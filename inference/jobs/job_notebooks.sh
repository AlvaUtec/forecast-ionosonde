#!/bin/bash
# Ejecuta los notebooks de analisis para una version de modelos (NB_VER=v3|v4) y
# uno o mas targets. Copias ejecutadas en inference/notebooks/executed_${NB_VER}/.
# Uso: sbatch --export=ALL,NB_VER=v4 inference/jobs/job_notebooks.sh hmF2 hF2
#      NOTEBOOKS="14_pacf_and_good_windows" para ejecutar solo algunos.
#SBATCH -J notebooks
#SBATCH -p mit_normal
#SBATCH -c 8
#SBATCH -t 0-04:00
#SBATCH --mem=64G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=alvamau@mit.edu

NB_VER=${NB_VER:-v4}
NOTEBOOKS=${NOTEBOOKS:-"08_base_vs_helio_comparison 09_attention_base_vs_helio 10_causality_vs_attention 11_training_curves_v3 12_ablation_and_scaling 13_baselines_iri 14_pacf_and_good_windows"}

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
cd /home/alvamau/forecast/ionosonde_coverage

RES=inference/${NB_RES_DIR:-results_${NB_VER}}
mkdir -p $RES
# causalidad: el notebook 10 lee inference/results/causality_v3 (NB_CAUSALITY para otra versión).
# La copia de results_v3/causality (v1, serie cruda) queda solo para reproducir v3: no citar.
export NB_CAUSALITY=${NB_CAUSALITY:-/home/alvamau/forecast/ionosonde_coverage/inference/results/causality_v3}
# datos independientes del modelo: se reutilizan los de v3
[ -d inference/results_v3/causality ] && cp -rn inference/results_v3/causality $RES/
[ -d inference/results_v3/baselines ] && cp -rn inference/results_v3/baselines $RES/

OUT=inference/notebooks/executed_$(basename $RES | sed 's/^results_//')
mkdir -p $OUT
for T in ${@:-hmF2 hF2}; do
  for NB in $NOTEBOOKS; do
    [ -f inference/notebooks/$NB.ipynb ] || continue
    echo "=== $NB — $T ($NB_VER) ==="
    NB_TARGET=$T NB_VER=$NB_VER NB_RES=/home/alvamau/forecast/ionosonde_coverage/$RES \
      python -m jupyter nbconvert --to notebook --execute inference/notebooks/$NB.ipynb \
      --output-dir $OUT --output ${NB}_$(basename $RES | sed 's/^results_//')_${T}.ipynb \
      --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.kernel_name=python3 \
      || echo "!!! FALLO $NB ($T)"
  done
done
ls -la $OUT
