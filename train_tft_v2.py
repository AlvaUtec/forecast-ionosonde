"""
TFT Model — Ionosfera Global Curada (v2: Helio, 4000 batches, 1 época por job)
Train: 2000 - 2022 | Val: 2023 | Test: 2024 - 2025

Flags:
  --use_helio_params : agrega Kp y F10.7obs (desde TFT_Chunks_Helio) a las past covariates
  --no_scalef2       : excluye scaleF2 de las past covariates

Comportamiento: entrena UNA época completa (con su validación), Darts guarda el
checkpoint, y el job termina. No empieza una segunda época que no cabría en 6h.
"""

import os
import glob
import logging
import warnings
import argparse
import pandas as pd
import numpy as np
import time

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"

from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel
from darts.utils.likelihood_models.torch import QuantileRegression
from pytorch_lightning.callbacks import ModelCheckpoint, Callback


class TimeBudgetCallback(Callback):

    """Definida solo para que checkpoints viejos puedan deserializarse.

    NO se usa en los callbacks del trainer."""

    def __init__(self, job_duration_hours: float = 6.0, buffer_minutes: float = 20.0):

        self.deadline = time.time() + job_duration_hours * 3600 - buffer_minutes * 60

        self.triggered = False

    def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):

        pass

    def state_dict(self):

        return {}

    def load_state_dict(self, state_dict):

        pass




# ── CALLBACK: detener tras completar UNA época entrenada en esta corrida ──────
class StopAfterNEpochs(Callback):
    """
    Detiene el entrenamiento tras completar `epochs_to_run` épocas de
    ENTRENAMIENTO en esta corrida (no cuenta épocas previas del checkpoint).
    Se dispara en on_train_epoch_end, después de que Darts ya guardó el ckpt.
    No persiste estado en el checkpoint (state_dict vacío) para no arrastrar
    conteos viejos al reanudar.
    """
    def __init__(self, epochs_to_run: int = 1):
        self.epochs_to_run = epochs_to_run
        self.epochs_this_run = 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

    def on_train_epoch_end(self, trainer, pl_module):
        self.epochs_this_run += 1
        if self.epochs_this_run >= self.epochs_to_run:
            print(f"\n[StopAfterNEpochs] {self.epochs_this_run} época(s) entrenada(s) "
                  f"en esta corrida → deteniendo limpiamente.")
            trainer.should_stop = True

# ── ARGUMENTOS DINÁMICOS DESDE EL SLURM ───────────────────────────────────────
parser = argparse.ArgumentParser(description="TFT Ionosfera Training")
parser.add_argument('--days',  type=int, required=True, help="Días de contexto (Input Chunk)")
parser.add_argument('--name',  type=str, required=True, help="Nombre del modelo/carpeta de checkpoint")
parser.add_argument('--batch', type=int, default=64,    help="Tamaño del batch")
parser.add_argument('--use_helio_params', action='store_true',
                    help="Agrega Kp y F10.7obs (desde TFT_Chunks_Helio) a las past covariates")
parser.add_argument('--no_scalef2', action='store_true',
                    help="Excluye scaleF2 de las past covariates")
parser.add_argument('--target', type=str, default='foF2',
                    choices=['foF2', 'hF2', 'hmF2'],
                    help="Variable objetivo a pronosticar (foF2, hF2=h'F2, o hmF2)")
args = parser.parse_args()

# ── CONFIGURACIÓN DE LA EJECUCIÓN ─────────────────────────────────────────────
STATIONS_TO_TRAIN = ["MILL", "JICA", "GRAH"]

INPUT_CHUNK      = args.days * 96  # Resolución 15min (96 pasos/día)
FORECAST_HORIZON = 24              # 6 horas * 4 pasos

TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')
VAL_END   = pd.Timestamp('2023-12-31 23:59:59')

WORK_DIR   = "checkpoints"
MODEL_NAME = args.name

DATA_DIR   = "TFT_Chunks_Ready"
HELIO_DIR  = "TFT_Chunks_Helio"

# ── Target y columnas de past covariates (dinámicas según target y flags) ─────
ALL_IONO_COLS = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
TARGET_COL    = args.target

PAST_COV_COLS = [c for c in ALL_IONO_COLS if c != TARGET_COL] + ['is_missing']
if args.no_scalef2 and 'scaleF2' in PAST_COV_COLS:
    PAST_COV_COLS = [c for c in PAST_COV_COLS if c != 'scaleF2']

HELIO_COLS = ['Kp', 'F10.7obs']  # se agregan solo si --use_helio_params

os.makedirs(WORK_DIR, exist_ok=True)

