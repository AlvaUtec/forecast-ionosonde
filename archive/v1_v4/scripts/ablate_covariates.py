"""
ablate_covariates.py — importancia por ABLACION (permutacion) + diagnostico de escalado.

Usa EXACTAMENTE las mismas ventanas que explain_tft_windows.py (misma semilla y
mismo muestreo), asi que `window_id` es comparable entre ambos resultados.

Por cada ventana se pronostica con varias VARIANTES y se guarda el error de cada una:

  pipe_sample   Como el pipeline actual: Scaler de Darts (ver nota 1) + num_samples=1
                (ver nota 2). Reproduce lo que hacen predict_test/unseen.
  pipe_median   Igual, pero tomando la MEDIANA (q0.50) en vez de una muestra.
  win_median    Escalado min-max con el propio CONTEXTO de la ventana + mediana.
                Es la referencia para la ablacion.
  abl:<var>     La referencia (ABL_REF) con la covariable <var> permutada en el tiempo dentro
                del contexto (rompe su relacion temporal, conserva su distribucion).
  abl:exogenas  Kp y F10.7obs permutadas a la vez (solo modelos Helio).
  abl:todas     Todas las covariables pasadas permutadas (queda solo el target).

Con --static_only (descomposicion de la predictibilidad, nov-2026) se calculan solo:
  pipe_median   referencia (requiere --scalers ckpt).
  abl:todas     igual que arriba (misma permutacion por ventana: sirve de control contra la corrida previa).
  abl:estaticas Latitude, Longitude y QD_Lat reemplazadas por las de OTRA estacion de entrenamiento,
                elegida al azar por ventana (el modelo cree estar en otra estacion; valores que si vio).
  abl:todo      abl:todas + abl:estaticas: solo queda la historia propia y el calendario (hora, dia del ano).
  y se escribe en ablation_static[_helio]/{target}/ sin tocar la ablacion anterior.

Importancia por ablacion de <var> = MAE(abl:<var>) - MAE(ABL_REF).
ABL_REF = pipe_median con --scalers ckpt (v4: escala global de entrenamiento),
          win_median con --scalers refit (v3: escala por chunk).

NOTA 1 (escalado). `Scaler()` de Darts con una LISTA de series ajusta un min-max
POR SERIE (global_fit=False). En entrenamiento cada chunk se normalizo con su
propio rango. En inferencia, `scaler.transform(serie_suelta)` usa el min-max del
PRIMER chunk de train (MILL) para cualquier estacion, y `transform(lista)` usa el
del chunk i de train para la serie i. El modelo recibe entonces entradas en una
escala distinta a la de entrenamiento. `win_median` normaliza con el rango del
contexto de 21 dias, que es lo mas parecido a lo que vio el modelo y no usa el futuro.

NOTA 2 (muestreo). Con QuantileRegression, `predict(num_samples=1)` NO devuelve la
mediana: sortea un cuantil al azar por paso. `predict_likelihood_parameters=True`
devuelve los cuantiles; aqui se usa q0.50.

Salida: inference/{results_dir}/ablation[_helio]/{target}/
  {EST}_abl_summary.parquet   una fila por (ventana, variante): mae, rmse, bias, kp_max...
  {EST}_abl_steps.parquet     una fila por (ventana, variante, paso): y_true, y_pred
"""
import os, glob, argparse, warnings, logging, time, json
import pandas as pd
import numpy as np

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"

from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel

from pytorch_lightning.callbacks import Callback


class TimeBudgetCallback(Callback):
    """Stub para deserializar checkpoints de train_tft.py / train_tft_v2.py."""
    def __init__(self, job_duration_hours=6.0, buffer_minutes=20.0):
        self.deadline = time.time() + job_duration_hours * 3600 - buffer_minutes * 60
        self.triggered = False

    def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):
        pass


class StopAfterNEpochs(Callback):
    """Stub para deserializar checkpoints entrenados con train_tft_v2.py."""
    def __init__(self, epochs_to_run: int = 1):
        self.epochs_to_run = epochs_to_run
        self.epochs_this_run = 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

    def on_train_epoch_end(self, trainer, pl_module):
        pass



class TrainLossMeter(Callback):
    """Stub para deserializar modelos entrenados con train_tft_v4.py."""
    def __init__(self):
        self.total, self.n = 0.0, 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

