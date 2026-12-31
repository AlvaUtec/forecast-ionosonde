#!/bin/bash
#SBATCH -J ionosonde_cov
#SBATCH -p mit_normal
#SBATCH -c 2
#SBATCH -t 0-08:00
#SBATCH --mem=4G
#SBATCH --array=0-7
#SBATCH -o outputs/coverage_%a.out
#SBATCH -e outputs/coverage_%a.err

PYTHON="${PYTHON:-python}"   # o la ruta al python de darts_env
N_CHUNKS=8

echo "========================================"
echo "Job ID  : $SLURM_JOB_ID"
echo "Array   : $SLURM_ARRAY_TASK_ID / $N_CHUNKS"
echo "Node    : $(hostname)"
echo "Inicio  : $(date)"
echo "========================================"

mkdir -p outputs
cd "$SLURM_SUBMIT_DIR"

"$PYTHON" -u data_download/fetch_coverage.py $SLURM_ARRAY_TASK_ID $N_CHUNKS

echo "Finalizado : $(date)"
