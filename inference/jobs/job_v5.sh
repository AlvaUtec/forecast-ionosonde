#!/bin/bash
# Entrenamiento v5 (Fase 2). Una corrida usa ~5.2 h de las 6 h encadenando épocas de 4000 lotes; el early stopping
# (paciencia 3 épocas) lo decide train_tft_v5.py y deja checkpoints/<modelo>/DONE. Si no terminó, se reencola.
# Uso:   sbatch -J TFTv5_helio_hmF2 inference/jobs/job_v5.sh helio hmF2
#        variantes: base | helio | helio_sza | helio_h96
#        EVAL_ZS=_cv21 en --export: la evaluación automática corre con --zero_shot_all y ese sufijo (E25)
#        argumentos extra van a train_tft_v5.py y definen el nombre, por ejemplo:
#          sbatch -J TFTv5_lst_hmF2 inference/jobs/job_v5.sh helio hmF2 --hora_local
#          sbatch -J TFTv5_helio_hmF2_s43 inference/jobs/job_v5.sh helio hmF2 --seed 43
#          sbatch -J TFTv5_rotPRUH inference/jobs/job_v5.sh helio hmF2 --train_stations PRUH JICA GRAH --tag rotPRUH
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
# Reenvíos (GPU ocupada, continuación por presupuesto, evaluación) conservan la exclusión de nodos y, con PART_LIST en
# --export (p. ej. mit_normal_gpu,mit_preemptable), las particiones y --requeue (28-nov, decisión de P1).
export EXCLUDE_NODES=${EXCLUDE_NODES:-node3006,node4207}
PEXTRA=${PART_LIST:+-p $PART_LIST --requeue}
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1
cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p outputs/train inference/jobs/logs
source inference/jobs/variants.sh
check_gpu inference/jobs/job_v5.sh $VARIANT $TARGET "$@"

# La GPU asignada puede venir ocupada por un proceso ajeno (29006295: otro proceso tenía 41.9 de 44.4 GB de la L40S y el
# nuestro, 2.4 GB). Se registra el estado y, si quedan < MIN_FREE_GB libres, se excluye el nodo y se reencola.
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "=== GPU en $SLURMD_NODENAME (CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES) ==="
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
FREE_GB=$(python -c "import torch; f,t=torch.cuda.mem_get_info(); print(int(f/2**30))" 2>/dev/null || echo 0)
echo "memoria libre: ${FREE_GB} GB"
if [ "$FREE_GB" -lt "${MIN_FREE_GB:-30}" ]; then
  export EXCLUDE_NODES=${EXCLUDE_NODES:+$EXCLUDE_NODES,}$SLURMD_NODENAME
  n=$(echo "$EXCLUDE_NODES" | tr ',' '\n' | sort -u | wc -l)
  echo "!!! GPU de $SLURMD_NODENAME ocupada por otro proceso (${FREE_GB} GB libres). Nodos excluidos: $EXCLUDE_NODES"
  if [ "$n" -gt 3 ]; then echo "!!! Más de 3 nodos con la GPU ocupada: no se reencola."; exit 1; fi
  sbatch -J "$SLURM_JOB_NAME" $PEXTRA -t "$(squeue -h -j $SLURM_JOB_ID -o %l)" --exclude="$EXCLUDE_NODES" --export=ALL inference/jobs/job_v5.sh $VARIANT $TARGET "$@"
  exit 0
fi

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

NAME=$(python train_tft_v5.py --target $TARGET $A "$@" --print_name | tail -n 1)
LOG=checkpoints/$NAME/resume_log.csv
N0=$( [ -f $LOG ] && tail -n +2 $LOG | wc -l || echo 0 )
echo "=== $NAME — épocas previas: $N0 ==="
python -u train_tft_v5.py --target $TARGET $A "$@"
RC=$?
N1=$( [ -f $LOG ] && tail -n +2 $LOG | wc -l || echo 0 )
echo "=== después: $N1 épocas (rc=$RC) ==="
if [ $RC -ne 0 ]; then echo "train_tft_v5.py devolvió $RC — NO se reencola."; exit $RC; fi
if [ -f checkpoints/$NAME/DONE ]; then
  echo "Fin del entrenamiento: $(cat checkpoints/$NAME/DONE). Lanzando la evaluación."
  sbatch -J v5eval_${NAME#TFT_v5_} $PEXTRA ${EXCLUDE_NODES:+--exclude=$EXCLUDE_NODES} inference/jobs/job_v5_eval.sh $VARIANT $TARGET --name $NAME ${EVAL_ZS:+--zero_shot_all --out_suffix $EVAL_ZS}
  if [ "${ANALISIS:-0}" = "1" ]; then           # ANALISIS=1 (y SOLO_ABL=1 para saltar la atención) en --export
    sbatch -J v5anal_${NAME#TFT_v5_} --exclude=${EXCLUDE_NODES:-node3006,node4207} --export=ALL,MODEL=$NAME \
      inference/jobs/job_v5_analisis.sh $VARIANT $TARGET
  fi
  exit 0
fi
if [ "$N1" -le "$N0" ]; then echo "!!! No se registró ninguna época nueva. NO se reencola."; exit 1; fi
if [ "$N1" -ge "${MAX_EPOCHS:-60}" ]; then echo "Tope de épocas alcanzado."; exit 0; fi
echo "Reencolando."
sbatch -J "$SLURM_JOB_NAME" $PEXTRA ${EXCLUDE_NODES:+--exclude=$EXCLUDE_NODES} inference/jobs/job_v5.sh $VARIANT $TARGET "$@"
