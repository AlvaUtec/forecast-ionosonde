"""
TFT Model — Ionosfera (v4: scaler GLOBAL + registro de train_loss)
Train: 2000-2022 | Val: 2023 | Test: 2024-2025

QUE CAMBIA RESPECTO A train_tft_v3.py (2026-10-12)
  1. Scaler(global_fit=True) para target y covariables: UN min-max por variable sobre
     todo el train. En v3, Scaler() con una lista ajustaba un min-max POR CHUNK, y en
     inferencia todas las estaciones se escalaban con el rango del primer chunk de MILL,
     distinto de lo que el modelo vio al entrenar. Con v4 el mismo scalers.pkl sirve
     para entrenamiento, validacion e inferencia (scripts con --scalers ckpt).
  2. resume_log.csv registra tambien train_loss por corrida (recomendacion del
     profesor Cristian: ver si el modelo en efecto aprende).
  3. El early stopping se decide en el job (job_21d_v4.sh) leyendo resume_log.csv:
     si val_loss no mejora en PATIENCE corridas, no se reencola. Asi sobrevive al
     reinicio cada 6 h, cosa que un callback EarlyStopping de Lightning no garantiza.
Todo lo demas (resume arreglado, StopAfterNEpochs, guardado de checkpoints) es v3.

--- docstring original de v3 ---

TFT Model — Ionosfera Global Curada (v3: resume de checkpoint ARREGLADO)
Train: 2000-2022 | Val: 2023 | Test: 2024-2025

====================================================================
QUE CAMBIA RESPECTO A train_tft_v2.py — Y POR QUE
====================================================================

v2 no acumulaba entrenamiento entre corridas SLURM. La causa esta en esta linea:

    my_model.trainer_params = pl_trainer_kwargs      # <-- v2, linea ~320

En Darts 0.41 (`darts/models/forecasting/torch_forecasting_model.py`), el
diccionario `self.trainer_params` NO es el dict que pasa el usuario. Se construye
en `__init__` (lineas 318-343) e incluye, ademas de lo del usuario:

    {
      "logger": <TensorBoardLogger|False>,
      "max_epochs": n_epochs,
      "check_val_every_n_epoch": nr_epochs_val_period,
      "enable_checkpointing": save_checkpoints,
      "callbacks": [<pl.callbacks.ModelCheckpoint de Darts>] + callbacks del usuario,
    }

Ese `ModelCheckpoint` es **la unica cosa que escribe** `last-epoch=N.ckpt` y
`best-epoch=N-val_loss=X.ckpt` dentro de `checkpoints/{MODEL_NAME}/checkpoints/`;
lo crea Darts con `CHECKPOINT_NAME_LAST = "last-{epoch}"` (linea 325).

Y `_setup_trainer` (linea 514) lee `self.trainer_params` TAL CUAL:

    trainer_params = {key: val for key, val in self.trainer_params.items()}

Por lo tanto, al reasignar el atributo entero con un dict crudo que no contiene
`callbacks=[ModelCheckpoint]` ni `enable_checkpointing`, en cada corrida reanudada:

  1. Desaparece el ModelCheckpoint de Darts  ->  NUNCA se reescribe
     `last-epoch=N.ckpt`. El archivo que hay en disco es el de la PRIMERA corrida.
  2. `enable_checkpointing` desaparece -> PyTorch Lightning usa su default (True) y
     como no encuentra ningun ModelCheckpoint en los callbacks, **crea uno propio**
     con `dirpath = default_root_dir/checkpoints`. Como `default_root_dir` tampoco
     esta en el dict, es `os.getcwd()`, o sea que los checkpoints reales de las
     corridas 2..N terminan tirados en
     `ionosonde_coverage/checkpoints/epoch=0-step=4000.ckpt` — fuera de la carpeta
     del modelo, donde nadie los mira.
  3. Como el paso 1 impide que `last-epoch=*.ckpt` avance, la corrida siguiente
     vuelve a cargar el checkpoint de la corrida 1.

Esto explica los tres sintomas observados, sin necesidad de ninguna otra hipotesis:
`last-epoch=0.ckpt` que nunca avanza, `global_step` clavado en 4000, y `val_loss`
que oscila sin tendencia durante 24 corridas (son 24 corridas independientes de
4000 batches desde los MISMOS pesos, que solo difieren en el shuffle y el dropout).

El mecanismo nativo de resume de Darts SI funciona y no hacia falta tocarlo:
`load_from_checkpoint` deja `model.load_ckpt_path = file_path` (linea 2194) y
`_train` se lo pasa a Lightning como `trainer.fit(..., ckpt_path=ckpt_path)`
(lineas 1343 y 1369). Eso restaura pesos, optimizador, scheduler y contadores.
El problema nunca fue el resume: era que el archivo desde el que se reanudaba
no se estaba actualizando.

--------------------------------------------------------------------
COMO COMPROBAR EL DIAGNOSTICO EN 10 SEGUNDOS (sobre los datos viejos)
--------------------------------------------------------------------
    # 1) checkpoints huerfanos que dejo Lightning fuera de la carpeta del modelo:
    ls -la checkpoints/*.ckpt

    # 2) la fecha de last-epoch=0.ckpt deberia ser la de la PRIMERA corrida,
    #    no la de la ultima:
    ls -la --time-style=full-iso checkpoints/TFT_Exp_21_Dias_Base_hmF2/checkpoints/

Si (1) muestra archivos y (2) muestra una fecha vieja, el diagnostico esta confirmado.

--------------------------------------------------------------------
LO QUE HACE ESTA VERSION
--------------------------------------------------------------------
  * NO reasigna `trainer_params`: lo MUTA, preservando el ModelCheckpoint de Darts,
    `enable_checkpointing` y el logger.
  * Si el ModelCheckpoint no esta (porque una corrida rota ya persistio un
    `trainer_params` mutilado dentro de `_model.pth.tar`), lo RECONSTRUYE identico
    al que crea Darts.
  * Resuelve el checkpoint "last" por el NUMERO DE EPOCA del nombre, no por mtime.
    Ordenar por mtime es justamente lo que hacia que se recargase el archivo
    equivocado.
  * Sube `n_epochs`, porque Darts usa `self.n_epochs` como `max_epochs` del trainer
    (`train_num_epochs = epochs if epochs > 0 else self.n_epochs`, linea 1306):
    con n_epochs=50 el entrenamiento se detendria en seco tras 50 corridas.
  * Imprime `current_epoch` y `global_step` al terminar, y los deja tambien en
    `checkpoints/{MODEL_NAME}/resume_log.csv`, para poder verificar de un vistazo
    que la corrida N+1 arranca donde termino la N.
  * Persiste los scalers en disco la primera vez y los reutiliza. En v2 se
    reajustaban en cada corrida; como el train set es identico, el resultado era el
    mismo, pero dependia de eso y no tiene por que.

Flags: identicos a v2 (--days --name --batch --target --use_helio_params --no_scalef2)
Nuevos: --batches_per_run (default 4000)  --max_total_epochs (default 500)
"""

