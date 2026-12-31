#!/bin/bash
#SBATCH -J TFT_test_base_hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-02:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/test_base_hmF2_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/test_base_hmF2_%j.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs

echo "=== TEST SET BASE (sin exogenas) — target hmF2 — last checkpoint (entrenamiento en curso, exploracion preliminar) ==="
python -u inference/scripts/predict_test.py --ckpt last --model_name TFT_Exp_21_Dias_Base_hmF2 --days 21 --no_scalef2 --target hmF2