# ── ARGS ───────────────────────────────────────────────────────────────────────
parser = argparse.ArgumentParser()
parser.add_argument('--ckpt',       type=str, default='last')
parser.add_argument('--results_dir', type=str, default='results',
                    help="Subcarpeta de inference/ donde se escribe (p.ej. results_v3)")
parser.add_argument('--model_name', type=str, default='TFT_Exp_21_Dias')
parser.add_argument('--days',       type=int, default=21)
parser.add_argument('--use_helio_params', action='store_true',
                    help="El MODELO usa Kp y F10.7obs como past covariates")
parser.add_argument('--no_scalef2', action='store_true',
                    help="Excluye scaleF2 de las past covariates")
parser.add_argument('--target', type=str, default='foF2',
                    choices=['foF2', 'hF2', 'hmF2', 'TEC'])
parser.add_argument('--n_windows', type=int, default=40,
                    help="Ventanas a muestrear por estacion")
parser.add_argument('--period', type=str, default='test',
                    choices=['test', 'all'],
                    help="'test' restringe las ventanas a 2024-2025")
parser.add_argument('--seed', type=int, default=42)
parser.add_argument('--batch_windows', type=int, default=16,
                    help="Ventanas por llamada a predict")
parser.add_argument('--stations', nargs='*', default=None,
                    help="Por defecto: MILL JICA GRAH PRUH EGLI")
parser.add_argument('--scalers', type=str, default='refit', choices=['refit', 'ckpt'],
                    help="ckpt: las variantes pipe_* usan checkpoints/{MODEL}/scalers.pkl (v4)")
parser.add_argument('--data_dir', type=str, default='TFT_Chunks_Ready',
                    help="Carpeta de chunks (TFT_Chunks_TEC para los experimentos con TEC)")
parser.add_argument('--covs', nargs='*', default=None,
                    help="Reemplaza la lista de past covariates (p.ej. --covs tec_missing para TEC univariado)")
parser.add_argument('--extra_covs', nargs='*', default=[],
                    help="Covariables extra a agregar (p.ej. --extra_covs TEC)")
parser.add_argument('--slot', type=str, default=None, choices=['base', 'helio'],
                    help="Carpeta de salida: 'helio' escribe en *_helio aunque el modelo no use Kp/F10.7 (pares con/sin TEC)")
parser.add_argument('--static_only', action='store_true',
                    help="Solo pipe_median, abl:todas, abl:estaticas y abl:todo, en ablation_static[_helio]/")
args = parser.parse_args()
if args.static_only and args.scalers != 'ckpt':
    parser.error("--static_only requiere --scalers ckpt (referencia pipe_median, modelos v4)")

BASE_DIR   = os.environ.get("IONO_BASE_DIR", "/home/alvamau/forecast/ionosonde_coverage")
DATA_DIR   = os.path.join(BASE_DIR, args.data_dir)
HELIO_DIR  = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
WORK_DIR   = os.path.join(BASE_DIR, "checkpoints")

TARGET_COL = args.target

SUBDIR  = "ablation_helio" if (args.use_helio_params if args.slot is None else args.slot == 'helio') else "ablation"
if args.static_only:
    SUBDIR = SUBDIR.replace("ablation", "ablation_static")
OUT_DIR = os.path.join(BASE_DIR, "inference", args.results_dir, SUBDIR, TARGET_COL)

STATIONS_TRAIN  = ["MILL", "JICA", "GRAH"]
STATIONS_UNSEEN = ["PRUH", "EGLI"]
ALL_STATIONS    = args.stations if args.stations else (STATIONS_TRAIN + STATIONS_UNSEEN)

INPUT_CHUNK      = args.days * 96
FORECAST_HORIZON = 24
MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON
TRAIN_END        = pd.Timestamp('2022-12-31 23:59:59')
TEST_START       = pd.Timestamp('2024-01-01 00:00:00')

ALL_IONO_COLS = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
PAST_COV_COLS = [c for c in ALL_IONO_COLS if c != TARGET_COL] + ['is_missing']
if args.no_scalef2 and 'scaleF2' in PAST_COV_COLS:
    PAST_COV_COLS = [c for c in PAST_COV_COLS if c != 'scaleF2']
