#!/bin/bash
# Evaluación de un modelo v5 terminado (predict_v5.py: TFT y líneas base en las mismas filas, MAE, RMSE, RMSE estilo
# LIFT, habilidad frente a IRI con IC y PICP). La lanza job_v5.sh al terminar el entrenamiento; también a mano:
#   sbatch -J v5eval_helio_hmF2 inference/jobs/job_v5_eval.sh helio hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-02:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.err
VARIANT=$1; TARGET=$2; shift 2
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd /home/alvamau/forecast/ionosonde_coverage
case $VARIANT in
  base)      A="--variant base" ;;
  helio)     A="--variant helio" ;;
  helio_sza) A="--variant helio --sza" ;;
  helio_h96) A="--variant helio --horizon 96" ;;
  *) echo "variante desconocida: $VARIANT"; exit 1 ;;
esac
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
python -u inference/scripts/predict_v5.py --target $TARGET $A "$@"
