#!/bin/bash
# Ablacion v3. hmF2 va primero (Helio y Base en las 2 GPU) y su notebook sale en
# cuanto terminan esos dos; h'F2 va despues con su propio notebook.
cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs
for T in hmF2 hF2; do
  IDS=""
  for V in helio base; do
    ID=$(sbatch --parsable -J v3abl_${V}_${T} inference/jobs/job_v3_ablation.sh $V $T)
    echo "v3abl_${V}_${T} -> $ID"; IDS="$IDS:$ID"
  done
  NB=$(sbatch --parsable -J v3_abl_nb_${T} --dependency=afterany$IDS inference/jobs/job_v3_ablation_notebook.sh $T)
  echo "notebook 12 ($T) -> $NB"
done
squeue -u $USER