if args.covs is not None:
    PAST_COV_COLS = list(args.covs)
PAST_COV_COLS += [c for c in args.extra_covs if c not in PAST_COV_COLS and c != TARGET_COL]
HELIO_COLS = ['Kp', 'F10.7obs']

os.makedirs(OUT_DIR, exist_ok=True)
print("=" * 70)
print(f"ABLATION — Modelo: {args.model_name} | ckpt: {args.ckpt}")
print(f"Target        : {TARGET_COL}")
print(f"Helio en modelo: {'SI' if args.use_helio_params else 'NO'}")
print(f"Past cov cols : {PAST_COV_COLS + (HELIO_COLS if args.use_helio_params else [])}")
print(f"Ventanas/est  : {args.n_windows}  | periodo: {args.period}")
print(f"Salida        : {OUT_DIR}")
print("=" * 70, flush=True)


# ── CARGA ──────────────────────────────────────────────────────────────────────
def load_helio_df(archivo, estacion, index):
    """Carga el gemelo Helio de un chunk SIEMPRE (para etiquetado geomagnetico),
    independientemente de si el modelo lo usa como covariable. None si no existe."""
    helio_path = os.path.join(HELIO_DIR, estacion, os.path.basename(archivo))
    if not os.path.exists(helio_path):
        return None
    dfh = pd.read_parquet(helio_path)
    if not isinstance(dfh.index, pd.DatetimeIndex):
        dfh.index = pd.to_datetime(dfh.index)
    dfh = dfh.reindex(index)
    if dfh.isna().any().any():
        dfh = dfh.interpolate('linear').ffill().bfill()
    return dfh


def load_chunk_full(archivo, estacion, need_helio_for_model):
    """Devuelve (ts_t, ts_p, dfh) o None. dfh puede ser None si no hay gemelo."""
    df = pd.read_parquet(archivo)
    if len(df) < MIN_LENGTH:
        return None
    if not isinstance(df.index, pd.DatetimeIndex):
        df.index = pd.to_datetime(df.index)

    float_cols = df.select_dtypes(include=['float64', 'float32']).columns
    df[float_cols] = df[float_cols].astype(np.float32)

    dfh = load_helio_df(archivo, estacion, df.index)

    cols_to_use = list(PAST_COV_COLS)
    if need_helio_for_model:
        if dfh is None:
            return None
        for col in HELIO_COLS:
            df[col] = dfh[col].astype(np.float32).values
        cols_to_use = cols_to_use + HELIO_COLS

    static_df = pd.DataFrame({
        'Latitude':  [df['Latitude'].iloc[0]],
        'Longitude': [df['Longitude'].iloc[0]],
        'QD_Lat':    [df['QD_Lat'].iloc[0]]
    }).astype(np.float32)

    ts_t = TimeSeries.from_dataframe(df, value_cols=[TARGET_COL],
                                     static_covariates=static_df).astype(np.float32)
    ts_p = TimeSeries.from_dataframe(df, value_cols=cols_to_use).astype(np.float32)
    return ts_t, ts_p, dfh


# ── SCALERS (refit desde train, igual que el resto de scripts) ─────────────────
print("Refiteando scalers desde train set...", flush=True)
train_t, train_p = [], []
for station in STATIONS_TRAIN:
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet"))):
        res = load_chunk_full(archivo, station, args.use_helio_params)
        if res is None:
            continue
        ts_t, ts_p, _ = res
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
print(f"  Scalers ajustados sobre {len(train_t)} chunks de train.", flush=True)


def resolve_last_ckpt(ckpt_dir):
    last_path = os.path.join(ckpt_dir, "last.ckpt")
    if os.path.exists(last_path):
        return "last.ckpt"
    candidates = glob.glob(os.path.join(ckpt_dir, "last-epoch=*.ckpt"))
    if not candidates:
        candidates = glob.glob(os.path.join(ckpt_dir, "*.ckpt"))
    if not candidates:
        raise FileNotFoundError(f"No se encontro ningun checkpoint en {ckpt_dir}")
    return os.path.basename(max(candidates, key=os.path.getmtime))


