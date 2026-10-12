"""
TFT Explainability MULTI-VENTANA — attention + variable importance + error por ventana.

A diferencia de explain_tft.py (que explica UNA sola ventana representativa por
estacion), este script muestrea N ventanas por estacion y, para cada una, guarda:

  - el perfil de atencion completo (peso por lag del encoder, promediado sobre
    los 24 pasos del horizonte, y tambien por paso del horizonte),
  - la variable importance (encoder / decoder / static),
  - el ERROR real del modelo en esa misma ventana (MAE / RMSE / bias),
  - el contexto geomagnetico de la ventana (Kp medio/max, F10.7 medio) — se carga
    SIEMPRE desde TFT_Chunks_Helio para etiquetar, aunque el modelo sea BASE y no
    use esas variables como covariables.

Esto es lo que permite responder "¿el attention predice el error?" y
"¿el patron de atencion cambia en tormenta geomagnetica?", que con una sola
ventana por estacion son preguntas imposibles de contestar.

Uso:
  python explain_tft_windows.py --ckpt last --model_name TFT_Exp_21_Dias_Base_hmF2 \
      --days 21 --no_scalef2 --target hmF2 --n_windows 40
  python explain_tft_windows.py --ckpt last --model_name TFT_Exp_21_Dias_Helio_v2_hmF2 \
      --days 21 --use_helio_params --no_scalef2 --target hmF2 --n_windows 40

Salida:
  inference/results/explainability_windows[_helio]/{target}/
      {EST}_win_summary.parquet     — 1 fila por ventana (error + stats de atencion + Kp)
      {EST}_win_profile.parquet     — perfil de atencion por lag y por ventana
      {EST}_win_importance.parquet  — importancia por variable y por ventana (formato largo)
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
from darts.explainability.tft_explainer import TFTExplainer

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
parser.add_argument('--stations', nargs='*', default=None,
                    help="Por defecto: MILL JICA GRAH PRUH EGLI")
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
args = parser.parse_args()

BASE_DIR   = "/home/alvamau/forecast/ionosonde_coverage"
DATA_DIR   = os.path.join(BASE_DIR, args.data_dir)
HELIO_DIR  = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
WORK_DIR   = os.path.join(BASE_DIR, "checkpoints")

TARGET_COL = args.target

SUBDIR  = "explainability_windows_helio" if (args.use_helio_params if args.slot is None else args.slot == 'helio') else "explainability_windows"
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
print(f"EXPLAIN WINDOWS — Modelo: {args.model_name} | ckpt: {args.ckpt}")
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


# ── ESTADISTICOS DE ATENCION ───────────────────────────────────────────────────
def attention_stats(profile, steps_per_hour=4.0):
    """profile: array de pesos sobre el encoder (indice 0 = mas antiguo,
    ultimo = mas reciente antes del forecast origin). Devuelve dict de stats."""
    p = np.asarray(profile, dtype=np.float64)
    p = np.where(np.isfinite(p), p, 0.0)
    s = p.sum()
    if s <= 0:
        return {}
    p = p / s
    n = len(p)
    # lag en horas hacia atras: el ultimo punto es lag ~0
    lag_h = (np.arange(n)[::-1] + 1) / steps_per_hour

    entropy = float(-(p[p > 0] * np.log(p[p > 0])).sum())
    entropy_norm = float(entropy / np.log(n))          # 1 = atencion uniforme
    com_h = float((p * lag_h).sum())                   # centro de masa (h atras)
    peak_h = float(lag_h[int(np.argmax(p))])
    frac_6h  = float(p[lag_h <= 6].sum())
    frac_24h = float(p[lag_h <= 24].sum())
    frac_7d  = float(p[lag_h <= 24 * 7].sum())
    # efectiva: cuantos pasos concentran el 50% / 90% de la masa (desde el mas reciente)
    cum = np.cumsum(p[::-1])
    eff50_h = float((np.searchsorted(cum, 0.50) + 1) / steps_per_hour)
    eff90_h = float((np.searchsorted(cum, 0.90) + 1) / steps_per_hour)
    # potencia diurna: energia del espectro de la atencion en el periodo 24 h
    try:
        pc = p - p.mean()
        spec = np.abs(np.fft.rfft(pc)) ** 2
        freqs = np.fft.rfftfreq(n, d=1.0 / steps_per_hour)   # ciclos por hora
        tot = spec[1:].sum()
        band = (freqs >= 1 / 26.0) & (freqs <= 1 / 22.0)
        diurnal_power = float(spec[band].sum() / tot) if tot > 0 else np.nan
        band12 = (freqs >= 1 / 13.0) & (freqs <= 1 / 11.0)
        semidiurnal_power = float(spec[band12].sum() / tot) if tot > 0 else np.nan
    except Exception:
        diurnal_power = semidiurnal_power = np.nan

    return dict(attn_entropy=entropy, attn_entropy_norm=entropy_norm,
                attn_com_h=com_h, attn_peak_h=peak_h,
                attn_frac_6h=frac_6h, attn_frac_24h=frac_24h, attn_frac_7d=frac_7d,
                attn_eff50_h=eff50_h, attn_eff90_h=eff90_h,
                attn_diurnal_power=diurnal_power,
                attn_semidiurnal_power=semidiurnal_power)


def get_attention_matrix(results):
    """Devuelve (matriz [n_tiempos x n_horizontes], indice temporal)."""
    attn = results.get_attention()
    try:
        adf = attn.to_dataframe()
    except Exception:
        adf = attn.pd_dataframe()
    return adf.values.astype(np.float64), adf.index


# ── LOOP PRINCIPAL ─────────────────────────────────────────────────────────────
rng = np.random.default_rng(args.seed)
manifest = dict(model=args.model_name, ckpt=ckpt_file, target=TARGET_COL,
                use_helio_params=bool(args.use_helio_params),
                n_windows=args.n_windows, period=args.period, seed=args.seed,
                stations={})

for station in ALL_STATIONS:
    t_station = time.time()
    print(f"\n{'='*60}\nEstacion: {station}", flush=True)
    archivos = sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))

    # 1) catalogo de ventanas candidatas (chunk, offset)
    candidatos = []
    cache = {}
    for archivo in archivos:
        res = load_chunk_full(archivo, station, args.use_helio_params)
        if res is None:
            continue
        ts_t, ts_p, dfh = res
        n_steps = len(ts_t) - INPUT_CHUNK - FORECAST_HORIZON
        if n_steps <= 0:
            continue
        cache[archivo] = (ts_t, ts_p, dfh)
        # un candidato cada FORECAST_HORIZON pasos (ventanas no solapadas en el target)
        for off in range(0, n_steps + 1, FORECAST_HORIZON):
            t0 = ts_t.time_index[INPUT_CHUNK + off]     # primer paso pronosticado
            if args.period == 'test' and t0 < TEST_START:
                continue
            candidatos.append((archivo, off, t0))

    if not candidatos:
        print("  [SKIP] sin ventanas candidatas en el periodo pedido", flush=True)
        manifest['stations'][station] = dict(n_candidatos=0, n_ok=0)
        continue

    k = min(args.n_windows, len(candidatos))
    idx = rng.choice(len(candidatos), size=k, replace=False)
    idx = np.sort(idx)
    seleccion = [candidatos[i] for i in idx]
    print(f"  Ventanas candidatas: {len(candidatos)} | muestreadas: {k}", flush=True)

    rows_summary, rows_profile, rows_imp = [], [], []
    n_ok = 0

    for wid, (archivo, off, t0) in enumerate(seleccion):
        try:
            ts_t, ts_p, dfh = cache[archivo]
            ts_sc = scaler_t.transform(ts_t).astype(np.float32)
            tp_sc = scaler_p.transform(ts_p).astype(np.float32)

            a, b = off, off + INPUT_CHUNK + FORECAST_HORIZON
            ts_win = ts_sc[a:b]
            tp_win = tp_sc[a:b]

            # --- explicacion ---
            explainer = TFTExplainer(model,
                                     background_series=ts_win,
                                     background_past_covariates=tp_win)
            results = explainer.explain()

            A, aidx = get_attention_matrix(results)      # [T x H]
            prof_all = np.nanmean(A, axis=1)             # promedio sobre horizontes
            # el encoder son los primeros INPUT_CHUNK puntos
            prof_enc = prof_all[:INPUT_CHUNK]
            stats = attention_stats(prof_enc)

            # --- error real del modelo en la MISMA ventana ---
            ctx_t = ts_sc[a: a + INPUT_CHUNK]
            ctx_p = tp_sc[a: b]
            pred = model.predict(n=FORECAST_HORIZON, series=ctx_t,
                                 past_covariates=ctx_p, num_samples=1,
                                 predict_likelihood_parameters=args.median)
            if args.median:
                from ckpt_utils import median_series
                pred = median_series(pred, TARGET_COL)
            pred_real = scaler_t.inverse_transform(pred).values().ravel()
            true_real = ts_t[a + INPUT_CHUNK: b].values().ravel()
            err = pred_real - true_real
            mae  = float(np.nanmean(np.abs(err)))
            rmse = float(np.sqrt(np.nanmean(err ** 2)))
            bias = float(np.nanmean(err))
            # error por paso del horizonte (para ver crecimiento con el horizonte)
            mae_h1 = float(np.nanmean(np.abs(err[:4])))    # primera hora
            mae_h6 = float(np.nanmean(np.abs(err[-4:])))   # ultima hora (h+6)

            # --- contexto geomagnetico de la ventana ---
            kp_mean = kp_max = f107_mean = np.nan
            if dfh is not None:
                seg = dfh.iloc[a: b]
                if 'Kp' in seg:
                    kp_mean = float(np.nanmean(seg['Kp'].values))
                    kp_max  = float(np.nanmax(seg['Kp'].values))
                if 'F10.7obs' in seg:
                    f107_mean = float(np.nanmean(seg['F10.7obs'].values))

            # --- variabilidad del target en el contexto y en el horizonte ---
            ctx_vals = ts_t[a: a + INPUT_CHUNK].values().ravel()
            tgt_std_ctx = float(np.nanstd(ctx_vals))
            tgt_std_hor = float(np.nanstd(true_real))
            # baseline de persistencia, para poner el MAE en contexto
            persist = float(np.nanmean(np.abs(ctx_vals[-1] - true_real)))

            row = dict(window_id=wid, station=station, chunk=os.path.basename(archivo),
                       offset=off, t0=t0, hour_utc=int(pd.Timestamp(t0).hour),
                       doy=int(pd.Timestamp(t0).dayofyear), year=int(pd.Timestamp(t0).year),
                       mae=mae, rmse=rmse, bias=bias, mae_h1=mae_h1, mae_h6=mae_h6,
                       mae_persistence=persist, skill_vs_persistence=float(1 - mae / persist) if persist > 0 else np.nan,
                       kp_mean=kp_mean, kp_max=kp_max, f107_mean=f107_mean,
                       target_std_ctx=tgt_std_ctx, target_std_horizon=tgt_std_hor)
            row.update(stats)

            # --- importancias ---
            fi = results.get_feature_importances()
            for tipo, key in (('encoder', 'encoder_importance'),
                              ('decoder', 'decoder_importance'),
                              ('static', 'static_covariates_importance')):
                try:
                    d = pd.DataFrame(fi[key])
                    if len(d) == 0:
                        continue
                    serie = d.iloc[0]
                    for var, val in serie.items():
                        rows_imp.append(dict(window_id=wid, station=station,
                                             type=tipo, variable=str(var),
                                             importance=float(val)))
                        if tipo == 'encoder':
                            row[f"imp_enc__{var}"] = float(val)
                        elif tipo == 'decoder':
                            row[f"imp_dec__{var}"] = float(val)
                except Exception as e:
                    print(f"    [WARN] importancias {tipo}: {e}", flush=True)

            rows_summary.append(row)

            # --- perfil de atencion (submuestreado a paso horario para no inflar el parquet) ---
            step = 4   # 1 punto por hora
            for j in range(0, INPUT_CHUNK, step):
                rows_profile.append(dict(window_id=wid, station=station,
                                         lag_h=float((INPUT_CHUNK - j) / 4.0),
                                         attn=float(prof_enc[j])))
            # atencion agregada por paso del horizonte (decoder)
            for h in range(A.shape[1]):
                rows_profile.append(dict(window_id=wid, station=station,
                                         lag_h=float(-(h + 1) / 4.0),   # negativo = futuro
                                         attn=float(np.nanmean(A[:INPUT_CHUNK, h]))))

            n_ok += 1
            if (wid + 1) % 10 == 0:
                print(f"    {wid+1}/{k} ventanas ({time.time()-t_station:.0f}s)", flush=True)

        except Exception as e:
            print(f"    [ERROR] ventana {wid} ({t0}): {type(e).__name__}: {e}", flush=True)
            continue

    if rows_summary:
        pd.DataFrame(rows_summary).to_parquet(
            os.path.join(OUT_DIR, f"{station}_win_summary.parquet"), index=False)
        pd.DataFrame(rows_profile).to_parquet(
            os.path.join(OUT_DIR, f"{station}_win_profile.parquet"), index=False)
        pd.DataFrame(rows_imp).to_parquet(
            os.path.join(OUT_DIR, f"{station}_win_importance.parquet"), index=False)
        print(f"  [OK] {n_ok}/{k} ventanas guardadas en {OUT_DIR} "
              f"({time.time()-t_station:.0f}s)", flush=True)
    else:
        print(f"  [WARN] ninguna ventana se pudo explicar para {station}", flush=True)

    manifest['stations'][station] = dict(n_candidatos=len(candidatos), n_ok=n_ok)

with open(os.path.join(OUT_DIR, "_manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2, default=str)

print("\n[DONE] Explainability multi-ventana completa.", flush=True)
