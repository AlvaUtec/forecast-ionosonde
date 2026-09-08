#!/bin/bash
#SBATCH -J TFT_21d_base_hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-06:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o outputs/train/train_21d_base_hmF2_%j.out
#SBATCH -e outputs/train/train_21d_base_hmF2_%j.err

module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env

export OMP_NUM_THREADS=8
export SLURM_NTASKS=1
export SLURM_NTASKS_PER_NODE=1

mkdir -p outputs/train
cd "$SLURM_SUBMIT_DIR"

# ── Límite de épocas a acumular (cambia este número si quieres parar antes) ────
MAX_EPOCHS_TARGET=10

# Cuenta cuántas épocas hay ya guardadas (busca last-epoch=N.ckpt)
CKPT_DIR="checkpoints/TFT_Exp_21_Dias_Base_hmF2/checkpoints"
LATEST_EPOCH=$(ls "$CKPT_DIR"/last-epoch=*.ckpt 2>/dev/null | sed -E 's/.*last-epoch=([0-9]+)\.ckpt/\1/' | sort -n | tail -1)
LATEST_EPOCH=${LATEST_EPOCH:-0}

echo "Iniciando experimento BASE (sin Helio) — target hmF2 (4000 batches, 1 época por job)..."
echo "Épocas ya acumuladas (aprox): $LATEST_EPOCH | objetivo: $MAX_EPOCHS_TARGET"

# Nota: mismas covariables/hiperparámetros que TFT_Exp_21_Dias_Helio_v2_hmF2, EXCEPTO --use_helio_params (sin Kp/F10.7obs)
python -u train_tft_v2.py --days 21 --name "TFT_Exp_21_Dias_Base_hmF2" --batch 256 --no_scalef2 --target hmF2
TRAIN_RC=$?

# ── Auto-relanzamiento: si el entrenamiento terminó bien y no llegamos al ──────
# objetivo de épocas, se encola otro job que continuará desde el checkpoint.
if [ $TRAIN_RC -eq 0 ]; then
    NEW_EPOCH=$(ls "$CKPT_DIR"/last-epoch=*.ckpt 2>/dev/null | sed -E 's/.*last-epoch=([0-9]+)\.ckpt/\1/' | sort -n | tail -1)
    NEW_EPOCH=${NEW_EPOCH:-0}
    if [ "$NEW_EPOCH" -lt "$MAX_EPOCHS_TARGET" ]; then
        echo "Época $NEW_EPOCH < objetivo $MAX_EPOCHS_TARGET → reencolando siguiente job..."
        sbatch job_21d_v2_base_hmF2.sh
    else
        echo "Objetivo de $MAX_EPOCHS_TARGET épocas alcanzado. No se reencola."
    fi
else
    echo "El entrenamiento devolvió código $TRAIN_RC (no 0). NO se reencola por seguridad."
fi
