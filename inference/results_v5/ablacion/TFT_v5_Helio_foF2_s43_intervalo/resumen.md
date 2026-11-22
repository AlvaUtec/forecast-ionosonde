# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_foF2_s43 (checkpoint last-epoch=2.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 1.02 | 0.04 | 0.8 | 0.03 |
| bloques | todos | Kp_prev | 1500 | 0.88 | 0.03 | 0.64 | 0.03 |
| bloques | todos | F107P_prev | 1500 | 0.04 | 0 | 0.04 | 0 |
| bloques | todos | Dst_prev | 1500 | 0.03 | 0 | 0.03 | 0 |
| bloques | todos | SN_prev | 1500 | 0.16 | 0.01 | 0.15 | 0 |
| bloques | tormenta | forzantes | 48 | 5.52 | 0.68 | 2 | 0.47 |
| bloques | tormenta | Kp_prev | 48 | 5.25 | 0.59 | 1.78 | 0.43 |
| bloques | tormenta | F107P_prev | 48 | -0.07 | 0.01 | -0.07 | 0.01 |
| bloques | tormenta | Dst_prev | 48 | 0.04 | 0.02 | 0.03 | 0.02 |
| bloques | tormenta | SN_prev | 48 | 0.14 | 0.08 | 0.28 | 0.07 |
| bloques | calma | forzantes | 1452 | 0.86 | 0.04 | 0.75 | 0.03 |
| bloques | calma | Kp_prev | 1452 | 0.72 | 0.04 | 0.59 | 0.03 |
| bloques | calma | F107P_prev | 1452 | 0.04 | 0 | 0.04 | 0 |
| bloques | calma | Dst_prev | 1452 | 0.03 | 0 | 0.03 | 0 |
| bloques | calma | SN_prev | 1452 | 0.16 | 0.01 | 0.14 | 0.01 |
| futuro | todos | forzantes | 500 | 2.77 | 0.07 | 1.17 | 0.07 |
| futuro | todos | Kp_prev | 500 | 2.48 | 0.06 | 0.97 | 0.06 |
| futuro | todos | F107P_prev | 500 | 0.05 | 0 | 0.07 | 0 |
| futuro | todos | Dst_prev | 500 | 0.43 | 0.01 | 0.24 | 0 |
| futuro | todos | SN_prev | 500 | 0.12 | 0.01 | 0.17 | 0.01 |
| futuro | tormenta | forzantes | 30 | 14.06 | 0.35 | 1.38 | 0.23 |
| futuro | tormenta | Kp_prev | 30 | 13.98 | 0.4 | 1.77 | 0.21 |
| futuro | tormenta | F107P_prev | 30 | -0.02 | 0.01 | -0.03 | 0.01 |
| futuro | tormenta | Dst_prev | 30 | 3.97 | 0.08 | 2.59 | 0.05 |
| futuro | tormenta | SN_prev | 30 | -0.42 | 0.02 | -0.11 | 0.02 |
| futuro | calma | forzantes | 470 | 1.91 | 0.07 | 1.15 | 0.07 |
| futuro | calma | Kp_prev | 470 | 1.6 | 0.05 | 0.91 | 0.06 |
| futuro | calma | F107P_prev | 470 | 0.06 | 0 | 0.08 | 0 |
| futuro | calma | Dst_prev | 470 | 0.16 | 0.01 | 0.05 | 0 |
| futuro | calma | SN_prev | 470 | 0.16 | 0.01 | 0.19 | 0.01 |
| ambas | todos | forzantes | 2000 | 1.53 | 0.04 | 0.9 | 0.02 |
| ambas | todos | Kp_prev | 2000 | 1.35 | 0.03 | 0.73 | 0.02 |
| ambas | todos | F107P_prev | 2000 | 0.04 | 0 | 0.05 | 0 |
| ambas | todos | Dst_prev | 2000 | 0.15 | 0 | 0.09 | 0 |
| ambas | todos | SN_prev | 2000 | 0.15 | 0.01 | 0.15 | 0.01 |
| ambas | tormenta | forzantes | 78 | 9.41 | 0.42 | 1.72 | 0.28 |
| ambas | tormenta | Kp_prev | 78 | 9.23 | 0.38 | 1.78 | 0.26 |
| ambas | tormenta | F107P_prev | 78 | -0.05 | 0.01 | -0.05 | 0.01 |
| ambas | tormenta | Dst_prev | 78 | 1.83 | 0.04 | 1.17 | 0.03 |
| ambas | tormenta | SN_prev | 78 | -0.12 | 0.04 | 0.1 | 0.04 |
| ambas | calma | forzantes | 1922 | 1.16 | 0.03 | 0.86 | 0.02 |
| ambas | calma | Kp_prev | 1922 | 0.97 | 0.03 | 0.68 | 0.02 |
| ambas | calma | F107P_prev | 1922 | 0.05 | 0 | 0.05 | 0 |
| ambas | calma | Dst_prev | 1922 | 0.07 | 0 | 0.04 | 0 |
| ambas | calma | SN_prev | 1922 | 0.16 | 0.01 | 0.16 | 0.01 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 15 | 7.82 | 0.84 | 3.62 |
| EGLI | Zero-shot | Kp_prev | 15 | 7.87 | 1 | 3.9 |
| EGLI | Zero-shot | F107P_prev | 15 | -0.01 | 0.02 | -0.11 |
| EGLI | Zero-shot | Dst_prev | 15 | -0.19 | 0.02 | -0.04 |
| EGLI | Zero-shot | SN_prev | 15 | 0.12 | 0.05 | 0.86 |
| GRAH | Entrenamiento | forzantes | 19 | 9.8 | 2.04 | 6.34 |
| GRAH | Entrenamiento | Kp_prev | 19 | 8.91 | 1.99 | 6.08 |
| GRAH | Entrenamiento | F107P_prev | 19 | -0.01 | 0.01 | -0.01 |
| GRAH | Entrenamiento | Dst_prev | 19 | 0.18 | 0.01 | 0.04 |
| GRAH | Entrenamiento | SN_prev | 19 | 0.42 | 0.05 | 0.66 |
| JICA | Entrenamiento | forzantes | 18 | 4.84 | 0.49 | -3.38 |
| JICA | Entrenamiento | Kp_prev | 18 | 5.74 | 0.36 | -2.91 |
| JICA | Entrenamiento | F107P_prev | 18 | -0.22 | 0.01 | -0.16 |
| JICA | Entrenamiento | Dst_prev | 18 | 0.04 | 0.06 | -0.03 |
| JICA | Entrenamiento | SN_prev | 18 | 0.3 | 0.15 | 0.56 |
| MILL | Entrenamiento | forzantes | 11 | -5.52 | 0.92 | -1 |
| MILL | Entrenamiento | Kp_prev | 11 | -3.57 | 0.96 | 0.58 |
| MILL | Entrenamiento | F107P_prev | 11 | -0.15 | 0.01 | -0.11 |
| MILL | Entrenamiento | Dst_prev | 11 | -0.64 | 0.03 | -0.33 |
| MILL | Entrenamiento | SN_prev | 11 | -1.84 | 0.07 | -2.18 |
| PRUH | Zero-shot | forzantes | 15 | 15.32 | 0.36 | 3.08 |
| PRUH | Zero-shot | Kp_prev | 15 | 14.33 | 0.32 | 2.44 |
| PRUH | Zero-shot | F107P_prev | 15 | 0.03 | 0.01 | 0.05 |
| PRUH | Zero-shot | Dst_prev | 15 | 4.85 | 0.09 | 3.76 |
| PRUH | Zero-shot | SN_prev | 15 | -0.33 | 0.03 | -0.28 |
