#!/bin/bash
# Chequeos de datos de la Fase 2 (CPU, sin entrenar): pesos, conjuntos, fuga, forzantes causales y ventanas de
# validación por estación (JICA incluida) para los tres targets y para el modelo de 24 h.
# Uso: sbatch -J v5check inference/jobs/job_v5_check.sh
#SBATCH -p mit_preemptable
#SBATCH -c 4
#SBATCH -t 0-00:30
#SBATCH --mem=32G
#SBATCH --requeue
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
cd /home/alvamau/forecast/ionosonde_coverage
for T in hmF2 hF2 foF2; do
  python -u train_tft_v5.py --target $T --variant helio --check_only || exit 1
done
python -u train_tft_v5.py --target hmF2 --variant helio --horizon 96 --check_only || exit 1
echo "TODOS LOS CHEQUEOS OK"
