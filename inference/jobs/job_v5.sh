#!/bin/bash
# Entrenamiento v5 (Fase 2). Una corrida usa ~5.2 h de las 6 h encadenando épocas de 4000 lotes; el early stopping
# (paciencia 3 épocas) lo decide train_tft_v5.py y deja checkpoints/<modelo>/DONE. Si no terminó, se reencola.
# Uso:   sbatch -J TFTv5_helio_hmF2 inference/jobs/job_v5.sh helio hmF2
#        variantes: base | helio | helio_sza | helio_h96
# Prueba corta (mide tiempos, no reencola):
#        sbatch -J v5smoke -t 0-00:30 --export=ALL,SMOKE=1 inference/jobs/job_v5.sh helio hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.err
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=alvamau@mit.edu

VARIANT=$1; TARGET=$2; shift 2
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1
cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p outputs/train inference/jobs/logs
source inference/jobs/variants.sh
check_gpu inference/jobs/job_v5.sh $VARIANT $TARGET "$@"

case $VARIANT in
  base)      A="--variant base" ;;
  helio)     A="--variant helio" ;;
  helio_sza) A="--variant helio --sza" ;;
  helio_h96) A="--variant helio --horizon 96" ;;
  *) echo "variante desconocida: $VARIANT"; exit 1 ;;
esac

if [ "${SMOKE:-0}" = "1" ]; then
  python -u train_tft_v5.py --target $TARGET $A --smoke "$@"
  exit $?
fi

NAME=$(python - <<PY
v="$VARIANT"; t="$TARGET"
n="TFT_v5_"+("Base" if v=="base" else "Helio")+("_SZA" if v=="helio_sza" else "")+("_H96" if v=="helio_h96" else "")+"_"+t
print(n)
PY
)
LOG=checkpoints/$NAME/resume_log.csv
N0=$( [ -f $LOG ] && tail -n +2 $LOG | wc -l || echo 0 )
echo "=== $NAME — épocas previas: $N0 ==="
python -u train_tft_v5.py --target $TARGET $A "$@"
RC=$?
N1=$( [ -f $LOG ] && tail -n +2 $LOG | wc -l || echo 0 )
echo "=== después: $N1 épocas (rc=$RC) ==="
if [ $RC -ne 0 ]; then echo "train_tft_v5.py devolvió $RC — NO se reencola."; exit $RC; fi
if [ -f checkpoints/$NAME/DONE ]; then echo "Fin del entrenamiento: $(cat checkpoints/$NAME/DONE)"; exit 0; fi
if [ "$N1" -le "$N0" ]; then echo "!!! No se registró ninguna época nueva. NO se reencola."; exit 1; fi
if [ "$N1" -ge "${MAX_EPOCHS:-60}" ]; then echo "Tope de épocas alcanzado."; exit 0; fi
echo "Reencolando."
sbatch -J "$SLURM_JOB_NAME" ${EXCLUDE_NODES:+--exclude=$EXCLUDE_NODES} inference/jobs/job_v5.sh $VARIANT $TARGET "$@"