print("=" * 60)
print(f"TFT IONOSFERA — Experimento: {MODEL_NAME}")
print(f"Target          : {TARGET_COL}")
print(f"Estaciones      : {STATIONS_TO_TRAIN}")
print(f"Input chunk     : {INPUT_CHUNK} pts ({args.days} días)")
print(f"Forecast horizon: {FORECAST_HORIZON} pts (6 horas)")
print(f"Batch Size      : {args.batch}")
print(f"Helio params    : {'SÍ (Kp, F10.7obs)' if args.use_helio_params else 'NO'}")
print(f"scaleF2         : {'EXCLUIDO' if args.no_scalef2 else 'incluido'}")
print(f"Past cov cols   : {PAST_COV_COLS + (HELIO_COLS if args.use_helio_params else [])}")
print("=" * 60)

# ── CARGA DINÁMICA DE DATOS Y CONVERSIÓN A TIME SERIES ────────────────────────
carpetas_estaciones = [
    d for d in os.listdir(DATA_DIR)
    if os.path.isdir(os.path.join(DATA_DIR, d))
]

if STATIONS_TO_TRAIN:
    carpetas_estaciones = [s for s in carpetas_estaciones if s in STATIONS_TO_TRAIN]

targets, past_covs = [], []
MIN_LENGTH = INPUT_CHUNK + FORECAST_HORIZON

stats = {
    "total": 0, "aceptados": 0, "rechazados": 0,
    "pasos_total": 0, "pasos_perdidos": 0, "sin_helio": 0,
}

print("Cargando chunks desde Parquet...")
for estacion in carpetas_estaciones:
    archivos_parquet = sorted(glob.glob(os.path.join(DATA_DIR, estacion, "*.parquet")))

    for archivo in archivos_parquet:
        df = pd.read_parquet(archivo)
        stats["total"] += 1
        n_pasos = len(df)
        stats["pasos_total"] += n_pasos

        if n_pasos < MIN_LENGTH:
            stats["rechazados"] += 1
            stats["pasos_perdidos"] += n_pasos
            duracion_h = n_pasos * 15 / 60
            print(f"  [SKIP] {os.path.basename(archivo)} — {n_pasos} pasos "
                  f"({duracion_h:.1f} h) < mínimo {MIN_LENGTH}")
            continue

        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)

        float_cols = df.select_dtypes(include=['float64', 'float32']).columns
        df[float_cols] = df[float_cols].astype(np.float32)

        # ── Merge con Helio si el flag está activo ─────────────────────────────
        cols_to_use = list(PAST_COV_COLS)
        if args.use_helio_params:
            nombre      = os.path.basename(archivo)
            helio_path  = os.path.join(HELIO_DIR, estacion, nombre)
            if not os.path.exists(helio_path):
                print(f"  [WARN] Sin gemelo Helio para {estacion}/{nombre} — se omite chunk")
                stats["sin_helio"] += 1
                continue

            df_helio = pd.read_parquet(helio_path)
            if not isinstance(df_helio.index, pd.DatetimeIndex):
                df_helio.index = pd.to_datetime(df_helio.index)

            # Alineamos por índice y pegamos las columnas solares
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

        ts_target = TimeSeries.from_dataframe(
            df, value_cols=[TARGET_COL], static_covariates=static_df
        ).astype(np.float32)

        ts_past = TimeSeries.from_dataframe(
            df, value_cols=cols_to_use
        ).astype(np.float32)

        targets.append(ts_target)
        past_covs.append(ts_past)
        stats["aceptados"] += 1

# ── Reporte de carga ───────────────────────────────────────────────────────────
pasos_perdidos = stats["pasos_perdidos"]
pasos_total    = stats["pasos_total"]
pct_chunks     = stats["rechazados"] / stats["total"] * 100 if stats["total"] else 0
pct_pasos      = pasos_perdidos / pasos_total * 100 if pasos_total else 0
dias_perdidos  = pasos_perdidos * 15 / 60 / 24
dias_total     = pasos_total   * 15 / 60 / 24

print("\n" + "─" * 60)
print(f"  Chunks totales   : {stats['total']}")
print(f"  Chunks aceptados : {stats['aceptados']}  ({100 - pct_chunks:.1f}%)")
print(f"  Chunks rechazados: {stats['rechazados']}  ({pct_chunks:.1f}%)")
if args.use_helio_params:
    print(f"  Sin gemelo Helio : {stats['sin_helio']}")
print(f"  Datos totales    : {dias_total:.1f} días ({pasos_total:,} pasos)")
print(f"  Datos perdidos   : {dias_perdidos:.1f} días ({pasos_perdidos:,} pasos) — {pct_pasos:.1f}%")
print(f"  Longitud mínima  : {MIN_LENGTH} pasos = {args.days} días + 6 h horizonte")
print("─" * 60)
print(f"\nTotal de chunks cargados: {len(targets)}")

# ── SPLIT TEMPORAL POR CHUNKS ─────────────────────────────────────────────────
train_t, val_t, test_t = [], [], []
train_p, val_p, test_p = [], [], []

