#!/bin/bash
#SBATCH -J TFT_90d
#SBATCH -p mit_normal_gpu
#SBATCH -c 8                         
#SBATCH -t 0-06:00                   
#SBATCH --mem=64G                    
#SBATCH -G h200:1                    
#SBATCH -o outputs/train/train_90d_%j.out      
#SBATCH -e outputs/train/train_90d_%j.err      

# --- Inicializar y Activar Conda ---
module load miniforge/24.3.0-0

# Inicializamos conda para que Bash lo entienda
eval "$(conda shell.bash hook)"

# Activamos TU entorno personal 
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

mkdir -p outputs/train
cd "$SLURM_SUBMIT_DIR"

echo "Iniciando experimento TITÁN de 90 días (GPU H200)"
python -u train_tft.py --days 90 --name "TFT_Exp_90_Dias" --batch 32