import os
import glob
import re
import csv
import logging
import warnings
import argparse
import pickle
import pandas as pd
import numpy as np

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"

from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel
from darts.utils.likelihood_models.torch import QuantileRegression
import pytorch_lightning as pl
from pytorch_lightning.callbacks import ModelCheckpoint, Callback


# ── STUBS para deserializar checkpoints viejos ────────────────────────────────
class TimeBudgetCallback(Callback):
    """Solo existe para que los checkpoints de v1/v2 se puedan deserializar."""
    def __init__(self, job_duration_hours: float = 6.0, buffer_minutes: float = 20.0):
        self.deadline = 0.0
        self.triggered = False

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass


class StopAfterNEpochs(Callback):
    """Detiene tras completar `epochs_to_run` epocas DE ESTA CORRIDA.
    Se dispara en on_train_epoch_end, despues de que el ModelCheckpoint ya guardo.
    No persiste estado (state_dict vacio) para no arrastrar conteos entre corridas."""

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
            print(f"\n[StopAfterNEpochs] {self.epochs_this_run} epoca(s) en esta corrida "
                  f"→ deteniendo limpiamente (epoch={trainer.current_epoch}, "
                  f"global_step={trainer.global_step}).", flush=True)
            trainer.should_stop = True


class TrainLossMeter(Callback):
    """Media de la perdida de entrenamiento sobre los batches de la corrida.
    Darts registra train_loss por paso (on_step), asi que callback_metrics solo
    guarda el ultimo batch; esto da la media de la epoca. Sin estado persistente."""

    def __init__(self):
        self.total = 0.0
        self.n = 0

    def state_dict(self):
        return {}

    def load_state_dict(self, state_dict):
        pass

    def on_train_epoch_start(self, trainer, pl_module):
        self.total, self.n = 0.0, 0

    def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):
        loss = outputs["loss"] if isinstance(outputs, dict) else outputs
        try:
            self.total += float(loss.detach().cpu()); self.n += 1
        except Exception:
            pass

    @property
    def mean(self):
        return self.total / self.n if self.n else float('nan')


