"""
Inferencia Rolling — Test Set (2024-2025)
Uso: python predict_test.py --ckpt last|best --model_name TFT_Exp_21_Dias
     python predict_test.py --ckpt last --model_name TFT_Exp_21_Dias_Helio --use_helio_params --no_scalef2
"""

import os, glob, argparse, warnings, logging
import pandas as pd
import numpy as np

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"

from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel

import time

from pytorch_lightning.callbacks import Callback

class TimeBudgetCallback(Callback):

    def __init__(self, job_duration_hours=6.0, buffer_minutes=20.0):

        self.deadline = time.time() + job_duration_hours*3600 - buffer_minutes*60

        self.triggered = False

    def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):

        if time.time() >= self.deadline and not self.triggered:

            self.triggered = True

            trainer.should_stop = True


class StopAfterNEpochs(Callback):
    """Stub para poder deserializar checkpoints entrenados con train_tft_v2.py
    (guarda esta clase como parte de pl_trainer_kwargs). No se usa aqui para nada,
    solo permite que torch.load/unpickle encuentre la clase por nombre."""

    def __init__(self, epochs_to_run: int = 1):
        self.epochs_to_run = epochs_to_run
        self.epochs_this_run = 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

    def on_train_epoch_end(self, trainer, pl_module):
        pass




parser = argparse.ArgumentParser()
parser.add_argument('--ckpt',       type=str, default='last',           help="'last' o 'best'")
parser.add_argument('--results_dir', type=str, default='results',
                    help="Subcarpeta de inference/ donde se escribe (p.ej. results_v3)")
parser.add_argument('--model_name', type=str, default='TFT_Exp_21_Dias')
parser.add_argument('--days',       type=int, default=21)
parser.add_argument('--use_helio_params', action='store_true',
                    help="Agrega Kp y F10.7obs desde TFT_Chunks_Helio")
parser.add_argument('--no_scalef2', action='store_true',
                    help="Excluye scaleF2 de las past covariates")
parser.add_argument('--target', type=str, default='foF2',
                    choices=['foF2', 'hF2', 'hmF2', 'TEC'],
                    help="Variable objetivo a pronosticar (foF2, hF2=h'F2, o hmF2)")
parser.add_argument('--scalers', type=str, default='refit', choices=['refit', 'ckpt'],
                    help="refit: reajusta Scaler() sobre train (v3). ckpt: carga checkpoints/{MODEL}/scalers.pkl (v4)")
parser.add_argument('--median', action='store_true',
                    help="Usa la mediana (q0.50) en vez de una muestra de num_samples=1")
parser.add_argument('--data_dir', type=str, default='TFT_Chunks_Ready',
                    help="Carpeta de chunks (TFT_Chunks_TEC para los experimentos con TEC)")
parser.add_argument('--covs', nargs='*', default=None,
                    help="Reemplaza la lista de past covariates (p.ej. --covs tec_missing para TEC univariado)")
parser.add_argument('--extra_covs', nargs='*', default=[],
                    help="Covariables extra a agregar (p.ej. --extra_covs TEC)")
parser.add_argument('--slot', type=str, default=None, choices=['base', 'helio'],
                    help="Carpeta de salida: 'helio' escribe en *_helio aunque el modelo no use Kp/F10.7 (pares con/sin TEC)")
parser.add_argument('--test_mode', type=str, default='overlap', choices=['overlap', 'start'],
                    help="overlap: todo chunk que llega a 2024-2025, pronosticando solo con origen en el test "
                         "(el contexto puede venir de 2023). start: solo chunks que EMPIEZAN despues de 2023 "
                         "(comportamiento hasta nov-2026, que dejaba fuera casi todo MILL y el 1er semestre 2024 de GRAH)")
parser.add_argument('--batch_size', type=int, default=64,
                    help="Ventanas por llamada a predict (solo con --median; guarda q0.10, q0.50 y q0.90)")
args = parser.parse_args()


class TrainLossMeter(Callback):
    """Stub para deserializar modelos entrenados con train_tft_v4.py."""
    def __init__(self):
        self.total, self.n = 0.0, 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

# ── CONFIG ─────────────────────────────────────────────────────────────────────
BASE_DIR         = os.environ.get("IONO_BASE_DIR", "/home/alvamau/forecast/ionosonde_coverage")
DATA_DIR         = os.path.join(BASE_DIR, args.data_dir)
HELIO_DIR        = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")

TARGET_COL       = args.target

