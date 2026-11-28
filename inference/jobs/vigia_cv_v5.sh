#!/bin/bash
# Vigía de E25 para el corte de P1 (28-nov). Corre en CPU y, cada 2 min:
#  1. a toda evaluación v5eval_* PENDIENTE sin ExcNodeList le pone node3006,node4207 (las de cvB y cvC las lanza la
#     copia vieja de job_v5.sh, que no pasa la exclusión);
#  2. cuando las evaluaciones de cvB y cvC ya arrancaron, suelta E26 (retenido con scontrol hold), una sola vez;
#  3. cuando las dos evaluaciones escribieron su resumen.md, corre red_amplia_v5.py y termina: Slurm manda el correo (END).
#  Si cvB o cvC desaparecen de la cola sin evaluación ni resumen en dos chequeos seguidos, termina con error (correo FAIL).
# Uso: sbatch inference/jobs/vigia_cv_v5.sh
#SBATCH -p mit_normal
#SBATCH -c 2
#SBATCH --mem=16G
#SBATCH -t 0-12:00
#SBATCH -J v5vigia_cv
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.out
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=alvamau@mit.edu
cd /home/alvamau/forecast/ionosonde_coverage
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
E=inference/results_v5/eval
G="B C"; soltado=0; declare -A perdido
log() { echo "[$(TZ=America/Lima date '+%d-%b %H:%M') Lima] $*"; }
listo() { [ -f $E/TFT_v5_Helio_LST_hmF2_cv$1_cv21/resumen.md ]; }
estado() { squeue --me -h -n "$1" -o %T | head -1; }
log "inicio; espera las evaluaciones de cv{B,C}"
while true; do
  for id in $(squeue --me -h -t PD -o "%i %j" | awk '$2 ~ /^v5eval_/ {print $1}'); do
    scontrol show job $id | grep -q 'ExcNodeList=node3006,node4207' || { scontrol update jobid=$id ExcNodeList=node3006,node4207 && log "ExcNodeList puesto en $id"; }
  done
  for id in $(squeue --me -h -t R -o "%i %j %N" | awk '$2 ~ /^v5eval_/ && ($3=="node3006" || $3=="node4207") {print $1}'); do
    log "OJO: la evaluación $id corre en un nodo excluido; revisar su salida"
  done
  arr=0
  for g in $G; do
    ev=$(estado v5eval_Helio_LST_hmF2_cv$g); tr=$(estado TFTv5_cv$g)
    if listo $g || [ "$ev" = "RUNNING" ]; then arr=$((arr+1)); fi
    if ! listo $g && [ -z "$ev" ] && [ -z "$tr" ]; then
      perdido[$g]=$(( ${perdido[$g]:-0} + 1 ))
      [ ${perdido[$g]} -ge 2 ] && { log "cv$g: sin entrenamiento, sin evaluación y sin resumen.md; ver outputs/train/"; exit 1; }
    else perdido[$g]=0; fi
  done
  if [ $soltado -eq 0 ] && [ $arr -eq 2 ]; then
    ids=$(squeue --me -h -t PD -o "%i %j %r" | awk '$2 ~ /^v5e26_/ && $3=="JobHeldUser" {print $1}')
    [ -n "$ids" ] && scontrol release $ids && log "E26 soltado: $ids"; soltado=1
  fi
  if listo B && listo C; then
    log "evaluaciones de cvB y cvC listas; consolidando"
    python -u inference/scripts/red_amplia_v5.py --target hmF2 || exit 1
    log "tablas/red_amplia_hmF2.csv lista; falta el commit"; exit 0
  fi
  sleep 120
done