for t, p in zip(targets, past_covs):
    try:
        if t.end_time() <= TRAIN_END:
            train_t.append(t); train_p.append(p)
        elif t.start_time() > VAL_END:
            test_t.append(t); test_p.append(p)
        else:
            _, aft_train   = t.split_after(TRAIN_END)
            _, aft_train_p = p.split_after(TRAIN_END)
            val_chunk_t, _ = aft_train.split_after(VAL_END)
            val_chunk_p, _ = aft_train_p.split_after(VAL_END)
            val_t.append(val_chunk_t); val_p.append(val_chunk_p)
    except Exception:
        continue

print(f"  Train series: {len(train_t)} | Val series: {len(val_t)} | Test series: {len(test_t)}")

# ── ESCALADO GLOBAL ───────────────────────────────────────────────────────────
print("Ajustando Scaler Global...")
scaler_target = Scaler()
scaler_past   = Scaler()

train_t_sc = scaler_target.fit_transform(train_t)
val_t_sc   = scaler_target.transform(val_t)
train_p_sc = scaler_past.fit_transform(train_p)
val_p_sc   = scaler_past.transform(val_p)

train_t_sc = [s.astype(np.float32) for s in train_t_sc]
val_t_sc   = [s.astype(np.float32) for s in val_t_sc]
train_p_sc = [s.astype(np.float32) for s in train_p_sc]
val_p_sc   = [s.astype(np.float32) for s in val_p_sc]

# ── CALLBACKS ─────────────────────────────────────────────────────────────────
# Solo el StopAfterNEpochs: entrena 1 época, Darts guarda, y el job termina.
# (Sin TimeBudgetCallback: ya no hace falta y causaba cortes al reanudar.)
stop_after_epoch = StopAfterNEpochs(epochs_to_run=1)

# ── CONFIGURACIÓN DEL TRAINER ─────────────────────────────────────────────────
pl_trainer_kwargs = {
    "accelerator":         "gpu",
    "devices":             1,
    "enable_progress_bar": True,
    "log_every_n_steps":   50,
    "limit_train_batches": 4000,   # época que cabe en el job de 6h
    "limit_val_batches":   500,
    "callbacks": [stop_after_epoch],
}

# ── MODELO Y RESUME DESDE CHECKPOINT ──────────────────────────────────────────
quantiles          = [0.1, 0.5, 0.9]
checkpoint_path    = os.path.join(WORK_DIR, MODEL_NAME)
lightning_ckpt_dir = os.path.join(checkpoint_path, "checkpoints")

has_valid_checkpoints = (
    os.path.exists(lightning_ckpt_dir)
    and len(glob.glob(os.path.join(lightning_ckpt_dir, "*.ckpt"))) > 0
)

if has_valid_checkpoints:
    last_ckpt = os.path.join(lightning_ckpt_dir, "last.ckpt")
    if not os.path.exists(last_ckpt):
        all_ckpts = glob.glob(os.path.join(lightning_ckpt_dir, "*.ckpt"))
        last_ckpt = max(all_ckpts, key=os.path.getmtime)

    print(f"\n[+] Reanudando desde: {os.path.basename(last_ckpt)}")
    # CLAVE: pasamos pl_trainer_kwargs nuevos para que use NUESTROS callbacks
    # (solo StopAfterNEpochs) y NO los que vinieran guardados en el checkpoint.
    my_model = TFTModel.load_from_checkpoint(
        model_name        = MODEL_NAME,
        work_dir          = WORK_DIR,
        best              = False,
        file_name         = os.path.basename(last_ckpt),
    )
    my_model.trainer_params = pl_trainer_kwargs
else:
    print("\n[*] Sin checkpoints previos. Iniciando modelo desde cero...")
    my_model = TFTModel(
        input_chunk_length  = INPUT_CHUNK,
        output_chunk_length = FORECAST_HORIZON,
        hidden_size         = 64,
        lstm_layers         = 2,
        num_attention_heads = 4,
        dropout             = 0.1,
        batch_size          = args.batch,
        n_epochs            = 50,
        add_encoders        = {"cyclic": {"future": ["hour", "dayofyear"]}},
        likelihood          = QuantileRegression(quantiles),
        optimizer_kwargs    = {"lr": 1e-3},
        model_name          = MODEL_NAME,
        work_dir            = WORK_DIR,
        save_checkpoints    = True,
        force_reset         = False,
        pl_trainer_kwargs   = pl_trainer_kwargs,
    )

# ── ENTRENAMIENTO ─────────────────────────────────────────────────────────────
print("\n=== INICIO DE FIT ===")
my_model.fit(
    series              = train_t_sc,
    past_covariates     = train_p_sc,
    val_series          = val_t_sc,
    val_past_covariates = val_p_sc,
    verbose             = True,
)
print("\nEntrenamiento finalizado con éxito.")