# Carpeta de salida: _helio si el flag está activo, más subcarpeta de target
# si no es foF2 (para no pisar los resultados del modelo original)
TEST_SUBDIR      = "test_helio" if (args.use_helio_params if args.slot is None else args.slot == 'helio') else "test"
OUT_DIR          = os.path.join(BASE_DIR, "inference", args.results_dir, TEST_SUBDIR, args.ckpt)
OUT_DIR = os.path.join(OUT_DIR, TARGET_COL)   # tambien foF2 (antes iba sin subcarpeta y se copiaba a mano)

STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]

INPUT_CHUNK      = args.days * 96
FORECAST_HORIZON = 24
MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON

TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')
VAL_END   = pd.Timestamp('2023-12-31 23:59:59')

# ── Columnas de past covariates (dinámicas según target y flags) ──────────────
ALL_IONO_COLS = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
PAST_COV_COLS = [c for c in ALL_IONO_COLS if c != TARGET_COL] + ['is_missing']
if args.no_scalef2 and 'scaleF2' in PAST_COV_COLS:
    PAST_COV_COLS = [c for c in PAST_COV_COLS if c != 'scaleF2']
if args.covs is not None:
    PAST_COV_COLS = list(args.covs)
PAST_COV_COLS += [c for c in args.extra_covs if c not in PAST_COV_COLS and c != TARGET_COL]
HELIO_COLS = ['Kp', 'F10.7obs']

os.makedirs(OUT_DIR, exist_ok=True)

print("=" * 60)
print(f"PREDICT TEST — Modelo: {args.model_name} | ckpt: {args.ckpt}")
print(f"Target       : {TARGET_COL}")
print(f"Helio params : {'SÍ' if args.use_helio_params else 'NO'}")
print(f"scaleF2      : {'EXCLUIDO' if args.no_scalef2 else 'incluido'}")
print(f"Past cov cols: {PAST_COV_COLS + (HELIO_COLS if args.use_helio_params else [])}")
print(f"Salida       : {OUT_DIR}")
print(f"Test mode    : {args.test_mode}")
print("=" * 60)


def load_chunk(archivo, estacion):
    """Carga un chunk, hace merge con Helio si corresponde, y devuelve (ts_t, ts_p) o None."""
    df = pd.read_parquet(archivo)
    if len(df) < MIN_LENGTH:
        return None
    if not isinstance(df.index, pd.DatetimeIndex):
        df.index = pd.to_datetime(df.index)

    float_cols = df.select_dtypes(include=['float64', 'float32']).columns
    df[float_cols] = df[float_cols].astype(np.float32)

    cols_to_use = list(PAST_COV_COLS)
    if args.use_helio_params:
        nombre     = os.path.basename(archivo)
        helio_path = os.path.join(HELIO_DIR, estacion, nombre)
        if not os.path.exists(helio_path):
            print(f"  [WARN] Sin gemelo Helio para {estacion}/{nombre} — se omite")
            return None
        df_helio = pd.read_parquet(helio_path)
        if not isinstance(df_helio.index, pd.DatetimeIndex):
            df_helio.index = pd.to_datetime(df_helio.index)
        df_helio = df_helio.reindex(df.index)
        if df_helio.isna().any().any():
            df_helio = df_helio.interpolate('linear').ffill().bfill()
        for col in HELIO_COLS:
            df[col] = df_helio[col].astype(np.float32).values
        cols_to_use = cols_to_use + HELIO_COLS

    static_df = pd.DataFrame({
        'Latitude':  [df['Latitude'].iloc[0]],
        'Longitude': [df['Longitude'].iloc[0]],
        'QD_Lat':    [df['QD_Lat'].iloc[0]]
    }).astype(np.float32)

    ts_t = TimeSeries.from_dataframe(df, value_cols=[TARGET_COL],
                                     static_covariates=static_df).astype(np.float32)
    ts_p = TimeSeries.from_dataframe(df, value_cols=cols_to_use).astype(np.float32)
    return ts_t, ts_p


# ── CARGA TODOS LOS CHUNKS (para refitear scalers) ─────────────────────────────
print("Cargando chunks para refitear scalers...")
all_targets, all_past = [], []

for station in STATIONS_TRAIN:
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet"))):
        res = load_chunk(archivo, station)
        if res is None:
            continue
        all_targets.append(res[0])
        all_past.append(res[1])

# Split y scaler — solo fitear sobre train
train_t, train_p, test_t, test_p = [], [], [], []
for t, p in zip(all_targets, all_past):
    try:
        if t.end_time() <= TRAIN_END:
            train_t.append(t); train_p.append(p)
        elif t.start_time() > VAL_END or (args.test_mode == 'overlap' and t.end_time() > VAL_END):
            test_t.append(t); test_p.append(p)
    except Exception:
        continue

print(f"  Train: {len(train_t)} series | Test: {len(test_t)} series")

