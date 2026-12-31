"""
Inferencia Zero-Shot — Estaciones no vistas (PRUH, EGLI)
Uso: python predict_unseen.py --stations PRUH EGLI --ckpt last --model_name TFT_Exp_21_Dias
     python predict_unseen.py --stations PRUH EGLI --ckpt last --model_name TFT_Exp_21_Dias_Helio --use_helio_params --no_scalef2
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
parser.add_argument('--stations',   nargs='+', default=['PRUH', 'EGLI'])
parser.add_argument('--ckpt',       type=str,  default='last')
parser.add_argument('--results_dir', type=str, default='results',
                    help="Subcarpeta de inference/ donde se escribe (p.ej. results_v3)")
parser.add_argument('--model_name', type=str,  default='TFT_Exp_21_Dias')
parser.add_argument('--days',       type=int,  default=21)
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
parser.add_argument('--batch_size', type=int, default=64,
                    help="Ventanas por llamada a predict (solo con --median; guarda q0.10, q0.50 y q0.90)")
args = parser.parse_args()

BASE_DIR         = os.environ.get("IONO_BASE_DIR", "/home/alvamau/forecast/ionosonde_coverage")
DATA_DIR         = os.path.join(BASE_DIR, args.data_dir)
HELIO_DIR        = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")

TARGET_COL       = args.target

UNSEEN_SUBDIR    = "unseen_helio" if (args.use_helio_params if args.slot is None else args.slot == 'helio') else "unseen"
OUT_DIR          = os.path.join(BASE_DIR, "inference", args.results_dir, UNSEEN_SUBDIR)
OUT_DIR = os.path.join(OUT_DIR, TARGET_COL)   # tambien foF2 (antes iba sin subcarpeta y se copiaba a mano)

STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]

INPUT_CHUNK      = args.days * 96
FORECAST_HORIZON = 24
MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON
TRAIN_END        = pd.Timestamp('2022-12-31 23:59:59')


class TrainLossMeter(Callback):
    """Stub para deserializar modelos entrenados con train_tft_v4.py."""
    def __init__(self):
        self.total, self.n = 0.0, 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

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
print(f"PREDICT UNSEEN — Modelo: {args.model_name} | ckpt: {args.ckpt}")
print(f"Target       : {TARGET_COL}")
print(f"Estaciones   : {args.stations}")
print(f"Helio params : {'SÍ' if args.use_helio_params else 'NO'}")
print(f"Past cov cols: {PAST_COV_COLS + (HELIO_COLS if args.use_helio_params else [])}")
print(f"Salida       : {OUT_DIR}")
print("=" * 60)


def load_chunk_full(archivo, estacion):
    """Carga un chunk (con merge Helio si corresponde). Devuelve (ts_t, ts_p, df) o None."""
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


# ── SCALER desde train ─────────────────────────────────────────────────────────
print("Refiteando scalers desde train set...")
train_t, train_p = [], []
for station in STATIONS_TRAIN:
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet"))):
        res = load_chunk_full(archivo, station)
        if res is None:
            continue
        ts_t, ts_p = res
        try:
            if ts_t.end_time() <= TRAIN_END:
                train_t.append(ts_t); train_p.append(ts_p)
        except Exception:
            pass

scaler_t = Scaler(); scaler_p = Scaler()
scaler_t.fit(train_t); scaler_p.fit(train_p)
if args.scalers == 'ckpt':
    from ckpt_utils import load_training_scalers
    scaler_t, scaler_p = load_training_scalers(WORK_DIR, args.model_name)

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


# ── MODELO ────────────────────────────────────────────────────────────────────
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

print(f"[+] Modelo: {ckpt_file}")
model = TFTModel.load_from_checkpoint(
    model_name=args.model_name, work_dir=WORK_DIR,
    best=False, file_name=ckpt_file
)

# ── INFERENCIA POR ESTACIÓN UNSEEN ────────────────────────────────────────────
for station in args.stations:
    print(f"\nEstación: {station}")
    archivos = sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))
    all_rows = []

    for chunk_idx, archivo in enumerate(archivos):
        res = load_chunk_full(archivo, station)
        if res is None:
            print(f"  [SKIP] {os.path.basename(archivo)} — muy corto o sin Helio")
            continue
        ts_t, ts_p = res

        ts_sc = scaler_t.transform(ts_t).astype(np.float32)
        tp_sc = scaler_p.transform(ts_p).astype(np.float32)
        ts_real = ts_t if args.scalers == 'ckpt' else scaler_t.inverse_transform(ts_sc)

        n_steps = len(ts_sc) - INPUT_CHUNK
        if args.median:
            # camino por lotes: mismos origenes que el bucle de abajo, guarda los tres cuantiles
            from ckpt_utils import predict_quantiles
            ends = []
            for step in range(0, len(ts_sc) - INPUT_CHUNK, FORECAST_HORIZON):
                end_ctx = INPUT_CHUNK + step
                if end_ctx + FORECAST_HORIZON > len(ts_sc):
                    break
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
                            'station':      station,
                            'chunk_idx':    chunk_idx,
                            'chunk_file':   os.path.basename(archivo),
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
            ctx_t = ts_sc[:end_ctx]
            ctx_p = tp_sc[:end_ctx + FORECAST_HORIZON]

            try:
                pred      = model.predict(n=FORECAST_HORIZON, series=ctx_t,
                                          past_covariates=ctx_p, num_samples=1,
                                          predict_likelihood_parameters=args.median)
                if args.median:
                    from ckpt_utils import median_series
                    pred = median_series(pred, TARGET_COL)
                pred_real = scaler_t.inverse_transform(pred)
                true_win  = ts_real[end_ctx: end_ctx + FORECAST_HORIZON]
                pred_vals = pred_real.to_dataframe()
                true_vals = true_win.to_dataframe()

                for h in range(FORECAST_HORIZON):
                    if h >= len(pred_vals) or h >= len(true_vals):
                        break
                    y_pred = float(pred_vals.iloc[h][TARGET_COL])
                    y_true = float(true_vals.iloc[h][TARGET_COL])
                    all_rows.append({
                        'station':      station,
                        'chunk_idx':    chunk_idx,
                        'chunk_file':   os.path.basename(archivo),
                        'time':         pred_vals.index[h],
                        'horizon_step': h + 1,
                        'horizon_h':    (h + 1) * 0.25,
                        f'{TARGET_COL}_true':    y_true,
                        f'{TARGET_COL}_q50':     y_pred,
                        'abs_error':    abs(y_pred - y_true),
                        'sq_error':     (y_pred - y_true) ** 2,
                        'pct_error':    abs(y_pred - y_true) / (abs(y_true) + 1e-8) * 100,
                    })
            except Exception:
                continue

    df_out = pd.DataFrame(all_rows)
    out_path = os.path.join(OUT_DIR, f"{station}_predictions.parquet")
    df_out.to_parquet(out_path, index=False)
    print(f"  [OK] {len(df_out)} predicciones → {out_path}")
    if len(df_out):
        print(f"  MAE: {df_out['abs_error'].mean():.4f} | RMSE: {np.sqrt(df_out['sq_error'].mean()):.4f}")
