#!/bin/bash
#SBATCH -J TFT_backtest_helio_hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-03:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH --array=0-5
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/backtest_helio_hmF2_%A_%a.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/backtest_helio_hmF2_%A_%a.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs

YEARS=(2000 2008 2009 2014 2019 2022)
YEAR=${YEARS[$SLURM_ARRAY_TASK_ID]}

echo "=== BACKTEST HELIO — target hmF2 — año $YEAR ==="
python -u inference/scripts/predict_backtest.py --year $YEAR --ckpt last --model_name TFT_Exp_21_Dias_Helio_v2_hmF2 --days 21 --use_helio_params --no_scalef2 --target hmF2
