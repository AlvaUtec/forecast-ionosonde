#!/bin/bash
# Re-entrenamiento v4 (scaler global, train_loss, early stopping) de Base y Helio
# para hmF2 y h'F2. Cada job se reencola solo hasta que val_loss deja de mejorar
# PATIENCE corridas seguidas, y entonces lanza la evaluacion y los notebooks.
# Las 2 GPU de la cuota se turnan; hmF2 va primero.
cd /home/alvamau/forecast/ionosonde_coverage
mkdir -p outputs/train inference/jobs/logs
for T in ${@:-hmF2 hF2}; do
  for V in helio base; do
    ID=$(sbatch --parsable -J TFTv4_${V}_${T} inference/jobs/job_21d_v4.sh $V $T)
    echo "TFTv4_${V}_${T} -> $ID"
  done
done
squeue -u $USER
