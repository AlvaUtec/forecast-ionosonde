#!/bin/bash
# Causalidad sobre los DATOS v5 (misma especificación que v3: anomalía completa, surrogates circulares, BH) con los
# mismos drivers que el modelo v5. CPU.
# Uso: sbatch -J v5caus_hmF2 inference/jobs/job_v5_causalidad.sh hmF2 test      (2024-2025, 999 surrogates)
#      sbatch -J v5caus_hmF2_all -t 1-00:00 inference/jobs/job_v5_causalidad.sh hmF2 all --n_surrogates 199 --granger_surrogates 199
#SBATCH -p mit_normal
#SBATCH -c 4
#SBATCH -t 0-06:00
#SBATCH --mem=32G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
TARGET=$1; PERIOD=${2:-test}; shift 2
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
cd /home/alvamau/forecast/ionosonde_coverage
python -u inference/scripts/causality_metrics.py --target $TARGET --data_v5 --anomaly_mode full --mask_missing \
  --period $PERIOD --n_surrogates 999 --granger_surrogates 999 --out_name causality_v5_$PERIOD "$@"
