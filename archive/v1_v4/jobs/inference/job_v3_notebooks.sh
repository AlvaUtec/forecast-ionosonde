#!/bin/bash
# Ejecuta los notebooks 08, 09 y 10 sobre los resultados v3, una vez por target.
# Deja copias ejecutadas en inference/notebooks/executed_v3/ (los originales no se tocan).
#SBATCH -J v3_notebooks
#SBATCH -p mit_normal
#SBATCH -c 8
#SBATCH -t 0-03:00
#SBATCH --mem=64G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd /home/alvamau/forecast/ionosonde_coverage
# La causalidad depende solo de los datos, no del modelo: se reutiliza la del 19-sep.
mkdir -p inference/results_v3
cp -rn inference/results/causality inference/results_v3/

OUT=inference/notebooks/executed_v3
mkdir -p $OUT
for T in hmF2 hF2; do
  for NB in 08_base_vs_helio_comparison 09_attention_base_vs_helio 10_causality_vs_attention; do
    echo "=== $NB — $T ==="
    NB_TARGET=$T python -m jupyter nbconvert --to notebook --execute \
        inference/notebooks/$NB.ipynb --output-dir $OUT --output ${NB}_v3_${T}.ipynb \
        --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.kernel_name=python3 \
      || echo "!!! FALLO $NB ($T) — ejecutalo a mano con TARGET='$T'"
  done
done
ls -la $OUT
