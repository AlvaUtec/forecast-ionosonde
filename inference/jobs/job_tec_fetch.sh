#!/bin/bash
# Descarga TEC de Madrigal para UN anio (array job: --array=2012-2025).
# Reanudable; si se acaba el tiempo se reencola solo para ese anio.
#SBATCH -J tec_fetch
#SBATCH -p mit_normal
#SBATCH -c 2
#SBATCH -t 0-06:00
#SBATCH --mem=16G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/tec_fetch_%a_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/tec_fetch_%a_%j.err

YEAR=${1:-$SLURM_ARRAY_TASK_ID}
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
cd /home/alvamau/forecast/ionosonde_coverage

if ! curl -s --max-time 20 -o /dev/null https://cedar.openmadrigal.org; then
    echo "!!! Este nodo no llega a cedar.openmadrigal.org. Corre la descarga en el login node:"
    echo "!!!   nohup python tec/fetch_madrigal_tec.py --year $YEAR --time_budget_min 100000 > tec_fetch_$YEAR.log 2>&1 &"
    exit 2
fi
python -u tec/fetch_madrigal_tec.py --year $YEAR --time_budget_min 330
RC=$?
if [ $RC -eq 3 ]; then
    echo "Quedan dias de $YEAR; reencolando."
    sbatch -J tec_fetch_$YEAR inference/jobs/job_tec_fetch.sh $YEAR
fi
exit 0
