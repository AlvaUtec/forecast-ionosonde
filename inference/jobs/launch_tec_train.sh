#!/bin/bash
# Experimentos con TEC (requieren TFT_Chunks_TEC/, ver job_tec_build.sh):
#   tec_uni / tec_iono         pronostico de TEC sin y con las variables de la ionosonda
#   tecset_base / tecset_tec   pronostico de hmF2 sin y con TEC, sobre los mismos tramos
cd /home/alvamau/forecast/ionosonde_coverage
[ -d TFT_Chunks_TEC ] || { echo "Falta TFT_Chunks_TEC/. Corre primero job_tec_build.sh"; exit 1; }
mkdir -p outputs/train inference/jobs/logs
for VT in "tec_uni TEC" "tec_iono TEC" "tecset_base hmF2" "tecset_tec hmF2"; do
  set -- $VT
  ID=$(sbatch --parsable -J TFTv4_$1_$2 inference/jobs/job_21d_v4.sh $1 $2)
  echo "TFTv4_$1_$2 -> $ID"
done
squeue -u $USER
