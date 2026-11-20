# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_foF2 (checkpoint last-epoch=1.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 1.39 | 0.04 | 0.58 | 0.02 |
| bloques | todos | Kp_prev | 1500 | 1.34 | 0.04 | 0.56 | 0.03 |
| bloques | todos | F107P_prev | 1500 | 0.08 | 0 | 0.06 | 0 |
| bloques | todos | Dst_prev | 1500 | -0 | 0 | -0 | 0 |
| bloques | todos | SN_prev | 1500 | 0.01 | 0 | 0.01 | 0 |
| bloques | tormenta | forzantes | 48 | 9 | 0.31 | 3.2 | 0.22 |
| bloques | tormenta | Kp_prev | 48 | 9.08 | 0.3 | 3.32 | 0.21 |
| bloques | tormenta | F107P_prev | 48 | 0.28 | 0.02 | 0.07 | 0.02 |
| bloques | tormenta | Dst_prev | 48 | -0 | 0 | -0.02 | 0 |
| bloques | tormenta | SN_prev | 48 | -0.09 | 0.01 | -0.17 | 0.01 |
| bloques | calma | forzantes | 1452 | 1.1 | 0.04 | 0.48 | 0.02 |
| bloques | calma | Kp_prev | 1452 | 1.05 | 0.04 | 0.45 | 0.02 |
| bloques | calma | F107P_prev | 1452 | 0.08 | 0 | 0.06 | 0 |
| bloques | calma | Dst_prev | 1452 | -0 | 0 | -0 | 0 |
| bloques | calma | SN_prev | 1452 | 0.02 | 0 | 0.02 | 0 |
| futuro | todos | forzantes | 500 | 3.4 | 0.09 | 2.99 | 0.07 |
| futuro | todos | Kp_prev | 500 | 3.19 | 0.1 | 2.82 | 0.07 |
| futuro | todos | F107P_prev | 500 | 0.19 | 0.01 | 0.17 | 0.01 |
| futuro | todos | Dst_prev | 500 | -0.01 | 0 | -0.01 | 0 |
| futuro | todos | SN_prev | 500 | 0.06 | 0 | 0.05 | 0 |
| futuro | tormenta | forzantes | 30 | 10.41 | 0.73 | 7.14 | 0.42 |
| futuro | tormenta | Kp_prev | 30 | 10.22 | 0.74 | 7.24 | 0.46 |
| futuro | tormenta | F107P_prev | 30 | 0.26 | 0.02 | 0.17 | 0.02 |
| futuro | tormenta | Dst_prev | 30 | 0.05 | 0.01 | 0.02 | 0 |
| futuro | tormenta | SN_prev | 30 | 0.13 | 0.01 | 0.02 | 0 |
| futuro | calma | forzantes | 470 | 2.91 | 0.09 | 2.7 | 0.06 |
| futuro | calma | Kp_prev | 470 | 2.69 | 0.1 | 2.5 | 0.06 |
| futuro | calma | F107P_prev | 470 | 0.18 | 0.01 | 0.17 | 0.01 |
| futuro | calma | Dst_prev | 470 | -0.01 | 0 | -0.02 | 0 |
| futuro | calma | SN_prev | 470 | 0.06 | 0 | 0.05 | 0 |
| ambas | todos | forzantes | 2000 | 1.95 | 0.04 | 1.25 | 0.02 |
| ambas | todos | Kp_prev | 2000 | 1.86 | 0.04 | 1.19 | 0.02 |
| ambas | todos | F107P_prev | 2000 | 0.11 | 0 | 0.09 | 0 |
| ambas | todos | Dst_prev | 2000 | -0 | 0 | -0.01 | 0 |
| ambas | todos | SN_prev | 2000 | 0.03 | 0 | 0.02 | 0 |
| ambas | tormenta | forzantes | 78 | 9.58 | 0.36 | 4.76 | 0.16 |
| ambas | tormenta | Kp_prev | 78 | 9.55 | 0.35 | 4.87 | 0.17 |
| ambas | tormenta | F107P_prev | 78 | 0.27 | 0.01 | 0.11 | 0.01 |
| ambas | tormenta | Dst_prev | 78 | 0.02 | 0 | -0 | 0 |
| ambas | tormenta | SN_prev | 78 | 0 | 0 | -0.1 | 0.01 |
| ambas | calma | forzantes | 1922 | 1.6 | 0.04 | 1.08 | 0.02 |
| ambas | calma | Kp_prev | 1922 | 1.5 | 0.05 | 1.01 | 0.02 |
| ambas | calma | F107P_prev | 1922 | 0.11 | 0 | 0.09 | 0 |
| ambas | calma | Dst_prev | 1922 | -0 | 0 | -0.01 | 0 |
| ambas | calma | SN_prev | 1922 | 0.03 | 0 | 0.03 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 15 | 9.56 | 0.5 | 3.95 |
| EGLI | Zero-shot | Kp_prev | 15 | 9.5 | 0.46 | 3.75 |
| EGLI | Zero-shot | F107P_prev | 15 | 0.68 | 0.03 | 0.48 |
| EGLI | Zero-shot | Dst_prev | 15 | -0.01 | 0 | -0.01 |
| EGLI | Zero-shot | SN_prev | 15 | 0.09 | 0.01 | 0.06 |
| GRAH | Entrenamiento | forzantes | 19 | 12.8 | 1.12 | 10.41 |
| GRAH | Entrenamiento | Kp_prev | 19 | 12.22 | 1.13 | 9.95 |
| GRAH | Entrenamiento | F107P_prev | 19 | 0.1 | 0.03 | 0.12 |
| GRAH | Entrenamiento | Dst_prev | 19 | 0.03 | 0 | 0.02 |
| GRAH | Entrenamiento | SN_prev | 19 | -0.06 | 0.01 | -0.08 |
| JICA | Entrenamiento | forzantes | 18 | 5.99 | 0.58 | -0.71 |
| JICA | Entrenamiento | Kp_prev | 18 | 5.51 | 0.54 | -0.85 |
| JICA | Entrenamiento | F107P_prev | 18 | 0.81 | 0.03 | 0.45 |
| JICA | Entrenamiento | Dst_prev | 18 | -0.06 | 0.01 | -0.06 |
| JICA | Entrenamiento | SN_prev | 18 | 0.25 | 0.01 | -0.05 |
| MILL | Entrenamiento | forzantes | 11 | -1.36 | 0.62 | 2.03 |
| MILL | Entrenamiento | Kp_prev | 11 | 0.04 | 0.63 | 3.83 |
| MILL | Entrenamiento | F107P_prev | 11 | -0.8 | 0.03 | -1.32 |
| MILL | Entrenamiento | Dst_prev | 11 | -0.06 | 0 | -0.04 |
| MILL | Entrenamiento | SN_prev | 11 | -0.69 | 0.02 | -0.67 |
| PRUH | Zero-shot | forzantes | 15 | 14.05 | 0.97 | 8.7 |
| PRUH | Zero-shot | Kp_prev | 15 | 14.44 | 0.99 | 9.14 |
| PRUH | Zero-shot | F107P_prev | 15 | -0.16 | 0.01 | -0.06 |
| PRUH | Zero-shot | Dst_prev | 15 | 0.13 | 0 | 0.08 |
| PRUH | Zero-shot | SN_prev | 15 | -0.08 | 0.01 | -0.07 |