# ── ARGUMENTOS ────────────────────────────────────────────────────────────────
parser = argparse.ArgumentParser(description="TFT Ionosfera Training v4")
parser.add_argument('--days',  type=int, required=True)
parser.add_argument('--name',  type=str, required=True)
parser.add_argument('--batch', type=int, default=64)
parser.add_argument('--use_helio_params', action='store_true')
parser.add_argument('--no_scalef2', action='store_true')
parser.add_argument('--target', type=str, default='foF2', choices=['foF2', 'hF2', 'hmF2', 'TEC'])
parser.add_argument('--batches_per_run', type=int, default=4000,
                    help="Batches de entrenamiento por corrida (cabe en el job de 6h)")
parser.add_argument('--max_total_epochs', type=int, default=500,
                    help="Tope global acumulado. Darts lo usa como max_epochs del trainer.")
parser.add_argument('--data_dir', type=str, default='TFT_Chunks_Ready',
                    help="Carpeta de chunks (TFT_Chunks_TEC para los experimentos con TEC)")
parser.add_argument('--covs', nargs='*', default=None,
                    help="Reemplaza la lista de past covariates (p.ej. --covs tec_missing para TEC univariado)")
parser.add_argument('--extra_covs', nargs='*', default=[],
                    help="Covariables extra a agregar (p.ej. --extra_covs TEC)")
args = parser.parse_args()

STATIONS_TO_TRAIN = ["MILL", "JICA", "GRAH"]
INPUT_CHUNK      = args.days * 96
FORECAST_HORIZON = 24
TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')
VAL_END   = pd.Timestamp('2023-12-31 23:59:59')

WORK_DIR   = "checkpoints"
MODEL_NAME = args.name
DATA_DIR   = args.data_dir
HELIO_DIR  = "TFT_Chunks_Helio"

ALL_IONO_COLS = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
TARGET_COL    = args.target
PAST_COV_COLS = [c for c in ALL_IONO_COLS if c != TARGET_COL] + ['is_missing']
if args.no_scalef2 and 'scaleF2' in PAST_COV_COLS:
    PAST_COV_COLS = [c for c in PAST_COV_COLS if c != 'scaleF2']
if args.covs is not None:
    PAST_COV_COLS = list(args.covs)
PAST_COV_COLS += [c for c in args.extra_covs if c not in PAST_COV_COLS and c != TARGET_COL]
HELIO_COLS = ['Kp', 'F10.7obs']

os.makedirs(WORK_DIR, exist_ok=True)
MODEL_DIR          = os.path.join(WORK_DIR, MODEL_NAME)
lightning_ckpt_dir = os.path.join(MODEL_DIR, "checkpoints")
SCALER_PATH        = os.path.join(MODEL_DIR, "scalers.pkl")
RESUME_LOG         = os.path.join(MODEL_DIR, "resume_log.csv")

print("=" * 66)
print(f"TFT IONOSFERA v4 (scaler global) — {MODEL_NAME}")
print(f"Target {TARGET_COL} | contexto {INPUT_CHUNK} pts ({args.days} d) | "
      f"horizonte {FORECAST_HORIZON} | batch {args.batch}")
print(f"Helio {'SI' if args.use_helio_params else 'NO'} | "
      f"scaleF2 {'EXCLUIDO' if args.no_scalef2 else 'incluido'}")
print(f"Past cov: {PAST_COV_COLS + (HELIO_COLS if args.use_helio_params else [])}")
print(f"Batches por corrida: {args.batches_per_run} | tope acumulado: "
      f"{args.max_total_epochs} epocas")
print("=" * 66, flush=True)


# ── CARGA DE DATOS ────────────────────────────────────────────────────────────
carpetas = [d for d in os.listdir(DATA_DIR)
            if os.path.isdir(os.path.join(DATA_DIR, d)) and d in STATIONS_TO_TRAIN]

