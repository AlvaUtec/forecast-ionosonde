"""
extract_attention_heads.py — atencion de CADA cabeza del TFT por separado (pedido del profesor).

La capa _InterpretableMultiHeadAttention de Darts calcula n_head mapas de atencion
y guarda todos en model.model._attn_out_weights con forma (lote, 24 pasos del
horizonte, n_head, 2016 + 24 posiciones). TFTExplainer los SUMA sobre las cabezas;
aqui se guardan por separado.

Usa EXACTAMENTE las mismas 300 ventanas por estacion de la ablacion (lee chunk y offset
de inference/{results_dir}/ablation[_helio]/{target}/{EST}_abl_summary.parquet), con
los scalers de entrenamiento (--scalers ckpt) y el mismo checkpoint (--ckpt bestval).

Salida: inference/{results_dir}/attention_heads[_helio]/{target}/
  {EST}_heads.npz          attn (ventanas, cabezas, 2040) en float16, promedio sobre los 24
                           pasos del horizonte; window_id; t0
  heads_summary.parquet    por ventana y cabeza: masa en las ultimas 24 h, en el decoder,
                           en el instante mas antiguo, entropia normalizada, centro de masa
                           (h) y energia espectral en la banda diurna (22-26 h)
  heads_profiles.parquet   perfil medio por estacion y cabeza (lag en horas)
  heads_corr.parquet       correlacion entre los perfiles medios de las cabezas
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
args = parser.parse_args()

BASE_DIR   = "/home/alvamau/forecast/ionosonde_coverage"
DATA_DIR   = os.path.join(BASE_DIR, args.data_dir)
HELIO_DIR  = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
WORK_DIR   = os.path.join(BASE_DIR, "checkpoints")

TARGET_COL = args.target

SUBDIR  = "ablation_helio" if (args.use_helio_params if args.slot is None else args.slot == 'helio') else "ablation"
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
print(f"ATTENTION HEADS — Modelo: {args.model_name} | ckpt: {args.ckpt}")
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


# ── LOOP PRINCIPAL: atencion por cabeza ─────────────────────────────────────
ABL_DIR = OUT_DIR                                   # ablation[_helio]/{target}
OUT_DIR = OUT_DIR.replace(os.sep + 'ablation', os.sep + 'attention_heads')
os.makedirs(OUT_DIR, exist_ok=True)
N_HEAD = int(model.model.multihead_attn.n_head)
L = INPUT_CHUNK + FORECAST_HORIZON
lag_h = (INPUT_CHUNK - np.arange(INPUT_CHUNK)) / 4.0          # posicion -> horas antes del origen
freqs = np.fft.rfftfreq(INPUT_CHUNK, d=0.25)                   # ciclos por hora
band = (freqs > 1 / 26) & (freqs < 1 / 22)
print(f"Cabezas: {N_HEAD} | ventanas desde {ABL_DIR}\nSalida: {OUT_DIR}", flush=True)

def metricas(enc, full):
    """enc: (n, INPUT_CHUNK) atencion del encoder; full: (n, L)."""
    tot = full.sum(axis=1) + 1e-12
    e = enc / (enc.sum(axis=1, keepdims=True) + 1e-12)
    ent = -(e * np.log(e + 1e-12)).sum(axis=1) / np.log(INPUT_CHUNK)
    P = np.abs(np.fft.rfft(e - e.mean(axis=1, keepdims=True), axis=1)) ** 2
    return dict(masa_ultimas_24h=enc[:, -96:].sum(axis=1) / tot,
                masa_decoder=full[:, INPUT_CHUNK:].sum(axis=1) / tot,
                masa_mas_antiguo_1h=enc[:, :4].sum(axis=1) / tot,
                entropia=ent, centro_masa_h=(e * lag_h).sum(axis=1),
                energia_diurna=P[:, band].sum(axis=1) / (P[:, 1:].sum(axis=1) + 1e-12))

rows, prof_rows, corr_rows = [], [], []
for station in ALL_STATIONS:
    f = os.path.join(ABL_DIR, f"{station}_abl_summary.parquet")
    if not os.path.exists(f):
        print(f"[SKIP] {station}: no existe {f}", flush=True); continue
    W = pd.read_parquet(f)
    W = W[W['variant'] == W['variant'].iloc[0]].drop_duplicates('window_id').sort_values('window_id')
    cache, A, ids, t0s = {}, [], [], []
    t_st = time.time()
    for b0 in range(0, len(W), args.batch_windows):
        S, C, lote_ids, lote_t0 = [], [], [], []
        for r in W.iloc[b0:b0 + args.batch_windows].itertuples():
            archivo = os.path.join(DATA_DIR, station, r.chunk)
            if archivo not in cache:
                cache[archivo] = load_chunk_full(archivo, station, args.use_helio_params)
            res = cache[archivo]
            if res is None:
                continue
            ts_t, ts_p, _ = res
            a, b = int(r.offset), int(r.offset) + L
            if b > len(ts_t):
                continue
            S.append(scaler_t.transform(ts_t[a:b]).astype(np.float32)[:INPUT_CHUNK])
            C.append(scaler_p.transform(ts_p[a:b]).astype(np.float32))
            lote_ids.append(int(r.window_id)); lote_t0.append(str(r.t0))
        if not S:
            continue
        model.predict(n=FORECAST_HORIZON, series=S, past_covariates=C, num_samples=1,
                      predict_likelihood_parameters=True, batch_size=len(S), verbose=False)
        w = model.model._attn_out_weights.detach().float().cpu().numpy()   # (B, 24, H, L)
        if w.shape[0] != len(S) or w.shape[2] != N_HEAD or w.shape[3] != L:
            raise RuntimeError(f"forma inesperada de _attn_out_weights: {w.shape} (lote {len(S)}, L {L})")
        A.append(w.mean(axis=1)); ids += lote_ids; t0s += lote_t0
    if not A:
        continue
    A = np.concatenate(A)                                              # (n, H, L)
    np.savez_compressed(os.path.join(OUT_DIR, f"{station}_heads.npz"), attn=A.astype(np.float16),
                        window_id=np.array(ids), t0=np.array(t0s))
    for h in range(N_HEAD):
        m = metricas(A[:, h, :INPUT_CHUNK], A[:, h, :])
        for i, wid in enumerate(ids):
            rows.append(dict(station=station, window_id=wid, head=h, **{k: float(v[i]) for k, v in m.items()}))
        perfil = A[:, h, :INPUT_CHUNK].mean(axis=0)
        horario = perfil.reshape(-1, 4).sum(axis=1)                    # 504 horas
        for k, val in enumerate(horario):
            prof_rows.append(dict(station=station, head=h, lag_h=int(504 - k), weight=float(val)))
    P = A[:, :, :INPUT_CHUNK].mean(axis=0)
    cc = np.corrcoef(P)
    for h1 in range(N_HEAD):
        for h2 in range(N_HEAD):
            corr_rows.append(dict(station=station, head_a=h1, head_b=h2, corr=float(cc[h1, h2])))
    print(f"  {station}: {len(ids)} ventanas ({time.time() - t_st:.0f}s)", flush=True)

pd.DataFrame(rows).to_parquet(os.path.join(OUT_DIR, 'heads_summary.parquet'), index=False)
pd.DataFrame(prof_rows).to_parquet(os.path.join(OUT_DIR, 'heads_profiles.parquet'), index=False)
pd.DataFrame(corr_rows).to_parquet(os.path.join(OUT_DIR, 'heads_corr.parquet'), index=False)
R = pd.DataFrame(rows)
if len(R):
    print(R.groupby('head')[['masa_ultimas_24h', 'masa_decoder', 'masa_mas_antiguo_1h', 'entropia',
                              'centro_masa_h', 'energia_diurna']].median().round(3).to_string())
print(f"[DONE] {OUT_DIR}", flush=True)
