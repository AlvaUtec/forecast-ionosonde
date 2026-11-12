#!/bin/bash
# Re-evaluacion de las predicciones v4 existentes (solo CPU): pasos observados, tormenta vs calma,
# zero-shot 2024-2025 y lineas base con el mismo filtro. Dos definiciones de tormenta:
#   reeval      Kp >= 5 en el instante pronosticado (principal)
#   reeval_kp24 Kp maximo >= 5 en las 24 h previas (sensibilidad: incluye la fase de recuperacion)
# Uso: sbatch -J reeval_v4 inference/jobs/job_reeval.sh [argumentos extra para reeval_v4.py]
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
python -u inference/scripts/reeval_v4.py "$@" || exit 1
python -u inference/scripts/reeval_v4.py --storm_window_h 24 --out_name reeval_kp24 "$@"
