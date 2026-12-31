#!/bin/bash
# Une TEC_raw/ con los chunks de ionosonda -> TFT_Chunks_TEC/. CPU, minutos.
#SBATCH -J tec_build
#SBATCH -p mit_normal
#SBATCH -c 4
#SBATCH -t 0-02:00
#SBATCH --mem=32G
#SBATCH -o /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.out
#SBATCH -e /home/alvamau/forecast/ionosonde_coverage/inference/jobs/logs/%x_%j.err
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=alvamau@mit.edu
module load miniforge/24.3.0-0
eval "$(conda shell.bash hook)"
conda activate darts_env
cd /home/alvamau/forecast/ionosonde_coverage
python -u tec/build_tec_chunks.py