targets, past_covs = [], []
MIN_LENGTH = INPUT_CHUNK + FORECAST_HORIZON
stats = {"total": 0, "aceptados": 0, "rechazados": 0, "sin_helio": 0}

print("Cargando chunks...", flush=True)
for estacion in carpetas:
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, estacion, "*.parquet"))):
        df = pd.read_parquet(archivo)
        stats["total"] += 1
        if len(df) < MIN_LENGTH:
            stats["rechazados"] += 1
            continue
        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)
        float_cols = df.select_dtypes(include=['float64', 'float32']).columns
        df[float_cols] = df[float_cols].astype(np.float32)

        cols_to_use = list(PAST_COV_COLS)
        if args.use_helio_params:
            helio_path = os.path.join(HELIO_DIR, estacion, os.path.basename(archivo))
            if not os.path.exists(helio_path):
                stats["sin_helio"] += 1
                continue
            dfh = pd.read_parquet(helio_path)
            if not isinstance(dfh.index, pd.DatetimeIndex):
                dfh.index = pd.to_datetime(dfh.index)
            dfh = dfh.reindex(df.index)
            if dfh.isna().any().any():
                dfh = dfh.interpolate('linear').ffill().bfill()
            for col in HELIO_COLS:
                df[col] = dfh[col].astype(np.float32).values
            cols_to_use = cols_to_use + HELIO_COLS

        static_df = pd.DataFrame({
            'Latitude':  [df['Latitude'].iloc[0]],
            'Longitude': [df['Longitude'].iloc[0]],
            'QD_Lat':    [df['QD_Lat'].iloc[0]]}).astype(np.float32)

        targets.append(TimeSeries.from_dataframe(
            df, value_cols=[TARGET_COL], static_covariates=static_df).astype(np.float32))
        past_covs.append(TimeSeries.from_dataframe(
            df, value_cols=cols_to_use).astype(np.float32))
        stats["aceptados"] += 1

print(f"  chunks: {stats['aceptados']}/{stats['total']} aceptados"
      + (f" | sin gemelo Helio: {stats['sin_helio']}" if args.use_helio_params else ""),
      flush=True)

# ── SPLIT ─────────────────────────────────────────────────────────────────────
train_t, val_t, train_p, val_p = [], [], [], []
for t, p in zip(targets, past_covs):
    try:
        if t.end_time() <= TRAIN_END:
            train_t.append(t); train_p.append(p)
        elif t.start_time() > VAL_END:
            pass
        else:
            _, aft   = t.split_after(TRAIN_END)
            _, aft_p = p.split_after(TRAIN_END)
            vt, _ = aft.split_after(VAL_END)
            vp, _ = aft_p.split_after(VAL_END)
            val_t.append(vt); val_p.append(vp)
    except Exception:
        continue
print(f"  train: {len(train_t)} series | val: {len(val_t)} series", flush=True)

# ── SCALERS (persistidos: se ajustan una sola vez, en la primera corrida) ──────
os.makedirs(MODEL_DIR, exist_ok=True)
if os.path.exists(SCALER_PATH):
    with open(SCALER_PATH, 'rb') as f:
        scaler_target, scaler_past = pickle.load(f)
    if not (getattr(scaler_target, "_global_fit", False) and getattr(scaler_past, "_global_fit", False)):
        raise SystemExit(f"[!] {SCALER_PATH} no es global (viene de v3?). Usa un nombre de modelo nuevo.")
    print(f"  scalers cargados de {SCALER_PATH}", flush=True)
    train_t_sc = scaler_target.transform(train_t)
    train_p_sc = scaler_past.transform(train_p)
else:
    scaler_target, scaler_past = Scaler(global_fit=True), Scaler(global_fit=True)
    train_t_sc = scaler_target.fit_transform(train_t)
    train_p_sc = scaler_past.fit_transform(train_p)
    with open(SCALER_PATH, 'wb') as f:
        pickle.dump((scaler_target, scaler_past), f)
    print(f"  scalers ajustados y guardados en {SCALER_PATH}", flush=True)

val_t_sc = scaler_target.transform(val_t)
val_p_sc = scaler_past.transform(val_p)

train_t_sc = [s.astype(np.float32) for s in train_t_sc]
train_p_sc = [s.astype(np.float32) for s in train_p_sc]
val_t_sc   = [s.astype(np.float32) for s in val_t_sc]
val_p_sc   = [s.astype(np.float32) for s in val_p_sc]


