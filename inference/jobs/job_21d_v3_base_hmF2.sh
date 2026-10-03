#!/bin/bash
#SBATCH -J TFTv3_base_hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o outputs/train/v3_base_hmF2_%j.out
#SBATCH -e outputs/train/v3_base_hmF2_%j.err

# Entrenamiento con train_tft_v3.py (resume arreglado). SIN exogenas, target hmF2.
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
MODEL_NAME="TFT_Exp_21_Dias_Base_v3_hmF2"
CKPT_DIR="checkpoints/${MODEL_NAME}/checkpoints"

RESUME_LOG="checkpoints/${MODEL_NAME}/resume_log.csv"
BATCHES_PER_RUN=4000

# El progreso se mide con el global_step de resume_log.csv, NO con el numero de
# epoca del nombre del .ckpt: Lightning a veces repite o salta ese numero entre
# corridas reanudadas (run 4 del 20-sep: cargo last-epoch=3 y volvio a escribir
# last-epoch=3, la guarda antigua lo tomo por "resume roto" y aborto con el
# entrenamiento sano: global_step 12000 -> 16000).
paso_actual () {
    if [ -f "$RESUME_LOG" ]; then
        tail -n +2 "$RESUME_LOG" | awk -F, 'NF>=5 {s=$5} END {print s+0}'
    else
        echo 0
    fi
}

TARGET_STEP=$((MAX_EPOCHS_TARGET * BATCHES_PER_RUN))
BEFORE=$(paso_actual)
echo "=== v3 base hmF2 — global_step antes de esta corrida: $BEFORE (objetivo $TARGET_STEP) ==="

if [ "$BEFORE" -ge "$TARGET_STEP" ]; then
    echo "Objetivo ya alcanzado; no se entrena."
    exit 0
fi

python -u train_tft_v3.py --days 21 --name "$MODEL_NAME" --batch 256 --no_scalef2 --target hmF2 \
    --batches_per_run $BATCHES_PER_RUN --max_total_epochs 500
TRAIN_RC=$?

AFTER=$(paso_actual)
echo "=== global_step despues de esta corrida: $AFTER ==="

if [ $TRAIN_RC -ne 0 ]; then
    echo "El entrenamiento devolvio $TRAIN_RC — NO se reencola."
    exit $TRAIN_RC
fi

# GUARDA DE SEGURIDAD: si el global_step no avanzo, el resume esta roto otra vez.
if [ "$AFTER" -le "$BEFORE" ]; then
    echo "!!! El global_step NO avanzo ($BEFORE -> $AFTER). El resume esta roto."
    echo "!!! Revisa $RESUME_LOG. NO se reencola."
    exit 1
fi

if [ "$AFTER" -lt "$TARGET_STEP" ]; then
    echo "global_step $AFTER < objetivo $TARGET_STEP → reencolando."
    sbatch inference/jobs/job_21d_v3_base_hmF2.sh
else
    echo "Objetivo de $MAX_EPOCHS_TARGET epocas alcanzado. Lanzando re-evaluacion y notebooks."
    mkdir -p inference/jobs/logs
    EV=$(sbatch --parsable -J v3eval_base_hmF2 inference/jobs/job_v3_eval.sh base hmF2)
    NB=$(sbatch --parsable --dependency=afterany:$EV inference/jobs/job_v3_notebooks.sh)
    echo "v3eval_base_hmF2 -> $EV ; v3_notebooks -> $NB"
fi
