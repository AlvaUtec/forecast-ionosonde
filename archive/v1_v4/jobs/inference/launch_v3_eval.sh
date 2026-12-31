#!/bin/bash
# Lanza la evaluacion v3 completa: 4 jobs GPU (se turnan por la cuota de 2) y,
# cuando terminen, el job CPU que ejecuta los notebooks 08-10.
cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs
IDS=""
for T in hmF2 hF2; do
  for V in base helio; do
    ID=$(sbatch --parsable -J v3eval_${V}_${T} inference/jobs/job_v3_eval.sh $V $T)
    echo "v3eval_${V}_${T} -> $ID"
    IDS="$IDS:$ID"
  done
done
NB=$(sbatch --parsable --dependency=afterany$IDS inference/jobs/job_v3_notebooks.sh)
echo "v3_notebooks -> $NB (corre cuando terminen los 4 anteriores)"
squeue -u $USER
