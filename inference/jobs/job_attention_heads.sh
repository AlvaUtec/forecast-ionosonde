#!/bin/bash
# Atencion por cabeza (pedido del profesor) para UN modelo, en las mismas 300 ventanas de la ablacion.
# Uso: sbatch -J heads_helio_hmF2 inference/jobs/job_attention_heads.sh helio hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-03:00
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
set_variant $1 $2 || exit 1
check_gpu inference/jobs/job_attention_heads.sh "$@"
python -u inference/scripts/extract_attention_heads.py --ckpt bestval --scalers ckpt --results_dir $RESULTS \
    --slot $SLOT --model_name $MODEL_NAME --days 21 $ARGS --target $TARGET --batch_windows 32
