#!/bin/bash
# Metricas de causalidad (CPU, sin GPU). Tambien se puede correr directo en el
# login node: tarda pocos minutos por estacion.
#   python inference/scripts/causality_metrics.py --target hmF2 --period test
#
# Si 'mit_normal' no es la particion CPU correcta en tu cuenta, cambia -p abajo
# (sinfo -s te lista las disponibles).
#SBATCH -J TFT_causality
#SBATCH -p mit_normal
#SBATCH -c 16
#SBATCH -t 0-02:00
#SBATCH --mem=64G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/causality_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/causality_%j.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=16

cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs

for T in hmF2 hF2; do
  echo "=== CAUSALIDAD — target $T ==="
  python -u inference/scripts/causality_metrics.py --target $T --period test --n_surrogates 200
done