scaler_t = Scaler(); scaler_p = Scaler()
scaler_t.fit(train_t); scaler_p.fit(train_p)
if args.scalers == 'ckpt':
    from ckpt_utils import load_training_scalers
    scaler_t, scaler_p = load_training_scalers(WORK_DIR, args.model_name)

test_t_sc = [s.astype(np.float32) for s in scaler_t.transform(test_t)]
test_p_sc = [s.astype(np.float32) for s in scaler_p.transform(test_p)]

def resolve_last_ckpt(ckpt_dir):
    """'last.ckpt' no siempre existe (Darts a veces solo guarda
    'last-epoch=N.ckpt'). Si falta, cae al .ckpt mas reciente por mtime."""
    last_path = os.path.join(ckpt_dir, "last.ckpt")
    if os.path.exists(last_path):
        return "last.ckpt"
    candidates = glob.glob(os.path.join(ckpt_dir, "last-epoch=*.ckpt"))
    if not candidates:
        candidates = glob.glob(os.path.join(ckpt_dir, "*.ckpt"))
    if not candidates:
        raise FileNotFoundError(f"No se encontro ningun checkpoint en {ckpt_dir}")
    return os.path.basename(max(candidates, key=os.path.getmtime))


# ── CARGA MODELO ───────────────────────────────────────────────────────────────
ckpt_dir = os.path.join(WORK_DIR, args.model_name, "checkpoints")
if args.ckpt == 'bestval':
    from ckpt_utils import resolve_bestval_ckpt
    ckpt_file = resolve_bestval_ckpt(ckpt_dir)
elif args.ckpt.endswith('.ckpt'):
    ckpt_file = args.ckpt
elif args.ckpt == 'last':
    ckpt_file = resolve_last_ckpt(ckpt_dir)
else:
    candidates = glob.glob(os.path.join(ckpt_dir, "best-epoch=*.ckpt"))
    ckpt_file  = os.path.basename(min(candidates,
                                      key=lambda f: float(f.split("val_loss=")[1].replace(".ckpt",""))))

print(f"\n[+] Cargando modelo desde: {ckpt_file}")
model = TFTModel.load_from_checkpoint(
    model_name=args.model_name, work_dir=WORK_DIR,
    best=False, file_name=ckpt_file
)

# ── INFERENCIA ROLLING ─────────────────────────────────────────────────────────
print("\nIniciando inferencia rolling sobre test set...")

station_map = {}
for ts, tp, t_orig in zip(test_t_sc, test_p_sc, test_t):
    lat = float(t_orig.static_covariates['Latitude'].values[0])
    lon = float(t_orig.static_covariates['Longitude'].values[0])
    key = f"{lat:.2f}_{lon:.2f}"
    if key not in station_map:
        station_map[key] = []
    station_map[key].append((ts, tp, t_orig))

coord_to_name = {}
for station in STATIONS_TRAIN:
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))[:1]:
        df = pd.read_parquet(archivo)
        lat = round(float(df['Latitude'].iloc[0]), 2)
        lon = round(float(df['Longitude'].iloc[0]), 2)
        coord_to_name[f"{lat:.2f}_{lon:.2f}"] = station

all_rows = []

