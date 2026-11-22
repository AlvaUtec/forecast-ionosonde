# Ablación por donante — TFT_v5_Helio_LST_hmF2 (checkpoint last-epoch=2.ckpt)

delta = cambio porcentual del interval score 80 % y del MAE al REEMPLAZAR esa entrada por la de otra ventana al azar (10 donantes; historia con donante de la misma estación o de cualquier estación; forzantes con donante de cualquier ventana). Mide la dependencia del nivel, no solo del orden temporal.; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | historia_misma_estacion | 1500 | 92.13 | 0.94 | 68.81 | 0.68 |
| bloques | todos | historia_cualquier_estacion | 1500 | 134.77 | 1.34 | 92.27 | 0.68 |
| bloques | todos | forzantes | 1500 | 16.41 | 0.28 | 14.48 | 0.26 |
| bloques | todos | Kp_prev | 1500 | 3.99 | 0.09 | 2.71 | 0.09 |
| bloques | todos | F107P_prev | 1500 | 8.61 | 0.13 | 8.74 | 0.11 |
| bloques | todos | Dst_prev | 1500 | 0.05 | 0.01 | 0.05 | 0.01 |
| bloques | todos | SN_prev | 1500 | -0.38 | 0.08 | -0.37 | 0.06 |
| bloques | tormenta | historia_misma_estacion | 49 | 44.27 | 3.06 | 34.15 | 2.1 |
| bloques | tormenta | historia_cualquier_estacion | 49 | 67.33 | 5.99 | 49.34 | 4.22 |
| bloques | tormenta | forzantes | 49 | 23.95 | 1.8 | 15.06 | 1.16 |
| bloques | tormenta | Kp_prev | 49 | 25.6 | 1.24 | 14.2 | 0.81 |
| bloques | tormenta | F107P_prev | 49 | 0.58 | 1.15 | 3.15 | 0.69 |
| bloques | tormenta | Dst_prev | 49 | -0.32 | 0.04 | -0.12 | 0.04 |
| bloques | tormenta | SN_prev | 49 | -1.76 | 0.41 | -1.01 | 0.28 |
| bloques | calma | historia_misma_estacion | 1451 | 94.72 | 0.97 | 70.61 | 0.69 |
| bloques | calma | historia_cualquier_estacion | 1451 | 138.43 | 1.52 | 94.5 | 0.8 |
| bloques | calma | forzantes | 1451 | 16 | 0.25 | 14.45 | 0.23 |
| bloques | calma | Kp_prev | 1451 | 2.81 | 0.05 | 2.11 | 0.06 |
| bloques | calma | F107P_prev | 1451 | 9.05 | 0.1 | 9.03 | 0.1 |
| bloques | calma | Dst_prev | 1451 | 0.07 | 0.01 | 0.06 | 0.01 |
| bloques | calma | SN_prev | 1451 | -0.3 | 0.08 | -0.34 | 0.06 |
| futuro | todos | historia_misma_estacion | 500 | 90.21 | 1.62 | 70.88 | 1.07 |
| futuro | todos | historia_cualquier_estacion | 500 | 124.3 | 2.17 | 89.71 | 1.26 |
| futuro | todos | forzantes | 500 | 25.16 | 0.62 | 19.54 | 0.35 |
| futuro | todos | Kp_prev | 500 | 4.85 | 0.2 | 3.44 | 0.13 |
| futuro | todos | F107P_prev | 500 | 12.56 | 0.48 | 10.8 | 0.36 |
| futuro | todos | Dst_prev | 500 | 0.11 | 0.01 | 0.18 | 0.01 |
| futuro | todos | SN_prev | 500 | 1.23 | 0.06 | 0.53 | 0.08 |
| futuro | tormenta | historia_misma_estacion | 47 | 68.95 | 2.94 | 54.55 | 1.85 |
| futuro | tormenta | historia_cualquier_estacion | 47 | 105.11 | 6.93 | 74.15 | 3.9 |
| futuro | tormenta | forzantes | 47 | 28.05 | 1.76 | 17.57 | 1.24 |
| futuro | tormenta | Kp_prev | 47 | 12.09 | 0.62 | 4.27 | 0.27 |
| futuro | tormenta | F107P_prev | 47 | -0.13 | 1.25 | 2.03 | 1 |
| futuro | tormenta | Dst_prev | 47 | 0.46 | 0.03 | 0.3 | 0.02 |
| futuro | tormenta | SN_prev | 47 | 2.46 | 0.27 | 2.41 | 0.26 |
| futuro | calma | historia_misma_estacion | 453 | 94.13 | 2.08 | 73.68 | 1.24 |
| futuro | calma | historia_cualquier_estacion | 453 | 127.84 | 2.25 | 92.38 | 1.33 |
| futuro | calma | forzantes | 453 | 24.62 | 0.59 | 19.88 | 0.4 |
| futuro | calma | Kp_prev | 453 | 3.51 | 0.24 | 3.3 | 0.17 |
| futuro | calma | F107P_prev | 453 | 14.9 | 0.54 | 12.31 | 0.42 |
| futuro | calma | Dst_prev | 453 | 0.05 | 0.01 | 0.16 | 0.02 |
| futuro | calma | SN_prev | 453 | 1 | 0.07 | 0.2 | 0.09 |
| ambas | todos | historia_misma_estacion | 2000 | 91.62 | 0.79 | 69.35 | 0.55 |
| ambas | todos | historia_cualquier_estacion | 2000 | 132 | 0.85 | 91.61 | 0.47 |
| ambas | todos | forzantes | 2000 | 18.72 | 0.25 | 15.78 | 0.21 |
| ambas | todos | Kp_prev | 2000 | 4.21 | 0.07 | 2.9 | 0.08 |
| ambas | todos | F107P_prev | 2000 | 9.66 | 0.14 | 9.27 | 0.1 |
| ambas | todos | Dst_prev | 2000 | 0.07 | 0 | 0.09 | 0.01 |
| ambas | todos | SN_prev | 2000 | 0.05 | 0.06 | -0.14 | 0.04 |
| ambas | tormenta | historia_misma_estacion | 96 | 57.13 | 2.2 | 44.53 | 1.46 |
| ambas | tormenta | historia_cualquier_estacion | 96 | 87.01 | 5.07 | 61.96 | 3.04 |
| ambas | tormenta | forzantes | 96 | 26.09 | 1.22 | 16.34 | 0.88 |
| ambas | tormenta | Kp_prev | 96 | 18.56 | 0.88 | 9.15 | 0.51 |
| ambas | tormenta | F107P_prev | 96 | 0.21 | 0.9 | 2.58 | 0.62 |
| ambas | tormenta | Dst_prev | 96 | 0.09 | 0.03 | 0.1 | 0.02 |
| ambas | tormenta | SN_prev | 96 | 0.44 | 0.24 | 0.73 | 0.2 |
| ambas | calma | historia_misma_estacion | 1904 | 94.58 | 0.86 | 71.34 | 0.58 |
| ambas | calma | historia_cualquier_estacion | 1904 | 135.86 | 1.14 | 93.99 | 0.6 |
| ambas | calma | forzantes | 1904 | 18.09 | 0.24 | 15.74 | 0.21 |
| ambas | calma | Kp_prev | 1904 | 2.98 | 0.05 | 2.4 | 0.07 |
| ambas | calma | F107P_prev | 1904 | 10.47 | 0.15 | 9.81 | 0.1 |
| ambas | calma | Dst_prev | 1904 | 0.07 | 0.01 | 0.09 | 0.01 |
| ambas | calma | SN_prev | 1904 | 0.01 | 0.06 | -0.21 | 0.04 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | historia_misma_estacion | 13 | 26.67 | 4.42 | 24.07 |
| EGLI | Zero-shot | historia_cualquier_estacion | 13 | 38.23 | 5.68 | 35.76 |
| EGLI | Zero-shot | forzantes | 13 | 18.69 | 2.52 | 6.55 |
| EGLI | Zero-shot | Kp_prev | 13 | 22.86 | 2.68 | 9.3 |
| EGLI | Zero-shot | F107P_prev | 13 | -9.09 | 2.51 | -5.16 |
| EGLI | Zero-shot | Dst_prev | 13 | 0.24 | 0.03 | 0.05 |
| EGLI | Zero-shot | SN_prev | 13 | -0.41 | 0.36 | -0.51 |
| GRAH | Entrenamiento | historia_misma_estacion | 19 | 59.04 | 5.56 | 41.81 |
| GRAH | Entrenamiento | historia_cualquier_estacion | 19 | 62.03 | 8.8 | 50.65 |
| GRAH | Entrenamiento | forzantes | 19 | 40.39 | 4.01 | 23.01 |
| GRAH | Entrenamiento | Kp_prev | 19 | 25.29 | 1.64 | 11.87 |
| GRAH | Entrenamiento | F107P_prev | 19 | 8.99 | 1.98 | 9.49 |
| GRAH | Entrenamiento | Dst_prev | 19 | 0.41 | 0.05 | 0.57 |
| GRAH | Entrenamiento | SN_prev | 19 | 1.62 | 0.35 | 1.48 |
| JICA | Entrenamiento | historia_misma_estacion | 27 | 62.6 | 5.45 | 48.57 |
| JICA | Entrenamiento | historia_cualquier_estacion | 27 | 153.32 | 10.06 | 95.96 |
| JICA | Entrenamiento | forzantes | 27 | 20.29 | 2.83 | 15.76 |
| JICA | Entrenamiento | Kp_prev | 27 | 19.13 | 1.06 | 10.03 |
| JICA | Entrenamiento | F107P_prev | 27 | -2.17 | 2.34 | 1.39 |
| JICA | Entrenamiento | Dst_prev | 27 | -0.37 | 0.06 | -0.12 |
| JICA | Entrenamiento | SN_prev | 27 | 0.91 | 0.68 | 2.03 |
| MILL | Entrenamiento | historia_misma_estacion | 16 | 72.11 | 3.23 | 60.03 |
| MILL | Entrenamiento | historia_cualquier_estacion | 16 | 55.5 | 4.3 | 47.68 |
| MILL | Entrenamiento | forzantes | 16 | 31.74 | 2.89 | 21.73 |
| MILL | Entrenamiento | Kp_prev | 16 | 12.95 | 1.72 | 6.97 |
| MILL | Entrenamiento | F107P_prev | 16 | 10.43 | 1.65 | 12.47 |
| MILL | Entrenamiento | Dst_prev | 16 | 0.12 | 0.04 | -0.04 |
| MILL | Entrenamiento | SN_prev | 16 | 0.43 | 0.21 | 0.2 |
| PRUH | Zero-shot | historia_misma_estacion | 21 | 59.9 | 4.21 | 46.07 |
| PRUH | Zero-shot | historia_cualquier_estacion | 21 | 64.89 | 4.93 | 49.13 |
| PRUH | Zero-shot | forzantes | 21 | 24.37 | 2.19 | 15.32 |
| PRUH | Zero-shot | Kp_prev | 21 | 12.51 | 1.05 | 6.81 |
| PRUH | Zero-shot | F107P_prev | 21 | -3.42 | 1.03 | -1.92 |
| PRUH | Zero-shot | Dst_prev | 21 | 0.36 | 0.03 | 0.14 |
| PRUH | Zero-shot | SN_prev | 21 | -0.64 | 0.33 | -0.59 |