ckpt_dir = os.path.join(WORK_DIR, args.model_name, "checkpoints")
if args.ckpt == 'bestval':
    from ckpt_utils import resolve_bestval_ckpt
    ckpt_file = resolve_bestval_ckpt(ckpt_dir)
elif args.ckpt.endswith('.ckpt'):
    ckpt_file = args.ckpt
elif args.ckpt == 'last':
    ckpt_file = resolve_last_ckpt(ckpt_dir)
else:
    cands = glob.glob(os.path.join(ckpt_dir, "best-epoch=*.ckpt"))
    ckpt_file = os.path.basename(min(cands,
                 key=lambda f: float(f.split("val_loss=")[1].replace(".ckpt", ""))))
print(f"[+] Checkpoint: {ckpt_file}", flush=True)

model = TFTModel.load_from_checkpoint(model_name=args.model_name, work_dir=WORK_DIR,
                                      best=False, file_name=ckpt_file)



# ── UTILIDADES ─────────────────────────────────────────────────────────────────
MODEL_COV_COLS = list(PAST_COV_COLS) + (HELIO_COLS if args.use_helio_params else [])
NO_SCALE = {'is_missing', 'tec_missing'}          # binaria: en train queda 0/1 con o sin escalar
ABL_REF = 'pipe_median' if args.scalers == 'ckpt' else 'win_median'   # escala en la que se permuta
QUANTILES = [0.1, 0.5, 0.9]
Q50 = QUANTILES.index(0.5)


def vals2d(ts):
    return ts.values(copy=True).astype(np.float64).reshape(len(ts), -1)


def make_ts(template, arr2d):
    return template.with_values(arr2d.astype(np.float32).reshape(arr2d.shape[0], arr2d.shape[1], 1))


def minmax_params(arr_ctx):
    lo = np.nanmin(arr_ctx, axis=0)
    hi = np.nanmax(arr_ctx, axis=0)
    rg = np.where((hi - lo) > 0, hi - lo, 1.0)
    return lo, rg


def median_of(pred):
    """pred con predict_likelihood_parameters=True: componentes q0.10, q0.50, q0.90."""
    v = pred.values(copy=True).reshape(len(pred), -1)
    return v[:, Q50] if v.shape[1] == len(QUANTILES) else v[:, 0]


def metrics(y_pred, y_true):
    e = y_pred - y_true
    return dict(mae=float(np.nanmean(np.abs(e))), rmse=float(np.sqrt(np.nanmean(e ** 2))),
                bias=float(np.nanmean(e)))


def run_predict(series, covs, likelihood_params):
    return model.predict(n=FORECAST_HORIZON, series=series, past_covariates=covs,
                         num_samples=1, predict_likelihood_parameters=likelihood_params,
                         batch_size=64, verbose=False)


# estaticas de cada estacion de entrenamiento (para abl:estaticas)
STATIC_DF = {}
for st in STATIONS_TRAIN:
    fs = sorted(glob.glob(os.path.join(DATA_DIR, st, "*.parquet")))
    if fs:
        d0 = pd.read_parquet(fs[0], columns=['Latitude', 'Longitude', 'QD_Lat'])
        STATIC_DF[st] = pd.DataFrame({c: [d0[c].iloc[0]] for c in ['Latitude', 'Longitude', 'QD_Lat']}).astype(np.float32)
if args.static_only:
    print("Estaticas de entrenamiento: " + "; ".join(f"{k} {v.values.ravel().round(2).tolist()}" for k, v in STATIC_DF.items()), flush=True)

# ── LOOP PRINCIPAL ─────────────────────────────────────────────────────────────
rng      = np.random.default_rng(args.seed)       # MISMO uso que explain_tft_windows.py
rng_perm = np.random.default_rng(args.seed + 1)   # aparte, para no alterar el muestreo
rng_stat = np.random.default_rng(args.seed + 2)   # estacion donante de abl:estaticas
manifest = dict(model=args.model_name, ckpt=ckpt_file, target=TARGET_COL,
                use_helio_params=bool(args.use_helio_params), n_windows=args.n_windows,
                period=args.period, seed=args.seed, covariates=MODEL_COV_COLS, stations={})

