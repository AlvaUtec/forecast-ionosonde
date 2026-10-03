#!/bin/bash
# Ablacion de covariables + diagnostico de escalado/muestreo para UN modelo v3.
# Uso (lo lanza launch_v3_ablation.sh):  sbatch -J v3abl_helio_hmF2 job_v3_ablation.sh helio hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-03:00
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
echo "=== ABLACION — $MODEL_NAME ==="
python -u inference/scripts/ablate_covariates.py --ckpt bestval --results_dir results_v3 \
    --model_name $MODEL_NAME --days 21 $EXTRA --no_scalef2 --target $TARGET \
    --n_windows 300 --period test --seed 42
