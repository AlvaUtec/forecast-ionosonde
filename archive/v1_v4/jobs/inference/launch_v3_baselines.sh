#!/bin/bash
# Lineas base (CPU) y notebook 13. El notebook espera tambien a los jobs de
# ablacion que sigan en cola, porque usa sus pronosticos por paso.
cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p inference/jobs/logs
python -c "import PyIRI" 2>/dev/null || pip install --quiet PyIRI     # en el login node hay red
BL=$(sbatch --parsable inference/jobs/job_baselines.sh)
echo "v3_baselines -> $BL"
ABL=$(squeue -u $USER -h -o "%i %j" | awk '$2 ~ /^v3abl_/ {print $1}' | paste -sd: -)
DEP="afterany:$BL${ABL:+:$ABL}"
NB=$(sbatch --parsable -J v3_baselines_nb --dependency=$DEP --export=ALL,NB_NAME=13_baselines_iri \
      inference/jobs/job_v3_ablation_notebook.sh hmF2 hF2)
echo "notebook 13 -> $NB (espera a: $DEP)"
squeue -u $USER
