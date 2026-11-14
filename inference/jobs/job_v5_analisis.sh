#!/bin/bash
# Atención y ablación/Shapley de un modelo v5 terminado, sobre el mismo conjunto fijo de ventanas
# (bloques de prueba intercalados + 2024-2025). GPU.
# Uso: sbatch -J v5anal_helio_hmF2 inference/jobs/job_v5_analisis.sh helio hmF2 [--K 20]
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-04:00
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
  *) echo "variante sin análisis: $VARIANT"; exit 1 ;;
esac
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
python -u inference/scripts/atencion_v5.py --target $TARGET $A || exit 1
python -u inference/scripts/ablacion_v5.py --target $TARGET $A "$@"
