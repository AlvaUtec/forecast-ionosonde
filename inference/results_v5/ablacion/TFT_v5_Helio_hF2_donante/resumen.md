# Ablación por donante — TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

delta = cambio porcentual del interval score 80 % y del MAE al REEMPLAZAR esa entrada por la de otra ventana al azar (10 donantes; historia con donante de la misma estación o de cualquier estación; forzantes con donante de cualquier ventana). Mide la dependencia del nivel, no solo del orden temporal.; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | historia_misma_estacion | 1500 | 48.23 | 0.46 | 39.13 | 0.32 |
| bloques | todos | historia_cualquier_estacion | 1500 | 50.94 | 0.59 | 41.34 | 0.49 |
| bloques | todos | forzantes | 1500 | 7.4 | 0.33 | 6.37 | 0.21 |
| bloques | todos | Kp_prev | 1500 | 2.21 | 0.18 | 1.83 | 0.11 |
| bloques | todos | F107P_prev | 1500 | 4.07 | 0.2 | 3.86 | 0.12 |
| bloques | todos | Dst_prev | 1500 | -0.01 | 0 | -0.01 | 0 |
| bloques | todos | SN_prev | 1500 | 0.05 | 0.05 | 0.07 | 0.04 |
| bloques | tormenta | historia_misma_estacion | 53 | 34.03 | 2.01 | 27.64 | 1.26 |
| bloques | tormenta | historia_cualquier_estacion | 53 | 40.31 | 3.06 | 30.96 | 2.04 |
| bloques | tormenta | forzantes | 53 | 4.7 | 0.68 | 4.61 | 0.61 |
| bloques | tormenta | Kp_prev | 53 | 4.33 | 0.42 | 4.71 | 0.4 |
| bloques | tormenta | F107P_prev | 53 | -0.49 | 0.92 | -0.1 | 0.44 |
| bloques | tormenta | Dst_prev | 53 | -0.04 | 0.01 | -0.02 | 0 |
| bloques | tormenta | SN_prev | 53 | -0.17 | 0.19 | 0.06 | 0.12 |
| bloques | calma | historia_misma_estacion | 1447 | 48.92 | 0.47 | 39.68 | 0.32 |
| bloques | calma | historia_cualquier_estacion | 1447 | 51.46 | 0.6 | 41.83 | 0.5 |
| bloques | calma | forzantes | 1447 | 7.53 | 0.35 | 6.45 | 0.24 |
| bloques | calma | Kp_prev | 1447 | 2.11 | 0.19 | 1.69 | 0.12 |
| bloques | calma | F107P_prev | 1447 | 4.29 | 0.19 | 4.05 | 0.12 |
| bloques | calma | Dst_prev | 1447 | -0.01 | 0 | -0.01 | 0 |
| bloques | calma | SN_prev | 1447 | 0.06 | 0.05 | 0.08 | 0.04 |
| futuro | todos | historia_misma_estacion | 500 | 37.03 | 0.65 | 26.16 | 0.39 |
| futuro | todos | historia_cualquier_estacion | 500 | 36.82 | 0.55 | 27.07 | 0.28 |
| futuro | todos | forzantes | 500 | 0.74 | 0.28 | 3.77 | 0.33 |
| futuro | todos | Kp_prev | 500 | 1.42 | 0.17 | 0.6 | 0.13 |
| futuro | todos | F107P_prev | 500 | -0.75 | 0.17 | 2.44 | 0.23 |
| futuro | todos | Dst_prev | 500 | -0.01 | 0 | -0.01 | 0 |
| futuro | todos | SN_prev | 500 | -1.11 | 0.07 | -0.56 | 0.05 |
| futuro | tormenta | historia_misma_estacion | 44 | 25.61 | 1.95 | 17.3 | 1.48 |
| futuro | tormenta | historia_cualquier_estacion | 44 | 27.46 | 1.4 | 18.88 | 1.58 |
| futuro | tormenta | forzantes | 44 | 3.95 | 0.99 | 5.24 | 1 |
| futuro | tormenta | Kp_prev | 44 | 3.81 | 0.8 | 0.74 | 0.52 |
| futuro | tormenta | F107P_prev | 44 | 0.67 | 0.52 | 2.86 | 0.3 |
| futuro | tormenta | Dst_prev | 44 | 0 | 0.01 | -0.02 | 0.01 |
| futuro | tormenta | SN_prev | 44 | -0.82 | 0.21 | -0.45 | 0.16 |
| futuro | calma | historia_misma_estacion | 456 | 38.61 | 0.89 | 27.32 | 0.53 |
| futuro | calma | historia_cualquier_estacion | 456 | 38.11 | 0.61 | 28.14 | 0.26 |
| futuro | calma | forzantes | 456 | 0.29 | 0.27 | 3.57 | 0.32 |
| futuro | calma | Kp_prev | 456 | 1.09 | 0.15 | 0.58 | 0.14 |
| futuro | calma | F107P_prev | 456 | -0.95 | 0.17 | 2.39 | 0.24 |
| futuro | calma | Dst_prev | 456 | -0.01 | 0 | -0 | 0 |
| futuro | calma | SN_prev | 456 | -1.15 | 0.06 | -0.57 | 0.05 |
| ambas | todos | historia_misma_estacion | 2000 | 45.3 | 0.38 | 35.76 | 0.27 |
| ambas | todos | historia_cualquier_estacion | 2000 | 47.24 | 0.48 | 37.64 | 0.39 |
| ambas | todos | forzantes | 2000 | 5.65 | 0.22 | 5.7 | 0.11 |
| ambas | todos | Kp_prev | 2000 | 2 | 0.13 | 1.51 | 0.07 |
| ambas | todos | F107P_prev | 2000 | 2.81 | 0.15 | 3.49 | 0.07 |
| ambas | todos | Dst_prev | 2000 | -0.01 | 0 | -0.01 | 0 |
| ambas | todos | SN_prev | 2000 | -0.25 | 0.05 | -0.09 | 0.03 |
| ambas | tormenta | historia_misma_estacion | 97 | 29.98 | 1.53 | 22.75 | 1.12 |
| ambas | tormenta | historia_cualquier_estacion | 97 | 34.14 | 1.93 | 25.25 | 1.56 |
| ambas | tormenta | forzantes | 97 | 4.34 | 0.65 | 4.91 | 0.67 |
| ambas | tormenta | Kp_prev | 97 | 4.08 | 0.55 | 2.83 | 0.37 |
| ambas | tormenta | F107P_prev | 97 | 0.07 | 0.38 | 1.3 | 0.19 |
| ambas | tormenta | Dst_prev | 97 | -0.02 | 0.01 | -0.02 | 0.01 |
| ambas | tormenta | SN_prev | 97 | -0.48 | 0.16 | -0.18 | 0.11 |
| ambas | calma | historia_misma_estacion | 1903 | 46.38 | 0.37 | 36.65 | 0.26 |
| ambas | calma | historia_cualquier_estacion | 1903 | 48.17 | 0.48 | 38.48 | 0.4 |
| ambas | calma | forzantes | 1903 | 5.75 | 0.26 | 5.75 | 0.15 |
| ambas | calma | Kp_prev | 1903 | 1.86 | 0.13 | 1.42 | 0.07 |
| ambas | calma | F107P_prev | 1903 | 3 | 0.16 | 3.64 | 0.09 |
| ambas | calma | Dst_prev | 1903 | -0.01 | 0 | -0.01 | 0 |
| ambas | calma | SN_prev | 1903 | -0.24 | 0.05 | -0.08 | 0.03 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | historia_misma_estacion | 14 | 30.03 | 4.56 | 30.86 |
| EGLI | Zero-shot | historia_cualquier_estacion | 14 | 27.94 | 4.97 | 29.83 |
| EGLI | Zero-shot | forzantes | 14 | 9.77 | 2 | 7.78 |
| EGLI | Zero-shot | Kp_prev | 14 | 9.48 | 1.78 | 5.94 |
| EGLI | Zero-shot | F107P_prev | 14 | -2.68 | 0.8 | -1.04 |
| EGLI | Zero-shot | Dst_prev | 14 | 0.04 | 0 | 0.01 |
| EGLI | Zero-shot | SN_prev | 14 | -0.07 | 0.1 | 0.49 |
| GRAH | Entrenamiento | historia_misma_estacion | 18 | 28.68 | 2.52 | 17.57 |
| GRAH | Entrenamiento | historia_cualquier_estacion | 18 | 36.86 | 3.77 | 29.57 |
| GRAH | Entrenamiento | forzantes | 18 | 12.81 | 1.17 | 13.2 |
| GRAH | Entrenamiento | Kp_prev | 18 | 9.87 | 1.2 | 9.08 |
| GRAH | Entrenamiento | F107P_prev | 18 | 2.66 | 0.72 | 4.8 |
| GRAH | Entrenamiento | Dst_prev | 18 | 0.05 | 0.02 | 0.05 |
| GRAH | Entrenamiento | SN_prev | 18 | 1.36 | 0.26 | 0.88 |
| JICA | Entrenamiento | historia_misma_estacion | 31 | 41.73 | 4.13 | 39.08 |
| JICA | Entrenamiento | historia_cualquier_estacion | 31 | 41.56 | 4.18 | 36.55 |
| JICA | Entrenamiento | forzantes | 31 | 9.73 | 1.59 | 12.15 |
| JICA | Entrenamiento | Kp_prev | 31 | 3.68 | 0.8 | 4.09 |
| JICA | Entrenamiento | F107P_prev | 31 | 4.92 | 1.63 | 5 |
| JICA | Entrenamiento | Dst_prev | 31 | -0.18 | 0.03 | -0.1 |
| JICA | Entrenamiento | SN_prev | 31 | 0.09 | 0.26 | -0.1 |
| MILL | Entrenamiento | historia_misma_estacion | 13 | 41.67 | 3.61 | 30.32 |
| MILL | Entrenamiento | historia_cualquier_estacion | 13 | 38.72 | 3.66 | 28.48 |
| MILL | Entrenamiento | forzantes | 13 | 10.95 | 1.8 | 6.77 |
| MILL | Entrenamiento | Kp_prev | 13 | 12.14 | 1.21 | 6.24 |
| MILL | Entrenamiento | F107P_prev | 13 | -2.64 | 0.93 | -1.07 |
| MILL | Entrenamiento | Dst_prev | 13 | -0.01 | 0.01 | -0.01 |
| MILL | Entrenamiento | SN_prev | 13 | -2.68 | 0.53 | -0.89 |
| PRUH | Zero-shot | historia_misma_estacion | 21 | 19.93 | 2.56 | 8.28 |
| PRUH | Zero-shot | historia_cualquier_estacion | 21 | 29.02 | 3.25 | 13.58 |
| PRUH | Zero-shot | forzantes | 21 | -4.56 | 1.32 | -4.31 |
| PRUH | Zero-shot | Kp_prev | 21 | -0.9 | 0.82 | -2.04 |
| PRUH | Zero-shot | F107P_prev | 21 | -2.24 | 0.48 | -1.1 |
| PRUH | Zero-shot | Dst_prev | 21 | 0.04 | 0.01 | 0 |
| PRUH | Zero-shot | SN_prev | 21 | -0.86 | 0.25 | -0.51 |
