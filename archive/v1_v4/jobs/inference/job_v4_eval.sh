#!/bin/bash
# Evaluacion completa de UN modelo v4: test, zero-shot, explainability y ablacion,
# todo con los scalers de entrenamiento (--scalers ckpt) y la mediana (--median).
# Al terminar, si los dos modelos (Base y Helio) del target ya estan evaluados,
# lanza los notebooks de ese target.
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=alvamau@mit.edu

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1
cd /home/alvamau/forecast/ionosonde_coverage
source inference/jobs/variants.sh
set_variant $1 $2 || exit 1
check_gpu inference/jobs/job_v4_eval.sh "$@"

STEPS=${STEPS:-test,unseen,explain,ablation}   # p.ej. STEPS=test,ablation repite solo esos pasos
NB_TRIGGER=${NB_TRIGGER:-1}                     # 0 = no lanzar los notebooks al final
run() { [[ ",$STEPS," == *",$1,"* ]]; }

COMMON="--ckpt bestval --scalers ckpt --results_dir $RESULTS --slot $SLOT --model_name $MODEL_NAME --days 21 $ARGS --target $TARGET"
RC=0
run test     && { echo "=== [1/4] TEST" ;      python -u inference/scripts/predict_test.py $COMMON --median || RC=1; }
run unseen   && { echo "=== [2/4] ZERO-SHOT" ; python -u inference/scripts/predict_unseen.py --stations PRUH EGLI $COMMON --median || RC=1; }
run explain  && { echo "=== [3/4] EXPLAIN" ;   python -u inference/scripts/explain_tft_windows.py $COMMON --median --n_windows 300 --period test --seed 42 || RC=1; }
run ablation && { echo "=== [4/4] ABLACION" ;  python -u inference/scripts/ablate_covariates.py $COMMON --n_windows 300 --period test --seed 42 || RC=1; }
echo "=== FIN $MODEL_NAME (rc=$RC) ==="

# el ultimo de los dos modelos del par en terminar lanza los notebooks de ese target
# solo se marca como evaluado si todos los pasos terminaron sin error
mkdir -p inference/$RESULTS/_done
[ $RC -eq 0 ] && touch inference/$RESULTS/_done/${VARIANT}_${TARGET}
if [ $RC -eq 0 ] && [ "$NB_TRIGGER" = 1 ] && [ -f inference/$RESULTS/_done/${PAIR}_${TARGET} ]; then
    NBS=""   # vacio = todos los notebooks
    [ "$RESULTS" = "results_tec" ] && NBS="08_base_vs_helio_comparison 09_attention_base_vs_helio 11_training_curves_v3 12_ablation_and_scaling"
    sbatch -J nb_${RESULTS}_${TARGET} --export=ALL,NB_VER=v4,NB_RES_DIR=$RESULTS,NOTEBOOKS="$NBS" inference/jobs/job_notebooks.sh $TARGET
fi
exit $RC
