#!/bin/bash
# Ejecuta un notebook una vez por target (por defecto el 12, ablacion). Copias en executed_v3/.
# Otro notebook: sbatch --export=ALL,NB_NAME=13_baselines_iri job_v3_ablation_notebook.sh hmF2 hF2
#SBATCH -J v3_abl_notebook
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
OUT=inference/notebooks/executed_v3
mkdir -p $OUT
for T in ${@:-hmF2 hF2}; do
  NB=${NB_NAME:-12_ablation_and_scaling}
  echo "=== $NB — $T ==="
  NB_TARGET=$T python -m jupyter nbconvert --to notebook --execute \
      inference/notebooks/$NB.ipynb --output-dir $OUT --output ${NB}_v3_${T}.ipynb \
      --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.kernel_name=python3 \
    || echo "!!! FALLO $NB ($T)"
done
ls -la $OUT
