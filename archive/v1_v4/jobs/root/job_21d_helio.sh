#!/bin/bash
#SBATCH -J TFT_21d_helio
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o outputs/train/train_21d_helio_%j.out
#SBATCH -e outputs/train/train_21d_helio_%j.err

# --- Inicializar y Activar Conda ---
module load miniforge/24.3.0-0

# Inicializamos conda para que Bash lo entienda
eval "$(conda shell.bash hook)"

# Activamos TU entorno personal (donde instalamos darts y pytorch-cuda)
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

mkdir -p outputs/train
cd "$SLURM_SUBMIT_DIR"

echo "Iniciando experimento de 21 días CON Helio params SIN scaleF2 (GPU L40S)..."
python -u train_tft.py --days 21 --name "TFT_Exp_21_Dias_Helio" --batch 256 --use_helio_params --no_scalef2