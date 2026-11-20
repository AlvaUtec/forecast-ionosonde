# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 1.73 | 0.05 | 0.97 | 0.04 |
| bloques | todos | Kp_prev | 1500 | 1.62 | 0.04 | 0.86 | 0.03 |
| bloques | todos | F107P_prev | 1500 | 0.01 | 0 | 0.06 | 0 |
| bloques | todos | Dst_prev | 1500 | -0.01 | 0 | -0.04 | 0 |
| bloques | todos | SN_prev | 1500 | 0 | 0 | -0.01 | 0 |
| bloques | tormenta | forzantes | 49 | 14.07 | 0.49 | 6.71 | 0.35 |
| bloques | tormenta | Kp_prev | 49 | 13.74 | 0.39 | 6.59 | 0.29 |
| bloques | tormenta | F107P_prev | 49 | -0.13 | 0.02 | -0.15 | 0.01 |
| bloques | tormenta | Dst_prev | 49 | 0.34 | 0.06 | 0.06 | 0.04 |
| bloques | tormenta | SN_prev | 49 | 0.12 | 0.02 | 0.07 | 0.01 |
| bloques | calma | forzantes | 1451 | 1.01 | 0.05 | 0.66 | 0.03 |
| bloques | calma | Kp_prev | 1451 | 0.91 | 0.04 | 0.55 | 0.03 |
| bloques | calma | F107P_prev | 1451 | 0.01 | 0 | 0.07 | 0 |
| bloques | calma | Dst_prev | 1451 | -0.03 | 0 | -0.04 | 0 |
| bloques | calma | SN_prev | 1451 | -0.01 | 0 | -0.02 | 0 |
| futuro | todos | forzantes | 500 | 3.57 | 0.08 | 1.9 | 0.05 |
| futuro | todos | Kp_prev | 500 | 3.26 | 0.08 | 1.83 | 0.05 |
| futuro | todos | F107P_prev | 500 | 0.09 | 0.01 | -0.01 | 0.01 |
| futuro | todos | Dst_prev | 500 | 0.17 | 0.01 | 0.11 | 0.01 |
| futuro | todos | SN_prev | 500 | 0.08 | 0 | 0.03 | 0 |
| futuro | tormenta | forzantes | 47 | 19.09 | 0.56 | 8.15 | 0.32 |
| futuro | tormenta | Kp_prev | 47 | 16.1 | 0.48 | 7.03 | 0.29 |
| futuro | tormenta | F107P_prev | 47 | 0.06 | 0.03 | 0.07 | 0.03 |
| futuro | tormenta | Dst_prev | 47 | 1.5 | 0.04 | 0.92 | 0.04 |
| futuro | tormenta | SN_prev | 47 | 0.18 | 0.02 | 0.06 | 0.02 |
| futuro | calma | forzantes | 453 | 1.3 | 0.08 | 0.97 | 0.06 |
| futuro | calma | Kp_prev | 453 | 1.38 | 0.07 | 1.06 | 0.06 |
| futuro | calma | F107P_prev | 453 | 0.09 | 0.01 | -0.02 | 0.01 |
| futuro | calma | Dst_prev | 453 | -0.03 | 0.01 | -0.01 | 0 |
| futuro | calma | SN_prev | 453 | 0.06 | 0 | 0.03 | 0 |
| ambas | todos | forzantes | 2000 | 2.2 | 0.04 | 1.21 | 0.03 |
| ambas | todos | Kp_prev | 2000 | 2.04 | 0.04 | 1.11 | 0.02 |
| ambas | todos | F107P_prev | 2000 | 0.03 | 0 | 0.04 | 0 |
| ambas | todos | Dst_prev | 2000 | 0.03 | 0 | 0 | 0 |
| ambas | todos | SN_prev | 2000 | 0.02 | 0 | -0 | 0 |
| ambas | tormenta | forzantes | 96 | 16.3 | 0.37 | 7.37 | 0.25 |
| ambas | tormenta | Kp_prev | 96 | 14.79 | 0.31 | 6.79 | 0.22 |
| ambas | tormenta | F107P_prev | 96 | -0.05 | 0.02 | -0.05 | 0.02 |
| ambas | tormenta | Dst_prev | 96 | 0.85 | 0.04 | 0.46 | 0.03 |
| ambas | tormenta | SN_prev | 96 | 0.14 | 0.01 | 0.07 | 0.01 |
| ambas | calma | forzantes | 1904 | 1.08 | 0.04 | 0.73 | 0.03 |
| ambas | calma | Kp_prev | 1904 | 1.02 | 0.03 | 0.67 | 0.03 |
| ambas | calma | F107P_prev | 1904 | 0.03 | 0 | 0.05 | 0 |
| ambas | calma | Dst_prev | 1904 | -0.03 | 0 | -0.03 | 0 |
| ambas | calma | SN_prev | 1904 | 0.01 | 0 | -0.01 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 13 | 49.04 | 1.3 | 19.67 |
| EGLI | Zero-shot | Kp_prev | 13 | 44.96 | 1.3 | 18.42 |
| EGLI | Zero-shot | F107P_prev | 13 | 0.01 | 0.02 | -0.12 |
| EGLI | Zero-shot | Dst_prev | 13 | 2.84 | 0.09 | 1.45 |
| EGLI | Zero-shot | SN_prev | 13 | -0.06 | 0.02 | -0.21 |
| GRAH | Entrenamiento | forzantes | 19 | 28.99 | 0.87 | 15.65 |
| GRAH | Entrenamiento | Kp_prev | 19 | 26.25 | 0.88 | 14.29 |
| GRAH | Entrenamiento | F107P_prev | 19 | 0.22 | 0.03 | -0.18 |
| GRAH | Entrenamiento | Dst_prev | 19 | 1.39 | 0.05 | 0.98 |
| GRAH | Entrenamiento | SN_prev | 19 | 0.38 | 0.03 | 0.26 |
| JICA | Entrenamiento | forzantes | 27 | 6.77 | 0.68 | 3.79 |
| JICA | Entrenamiento | Kp_prev | 27 | 7 | 0.51 | 4.07 |
| JICA | Entrenamiento | F107P_prev | 27 | -0.35 | 0.06 | 0.07 |
| JICA | Entrenamiento | Dst_prev | 27 | 0.12 | 0.13 | 0.21 |
| JICA | Entrenamiento | SN_prev | 27 | 0.36 | 0.05 | 0.17 |
| MILL | Entrenamiento | forzantes | 16 | 11.56 | 0.52 | 4.57 |
| MILL | Entrenamiento | Kp_prev | 16 | 10.39 | 0.49 | 3.98 |
| MILL | Entrenamiento | F107P_prev | 16 | 0.17 | 0.02 | 0.14 |
| MILL | Entrenamiento | Dst_prev | 16 | 0.51 | 0.02 | 0.32 |
| MILL | Entrenamiento | SN_prev | 16 | 0.07 | 0.01 | 0.06 |
| PRUH | Zero-shot | forzantes | 21 | 8.06 | 0.48 | 2.22 |
| PRUH | Zero-shot | Kp_prev | 21 | 6.52 | 0.45 | 1.56 |
| PRUH | Zero-shot | F107P_prev | 21 | 0 | 0.02 | -0.13 |
| PRUH | Zero-shot | Dst_prev | 21 | 0.58 | 0.04 | 0.03 |
| PRUH | Zero-shot | SN_prev | 21 | -0.01 | 0.01 | 0.01 |
