# Bug de resume en `train_tft_v2.py` — diagnóstico y corrección

**Estado: causa raíz identificada y corregida en `train_tft_v3.py`.**
Fecha: 2026-09-19. Darts 0.41.0, `darts/models/forecasting/torch_forecasting_model.py`.

---

## Resumen en una frase

El resume nativo de Darts nunca estuvo roto. Lo que estaba roto era que **el checkpoint desde el que
se reanudaba no se volvía a escribir nunca**, porque una sola línea de `train_tft_v2.py` borraba el
callback de Lightning que lo escribe.

---

## La línea culpable

```python
# train_tft_v2.py, línea ~320
my_model = TFTModel.load_from_checkpoint(...)
my_model.trainer_params = pl_trainer_kwargs      # ← aquí
```

## Por qué rompe

En Darts, `self.trainer_params` **no es** el diccionario que pasa el usuario. Se construye en
`__init__` (`torch_forecasting_model.py`, líneas 318-343) y contiene, además de lo del usuario:

```python
self.trainer_params = {
    "logger": model_logger,
    "max_epochs": n_epochs,
    "check_val_every_n_epoch": nr_epochs_val_period,
    "enable_checkpointing": save_checkpoints,
    "callbacks": [checkpoint_callback],          # ← ModelCheckpoint creado por Darts
}
```

Ese `checkpoint_callback` es un `pl.callbacks.ModelCheckpoint` con
`dirpath=checkpoints/{MODEL_NAME}/checkpoints`, `save_last=True`, `monitor="val_loss"` y
`CHECKPOINT_NAME_LAST = "last-{epoch}"` (líneas 318-325). **Es lo único que escribe
`last-epoch=N.ckpt` y `best-epoch=N-val_loss=X.ckpt`.**

Y `_setup_trainer` (línea 514) lee el atributo tal cual, sin reconstruir nada:

```python
trainer_params = {key: val for key, val in self.trainer_params.items()}
```

Por tanto, al reasignar el atributo entero con un dict crudo que no contiene ese callback:

1. **Desaparece el `ModelCheckpoint` de Darts** → nunca se reescribe `last-epoch=N.ckpt`. El archivo
   que queda en disco es el de la **primera** corrida.
2. **Desaparece `enable_checkpointing`** → Lightning usa su default (`True`), no encuentra ningún
   `ModelCheckpoint` en los callbacks y **crea uno propio**, con `dirpath = default_root_dir/checkpoints`.
   Como `default_root_dir` tampoco está en el dict, vale `os.getcwd()`, así que los checkpoints reales
   de las corridas 2..N acabaron en `ionosonde_coverage/checkpoints/epoch=0-step=4000.ckpt`,
   fuera de la carpeta del modelo.
3. Como (1) impide que `last-epoch=*.ckpt` avance, la corrida siguiente vuelve a cargar el checkpoint
   de la corrida 1. Y la siguiente. Y las 24.

## Esto explica los cuatro síntomas, sin hipótesis adicionales

| Síntoma observado | Explicación |
|---|---|
| `last-epoch=0.ckpt` nunca avanza | nunca se reescribe; es el archivo de la corrida 1 |
| `global_step` siempre 4000 | cada corrida parte del mismo estado y entrena `limit_train_batches=4000` |
| `val_loss` oscila sin tendencia | son N corridas **independientes** de 4000 batches desde los mismos pesos, que solo difieren en el shuffle del dataloader y el RNG del dropout |
| el job se reencoló 24 veces en vez de 10 | el auto-relanzamiento paraba cuando `last-epoch=N` llegaba al objetivo; como N nunca subía de 0, la condición nunca se cumplía |

## El mecanismo de resume de Darts sí funcionaba

- `load_from_checkpoint` deja `model.load_ckpt_path = file_path` (línea 2194).
- `_train` lo consume y se lo pasa a Lightning: `trainer.fit(..., ckpt_path=ckpt_path)` (líneas 1343, 1369).

Eso restaura pesos, **optimizador, scheduler y contadores de época/paso**. No había que arreglar nada
ahí. La hipótesis que barajábamos el 15-sep ("el resume nativo de Darts no se activa") era incorrecta.

---

## Cómo confirmarlo en 10 segundos sobre los datos que ya hay

