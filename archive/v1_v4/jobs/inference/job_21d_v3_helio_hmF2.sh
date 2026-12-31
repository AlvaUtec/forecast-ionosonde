#!/bin/bash
#SBATCH -J TFTv3_helio_hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o outputs/train/v3_helio_hmF2_%j.out
#SBATCH -e outputs/train/v3_helio_hmF2_%j.err

# Entrenamiento con train_tft_v3.py (resume arreglado). CON Kp/F10.7obs, target hmF2.
#
# Diferencia importante respecto a los jobs v2: el auto-relanzamiento ahora
# ABORTA si la epoca no avanza entre corridas. Con v2, como last-epoch=N.ckpt
# nunca se reescribia, la condicion de parada nunca se cumplia y el job se
# reencolaba indefinidamente — asi se quemaron ~96 GPU-h por target sin entrenar.

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

cd "$SLURM_SUBMIT_DIR"
mkdir -p outputs/train

MAX_EPOCHS_TARGET=10
MODEL_NAME="TFT_Exp_21_Dias_Helio_v3_hmF2"
CKPT_DIR="checkpoints/${MODEL_NAME}/checkpoints"

epoca_actual () {
    ls "$CKPT_DIR"/last-epoch=*.ckpt 2>/dev/null \
      | sed -E 's/.*last-epoch=([0-9]+)\.ckpt/\1/' | sort -n | tail -1
}

BEFORE=$(epoca_actual); BEFORE=${BEFORE:-(-1)}
echo "=== v3 helio hmF2 — epoca antes de esta corrida: $BEFORE (objetivo $MAX_EPOCHS_TARGET) ==="

python -u train_tft_v3.py --days 21 --name "$MODEL_NAME" --batch 256 --use_helio_params --no_scalef2 --target hmF2 \
    --batches_per_run 4000 --max_total_epochs 500
TRAIN_RC=$?

AFTER=$(epoca_actual); AFTER=${AFTER:-(-1)}
echo "=== epoca despues de esta corrida: $AFTER ==="

if [ $TRAIN_RC -ne 0 ]; then
    echo "El entrenamiento devolvio $TRAIN_RC — NO se reencola."
    exit $TRAIN_RC
fi

# GUARDA DE SEGURIDAD: si la epoca no avanzo, el resume esta roto otra vez.
# Parar aqui en vez de reencolar para siempre.
if [ "$AFTER" -le "$BEFORE" ]; then
    echo "!!! La epoca NO avanzo ($BEFORE -> $AFTER). El resume esta roto."
    echo "!!! Revisa checkpoints/${MODEL_NAME}/resume_log.csv y los .ckpt sueltos en checkpoints/."
    echo "!!! NO se reencola."
    exit 1
fi

if [ "$AFTER" -lt "$MAX_EPOCHS_TARGET" ]; then
    echo "Epoca $AFTER < objetivo $MAX_EPOCHS_TARGET → reencolando."
    sbatch inference/jobs/job_21d_v3_helio_hmF2.sh
else
    echo "Objetivo de $MAX_EPOCHS_TARGET epocas alcanzado."
fi
