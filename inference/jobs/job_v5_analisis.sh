#!/bin/bash
# Atención y ablación/Shapley de un modelo v5 terminado, sobre el mismo conjunto fijo de ventanas
# (bloques de prueba intercalados + 2024-2025). GPU.
# Uso: sbatch -J v5anal_helio_hmF2 inference/jobs/job_v5_analisis.sh helio hmF2 [--K 20]
# Contraste 6 h vs 24 h (mismas ventanas, chunks apto_24h):
#   sbatch -J v5emp_helio_hmF2 inference/jobs/job_v5_analisis.sh helio hmF2 --emparejado      (solo ablación)
#   sbatch -J v5emp_h96_hmF2   inference/jobs/job_v5_analisis.sh helio_h96 hmF2               (siempre emparejado)
# y luego, en CPU: python inference/scripts/contraste_horizonte_v5.py --target hmF2
# Modelos con nombre propio (semillas, hora local, rotación): MODEL=<nombre> toma todo de su config_v5.json;
# SOLO_ABL=1 salta la atención. Ej.:
#   sbatch -J v5anal_s43 --export=ALL,MODEL=TFT_v5_Helio_hmF2_s43 inference/jobs/job_v5_analisis.sh helio hmF2
#SBATCH -p mit_normal_gpu
#SBATCH -c 8
#SBATCH -t 0-04:00
#SBATCH --mem=64G
#SBATCH -G l40s:1
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/outputs/train/%x_%j.err
VARIANT=$1; TARGET=$2; shift 2
EMP=""; if [ "$1" == "--emparejado" ]; then EMP="--emparejado"; shift; fi
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
export OMP_NUM_THREADS=8 SLURM_NTASKS=1 SLURM_NTASKS_PER_NODE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
cd /home/alvamau/forecast/ionosonde_coverage
case $VARIANT in
  base)      A="--variant base" ;;
  helio)     A="--variant helio" ;;
  helio_sza) A="--variant helio --sza" ;;
  helio_h96) A="--variant helio --horizon 96"; EMP="--emparejado" ;;
  *) echo "variante sin análisis: $VARIANT"; exit 1 ;;
esac
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
# en 6 h emparejado la atención no hace falta (ya existe sobre todos los chunks); en 24 h sale como material de apoyo
N=${MODEL:+--name $MODEL}
if [ "${SOLO_ABL:-0}" != "1" ] && { [ -z "$EMP" ] || [ "$VARIANT" == "helio_h96" ]; }; then
  python -u inference/scripts/atencion_v5.py --target $TARGET $A $EMP $N || exit 1
fi
python -u inference/scripts/ablacion_v5.py --target $TARGET $A $EMP $N "$@"
