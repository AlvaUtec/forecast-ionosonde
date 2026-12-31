#!/bin/bash
# Job CPU corto y genérico para los análisis de la Fase 0 (walltime 30 min: entra por backfill).
# Uso: sbatch -J <nombre> inference/jobs/job_fase0.sh <script.py de inference/scripts> [argumentos]
#   sbatch -J f0_huecos inference/jobs/job_fase0.sh fase0_huecos.py
#   sbatch -J f0_caus_hmF2 inference/jobs/job_fase0.sh causality_metrics.py --target hmF2 --anomaly_mode full ...
#SBATCH -p mit_preemptable
#SBATCH -c 4
#SBATCH -t 0-00:30
#SBATCH --mem=32G
#SBATCH --requeue
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=alvamau@mit.edu

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
cd /home/alvamau/forecast/ionosonde_coverage
SCRIPT=$1; shift
python -u inference/scripts/$SCRIPT "$@"
