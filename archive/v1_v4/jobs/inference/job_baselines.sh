#!/bin/bash
# Lineas base independientes del modelo: IRI (PyIRI), climatologia de entrenamiento
# y persistencia diurna, sobre los datos crudos. CPU, pocos minutos.
#SBATCH -J v3_baselines
#SBATCH -p mit_normal
#SBATCH -c 4
#SBATCH -t 0-01:00
#SBATCH --mem=32G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd /home/alvamau/forecast/ionosonde_coverage
python -c "import PyIRI" 2>/dev/null || pip install --quiet PyIRI
if python -c "import PyIRI" 2>/dev/null; then
    python -u inference/scripts/baseline_iri.py --results_dir results_v3 --start 2024-01-01
else
    echo "!!! PyIRI no se pudo instalar (sin red en el nodo?). Se calculan solo climatologia y persistencia diurna."
    echo "!!! Instala en el login node:  pip install PyIRI   y relanza este job."
    python -u inference/scripts/baseline_iri.py --results_dir results_v3 --start 2024-01-01 --no_iri
fi