# ── RESOLVER EL CHECKPOINT "LAST" POR NUMERO DE EPOCA, NO POR MTIME ───────────
def resolve_last_ckpt(ckpt_dir):
    """Devuelve el nombre del checkpoint 'last' con la epoca MAS ALTA.
    Ordenar por mtime (lo que hacia v2) puede devolver un archivo mas viejo si
    algo toca los ficheros, y en v2 devolvia siempre el de la corrida 1."""
    cands = glob.glob(os.path.join(ckpt_dir, "last-epoch=*.ckpt"))
    if cands:
        def epoca(f):
            m = re.search(r'last-epoch=(\d+)\.ckpt', os.path.basename(f))
            return int(m.group(1)) if m else -1
        mejor = max(cands, key=lambda f: (epoca(f), os.path.getmtime(f)))
        return os.path.basename(mejor), epoca(mejor)
    if os.path.exists(os.path.join(ckpt_dir, "last.ckpt")):
        return "last.ckpt", None
    otros = glob.glob(os.path.join(ckpt_dir, "*.ckpt"))
    if otros:
        return os.path.basename(max(otros, key=os.path.getmtime)), None
    return None, None


def make_darts_checkpoint_callback(ckpt_dir):
    """Reconstruye EXACTAMENTE el ModelCheckpoint que crea Darts en __init__
    (torch_forecasting_model.py, lineas 318-325)."""
    cb = ModelCheckpoint(
        dirpath=ckpt_dir,
        save_last=True,
        monitor="val_loss",
        filename="best-{epoch}-{val_loss:.2f}",
    )
    cb.CHECKPOINT_NAME_LAST = "last-{epoch}"
    return cb


stop_after_epoch = StopAfterNEpochs(epochs_to_run=1)
train_loss_meter = TrainLossMeter()

# Parametros del trainer que SI queremos imponer en cada corrida.
# Ojo: 'callbacks' se trata aparte, nunca se pisa el ModelCheckpoint de Darts.
TRAINER_OVERRIDES = {
    "accelerator":         "gpu",
    "devices":             1,
    "enable_progress_bar": True,
    "log_every_n_steps":   50,
    "limit_train_batches": args.batches_per_run,
    "limit_val_batches":   500,
    "enable_checkpointing": True,
    "default_root_dir":    MODEL_DIR,   # por si PL crea algo propio, que caiga aqui
}

quantiles = [0.1, 0.5, 0.9]
has_ckpt = (os.path.exists(lightning_ckpt_dir)
            and len(glob.glob(os.path.join(lightning_ckpt_dir, "*.ckpt"))) > 0)

if has_ckpt:
    ckpt_file, ckpt_epoch = resolve_last_ckpt(lightning_ckpt_dir)
    print(f"\n[+] Reanudando desde: {ckpt_file}"
          + (f"  (epoca {ckpt_epoch} completada)" if ckpt_epoch is not None else ""),
          flush=True)

    my_model = TFTModel.load_from_checkpoint(
        model_name = MODEL_NAME,
        work_dir   = WORK_DIR,
        best       = False,
        file_name  = ckpt_file,
    )

    # ── EL ARREGLO ────────────────────────────────────────────────────────────
    # v2 hacia:  my_model.trainer_params = pl_trainer_kwargs
    # Eso borraba el ModelCheckpoint de Darts, enable_checkpointing y el logger,
    # y por eso `last-epoch=N.ckpt` no volvia a escribirse nunca.
    # Aqui MUTAMOS el dict y preservamos (o reconstruimos) el ModelCheckpoint.
    tp = my_model.trainer_params
    ckpt_cbs = [cb for cb in tp.get("callbacks", []) if isinstance(cb, ModelCheckpoint)]
    if not ckpt_cbs:
        print("[!] El checkpoint no traia ModelCheckpoint en trainer_params "
              "(secuela de las corridas con v2) — se reconstruye.", flush=True)
        ckpt_cbs = [make_darts_checkpoint_callback(lightning_ckpt_dir)]
    else:
        # forzamos el dirpath correcto por si venia apuntando a otro sitio
        for cb in ckpt_cbs:
            cb.dirpath = lightning_ckpt_dir

    tp.update(TRAINER_OVERRIDES)
    tp["callbacks"] = ckpt_cbs + [stop_after_epoch, train_loss_meter]

    # Darts usa self.n_epochs como max_epochs del trainer
    # (train_num_epochs = epochs if epochs > 0 else self.n_epochs, linea 1306).
    # Con n_epochs=50, el entrenamiento se pararia en seco tras 50 corridas.
    my_model.n_epochs = args.max_total_epochs
    tp["max_epochs"] = args.max_total_epochs

    print(f"[i] trainer_params callbacks: "
          f"{[type(c).__name__ for c in tp['callbacks']]}", flush=True)
    print(f"[i] enable_checkpointing={tp.get('enable_checkpointing')} | "
          f"max_epochs={tp.get('max_epochs')} | "
          f"ModelCheckpoint.dirpath={ckpt_cbs[0].dirpath}", flush=True)
    print(f"[i] load_ckpt_path={my_model.load_ckpt_path}", flush=True)
    assert my_model.load_ckpt_path is not None, \
        "load_ckpt_path es None: Lightning NO va a restaurar optimizador ni contadores."
