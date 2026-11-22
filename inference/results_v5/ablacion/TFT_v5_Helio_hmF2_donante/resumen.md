# Ablación por donante — TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

delta = cambio porcentual del interval score 80 % y del MAE al REEMPLAZAR esa entrada por la de otra ventana al azar (10 donantes; historia con donante de la misma estación o de cualquier estación; forzantes con donante de cualquier ventana). Mide la dependencia del nivel, no solo del orden temporal.; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | historia_misma_estacion | 1500 | 82.33 | 1.08 | 62.08 | 0.69 |
| bloques | todos | historia_cualquier_estacion | 1500 | 113.82 | 1.07 | 81.74 | 0.61 |
| bloques | todos | forzantes | 1500 | 11.89 | 0.38 | 11.15 | 0.32 |
| bloques | todos | Kp_prev | 1500 | 3.61 | 0.2 | 2.52 | 0.13 |
| bloques | todos | F107P_prev | 1500 | 6.35 | 0.08 | 7.33 | 0.16 |
| bloques | todos | Dst_prev | 1500 | 0.04 | 0.01 | 0.02 | 0.01 |
| bloques | todos | SN_prev | 1500 | 0.15 | 0.04 | -0.01 | 0.04 |
| bloques | tormenta | historia_misma_estacion | 49 | 22.23 | 3.14 | 19.46 | 2.34 |
| bloques | tormenta | historia_cualquier_estacion | 49 | 41.37 | 5.04 | 31.75 | 3.39 |
| bloques | tormenta | forzantes | 49 | 10.8 | 1.35 | 5.97 | 0.91 |
| bloques | tormenta | Kp_prev | 49 | 17.93 | 1.72 | 9.29 | 0.95 |
| bloques | tormenta | F107P_prev | 49 | -5.67 | 0.77 | -2.25 | 0.71 |
| bloques | tormenta | Dst_prev | 49 | 0.5 | 0.1 | 0.19 | 0.06 |
| bloques | tormenta | SN_prev | 49 | -1.4 | 0.31 | -0.94 | 0.19 |
| bloques | calma | historia_misma_estacion | 1451 | 85.83 | 1.14 | 64.4 | 0.73 |
| bloques | calma | historia_cualquier_estacion | 1451 | 118.05 | 1.25 | 84.46 | 0.74 |
| bloques | calma | forzantes | 1451 | 11.96 | 0.36 | 11.43 | 0.33 |
| bloques | calma | Kp_prev | 1451 | 2.78 | 0.2 | 2.15 | 0.13 |
| bloques | calma | F107P_prev | 1451 | 7.05 | 0.08 | 7.86 | 0.16 |
| bloques | calma | Dst_prev | 1451 | 0.01 | 0.01 | 0.01 | 0.01 |
| bloques | calma | SN_prev | 1451 | 0.24 | 0.05 | 0.05 | 0.04 |
| futuro | todos | historia_misma_estacion | 500 | 81.66 | 1.34 | 63.98 | 0.89 |
| futuro | todos | historia_cualquier_estacion | 500 | 107.74 | 1.63 | 79.86 | 0.95 |
| futuro | todos | forzantes | 500 | 12.4 | 0.42 | 11.39 | 0.38 |
| futuro | todos | Kp_prev | 500 | 5.24 | 0.14 | 2.2 | 0.12 |
| futuro | todos | F107P_prev | 500 | 3.92 | 0.33 | 6.7 | 0.28 |
| futuro | todos | Dst_prev | 500 | 0.14 | 0.03 | 0.08 | 0.02 |
| futuro | todos | SN_prev | 500 | 0.69 | 0.08 | 0.39 | 0.06 |
| futuro | tormenta | historia_misma_estacion | 47 | 98.42 | 3.33 | 69.34 | 1.69 |
| futuro | tormenta | historia_cualquier_estacion | 47 | 123.73 | 7.03 | 84.78 | 4.31 |
| futuro | tormenta | forzantes | 47 | 35.68 | 1.22 | 21.87 | 0.77 |
| futuro | tormenta | Kp_prev | 47 | 22.95 | 0.94 | 8.87 | 0.51 |
| futuro | tormenta | F107P_prev | 47 | 4.92 | 1.1 | 7.73 | 1.18 |
| futuro | tormenta | Dst_prev | 47 | 1.28 | 0.1 | 0.6 | 0.08 |
| futuro | tormenta | SN_prev | 47 | 1.53 | 0.33 | 1.05 | 0.23 |
| futuro | calma | historia_misma_estacion | 453 | 79.2 | 1.55 | 63.18 | 0.95 |
| futuro | calma | historia_cualquier_estacion | 453 | 105.4 | 1.08 | 79.13 | 0.65 |
| futuro | calma | forzantes | 453 | 8.99 | 0.46 | 9.82 | 0.44 |
| futuro | calma | Kp_prev | 453 | 2.65 | 0.16 | 1.2 | 0.14 |
| futuro | calma | F107P_prev | 453 | 3.78 | 0.32 | 6.55 | 0.28 |
| futuro | calma | Dst_prev | 453 | -0.03 | 0.04 | 0 | 0.02 |
| futuro | calma | SN_prev | 453 | 0.57 | 0.08 | 0.29 | 0.06 |
| ambas | todos | historia_misma_estacion | 2000 | 82.16 | 0.91 | 62.56 | 0.56 |
| ambas | todos | historia_cualquier_estacion | 2000 | 112.27 | 0.84 | 81.27 | 0.52 |
| ambas | todos | forzantes | 2000 | 12.02 | 0.3 | 11.21 | 0.23 |
| ambas | todos | Kp_prev | 2000 | 4.03 | 0.15 | 2.44 | 0.09 |
| ambas | todos | F107P_prev | 2000 | 5.73 | 0.08 | 7.18 | 0.11 |
| ambas | todos | Dst_prev | 2000 | 0.06 | 0.01 | 0.03 | 0.01 |
| ambas | todos | SN_prev | 2000 | 0.29 | 0.03 | 0.1 | 0.02 |
| ambas | tormenta | historia_misma_estacion | 96 | 56.01 | 1.69 | 42.42 | 1.12 |
| ambas | tormenta | historia_cualquier_estacion | 96 | 77.89 | 4.93 | 56.16 | 3.21 |
| ambas | tormenta | forzantes | 96 | 21.83 | 0.81 | 13.29 | 0.38 |
| ambas | tormenta | Kp_prev | 96 | 20.16 | 1.14 | 9.09 | 0.59 |
| ambas | tormenta | F107P_prev | 96 | -0.97 | 0.68 | 2.34 | 0.65 |
| ambas | tormenta | Dst_prev | 96 | 0.85 | 0.07 | 0.38 | 0.05 |
| ambas | tormenta | SN_prev | 96 | -0.1 | 0.23 | -0.02 | 0.16 |
| ambas | calma | historia_misma_estacion | 1904 | 84.24 | 0.99 | 64.11 | 0.61 |
| ambas | calma | historia_cualquier_estacion | 1904 | 115 | 0.97 | 83.2 | 0.6 |
| ambas | calma | forzantes | 1904 | 11.24 | 0.3 | 11.05 | 0.27 |
| ambas | calma | Kp_prev | 1904 | 2.75 | 0.13 | 1.93 | 0.09 |
| ambas | calma | F107P_prev | 1904 | 6.26 | 0.07 | 7.55 | 0.12 |
| ambas | calma | Dst_prev | 1904 | 0 | 0.01 | 0 | 0.01 |
| ambas | calma | SN_prev | 1904 | 0.32 | 0.03 | 0.1 | 0.02 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | historia_misma_estacion | 13 | 50.58 | 7.26 | 35.96 |
| EGLI | Zero-shot | historia_cualquier_estacion | 13 | 53.99 | 6 | 37.94 |
| EGLI | Zero-shot | forzantes | 13 | 45.45 | 2.82 | 18.86 |
| EGLI | Zero-shot | Kp_prev | 13 | 47.75 | 3.33 | 18.76 |
| EGLI | Zero-shot | F107P_prev | 13 | -3.09 | 1.17 | -2.85 |
| EGLI | Zero-shot | Dst_prev | 13 | 2.43 | 0.11 | 1.22 |
| EGLI | Zero-shot | SN_prev | 13 | -1.37 | 0.3 | 0.01 |
| GRAH | Entrenamiento | historia_misma_estacion | 19 | 79.45 | 8.9 | 55.53 |
| GRAH | Entrenamiento | historia_cualquier_estacion | 19 | 86.35 | 8.32 | 65.39 |
| GRAH | Entrenamiento | forzantes | 19 | 44.76 | 3.74 | 27.76 |
| GRAH | Entrenamiento | Kp_prev | 19 | 32.24 | 2.11 | 15.59 |
| GRAH | Entrenamiento | F107P_prev | 19 | 11.45 | 1.96 | 12.09 |
| GRAH | Entrenamiento | Dst_prev | 19 | 0.88 | 0.18 | 0.75 |
| GRAH | Entrenamiento | SN_prev | 19 | 1.27 | 0.36 | 0.72 |
| JICA | Entrenamiento | historia_misma_estacion | 27 | 81.04 | 4.76 | 56.66 |
| JICA | Entrenamiento | historia_cualquier_estacion | 27 | 154.44 | 10.76 | 100.7 |
| JICA | Entrenamiento | forzantes | 27 | 10.77 | 1.85 | 10.37 |
| JICA | Entrenamiento | Kp_prev | 27 | 11.16 | 1.54 | 6.43 |
| JICA | Entrenamiento | F107P_prev | 27 | -2.87 | 1.63 | 1.15 |
| JICA | Entrenamiento | Dst_prev | 27 | 0.6 | 0.18 | 0.64 |
| JICA | Entrenamiento | SN_prev | 27 | 0.49 | 0.68 | -0.15 |
| MILL | Entrenamiento | historia_misma_estacion | 16 | 82.58 | 4.69 | 63.52 |
| MILL | Entrenamiento | historia_cualquier_estacion | 16 | 68.92 | 6.06 | 49.36 |
| MILL | Entrenamiento | forzantes | 16 | 32.08 | 3.19 | 17.48 |
| MILL | Entrenamiento | Kp_prev | 16 | 18.76 | 2.05 | 6.97 |
| MILL | Entrenamiento | F107P_prev | 16 | 7.68 | 1.24 | 7.72 |
| MILL | Entrenamiento | Dst_prev | 16 | 0.66 | 0.08 | 0.18 |
| MILL | Entrenamiento | SN_prev | 16 | 0.56 | 0.17 | -0.1 |
| PRUH | Zero-shot | historia_misma_estacion | 21 | 21.52 | 2.91 | 18.56 |
| PRUH | Zero-shot | historia_cualquier_estacion | 21 | 27.43 | 4.54 | 23.23 |
| PRUH | Zero-shot | forzantes | 21 | 9.58 | 2 | 4.97 |
| PRUH | Zero-shot | Kp_prev | 21 | 12.62 | 1.34 | 4.9 |
| PRUH | Zero-shot | F107P_prev | 21 | -6.19 | 0.82 | -0.93 |
| PRUH | Zero-shot | Dst_prev | 21 | 0.49 | 0.09 | -0.33 |
| PRUH | Zero-shot | SN_prev | 21 | -0.82 | 0.23 | -0.25 |
