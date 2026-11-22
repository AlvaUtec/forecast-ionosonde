# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_hmF2_s44 (checkpoint last-epoch=1.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 1.53 | 0.03 | 0.74 | 0.02 |
| bloques | todos | Kp_prev | 1500 | 1.4 | 0.02 | 0.66 | 0.02 |
| bloques | todos | F107P_prev | 1500 | 0.09 | 0 | 0.07 | 0 |
| bloques | todos | Dst_prev | 1500 | 0.07 | 0 | 0.02 | 0 |
| bloques | todos | SN_prev | 1500 | -0.01 | 0 | -0.02 | 0 |
| bloques | tormenta | forzantes | 49 | 15.56 | 0.17 | 8.53 | 0.14 |
| bloques | tormenta | Kp_prev | 49 | 15.16 | 0.17 | 8.46 | 0.14 |
| bloques | tormenta | F107P_prev | 49 | 0.08 | 0.01 | 0.04 | 0.01 |
| bloques | tormenta | Dst_prev | 49 | 0.46 | 0.02 | 0.39 | 0.02 |
| bloques | tormenta | SN_prev | 49 | -0.04 | 0.01 | -0.06 | 0.01 |
| bloques | calma | forzantes | 1451 | 0.74 | 0.03 | 0.33 | 0.02 |
| bloques | calma | Kp_prev | 1451 | 0.63 | 0.03 | 0.25 | 0.02 |
| bloques | calma | F107P_prev | 1451 | 0.09 | 0 | 0.07 | 0 |
| bloques | calma | Dst_prev | 1451 | 0.05 | 0 | 0 | 0 |
| bloques | calma | SN_prev | 1451 | -0.01 | 0 | -0.02 | 0 |
| futuro | todos | forzantes | 500 | 2.69 | 0.08 | 1.32 | 0.05 |
| futuro | todos | Kp_prev | 500 | 2.4 | 0.08 | 1.31 | 0.06 |
| futuro | todos | F107P_prev | 500 | 0.2 | 0.01 | 0.06 | 0 |
| futuro | todos | Dst_prev | 500 | 0.3 | 0.01 | 0.12 | 0.01 |
| futuro | todos | SN_prev | 500 | -0.01 | 0 | -0.06 | 0 |
| futuro | tormenta | forzantes | 47 | 16.6 | 0.27 | 6.97 | 0.15 |
| futuro | tormenta | Kp_prev | 47 | 15.04 | 0.33 | 6.96 | 0.19 |
| futuro | tormenta | F107P_prev | 47 | -0.01 | 0.01 | -0.19 | 0.02 |
| futuro | tormenta | Dst_prev | 47 | 1.91 | 0.04 | 0.65 | 0.02 |
| futuro | tormenta | SN_prev | 47 | 0.13 | 0.01 | 0.17 | 0.01 |
| futuro | calma | forzantes | 453 | 0.6 | 0.06 | 0.47 | 0.05 |
| futuro | calma | Kp_prev | 453 | 0.5 | 0.06 | 0.46 | 0.05 |
| futuro | calma | F107P_prev | 453 | 0.24 | 0.01 | 0.1 | 0.01 |
| futuro | calma | Dst_prev | 453 | 0.06 | 0.01 | 0.04 | 0.01 |
| futuro | calma | SN_prev | 453 | -0.03 | 0 | -0.09 | 0.01 |
| ambas | todos | forzantes | 2000 | 1.82 | 0.03 | 0.89 | 0.02 |
| ambas | todos | Kp_prev | 2000 | 1.65 | 0.03 | 0.82 | 0.02 |
| ambas | todos | F107P_prev | 2000 | 0.12 | 0 | 0.06 | 0 |
| ambas | todos | Dst_prev | 2000 | 0.13 | 0 | 0.05 | 0 |
| ambas | todos | SN_prev | 2000 | -0.01 | 0 | -0.03 | 0 |
| ambas | tormenta | forzantes | 96 | 16.04 | 0.17 | 7.79 | 0.1 |
| ambas | tormenta | Kp_prev | 96 | 15.11 | 0.21 | 7.75 | 0.12 |
| ambas | tormenta | F107P_prev | 96 | 0.04 | 0.01 | -0.07 | 0.01 |
| ambas | tormenta | Dst_prev | 96 | 1.12 | 0.02 | 0.51 | 0.01 |
| ambas | tormenta | SN_prev | 96 | 0.04 | 0.01 | 0.05 | 0.01 |
| ambas | calma | forzantes | 1904 | 0.71 | 0.03 | 0.36 | 0.02 |
| ambas | calma | Kp_prev | 1904 | 0.6 | 0.03 | 0.3 | 0.02 |
| ambas | calma | F107P_prev | 1904 | 0.12 | 0 | 0.07 | 0 |
| ambas | calma | Dst_prev | 1904 | 0.05 | 0 | 0.01 | 0 |
| ambas | calma | SN_prev | 1904 | -0.01 | 0 | -0.03 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 13 | 35.56 | 0.69 | 15.12 |
| EGLI | Zero-shot | Kp_prev | 13 | 33.47 | 0.89 | 15.1 |
| EGLI | Zero-shot | F107P_prev | 13 | -0.06 | 0.01 | -0.08 |
| EGLI | Zero-shot | Dst_prev | 13 | 3.74 | 0.13 | 2.01 |
| EGLI | Zero-shot | SN_prev | 13 | -0.03 | 0 | -0.02 |
| GRAH | Entrenamiento | forzantes | 19 | 17 | 0.72 | 10.38 |
| GRAH | Entrenamiento | Kp_prev | 19 | 16.66 | 0.71 | 10.2 |
| GRAH | Entrenamiento | F107P_prev | 19 | -0.11 | 0.02 | -0.18 |
| GRAH | Entrenamiento | Dst_prev | 19 | 0.4 | 0.02 | 0.33 |
| GRAH | Entrenamiento | SN_prev | 19 | 0.07 | 0 | 0.07 |
| JICA | Entrenamiento | forzantes | 27 | 11.28 | 0.37 | 6.84 |
| JICA | Entrenamiento | Kp_prev | 27 | 10.86 | 0.33 | 7.33 |
| JICA | Entrenamiento | F107P_prev | 27 | 0.01 | 0.02 | -0.18 |
| JICA | Entrenamiento | Dst_prev | 27 | -0.12 | 0.03 | -0.4 |
| JICA | Entrenamiento | SN_prev | 27 | 0.16 | 0.03 | 0.2 |
| MILL | Entrenamiento | forzantes | 16 | 5.68 | 0.3 | 0.72 |
| MILL | Entrenamiento | Kp_prev | 16 | 4.77 | 0.3 | 0.1 |
| MILL | Entrenamiento | F107P_prev | 16 | 0.13 | 0.01 | 0.06 |
| MILL | Entrenamiento | Dst_prev | 16 | 0.57 | 0.02 | 0.1 |
| MILL | Entrenamiento | SN_prev | 16 | 0.04 | 0 | 0.01 |
| PRUH | Zero-shot | forzantes | 21 | 13.55 | 0.4 | 6.46 |
| PRUH | Zero-shot | Kp_prev | 21 | 12.54 | 0.4 | 6.27 |
| PRUH | Zero-shot | F107P_prev | 21 | 0.13 | 0.01 | 0.04 |
| PRUH | Zero-shot | Dst_prev | 21 | 1.3 | 0.04 | 0.79 |
| PRUH | Zero-shot | SN_prev | 21 | -0.03 | 0 | -0.02 |
