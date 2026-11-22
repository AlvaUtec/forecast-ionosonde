# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_hF2_s44 (checkpoint last-epoch=2.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 0.43 | 0.03 | -0.12 | 0.03 |
| bloques | todos | Kp_prev | 1500 | 0.4 | 0.03 | -0.12 | 0.02 |
| bloques | todos | F107P_prev | 1500 | 0.02 | 0 | -0.04 | 0 |
| bloques | todos | Dst_prev | 1500 | 0.02 | 0 | -0.01 | 0 |
| bloques | todos | SN_prev | 1500 | 0 | 0 | 0.01 | 0 |
| bloques | tormenta | forzantes | 53 | 2.41 | 0.25 | -0.85 | 0.23 |
| bloques | tormenta | Kp_prev | 53 | 1.47 | 0.19 | -1.24 | 0.19 |
| bloques | tormenta | F107P_prev | 53 | -0.01 | 0.01 | -0.07 | 0.02 |
| bloques | tormenta | Dst_prev | 53 | 0.58 | 0.04 | 0.35 | 0.04 |
| bloques | tormenta | SN_prev | 53 | -0.01 | 0.01 | 0.05 | 0.02 |
| bloques | calma | forzantes | 1447 | 0.33 | 0.03 | -0.08 | 0.02 |
| bloques | calma | Kp_prev | 1447 | 0.34 | 0.04 | -0.07 | 0.02 |
| bloques | calma | F107P_prev | 1447 | 0.03 | 0 | -0.04 | 0 |
| bloques | calma | Dst_prev | 1447 | -0.01 | 0.01 | -0.03 | 0 |
| bloques | calma | SN_prev | 1447 | 0 | 0 | 0 | 0 |
| futuro | todos | forzantes | 500 | 2.3 | 0.07 | 1.25 | 0.08 |
| futuro | todos | Kp_prev | 500 | 2.06 | 0.06 | 0.96 | 0.07 |
| futuro | todos | F107P_prev | 500 | 0.04 | 0.01 | 0.05 | 0.01 |
| futuro | todos | Dst_prev | 500 | -0.03 | 0.02 | -0.15 | 0.01 |
| futuro | todos | SN_prev | 500 | -0 | 0 | -0.01 | 0 |
| futuro | tormenta | forzantes | 44 | 13.46 | 0.38 | 6.18 | 0.27 |
| futuro | tormenta | Kp_prev | 44 | 12.77 | 0.33 | 5.31 | 0.22 |
| futuro | tormenta | F107P_prev | 44 | -0.78 | 0.05 | -0.47 | 0.03 |
| futuro | tormenta | Dst_prev | 44 | 0.92 | 0.06 | 0.22 | 0.04 |
| futuro | tormenta | SN_prev | 44 | -0.08 | 0.01 | -0.04 | 0.01 |
| futuro | calma | forzantes | 456 | 0.77 | 0.09 | 0.61 | 0.09 |
| futuro | calma | Kp_prev | 456 | 0.59 | 0.09 | 0.4 | 0.09 |
| futuro | calma | F107P_prev | 456 | 0.15 | 0.01 | 0.12 | 0.01 |
| futuro | calma | Dst_prev | 456 | -0.16 | 0.01 | -0.2 | 0.01 |
| futuro | calma | SN_prev | 456 | 0.01 | 0 | -0 | 0 |
| ambas | todos | forzantes | 2000 | 0.91 | 0.03 | 0.22 | 0.03 |
| ambas | todos | Kp_prev | 2000 | 0.82 | 0.03 | 0.15 | 0.03 |
| ambas | todos | F107P_prev | 2000 | 0.03 | 0 | -0.02 | 0 |
| ambas | todos | Dst_prev | 2000 | 0.01 | 0.01 | -0.05 | 0 |
| ambas | todos | SN_prev | 2000 | 0 | 0 | 0 | 0 |
| ambas | tormenta | forzantes | 97 | 7.39 | 0.23 | 2.32 | 0.18 |
| ambas | tormenta | Kp_prev | 97 | 6.56 | 0.19 | 1.71 | 0.16 |
| ambas | tormenta | F107P_prev | 97 | -0.36 | 0.02 | -0.25 | 0.02 |
| ambas | tormenta | Dst_prev | 97 | 0.73 | 0.03 | 0.29 | 0.03 |
| ambas | tormenta | SN_prev | 97 | -0.04 | 0.01 | 0.01 | 0.01 |
| ambas | calma | forzantes | 1903 | 0.44 | 0.04 | 0.08 | 0.03 |
| ambas | calma | Kp_prev | 1903 | 0.4 | 0.04 | 0.04 | 0.03 |
| ambas | calma | F107P_prev | 1903 | 0.06 | 0 | -0 | 0 |
| ambas | calma | Dst_prev | 1903 | -0.05 | 0.01 | -0.07 | 0 |
| ambas | calma | SN_prev | 1903 | 0.01 | 0 | 0 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 14 | 7.35 | 0.68 | 2.75 |
| EGLI | Zero-shot | Kp_prev | 14 | 6.56 | 0.75 | 2.53 |
| EGLI | Zero-shot | F107P_prev | 14 | 0.01 | 0.02 | -0.03 |
| EGLI | Zero-shot | Dst_prev | 14 | 0.19 | 0.05 | -1.04 |
| EGLI | Zero-shot | SN_prev | 14 | 0.12 | 0.01 | 0.1 |
| GRAH | Entrenamiento | forzantes | 18 | 9.87 | 0.49 | 6.87 |
| GRAH | Entrenamiento | Kp_prev | 18 | 9.61 | 0.42 | 6.4 |
| GRAH | Entrenamiento | F107P_prev | 18 | 0.1 | 0.01 | -0.02 |
| GRAH | Entrenamiento | Dst_prev | 18 | 1.86 | 0.06 | 1.1 |
| GRAH | Entrenamiento | SN_prev | 18 | 0.03 | 0 | 0.02 |
| JICA | Entrenamiento | forzantes | 31 | 7.52 | 0.38 | 1.39 |
| JICA | Entrenamiento | Kp_prev | 31 | 7.06 | 0.35 | 1.02 |
| JICA | Entrenamiento | F107P_prev | 31 | -1.05 | 0.05 | -0.62 |
| JICA | Entrenamiento | Dst_prev | 31 | -0.25 | 0.05 | -0.26 |
| JICA | Entrenamiento | SN_prev | 31 | -0.04 | 0.03 | 0.06 |
| MILL | Entrenamiento | forzantes | 13 | -6.57 | 0.5 | -12.82 |
| MILL | Entrenamiento | Kp_prev | 13 | -6.67 | 0.55 | -13.51 |
| MILL | Entrenamiento | F107P_prev | 13 | -0.23 | 0.01 | -0.16 |
| MILL | Entrenamiento | Dst_prev | 13 | 0.32 | 0.08 | 0.3 |
| MILL | Entrenamiento | SN_prev | 13 | -0 | 0 | 0.03 |
| PRUH | Zero-shot | forzantes | 21 | 10.95 | 0.49 | 7.03 |
| PRUH | Zero-shot | Kp_prev | 21 | 9.51 | 0.42 | 6.12 |
| PRUH | Zero-shot | F107P_prev | 21 | -0.21 | 0.03 | -0.17 |
| PRUH | Zero-shot | Dst_prev | 21 | 1.24 | 0.07 | 0.78 |
| PRUH | Zero-shot | SN_prev | 21 | -0.11 | 0 | -0.07 |
