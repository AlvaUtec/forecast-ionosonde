#!/bin/bash
# Analisis de CPU pedidos por el profesor: impacto de is_missing y PACF con 20 rezagos.
# Uso: sbatch -J analisis_v4 inference/jobs/job_analisis_profesor.sh [--res results_v4] [--data_dir TFT_Chunks_Ready]
#SBATCH -p mit_preemptable
#SBATCH -c 4
#SBATCH -t 0-02:00
#SBATCH --mem=32G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=alvamau@mit.edu

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=4
cd /home/alvamau/forecast/ionosonde_coverage
python -u inference/scripts/analisis_profesor.py "$@"