```bash
cd /home/alvamau/forecast/ionosonde_coverage

# 1) Checkpoints huérfanos que dejó Lightning fuera de la carpeta del modelo
ls -la checkpoints/*.ckpt

# 2) La fecha de last-epoch=0.ckpt debería ser la de la PRIMERA corrida, no la última
ls -la --time-style=full-iso checkpoints/TFT_Exp_21_Dias_Base_hmF2/checkpoints/

# 3) Fecha de la primera y la última corrida, para comparar
ls -la --time-style=full-iso outputs/train/ | head -5
ls -la --time-style=full-iso outputs/train/ | tail -5
```

Si (1) devuelve archivos y la fecha de (2) coincide con la primera corrida y no con la última, el
diagnóstico queda confirmado.

---

## La corrección (`train_tft_v3.py`)

En vez de reasignar, se **muta** el diccionario y se preserva el `ModelCheckpoint`:

```python
tp = my_model.trainer_params
ckpt_cbs = [cb for cb in tp.get("callbacks", []) if isinstance(cb, ModelCheckpoint)]
if not ckpt_cbs:                       # si una corrida rota ya persistió un dict mutilado
    ckpt_cbs = [make_darts_checkpoint_callback(lightning_ckpt_dir)]
for cb in ckpt_cbs:
    cb.dirpath = lightning_ckpt_dir

tp.update(TRAINER_OVERRIDES)           # accelerator, devices, limit_train_batches, ...
tp["callbacks"] = ckpt_cbs + [stop_after_epoch]
tp["enable_checkpointing"] = True
tp["default_root_dir"] = MODEL_DIR     # por si PL crea algo propio, que caiga aquí
```

Cambios adicionales, todos por la misma familia de problemas:

- **`resolve_last_ckpt` ordena por número de época del nombre, no por `mtime`.** Ordenar por mtime es
  exactamente lo que hacía que se recargara el archivo equivocado.
- **`n_epochs` sube a 500.** Darts usa `self.n_epochs` como `max_epochs` del trainer
  (`train_num_epochs = epochs if epochs > 0 else self.n_epochs`, línea 1306). Con `n_epochs=50` el
  entrenamiento se pararía en seco tras 50 corridas acumuladas, sin avisar.
- **Los scalers se persisten** en `checkpoints/{MODEL}/scalers.pkl` en vez de reajustarse cada corrida.
  Como el train set es idéntico el resultado era el mismo, pero dependía de eso sin necesidad.
- **Log de verificación**: cada corrida añade una fila a `checkpoints/{MODEL}/resume_log.csv` con
  `current_epoch`, `global_step` y `val_loss`, y el script avisa si encuentra checkpoints sueltos en
  `checkpoints/`.
- **Guarda de seguridad en el job**: el auto-relanzamiento aborta si la época **no avanzó** entre
  corridas. Con v2, un resume roto se traducía en reencolar indefinidamente; con v3 se para a la
  segunda.

---

## Antes de re-entrenar: correr el autotest

```bash
sbatch inference/jobs/job_resume_selftest.sh     # ~15 min, modelo desechable
```

Entrena tres veces seguidas 60 batches cada una. Criterio de aceptación:

```
global_step :  60 → 120 → 180
current_epoch: 1  →  2  →  3
```

Si se repite `60, 60, 60`, el resume sigue roto y **no** hay que lanzar el re-entrenamiento.

## Después, el re-entrenamiento limpio

```bash
sbatch inference/jobs/job_21d_v3_base_hmF2.sh
sbatch inference/jobs/job_21d_v3_helio_hmF2.sh
sbatch inference/jobs/job_21d_v3_base_hF2.sh
sbatch inference/jobs/job_21d_v3_helio_hF2.sh
```

Usan nombres de modelo **nuevos** (`..._v3_...`) a propósito: los checkpoints viejos no se tocan, así
que los resultados actuales siguen siendo reproducibles mientras el re-entrenamiento avanza.

Nota sobre GPUs: `mit_normal_gpu` tiene nodos **H200 (8 GPUs/nodo, 140 GB)** además de los L40S
(4/nodo, 44 GB). Una vez verificado que el resume funciona, `-G h200:4` con
`pl_trainer_kwargs={'devices': 4, 'strategy': 'ddp'}` es la palanca real contra el `MaxTime=06:00:00`.
Pero conviene cambiar **una cosa a la vez**: primero confirmar que v3 acumula entrenamiento en 1 GPU,
y solo después meter DDP.
