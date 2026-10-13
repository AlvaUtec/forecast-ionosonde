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
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=alvamau@mit.edu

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
    sbatch -J tec_fetch_$YEAR --export=ALL,TEC_PASS=${TEC_PASS:-0} inference/jobs/job_tec_fetch.sh $YEAR
    exit 0
fi
if [ $RC -eq 4 ]; then
    PASS=$(( ${TEC_PASS:-0} + 1 ))
    if [ $PASS -le 3 ]; then
        echo "Hubo dias fallidos en $YEAR; reintento $PASS de 3 en un job nuevo."
        sbatch -J tec_fetch_$YEAR --begin=now+30minutes --export=ALL,TEC_PASS=$PASS inference/jobs/job_tec_fetch.sh $YEAR
    else
        echo "!!! $YEAR sigue con dias fallidos tras 3 reintentos. Revisa los [ERROR] de este log."
        exit 1   # dispara el correo de FAIL
    fi
    exit 0
fi
# Si TODOS los anios estan completos (un archivo o marca de vacio por dia), el job que
# lo detecta lanza la construccion de chunks (que avisa por correo al terminar).
FALTAN=$(python - <<'PY'
import glob, pandas as pd
faltan = 0
for y in range(2012, 2026):
    dias = {d.strftime('%Y-%m-%d') for d in pd.date_range(f'{y}-01-01', f'{y}-12-31')}
    hay = {f.split('/')[-1][:10] for f in glob.glob(f'TEC_raw/MILL/{y}-*.parquet') + glob.glob(f'TEC_raw/_empty/{y}-*')}
    faltan += len(dias - hay)
print(faltan)
PY
)
echo "Anio $YEAR terminado; dias pendientes en 2012-2025: $FALTAN"
if [ "$FALTAN" -eq 0 ] && mkdir TEC_raw/.build_lanzado 2>/dev/null; then
    sbatch inference/jobs/job_tec_build.sh
fi
exit 0
