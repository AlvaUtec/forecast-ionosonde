#!/bin/bash
# Análisis de CPU de la Fase 2 (sin GPU). Uso: sbatch -J v5cpu_<nombre> inference/jobs/job_v5_cpu.sh <script.py> [args]
#   sbatch -J v5cpu_faltantes inference/jobs/job_v5_cpu.sh faltantes_v5.py
#   sbatch -J v5cpu_ml_hmF2   inference/jobs/job_v5_cpu.sh baselines_ml_v5.py --target hmF2
#SBATCH -p mit_normal
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -o outputs/train/%x_%j.out
#SBATCH -e outputs/train/%x_%j.err
S=$1; shift
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8
cd "${IONO_BASE_DIR:-$SLURM_SUBMIT_DIR}"
python -u inference/scripts/$S "$@"