else:
    print("\n[*] Sin checkpoints previos. Modelo desde cero.", flush=True)
    my_model = TFTModel(
        input_chunk_length  = INPUT_CHUNK,
        output_chunk_length = FORECAST_HORIZON,
        hidden_size         = 64,
        lstm_layers         = 2,
        num_attention_heads = 4,
        dropout             = 0.1,
        batch_size          = args.batch,
        n_epochs            = args.max_total_epochs,
        add_encoders        = {"cyclic": {"future": ["hour", "dayofyear"]}},
        likelihood          = QuantileRegression(quantiles),
        optimizer_kwargs    = {"lr": 1e-3},
        model_name          = MODEL_NAME,
        work_dir            = WORK_DIR,
        save_checkpoints    = True,
        force_reset         = False,
        pl_trainer_kwargs   = {**TRAINER_OVERRIDES, "callbacks": [stop_after_epoch, train_loss_meter]},
    )

# ── ENTRENAMIENTO ─────────────────────────────────────────────────────────────
print("\n=== INICIO DE FIT ===", flush=True)
my_model.fit(
    series              = train_t_sc,
    past_covariates     = train_p_sc,
    val_series          = val_t_sc,
    val_past_covariates = val_p_sc,
    verbose             = True,
)

# ── VERIFICACION: esto es lo que hay que mirar entre corrida y corrida ─────────
tr = my_model.trainer
epoch_fin = int(tr.current_epoch)
step_fin  = int(tr.global_step)
val_loss  = tr.callback_metrics.get("val_loss", None)
val_loss  = float(val_loss) if val_loss is not None else float('nan')
train_loss = train_loss_meter.mean
print(f"train_loss={train_loss:.6f}", flush=True)

print("\n" + "=" * 66)
print(f"FIN DE CORRIDA — current_epoch={epoch_fin} | global_step={step_fin} | "
      f"val_loss={val_loss:.6f}")
print("Si la proxima corrida NO arranca en estos numeros, el resume sigue roto.")
print("=" * 66, flush=True)

nuevo = not os.path.exists(RESUME_LOG)
with open(RESUME_LOG, 'a', newline='') as f:
    w = csv.writer(f)
    if nuevo:
        w.writerow(['timestamp', 'slurm_job_id', 'ckpt_cargado', 'current_epoch',
                    'global_step', 'val_loss', 'train_loss'])
    w.writerow([pd.Timestamp.now().isoformat(),
                os.environ.get('SLURM_JOB_ID', '-'),
                ckpt_file if has_ckpt else 'desde_cero',
                epoch_fin, step_fin, f"{val_loss:.6f}", f"{train_loss:.6f}"])

ckpts = sorted(glob.glob(os.path.join(lightning_ckpt_dir, "*.ckpt")))
print(f"\nCheckpoints en {lightning_ckpt_dir}:")
for c in ckpts:
    print(f"  {os.path.basename(c):45s} {pd.Timestamp(os.path.getmtime(c), unit='s')}")

huerfanos = glob.glob(os.path.join(WORK_DIR, "*.ckpt"))
if huerfanos:
    print(f"\n[!] ATENCION: hay {len(huerfanos)} checkpoint(s) sueltos en {WORK_DIR}/ "
          f"— son restos de las corridas con v2: {[os.path.basename(h) for h in huerfanos]}")

print("\nEntrenamiento finalizado con exito.", flush=True)
