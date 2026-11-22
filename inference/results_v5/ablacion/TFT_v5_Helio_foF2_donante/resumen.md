# Ablación por donante — TFT_v5_Helio_foF2 (checkpoint last-epoch=1.ckpt)

delta = cambio porcentual del interval score 80 % y del MAE al REEMPLAZAR esa entrada por la de otra ventana al azar (10 donantes; historia con donante de la misma estación o de cualquier estación; forzantes con donante de cualquier ventana). Mide la dependencia del nivel, no solo del orden temporal.; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | historia_misma_estacion | 1500 | 192.86 | 1.53 | 134.12 | 0.92 |
| bloques | todos | historia_cualquier_estacion | 1500 | 220.28 | 2.06 | 150.34 | 1.23 |
| bloques | todos | forzantes | 1500 | 26.56 | 0.71 | 22.92 | 0.47 |
| bloques | todos | Kp_prev | 1500 | 4.41 | 0.19 | 3.86 | 0.13 |
| bloques | todos | F107P_prev | 1500 | 20.58 | 0.71 | 17.99 | 0.48 |
| bloques | todos | Dst_prev | 1500 | 0.01 | 0 | 0 | 0 |
| bloques | todos | SN_prev | 1500 | 0.1 | 0.05 | 0.14 | 0.04 |
| bloques | tormenta | historia_misma_estacion | 48 | 144.12 | 7.1 | 93.77 | 4.11 |
| bloques | tormenta | historia_cualquier_estacion | 48 | 179.94 | 6.75 | 114.75 | 3.89 |
| bloques | tormenta | forzantes | 48 | 33.01 | 2.84 | 18.35 | 1.86 |
| bloques | tormenta | Kp_prev | 48 | 14.29 | 1.5 | 5.07 | 0.9 |
| bloques | tormenta | F107P_prev | 48 | 10.94 | 1.49 | 8.55 | 1.17 |
| bloques | tormenta | Dst_prev | 48 | -0.03 | 0.01 | -0.04 | 0 |
| bloques | tormenta | SN_prev | 48 | -0.15 | 0.23 | -0.1 | 0.15 |
| bloques | calma | historia_misma_estacion | 1452 | 194.68 | 1.47 | 135.76 | 0.89 |
| bloques | calma | historia_cualquier_estacion | 1452 | 221.79 | 2.14 | 151.78 | 1.29 |
| bloques | calma | forzantes | 1452 | 26.32 | 0.75 | 23.1 | 0.51 |
| bloques | calma | Kp_prev | 1452 | 4.04 | 0.18 | 3.81 | 0.14 |
| bloques | calma | F107P_prev | 1452 | 20.94 | 0.76 | 18.37 | 0.51 |
| bloques | calma | Dst_prev | 1452 | 0.01 | 0 | 0 | 0 |
| bloques | calma | SN_prev | 1452 | 0.11 | 0.05 | 0.15 | 0.04 |
| futuro | todos | historia_misma_estacion | 500 | 251.95 | 3.01 | 166.19 | 1.92 |
| futuro | todos | historia_cualquier_estacion | 500 | 284.37 | 2.43 | 185.34 | 1.66 |
| futuro | todos | forzantes | 500 | 51.17 | 0.95 | 35.87 | 0.6 |
| futuro | todos | Kp_prev | 500 | 6.99 | 0.43 | 5.03 | 0.39 |
| futuro | todos | F107P_prev | 500 | 40.99 | 1.18 | 29.09 | 0.72 |
| futuro | todos | Dst_prev | 500 | 0 | 0 | -0 | 0 |
| futuro | todos | SN_prev | 500 | -0.09 | 0.03 | -0.13 | 0.03 |
| futuro | tormenta | historia_misma_estacion | 30 | 232 | 12.83 | 150.18 | 7.55 |
| futuro | tormenta | historia_cualquier_estacion | 30 | 260.43 | 12.3 | 168.62 | 7.35 |
| futuro | tormenta | forzantes | 30 | 41.07 | 2.54 | 23.67 | 1.78 |
| futuro | tormenta | Kp_prev | 30 | 20.3 | 1.58 | 13.14 | 1.12 |
| futuro | tormenta | F107P_prev | 30 | 15.31 | 2.6 | 7.84 | 1.65 |
| futuro | tormenta | Dst_prev | 30 | 0.05 | 0.01 | 0 | 0.01 |
| futuro | tormenta | SN_prev | 30 | 0.74 | 0.13 | -0.08 | 0.1 |
| futuro | calma | historia_misma_estacion | 470 | 253.34 | 3.32 | 167.32 | 2.11 |
| futuro | calma | historia_cualquier_estacion | 470 | 286.05 | 1.95 | 186.53 | 1.39 |
| futuro | calma | forzantes | 470 | 51.87 | 1.1 | 36.73 | 0.67 |
| futuro | calma | Kp_prev | 470 | 6.06 | 0.41 | 4.45 | 0.38 |
| futuro | calma | F107P_prev | 470 | 42.79 | 1.25 | 30.59 | 0.77 |
| futuro | calma | Dst_prev | 470 | -0 | 0 | -0 | 0 |
| futuro | calma | SN_prev | 470 | -0.15 | 0.04 | -0.14 | 0.04 |
| ambas | todos | historia_misma_estacion | 2000 | 209.43 | 1.08 | 143.06 | 0.62 |
| ambas | todos | historia_cualquier_estacion | 2000 | 238.25 | 1.57 | 160.09 | 0.98 |
| ambas | todos | forzantes | 2000 | 33.46 | 0.6 | 26.52 | 0.35 |
| ambas | todos | Kp_prev | 2000 | 5.13 | 0.18 | 4.19 | 0.14 |
| ambas | todos | F107P_prev | 2000 | 26.31 | 0.6 | 21.08 | 0.4 |
| ambas | todos | Dst_prev | 2000 | 0 | 0 | 0 | 0 |
| ambas | todos | SN_prev | 2000 | 0.04 | 0.04 | 0.06 | 0.03 |
| ambas | tormenta | historia_misma_estacion | 78 | 180.55 | 6.4 | 116.1 | 3.55 |
| ambas | tormenta | historia_cualquier_estacion | 78 | 213.3 | 6.01 | 136.07 | 3.7 |
| ambas | tormenta | forzantes | 78 | 36.35 | 2.19 | 20.46 | 1.44 |
| ambas | tormenta | Kp_prev | 78 | 16.78 | 1.11 | 8.27 | 0.74 |
| ambas | tormenta | F107P_prev | 78 | 12.75 | 1.78 | 8.27 | 1.23 |
| ambas | tormenta | Dst_prev | 78 | 0 | 0.01 | -0.02 | 0 |
| ambas | tormenta | SN_prev | 78 | 0.22 | 0.1 | -0.09 | 0.07 |
| ambas | calma | historia_misma_estacion | 1922 | 210.76 | 1.11 | 144.37 | 0.63 |
| ambas | calma | historia_cualquier_estacion | 1922 | 239.41 | 1.61 | 161.27 | 1.01 |
| ambas | calma | forzantes | 1922 | 33.32 | 0.64 | 26.82 | 0.38 |
| ambas | calma | Kp_prev | 1922 | 4.59 | 0.17 | 3.99 | 0.14 |
| ambas | calma | F107P_prev | 1922 | 26.93 | 0.63 | 21.71 | 0.41 |
| ambas | calma | Dst_prev | 1922 | 0 | 0 | 0 | 0 |
| ambas | calma | SN_prev | 1922 | 0.04 | 0.04 | 0.07 | 0.03 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | historia_misma_estacion | 15 | 166.27 | 11.1 | 113.37 |
| EGLI | Zero-shot | historia_cualquier_estacion | 15 | 181.01 | 9.21 | 123.22 |
| EGLI | Zero-shot | forzantes | 15 | 37.79 | 7.84 | 24.65 |
| EGLI | Zero-shot | Kp_prev | 15 | 10.55 | 2.45 | 3.73 |
| EGLI | Zero-shot | F107P_prev | 15 | 9.79 | 3.04 | 7.33 |
| EGLI | Zero-shot | Dst_prev | 15 | -0.03 | 0.01 | -0.03 |
| EGLI | Zero-shot | SN_prev | 15 | 1.19 | 0.28 | 0.62 |
| GRAH | Entrenamiento | historia_misma_estacion | 19 | 295.37 | 16.32 | 182.28 |
| GRAH | Entrenamiento | historia_cualquier_estacion | 19 | 280.82 | 16.69 | 176.86 |
| GRAH | Entrenamiento | forzantes | 19 | 70.02 | 9.09 | 37.51 |
| GRAH | Entrenamiento | Kp_prev | 19 | 24.36 | 4.46 | 14.41 |
| GRAH | Entrenamiento | F107P_prev | 19 | 24.68 | 5.83 | 14.61 |
| GRAH | Entrenamiento | Dst_prev | 19 | -0.04 | 0.01 | -0.01 |
| GRAH | Entrenamiento | SN_prev | 19 | 0.01 | 0.27 | -0.07 |
| JICA | Entrenamiento | historia_misma_estacion | 18 | 156.96 | 9.23 | 89.68 |
| JICA | Entrenamiento | historia_cualquier_estacion | 18 | 240.48 | 13.83 | 130.72 |
| JICA | Entrenamiento | forzantes | 18 | 15.68 | 1.38 | 5.02 |
| JICA | Entrenamiento | Kp_prev | 18 | 9.82 | 1.02 | -0.63 |
| JICA | Entrenamiento | F107P_prev | 18 | 2.31 | 2.21 | 1.28 |
| JICA | Entrenamiento | Dst_prev | 18 | -0.12 | 0.02 | -0.12 |
| JICA | Entrenamiento | SN_prev | 18 | 0.15 | 0.38 | -0.28 |
| MILL | Entrenamiento | historia_misma_estacion | 11 | 356.36 | 25.98 | 182.6 |
| MILL | Entrenamiento | historia_cualquier_estacion | 11 | 427.38 | 39.34 | 218.15 |
| MILL | Entrenamiento | forzantes | 11 | 28.05 | 4.71 | 16.38 |
| MILL | Entrenamiento | Kp_prev | 11 | 16.02 | 1.28 | 11.63 |
| MILL | Entrenamiento | F107P_prev | 11 | 13.09 | 4.85 | 4.03 |
| MILL | Entrenamiento | Dst_prev | 11 | -0.06 | 0.01 | -0.04 |
| MILL | Entrenamiento | SN_prev | 11 | -1.13 | 0.53 | -0.99 |
| PRUH | Zero-shot | historia_misma_estacion | 15 | 92.74 | 8.38 | 71.47 |
| PRUH | Zero-shot | historia_cualquier_estacion | 15 | 109.15 | 10.39 | 88.34 |
| PRUH | Zero-shot | forzantes | 15 | 36.22 | 2.72 | 23.8 |
| PRUH | Zero-shot | Kp_prev | 15 | 23.61 | 1.76 | 16.73 |
| PRUH | Zero-shot | F107P_prev | 15 | 17.45 | 3.25 | 14.2 |
| PRUH | Zero-shot | Dst_prev | 15 | 0.19 | 0.01 | 0.1 |
| PRUH | Zero-shot | SN_prev | 15 | 0.07 | 0.17 | -0.12 |
