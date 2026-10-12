"""
TFT Explainability — Variable importance + Attention maps
Uso: python explain_tft.py --ckpt last --model_name TFT_Exp_21_Dias
     python explain_tft.py --ckpt last --model_name TFT_Exp_21_Dias_Helio --use_helio_params --no_scalef2
"""

import os, glob, argparse, warnings, logging
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"

from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel
from darts.explainability.tft_explainer import TFTExplainer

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
parser.add_argument('--ckpt',       type=str, default='last')
parser.add_argument('--model_name', type=str, default='TFT_Exp_21_Dias')
parser.add_argument('--days',       type=int, default=21)
parser.add_argument('--use_helio_params', action='store_true',
                    help="Agrega Kp y F10.7obs desde TFT_Chunks_Helio")
parser.add_argument('--no_scalef2', action='store_true',
                    help="Excluye scaleF2 de las past covariates")
parser.add_argument('--target', type=str, default='foF2',
                    choices=['foF2', 'hF2', 'hmF2'],
                    help="Variable objetivo a pronosticar (foF2, hF2=h'F2, o hmF2)")
args = parser.parse_args()

BASE_DIR         = "/home/alvamau/forecast/ionosonde_coverage"
DATA_DIR         = os.path.join(BASE_DIR, "TFT_Chunks_Ready")
HELIO_DIR        = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")

TARGET_COL       = args.target

EXPL_SUBDIR      = "explainability_helio" if args.use_helio_params else "explainability"
OUT_DIR          = os.path.join(BASE_DIR, "inference", "results", EXPL_SUBDIR)
if TARGET_COL != 'foF2':
    OUT_DIR = os.path.join(OUT_DIR, TARGET_COL)

STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]
STATIONS_UNSEEN  = ["PRUH", "EGLI"]
ALL_STATIONS     = STATIONS_TRAIN + STATIONS_UNSEEN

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
HELIO_COLS = ['Kp', 'F10.7obs']

os.makedirs(OUT_DIR, exist_ok=True)
print("=" * 60)
print(f"EXPLAIN — Modelo: {args.model_name} | ckpt: {args.ckpt}")
print(f"Target       : {TARGET_COL}")
print(f"Helio params : {'SÍ' if args.use_helio_params else 'NO'}")
print(f"Past cov cols: {PAST_COV_COLS + (HELIO_COLS if args.use_helio_params else [])}")
print(f"Salida       : {OUT_DIR}")
print("=" * 60)


def load_chunk_full(archivo, estacion):
    """Carga un chunk (con merge Helio si corresponde). Devuelve (ts_t, ts_p) o None."""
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


# ── SCALER ─────────────────────────────────────────────────────────────────────
print("Refiteando scalers...")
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
ckpt_file = resolve_last_ckpt(ckpt_dir) if args.ckpt == 'last' else os.path.basename(
    min(glob.glob(os.path.join(ckpt_dir, "best-epoch=*.ckpt")),
        key=lambda f: float(f.split("val_loss=")[1].replace(".ckpt",""))))

print(f"[+] Modelo: {ckpt_file}")
model = TFTModel.load_from_checkpoint(
    model_name=args.model_name, work_dir=WORK_DIR,
    best=False, file_name=ckpt_file
)

# ── EXPLAINER POR ESTACIÓN ────────────────────────────────────────────────────
for station in ALL_STATIONS:
    print(f"\n{'='*50}\nEstación: {station}")
    archivos = sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))
    chunks_validos = [a for a in archivos if len(pd.read_parquet(a)) >= MIN_LENGTH]

    if not chunks_validos:
        print(f"  [SKIP] Sin chunks válidos")
        continue

    chunk_repr = chunks_validos[len(chunks_validos) // 2]
    print(f"  Chunk representativo: {os.path.basename(chunk_repr)}")

    res = load_chunk_full(chunk_repr, station)
    if res is None:
        print(f"  [SKIP] No se pudo cargar el chunk (¿sin gemelo Helio?)")
        continue
    ts_t, ts_p = res

    ts_sc = scaler_t.transform(ts_t).astype(np.float32)
    tp_sc = scaler_p.transform(ts_p).astype(np.float32)

    ts_ctx = ts_sc[:INPUT_CHUNK + FORECAST_HORIZON]
    tp_ctx = tp_sc[:INPUT_CHUNK + FORECAST_HORIZON]

    try:
        explainer = TFTExplainer(
            model,
            background_series          = ts_ctx,
            background_past_covariates = tp_ctx,
        )
        results = explainer.explain()

        # ── Variable importance ───────────────────────────────────────────────
        enc_imp = results.get_feature_importances()['encoder_importance']
        dec_imp = results.get_feature_importances()['decoder_importance']
        sta_imp = results.get_feature_importances()['static_covariates_importance']

        enc_df = pd.DataFrame(enc_imp).assign(station=station, type='encoder')
        dec_df = pd.DataFrame(dec_imp).assign(station=station, type='decoder')
        sta_df = pd.DataFrame(sta_imp).assign(station=station, type='static')

        imp_df = pd.concat([enc_df, dec_df, sta_df], ignore_index=True)
        imp_path = os.path.join(OUT_DIR, f"{station}_feature_importance.parquet")
        imp_df.to_parquet(imp_path, index=False)
        print(f"  [OK] Feature importance → {imp_path}")

        # ── Attention maps ────────────────────────────────────────────────────
        attn = results.get_attention()
        attn_path = os.path.join(OUT_DIR, f"{station}_attention.parquet")
        attn.to_dataframe().to_parquet(attn_path)
        print(f"  [OK] Attention map → {attn_path}")

        # ── Plots ─────────────────
        try:
            explainer.plot_variable_selection(results)
            fig = plt.gcf()
            fig.savefig(os.path.join(OUT_DIR, f"{station}_variable_selection.png"),
                        dpi=150, bbox_inches='tight')
            plt.close('all')
            print(f"  [OK] Plot variable selection guardado")
        except Exception as e:
            print(f"  [WARN] variable_selection plot falló: {e}")
        try:
            explainer.plot_attention(results, plot_type='all')
            fig = plt.gcf()
            fig.savefig(os.path.join(OUT_DIR, f"{station}_attention_all.png"),
                        dpi=150, bbox_inches='tight')
            plt.close('all')
            print(f"  [OK] Plot attention_all guardado")
        except Exception as e:
            print(f"  [WARN] attention_all plot falló: {e}")
        try:
            explainer.plot_attention(results, plot_type='heatmap')
            fig = plt.gcf()
            fig.savefig(os.path.join(OUT_DIR, f"{station}_attention_heatmap.png"),
                        dpi=150, bbox_inches='tight')
            plt.close('all')
            print(f"  [OK] Plot attention_heatmap guardado")
        except Exception as e:
            print(f"  [WARN] attention_heatmap plot falló: {e}")

    except Exception as e:
        print(f"  [ERROR] {e}")
        continue

print("\n[DONE] Explainability completa.")
