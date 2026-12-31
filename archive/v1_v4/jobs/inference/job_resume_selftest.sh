#!/bin/bash
#SBATCH -J TFT_resume_selftest
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-01:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o outputs/train/resume_selftest_%j.out
#SBATCH -e outputs/train/resume_selftest_%j.err

# AUTOTEST DEL RESUME — corre ANTES de lanzar el re-entrenamiento en serio.
#
# Entrena dos veces seguidas, 60 batches cada una, sobre un modelo desechable.
# Si el resume funciona, la segunda corrida arranca donde termino la primera:
#   corrida 1 -> current_epoch=1, global_step=60
#   corrida 2 -> current_epoch=2, global_step=120
# Si la segunda vuelve a dar global_step=60, el resume sigue roto y NO hay que
# lanzar el re-entrenamiento.

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

cd "$SLURM_SUBMIT_DIR"
mkdir -p outputs/train

MODEL_NAME="TFT_RESUME_SELFTEST"
rm -rf "checkpoints/${MODEL_NAME}"          # modelo desechable: empezamos limpio

for RUN in 1 2 3; do
  echo ""
  echo "############## CORRIDA $RUN ##############"
  python -u train_tft_v3.py --days 21 --name "$MODEL_NAME" --batch 64 --no_scalef2 \
      --target hmF2 --batches_per_run 60 --max_total_epochs 500
  RC=$?
  if [ $RC -ne 0 ]; then echo "Corrida $RUN fallo con codigo $RC"; exit $RC; fi
done

echo ""
echo "################ RESULTADO DEL AUTOTEST ################"
cat "checkpoints/${MODEL_NAME}/resume_log.csv"
echo ""
echo "Checkpoints generados:"
ls -la "checkpoints/${MODEL_NAME}/checkpoints/"
echo ""
echo "Checkpoints sueltos en checkpoints/ (deberia estar vacio):"
ls -la checkpoints/*.ckpt 2>/dev/null || echo "  (ninguno — correcto)"
echo ""
echo "CRITERIO: global_step debe ir 60 -> 120 -> 180 y current_epoch 1 -> 2 -> 3."
echo "Si se repite 60, 60, 60, el resume sigue roto."