for station in ALL_STATIONS:
    t_station = time.time()
    print(f"\n{'='*60}\nEstacion: {station}", flush=True)
    archivos = sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))

    candidatos, cache = [], {}
    for archivo in archivos:
        res = load_chunk_full(archivo, station, args.use_helio_params)
        if res is None:
            continue
        ts_t, ts_p, dfh = res
        n_steps = len(ts_t) - INPUT_CHUNK - FORECAST_HORIZON
        if n_steps <= 0:
            continue
        cache[archivo] = (ts_t, ts_p, dfh)
        for off in range(0, n_steps + 1, FORECAST_HORIZON):
            t0 = ts_t.time_index[INPUT_CHUNK + off]
            if args.period == 'test' and t0 < TEST_START:
                continue
            candidatos.append((archivo, off, t0))

    if not candidatos:
        print("  [SKIP] sin ventanas candidatas", flush=True)
        manifest['stations'][station] = dict(n_candidatos=0, n_ok=0)
        continue

    k = min(args.n_windows, len(candidatos))
    idx = np.sort(rng.choice(len(candidatos), size=k, replace=False))
    seleccion = [candidatos[i] for i in idx]
    print(f"  Ventanas candidatas: {len(candidatos)} | muestreadas: {k}", flush=True)

    rows_sum, rows_step = [], []
    n_ok = 0

    for b0 in range(0, k, args.batch_windows):
        lote = list(enumerate(seleccion))[b0: b0 + args.batch_windows]
        try:
            S_med, C_med, meta_med = [], [], []     # variantes con mediana
            S_smp, C_smp, meta_smp = [], [], []     # pipe_sample
            info = {}
            for wid, (archivo, off, t0) in lote:
                ts_t, ts_p, dfh = cache[archivo]
                a, b = off, off + INPUT_CHUNK + FORECAST_HORIZON
                t_win, p_win = ts_t[a:b], ts_p[a:b]
                y_true = vals2d(t_win)[INPUT_CHUNK:, 0]
                ctx_raw = vals2d(t_win)[:INPUT_CHUNK, 0]

                kp_mean = kp_max = f107_mean = np.nan
                if dfh is not None:
                    seg = dfh.iloc[a:b]
                    if 'Kp' in seg:
                        kp_mean = float(np.nanmean(seg['Kp'].values)); kp_max = float(np.nanmax(seg['Kp'].values))
                    if 'F10.7obs' in seg:
                        f107_mean = float(np.nanmean(seg['F10.7obs'].values))

                # --- escalado del pipeline (Scaler de Darts, primer chunk de train) ---
                t_pipe = scaler_t.transform(t_win).astype(np.float32)
                p_pipe = scaler_p.transform(p_win).astype(np.float32)
                if not args.static_only:
                    S_smp.append(t_pipe[:INPUT_CHUNK]); C_smp.append(p_pipe); meta_smp.append((wid, 'pipe_sample'))
                S_med.append(t_pipe[:INPUT_CHUNK]); C_med.append(p_pipe); meta_med.append((wid, 'pipe_median'))

                # --- escalado por contexto de la ventana ---
                T = vals2d(t_win); P = vals2d(p_win)
                t_lo, t_rg = minmax_params(T[:INPUT_CHUNK])
                p_lo, p_rg = minmax_params(P[:INPUT_CHUNK])
                for jc, c in enumerate(MODEL_COV_COLS):
                    if c in NO_SCALE:
                        p_lo[jc], p_rg[jc] = 0.0, 1.0
                Tw = (T - t_lo) / t_rg
                Pw = (P - p_lo) / p_rg
                t_w = make_ts(t_win, Tw)[:INPUT_CHUNK]
                if not args.static_only:
                    S_med.append(t_w); C_med.append(make_ts(p_win, Pw)); meta_med.append((wid, 'win_median'))

                grupos = {f"abl:{c}": [jc] for jc, c in enumerate(MODEL_COV_COLS)}
                if args.use_helio_params:
                    grupos["abl:exogenas"] = [MODEL_COV_COLS.index(c) for c in HELIO_COLS]
                grupos["abl:todas"] = list(range(len(MODEL_COV_COLS)))
                if args.static_only:
                    grupos = {"abl:todas": grupos["abl:todas"]}
                perm = rng_perm.permutation(INPUT_CHUNK)   # una por ventana, igual que la corrida completa
                if ABL_REF == 'pipe_median':
                    P_ref, t_ref, p_tmpl = vals2d(p_pipe), t_pipe[:INPUT_CHUNK], p_pipe
                else:
                    P_ref, t_ref, p_tmpl = Pw, t_w, p_win
                for nombre, cols in grupos.items():
                    Pa = P_ref.copy()
                    for jc in cols:
                        Pa[:INPUT_CHUNK, jc] = P_ref[:INPUT_CHUNK, jc][perm]
                    S_med.append(t_ref); C_med.append(make_ts(p_tmpl, Pa)); meta_med.append((wid, nombre))
                static_from = None
                if args.static_only:
                    static_from = str(rng_stat.choice([s for s in STATIONS_TRAIN if s != station and s in STATIC_DF]))
                    t_sw = t_ref.with_static_covariates(STATIC_DF[static_from])
                    S_med.append(t_sw); C_med.append(p_tmpl); meta_med.append((wid, 'abl:estaticas'))
                    S_med.append(t_sw); C_med.append(make_ts(p_tmpl, Pa)); meta_med.append((wid, 'abl:todo'))  # Pa = abl:todas

                info[wid] = dict(y_true=y_true, t_lo=float(t_lo[0]), t_rg=float(t_rg[0]),
                                 base=dict(window_id=wid, station=station, chunk=os.path.basename(archivo),
                                           offset=off, t0=t0, hour_utc=int(pd.Timestamp(t0).hour),
                                           static_from=static_from,
                                           kp_mean=kp_mean, kp_max=kp_max, f107_mean=f107_mean,
                                           target_std_ctx=float(np.nanstd(ctx_raw)),
                                           mae_persistence=float(np.nanmean(np.abs(ctx_raw[-1] - y_true)))))

            preds_med = run_predict(S_med, C_med, True)
            preds_smp = run_predict(S_smp, C_smp, False) if S_smp else []

            def guardar(wid, variante, y_pred):
                d = info[wid]
                row = dict(d['base']); row['variant'] = variante
                row.update(metrics(y_pred, d['y_true']))
                rows_sum.append(row)
                for h in range(FORECAST_HORIZON):
                    rows_step.append(dict(window_id=wid, station=station, variant=variante,
                                          horizon_h=(h + 1) * 0.25,
                                          y_true=float(d['y_true'][h]), y_pred=float(y_pred[h])))

            for (wid, variante), pr in zip(meta_med, preds_med):
                med = median_of(pr)
                if variante == 'pipe_median' or (variante.startswith('abl:') and ABL_REF == 'pipe_median'):
                    ts_med = TimeSeries.from_times_and_values(pr.time_index, med.astype(np.float32))
                    y_pred = scaler_t.inverse_transform(ts_med).values().ravel().astype(np.float64)
                else:
                    y_pred = med * info[wid]['t_rg'] + info[wid]['t_lo']
                guardar(wid, variante, y_pred)
            for (wid, variante), pr in zip(meta_smp, preds_smp):
                y_pred = scaler_t.inverse_transform(pr).values().ravel().astype(np.float64)
                guardar(wid, variante, y_pred)

            n_ok += len(lote)
            print(f"    {min(b0 + args.batch_windows, k)}/{k} ventanas ({time.time()-t_station:.0f}s)", flush=True)
        except Exception as e:
            import traceback
            print(f"    [ERROR] lote {b0}: {type(e).__name__}: {e}", flush=True)
            traceback.print_exc()
            continue

    if rows_sum:
        pd.DataFrame(rows_sum).to_parquet(os.path.join(OUT_DIR, f"{station}_abl_summary.parquet"), index=False)
        pd.DataFrame(rows_step).to_parquet(os.path.join(OUT_DIR, f"{station}_abl_steps.parquet"), index=False)
        s = pd.DataFrame(rows_sum).groupby('variant')['mae'].mean().round(2)
        print(f"  [OK] {n_ok}/{k} ventanas ({time.time()-t_station:.0f}s). MAE medio por variante:", flush=True)
        print(s.to_string(), flush=True)
    manifest['stations'][station] = dict(n_candidatos=len(candidatos), n_ok=n_ok)

with open(os.path.join(OUT_DIR, "_manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2, default=str)
print("\n[DONE] Ablacion completa.", flush=True)
