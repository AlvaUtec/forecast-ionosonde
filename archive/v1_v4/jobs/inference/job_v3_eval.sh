#!/bin/bash
# Evaluacion completa de UN modelo v3 con el checkpoint de mejor val_loss:
# test 2024-2025 + zero-shot PRUH/EGLI + explainability multi-ventana.
# Escribe en inference/results_v3/ (no toca los resultados v2 de inference/results/).
# Uso (lo lanza launch_v3_eval.sh):  sbatch -J v3eval_base_hmF2 job_v3_eval.sh base hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err

VARIANT=$1   # base | helio
TARGET=$2    # hmF2 | hF2
if [ "$VARIANT" = "helio" ]; then
    MODEL_NAME="TFT_Exp_21_Dias_Helio_v3_${TARGET}"; EXTRA="--use_helio_params"
else
    MODEL_NAME="TFT_Exp_21_Dias_Base_v3_${TARGET}";  EXTRA=""
fi

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

cd /home/alvamau/forecast/ionosonde_coverage
COMMON="--ckpt bestval --results_dir results_v3 --model_name $MODEL_NAME --days 21 $EXTRA --no_scalef2 --target $TARGET"
RC=0

echo "=== [1/3] TEST — $MODEL_NAME ==="
python -u inference/scripts/predict_test.py $COMMON || RC=1

echo "=== [2/3] ZERO-SHOT PRUH/EGLI — $MODEL_NAME ==="
python -u inference/scripts/predict_unseen.py --stations PRUH EGLI $COMMON || RC=1

echo "=== [3/3] EXPLAIN MULTI-VENTANA — $MODEL_NAME ==="
python -u inference/scripts/explain_tft_windows.py $COMMON --n_windows 300 --period test --seed 42 || RC=1

echo "=== FIN $MODEL_NAME (rc=$RC) ==="
exit $RC
