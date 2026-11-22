# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_foF2_s44 (checkpoint last-epoch=3.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | -0.45 | 0.05 | -0.2 | 0.04 |
| bloques | todos | Kp_prev | 1500 | -0.53 | 0.05 | -0.3 | 0.05 |
| bloques | todos | F107P_prev | 1500 | -0.07 | 0 | -0.06 | 0 |
| bloques | todos | Dst_prev | 1500 | -0.01 | 0 | -0.01 | 0 |
| bloques | todos | SN_prev | 1500 | 0.04 | 0 | 0.03 | 0 |
| bloques | tormenta | forzantes | 48 | -0.74 | 0.51 | -2.02 | 0.55 |
| bloques | tormenta | Kp_prev | 48 | -0.66 | 0.51 | -1.92 | 0.55 |
| bloques | tormenta | F107P_prev | 48 | -0.95 | 0.03 | -0.45 | 0.03 |
| bloques | tormenta | Dst_prev | 48 | -0.33 | 0.01 | -0.12 | 0.01 |
| bloques | tormenta | SN_prev | 48 | -0.25 | 0.01 | -0.13 | 0.01 |
| bloques | calma | forzantes | 1452 | -0.43 | 0.06 | -0.13 | 0.04 |
| bloques | calma | Kp_prev | 1452 | -0.52 | 0.06 | -0.24 | 0.05 |
| bloques | calma | F107P_prev | 1452 | -0.04 | 0.01 | -0.05 | 0 |
| bloques | calma | Dst_prev | 1452 | -0 | 0 | -0 | 0 |
| bloques | calma | SN_prev | 1452 | 0.05 | 0 | 0.03 | 0 |
| futuro | todos | forzantes | 500 | 2.9 | 0.15 | 2.32 | 0.13 |
| futuro | todos | Kp_prev | 500 | 2.46 | 0.14 | 1.98 | 0.13 |
| futuro | todos | F107P_prev | 500 | 0.23 | 0.01 | 0.12 | 0.01 |
| futuro | todos | Dst_prev | 500 | 0.08 | 0 | 0.05 | 0 |
| futuro | todos | SN_prev | 500 | 0 | 0 | -0.01 | 0 |
| futuro | tormenta | forzantes | 30 | 15.12 | 0.66 | 11.98 | 0.55 |
| futuro | tormenta | Kp_prev | 30 | 15.08 | 0.64 | 11.89 | 0.5 |
| futuro | tormenta | F107P_prev | 30 | 0.11 | 0.02 | -0.08 | 0.02 |
| futuro | tormenta | Dst_prev | 30 | 0.44 | 0.01 | 0.16 | 0.01 |
| futuro | tormenta | SN_prev | 30 | -0.1 | 0.01 | -0.07 | 0.01 |
| futuro | calma | forzantes | 470 | 2.11 | 0.15 | 1.67 | 0.12 |
| futuro | calma | Kp_prev | 470 | 1.64 | 0.14 | 1.32 | 0.12 |
| futuro | calma | F107P_prev | 470 | 0.24 | 0.01 | 0.13 | 0.01 |
| futuro | calma | Dst_prev | 470 | 0.05 | 0 | 0.04 | 0 |
| futuro | calma | SN_prev | 470 | 0.01 | 0 | -0.01 | 0 |
| ambas | todos | forzantes | 2000 | 0.49 | 0.05 | 0.51 | 0.05 |
| ambas | todos | Kp_prev | 2000 | 0.31 | 0.05 | 0.34 | 0.05 |
| ambas | todos | F107P_prev | 2000 | 0.01 | 0.01 | -0.01 | 0 |
| ambas | todos | Dst_prev | 2000 | 0.01 | 0 | 0.01 | 0 |
| ambas | todos | SN_prev | 2000 | 0.03 | 0 | 0.02 | 0 |
| ambas | tormenta | forzantes | 78 | 5.62 | 0.5 | 3.49 | 0.45 |
| ambas | tormenta | Kp_prev | 78 | 5.65 | 0.49 | 3.52 | 0.46 |
| ambas | tormenta | F107P_prev | 78 | -0.53 | 0.02 | -0.31 | 0.02 |
| ambas | tormenta | Dst_prev | 78 | -0.02 | 0.01 | -0.01 | 0.01 |
| ambas | tormenta | SN_prev | 78 | -0.19 | 0.01 | -0.11 | 0.01 |
| ambas | calma | forzantes | 1922 | 0.27 | 0.06 | 0.37 | 0.05 |
| ambas | calma | Kp_prev | 1922 | 0.07 | 0.07 | 0.19 | 0.06 |
| ambas | calma | F107P_prev | 1922 | 0.04 | 0.01 | 0 | 0 |
| ambas | calma | Dst_prev | 1922 | 0.01 | 0 | 0.01 | 0 |
| ambas | calma | SN_prev | 1922 | 0.04 | 0 | 0.02 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 15 | 3.06 | 0.57 | -6.07 |
| EGLI | Zero-shot | Kp_prev | 15 | 3.29 | 0.57 | -5.65 |
| EGLI | Zero-shot | F107P_prev | 15 | 0.08 | 0.06 | -0.03 |
| EGLI | Zero-shot | Dst_prev | 15 | -0.32 | 0.01 | -0.38 |
| EGLI | Zero-shot | SN_prev | 15 | -0.42 | 0.01 | -0.33 |
| GRAH | Entrenamiento | forzantes | 19 | 4.16 | 2.05 | 9.43 |
| GRAH | Entrenamiento | Kp_prev | 19 | 3.96 | 2.09 | 9.13 |
| GRAH | Entrenamiento | F107P_prev | 19 | -0.63 | 0.06 | -0.38 |
| GRAH | Entrenamiento | Dst_prev | 19 | -0.03 | 0.01 | -0.04 |
| GRAH | Entrenamiento | SN_prev | 19 | -0.43 | 0.04 | -0.24 |
| JICA | Entrenamiento | forzantes | 18 | 0.32 | 0.88 | 2.04 |
| JICA | Entrenamiento | Kp_prev | 18 | 1.07 | 0.82 | 2.58 |
| JICA | Entrenamiento | F107P_prev | 18 | -1.14 | 0.03 | -0.14 |
| JICA | Entrenamiento | Dst_prev | 18 | -0.26 | 0.03 | 0.08 |
| JICA | Entrenamiento | SN_prev | 18 | -0.11 | 0.01 | -0.09 |
| MILL | Entrenamiento | forzantes | 11 | -1.37 | 0.73 | -4.55 |
| MILL | Entrenamiento | Kp_prev | 11 | -1.72 | 0.67 | -4.23 |
| MILL | Entrenamiento | F107P_prev | 11 | -0.85 | 0.18 | -0.8 |
| MILL | Entrenamiento | Dst_prev | 11 | 0.09 | 0.03 | 0.23 |
| MILL | Entrenamiento | SN_prev | 11 | -0.14 | 0.02 | 0.1 |
| PRUH | Zero-shot | forzantes | 15 | 13.59 | 0.67 | 11.45 |
| PRUH | Zero-shot | Kp_prev | 15 | 13.15 | 0.67 | 10.81 |
| PRUH | Zero-shot | F107P_prev | 15 | -0.28 | 0.02 | -0.42 |
| PRUH | Zero-shot | Dst_prev | 15 | 0.32 | 0.01 | 0.11 |
| PRUH | Zero-shot | SN_prev | 15 | -0.01 | 0.01 | 0.04 |
