#!/bin/bash
# IRI (PyIRI) para la evaluación v5, 2000–2025, 21 estaciones. CPU; un archivo por año (reanudable).
# Uso: sbatch -J v5iri inference/jobs/job_v5_iri.sh
#SBATCH -p mit_preemptable
#SBATCH -c 4
#SBATCH -t 0-04:00
#SBATCH --mem=32G
#SBATCH --requeue
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
cd /home/alvamau/forecast/ionosonde_coverage
python -u inference/scripts/baselines_v5.py "$@"
