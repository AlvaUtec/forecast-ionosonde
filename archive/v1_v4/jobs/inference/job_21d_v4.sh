#!/bin/bash
# Entrenamiento v4 (scaler global + train_loss) con reencolamiento y early stopping.
# Uso: sbatch -J TFTv4_helio_hmF2 inference/jobs/job_21d_v4.sh helio hmF2
#      (TEC: tec_uni TEC, tec_iono TEC, tecset_base hmF2, tecset_tec hmF2)
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.err
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=alvamau@mit.edu

# $1 = variante (ver variants.sh: base helio tecset_base tecset_tec tec_uni tec_iono), $2 = target
PATIENCE=${PATIENCE:-3}         # corridas sin mejorar val_loss antes de parar
MAX_EPOCHS=${MAX_EPOCHS:-15}    # tope duro de corridas (epocas de 4000 batches)
BATCHES_PER_RUN=4000

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1

cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p outputs/train inference/jobs/logs
source inference/jobs/variants.sh
set_variant $1 $2 || exit 1
check_gpu inference/jobs/job_21d_v4.sh "$@"
RESUME_LOG="checkpoints/${MODEL_NAME}/resume_log.csv"

estado () {   # imprime: n_corridas global_step corridas_desde_el_mejor
    python - "$RESUME_LOG" <<'PY'
import sys, os, pandas as pd
f = sys.argv[1]
if not os.path.exists(f):
    print(0, 0, 0); sys.exit()
d = pd.read_csv(f)
best = int(d['val_loss'].idxmin())
print(len(d), int(d['global_step'].iloc[-1]), len(d) - 1 - best)
PY
}

read N0 S0 W0 <<< "$(estado)"
echo "=== $MODEL_NAME — corridas previas $N0, global_step $S0, corridas sin mejorar $W0 (paciencia $PATIENCE, tope $MAX_EPOCHS) ==="

python -u train_tft_v4.py --days 21 --name "$MODEL_NAME" --batch 256 $ARGS --target $TARGET \
    --batches_per_run $BATCHES_PER_RUN --max_total_epochs 500
RC=$?
read N1 S1 W1 <<< "$(estado)"
echo "=== despues: corridas $N1, global_step $S1, corridas sin mejorar $W1 ==="

if [ $RC -ne 0 ]; then echo "Entrenamiento devolvio $RC — NO se reencola."; exit $RC; fi
if [ "$S1" -le "$S0" ]; then echo "!!! global_step no avanzo ($S0 -> $S1). NO se reencola."; exit 1; fi

if [ "$W1" -ge "$PATIENCE" ] || [ "$N1" -ge "$MAX_EPOCHS" ]; then
    echo "Fin del entrenamiento (early stopping: $W1 corridas sin mejorar; corridas: $N1). Lanzando evaluacion v4."
    sbatch -J v4eval_${VARIANT}_${TARGET} ${EXCLUDE_NODES:+--exclude=$EXCLUDE_NODES} inference/jobs/job_v4_eval.sh $VARIANT $2
else
    echo "Reencolando."
    sbatch -J TFTv4_${VARIANT}_${TARGET} ${EXCLUDE_NODES:+--exclude=$EXCLUDE_NODES} inference/jobs/job_21d_v4.sh $VARIANT $2
fi
