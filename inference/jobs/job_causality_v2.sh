#!/bin/bash
# Causalidad corregida: sin los pasos rellenados (is_missing) y sobre la anomalia (sin ciclo diurno ni estacional).
# Uso: sbatch -J causality_v2_hmF2 inference/jobs/job_causality_v2.sh hmF2
#SBATCH -p mit_normal
#SBATCH -c 16
#SBATCH -t 0-12:00
#SBATCH --mem=64G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=alvamau@mit.edu

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=16
cd /home/alvamau/forecast/ionosonde_coverage
python -u inference/scripts/causality_metrics.py --target $1 --period test --n_surrogates 200 \
    --mask_missing --anomaly --out_name causality_v2
