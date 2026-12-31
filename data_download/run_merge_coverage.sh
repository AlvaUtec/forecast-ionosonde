#!/bin/bash
#SBATCH -J merge_coverage
#SBATCH -p mit_normal
#SBATCH -c 2
#SBATCH -t 0-00:10
#SBATCH --mem=4G
#SBATCH -o outputs/merge_coverage.out
#SBATCH -e outputs/merge_coverage.err

PYTHON="${PYTHON:-python}"   # o la ruta al python de darts_env
N_CHUNKS=8

cd "$SLURM_SUBMIT_DIR"

echo "Merging chunks..."
"$PYTHON" -u data_download/fetch_coverage.py merge $N_CHUNKS

echo "Generating plot..."
"$PYTHON" -u data_download/fetch_coverage.py plot

echo "Done: $(date)"
