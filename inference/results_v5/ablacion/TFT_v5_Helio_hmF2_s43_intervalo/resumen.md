# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_hmF2_s43 (checkpoint last-epoch=1.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 2.07 | 0.04 | 1.24 | 0.03 |
| bloques | todos | Kp_prev | 1500 | 2.03 | 0.04 | 1.2 | 0.03 |
| bloques | todos | F107P_prev | 1500 | 0.04 | 0 | 0.03 | 0 |
| bloques | todos | Dst_prev | 1500 | 0 | 0 | -0 | 0 |
| bloques | todos | SN_prev | 1500 | 0.03 | 0 | 0.03 | 0 |
| bloques | tormenta | forzantes | 49 | 15.91 | 0.25 | 9.14 | 0.16 |
| bloques | tormenta | Kp_prev | 49 | 15.81 | 0.26 | 9.14 | 0.16 |
| bloques | tormenta | F107P_prev | 49 | 0.01 | 0.01 | -0 | 0.01 |
| bloques | tormenta | Dst_prev | 49 | 0.06 | 0.01 | 0 | 0 |
| bloques | tormenta | SN_prev | 49 | 0.07 | 0.01 | 0.07 | 0.01 |
| bloques | calma | forzantes | 1451 | 1.29 | 0.04 | 0.82 | 0.04 |
| bloques | calma | Kp_prev | 1451 | 1.25 | 0.04 | 0.77 | 0.04 |
| bloques | calma | F107P_prev | 1451 | 0.04 | 0 | 0.03 | 0 |
| bloques | calma | Dst_prev | 1451 | 0 | 0 | -0 | 0 |
| bloques | calma | SN_prev | 1451 | 0.03 | 0 | 0.03 | 0 |
| futuro | todos | forzantes | 500 | 2.16 | 0.06 | 1.13 | 0.05 |
| futuro | todos | Kp_prev | 500 | 2.12 | 0.06 | 1.12 | 0.05 |
| futuro | todos | F107P_prev | 500 | 0.02 | 0 | -0.04 | 0 |
| futuro | todos | Dst_prev | 500 | 0.01 | 0 | -0.01 | 0 |
| futuro | todos | SN_prev | 500 | -0.02 | 0 | -0.02 | 0 |
| futuro | tormenta | forzantes | 47 | 13.52 | 0.34 | 5.02 | 0.23 |
| futuro | tormenta | Kp_prev | 47 | 13.77 | 0.34 | 5.37 | 0.23 |
| futuro | tormenta | F107P_prev | 47 | -0.36 | 0.01 | -0.42 | 0.01 |
| futuro | tormenta | Dst_prev | 47 | 0.07 | 0 | 0.02 | 0 |
| futuro | tormenta | SN_prev | 47 | -0.11 | 0.01 | -0.07 | 0.01 |
| futuro | calma | forzantes | 453 | 0.43 | 0.09 | 0.54 | 0.06 |
| futuro | calma | Kp_prev | 453 | 0.35 | 0.09 | 0.47 | 0.06 |
| futuro | calma | F107P_prev | 453 | 0.07 | 0 | 0.02 | 0 |
| futuro | calma | Dst_prev | 453 | 0 | 0 | -0.01 | 0 |
| futuro | calma | SN_prev | 453 | -0.01 | 0 | -0.01 | 0 |
| ambas | todos | forzantes | 2000 | 2.1 | 0.04 | 1.21 | 0.03 |
| ambas | todos | Kp_prev | 2000 | 2.05 | 0.04 | 1.18 | 0.03 |
| ambas | todos | F107P_prev | 2000 | 0.03 | 0 | 0.01 | 0 |
| ambas | todos | Dst_prev | 2000 | 0 | 0 | -0 | 0 |
| ambas | todos | SN_prev | 2000 | 0.02 | 0 | 0.02 | 0 |
| ambas | tormenta | forzantes | 96 | 14.81 | 0.24 | 7.17 | 0.15 |
| ambas | tormenta | Kp_prev | 96 | 14.88 | 0.24 | 7.34 | 0.15 |
| ambas | tormenta | F107P_prev | 96 | -0.16 | 0 | -0.2 | 0.01 |
| ambas | tormenta | Dst_prev | 96 | 0.06 | 0 | 0.01 | 0 |
| ambas | tormenta | SN_prev | 96 | -0.01 | 0 | 0 | 0 |
| ambas | calma | forzantes | 1904 | 1.09 | 0.05 | 0.75 | 0.04 |
| ambas | calma | Kp_prev | 1904 | 1.03 | 0.05 | 0.7 | 0.04 |
| ambas | calma | F107P_prev | 1904 | 0.05 | 0 | 0.03 | 0 |
| ambas | calma | Dst_prev | 1904 | 0 | 0 | -0 | 0 |
| ambas | calma | SN_prev | 1904 | 0.02 | 0 | 0.02 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 13 | 27.13 | 0.44 | 13.56 |
| EGLI | Zero-shot | Kp_prev | 13 | 26.81 | 0.44 | 13.42 |
| EGLI | Zero-shot | F107P_prev | 13 | -0.07 | 0.01 | 0 |
| EGLI | Zero-shot | Dst_prev | 13 | 0.47 | 0.01 | 0.2 |
| EGLI | Zero-shot | SN_prev | 13 | -0.11 | 0.01 | -0.06 |
| GRAH | Entrenamiento | forzantes | 19 | 27.69 | 1.02 | 13.52 |
| GRAH | Entrenamiento | Kp_prev | 19 | 27.37 | 1.02 | 13.53 |
| GRAH | Entrenamiento | F107P_prev | 19 | 0.06 | 0.01 | -0.01 |
| GRAH | Entrenamiento | Dst_prev | 19 | -0.1 | 0 | -0.07 |
| GRAH | Entrenamiento | SN_prev | 19 | 0.18 | 0.01 | 0.17 |
| JICA | Entrenamiento | forzantes | 27 | 8.85 | 0.32 | 2.38 |
| JICA | Entrenamiento | Kp_prev | 27 | 9.51 | 0.3 | 3.03 |
| JICA | Entrenamiento | F107P_prev | 27 | -0.48 | 0.02 | -0.67 |
| JICA | Entrenamiento | Dst_prev | 27 | 0.1 | 0.01 | 0 |
| JICA | Entrenamiento | SN_prev | 27 | -0.1 | 0.01 | -0.12 |
| MILL | Entrenamiento | forzantes | 16 | 5.57 | 0.23 | 1.36 |
| MILL | Entrenamiento | Kp_prev | 16 | 5.45 | 0.23 | 1.27 |
| MILL | Entrenamiento | F107P_prev | 16 | 0.02 | 0 | 0.05 |
| MILL | Entrenamiento | Dst_prev | 16 | -0 | 0 | -0.04 |
| MILL | Entrenamiento | SN_prev | 16 | 0.09 | 0.01 | 0.1 |
| PRUH | Zero-shot | forzantes | 21 | 12.42 | 0.44 | 8.13 |
| PRUH | Zero-shot | Kp_prev | 21 | 12.35 | 0.44 | 8.12 |
| PRUH | Zero-shot | F107P_prev | 21 | -0.07 | 0.01 | -0.03 |
| PRUH | Zero-shot | Dst_prev | 21 | -0.06 | 0.01 | -0.01 |
| PRUH | Zero-shot | SN_prev | 21 | 0 | 0.01 | 0.03 |
