#!/bin/bash
# Ablacion de las estaticas (geografia) para la descomposicion de la predictibilidad.
# Mismas 300 ventanas por estacion (seed 42) que la ablacion v4; variantes pipe_median, abl:todas,
# abl:estaticas y abl:todo -> inference/results_v4/ablation_static[_helio]/{target}/.
# Un job por variante de modelo, recorre los targets; salta los que ya tienen _manifest.json.
# Uso: sbatch -J abl_static_base  inference/jobs/job_ablation_static.sh base  [foF2 hmF2 hF2]
#      sbatch -J abl_static_helio inference/jobs/job_ablation_static.sh helio [foF2 hmF2 hF2]
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=alvamau@mit.edu

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1
cd /home/alvamau/forecast/ionosonde_coverage
source inference/jobs/variants.sh
VAR=$1; shift
TARGETS=${*:-foF2 hmF2 hF2}
check_gpu inference/jobs/job_ablation_static.sh "$VAR" $TARGETS

RC=0
for T in $TARGETS; do
    set_variant $VAR $T || { RC=1; continue; }
    [ "$SLOT" = helio ] && SUB=ablation_static_helio || SUB=ablation_static
    if [ -f inference/$RESULTS/$SUB/$TARGET/_manifest.json ]; then
        echo "=== $MODEL_NAME ya tiene $SUB/$TARGET, se salta"; continue
    fi
    echo "=== ABLACION ESTATICAS $MODEL_NAME ($TARGET)"
    python -u inference/scripts/ablate_covariates.py --ckpt bestval --scalers ckpt --results_dir $RESULTS \
        --slot $SLOT --model_name $MODEL_NAME --days 21 $ARGS --target $TARGET \
        --n_windows 300 --period test --seed 42 --static_only || RC=1
done
echo "=== FIN ablacion estaticas $VAR (rc=$RC)"
exit $RC
