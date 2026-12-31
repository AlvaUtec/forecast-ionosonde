#!/bin/bash
#SBATCH -J TFTwin_helio_hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-01:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/explainwin_helio_hmF2_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/explainwin_helio_hmF2_%j.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs

echo "=== EXPLAIN MULTI-VENTANA HELIO — target hmF2 — 300 ventanas/estacion sobre test 2024-2025 ==="
python -u inference/scripts/explain_tft_windows.py \
    --ckpt last --model_name TFT_Exp_21_Dias_Helio_v2_hmF2 --days 21 --use_helio_params --no_scalef2 --target hmF2 \
    --n_windows 300 --period test --seed 42
