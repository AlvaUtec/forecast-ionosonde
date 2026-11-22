#!/bin/bash
# Script genérico en GPU. Uso: sbatch -J v5gpu_<nombre> inference/jobs/job_v5_gpu.sh <script.py> [args]
#   sbatch -J v5desf_fino inference/jobs/job_v5_gpu.sh desfase_v5.py --name TFT_v5_Helio_hmF2 --stations PRUH EGLI --paso_h 0.25 --k_max 8 --out_suffix _fino
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-02:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.err
S=$1; shift
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd /home/alvamau/forecast/ionosonde_coverage
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
python -u inference/scripts/$S "$@"