for coord_key, series_list in station_map.items():
    station_name = coord_to_name.get(coord_key, coord_key)
    print(f"\n  Estación: {station_name} — {len(series_list)} chunks de test")

    for chunk_idx, (ts_sc, tp_sc, ts_orig) in enumerate(series_list):
        # con --scalers ckpt la verdad es el chunk crudo; con refit se mantiene el comportamiento v3
        ts_real = ts_orig if args.scalers == 'ckpt' else scaler_t.inverse_transform(ts_sc)
        n_steps = len(ts_sc) - INPUT_CHUNK
        if n_steps <= 0:
            continue

        if args.median:
            # camino por lotes: mismos origenes que el bucle de abajo, guarda los tres cuantiles
            from ckpt_utils import predict_quantiles
            ends = []
            for step in range(0, len(ts_sc) - INPUT_CHUNK, FORECAST_HORIZON):
                end_ctx = INPUT_CHUNK + step
                if end_ctx + FORECAST_HORIZON > len(ts_sc):
                    break
                if ts_sc.time_index[end_ctx] <= VAL_END:
                    continue
                ends.append(end_ctx)
            for b0 in range(0, len(ends), args.batch_size):
                lote = ends[b0:b0 + args.batch_size]
                S = [ts_sc[e - INPUT_CHUNK:e] for e in lote]
                C = [tp_sc[e - INPUT_CHUNK:e + FORECAST_HORIZON] for e in lote]
                try:
                    res = predict_quantiles(model, scaler_t, TARGET_COL, S, C, FORECAST_HORIZON)
                except Exception as ex:
                    print(f"    [SKIP lote {b0}] {ex}")
                    continue
                for e, (tidx, (q10, q50, q90)) in zip(lote, res):
                    yt_all = ts_real[e:e + FORECAST_HORIZON].values().ravel()
                    for h in range(min(len(q50), len(yt_all))):
                        y_true, y_pred = float(yt_all[h]), float(q50[h])
                        all_rows.append({
                            'station':      station_name,
                            'chunk_idx':    chunk_idx,
                            'time':         tidx[h],
                            'horizon_step': h + 1,
                            'horizon_h':    (h + 1) * 0.25,
                            f'{TARGET_COL}_true': y_true,
                            f'{TARGET_COL}_q50':  y_pred,
                            f'{TARGET_COL}_q10':  float(q10[h]),
                            f'{TARGET_COL}_q90':  float(q90[h]),
                            'abs_error':    abs(y_pred - y_true),
                            'sq_error':     (y_pred - y_true) ** 2,
                            'pct_error':    abs(y_pred - y_true) / (abs(y_true) + 1e-8) * 100,
                        })
            continue

        for step in range(0, n_steps, FORECAST_HORIZON):
            end_ctx = INPUT_CHUNK + step
            if end_ctx + FORECAST_HORIZON > len(ts_sc):
                break
            if ts_sc.time_index[end_ctx] <= VAL_END:
                continue   # el primer paso pronosticado debe caer en el test (2024-2025)

            ctx_t = ts_sc[:end_ctx]
            ctx_p = tp_sc[:end_ctx + FORECAST_HORIZON]

            try:
                pred = model.predict(
                    n               = FORECAST_HORIZON,
                    series          = ctx_t,
                    past_covariates = ctx_p,
                    num_samples     = 1,
                    predict_likelihood_parameters = args.median,
                )
            except Exception as e:
                print(f"    [SKIP step {step}] {e}")
                continue

            if args.median:
                from ckpt_utils import median_series
                pred = median_series(pred, TARGET_COL)
            pred_real = scaler_t.inverse_transform(pred)
            true_window = ts_real[end_ctx: end_ctx + FORECAST_HORIZON]

            pred_vals = pred_real.to_dataframe()
            true_vals = true_window.to_dataframe()

            for h in range(FORECAST_HORIZON):
                if h >= len(pred_vals) or h >= len(true_vals):
                    break
                t_idx       = pred_vals.index[h]
                y_pred_q50  = float(pred_vals.iloc[h][TARGET_COL])
                y_true      = float(true_vals.iloc[h][TARGET_COL])

                all_rows.append({
                    'station':     station_name,
                    'chunk_idx':   chunk_idx,
                    'time':        t_idx,
                    'horizon_step': h + 1,
                    'horizon_h':   (h + 1) * 0.25,
                    f'{TARGET_COL}_true':   y_true,
                    f'{TARGET_COL}_q50':    y_pred_q50,
                    'abs_error':   abs(y_pred_q50 - y_true),
                    'sq_error':    (y_pred_q50 - y_true) ** 2,
                    'pct_error':   abs(y_pred_q50 - y_true) / (abs(y_true) + 1e-8) * 100,
                })

# ── GUARDA RESULTADOS ──────────────────────────────────────────────────────────
df_out = pd.DataFrame(all_rows)

metrics_rows = []
for station in df_out['station'].unique():
    for h in df_out['horizon_step'].unique():
        mask = (df_out['station'] == station) & (df_out['horizon_step'] == h)
        sub  = df_out[mask]
        if len(sub) == 0:
            continue
        metrics_rows.append({
            'station':     station,
            'horizon_step': h,
            'horizon_h':   h * 0.25,
            'MAE':         sub['abs_error'].mean(),
            'RMSE':        np.sqrt(sub['sq_error'].mean()),
            'MAPE':        sub['pct_error'].mean(),
            'n_samples':   len(sub),
        })

df_metrics = pd.DataFrame(metrics_rows)

for station in df_out['station'].unique():
    pred_path = os.path.join(OUT_DIR, f"{station}_predictions.parquet")
    metr_path = os.path.join(OUT_DIR, f"{station}_metrics.parquet")
    df_out[df_out['station'] == station].to_parquet(pred_path, index=False)
    df_metrics[df_metrics['station'] == station].to_parquet(metr_path, index=False)
    print(f"  [OK] {station} → {pred_path}")

summary_path = os.path.join(OUT_DIR, "summary_metrics.parquet")
df_metrics.to_parquet(summary_path, index=False)
print(f"\n[DONE] Resumen guardado en {summary_path}")
print(df_metrics.groupby('horizon_step')[['MAE','RMSE','MAPE']].mean().to_string())
