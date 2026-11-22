# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_hF2_s43 (checkpoint last-epoch=2.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 0.01 | 0.02 | 0.16 | 0.04 |
| bloques | todos | Kp_prev | 1500 | 0.02 | 0.02 | 0.11 | 0.04 |
| bloques | todos | F107P_prev | 1500 | -0.02 | 0 | 0.06 | 0 |
| bloques | todos | Dst_prev | 1500 | 0 | 0 | 0 | 0 |
| bloques | todos | SN_prev | 1500 | -0.02 | 0 | -0 | 0 |
| bloques | tormenta | forzantes | 53 | 6.9 | 0.3 | 2.84 | 0.19 |
| bloques | tormenta | Kp_prev | 53 | 6.17 | 0.29 | 2.22 | 0.18 |
| bloques | tormenta | F107P_prev | 53 | 0.2 | 0.01 | 0.16 | 0.01 |
| bloques | tormenta | Dst_prev | 53 | 0.72 | 0.02 | 0.47 | 0.02 |
| bloques | tormenta | SN_prev | 53 | 0.05 | 0.01 | 0.06 | 0 |
| bloques | calma | forzantes | 1447 | -0.29 | 0.02 | 0.03 | 0.03 |
| bloques | calma | Kp_prev | 1447 | -0.25 | 0.02 | 0.01 | 0.03 |
| bloques | calma | F107P_prev | 1447 | -0.03 | 0 | 0.06 | 0 |
| bloques | calma | Dst_prev | 1447 | -0.03 | 0 | -0.02 | 0 |
| bloques | calma | SN_prev | 1447 | -0.02 | 0 | -0 | 0 |
| futuro | todos | forzantes | 500 | 2.6 | 0.07 | 0.91 | 0.05 |
| futuro | todos | Kp_prev | 500 | 2.58 | 0.08 | 0.87 | 0.06 |
| futuro | todos | F107P_prev | 500 | 0.01 | 0.01 | -0.01 | 0 |
| futuro | todos | Dst_prev | 500 | -0 | 0 | 0 | 0 |
| futuro | todos | SN_prev | 500 | 0.01 | 0 | 0 | 0 |
| futuro | tormenta | forzantes | 44 | 8.02 | 0.42 | 4.01 | 0.25 |
| futuro | tormenta | Kp_prev | 44 | 8.24 | 0.4 | 3.73 | 0.25 |
| futuro | tormenta | F107P_prev | 44 | -0.06 | 0.03 | -0.06 | 0.02 |
| futuro | tormenta | Dst_prev | 44 | -0.24 | 0.03 | 0.16 | 0.01 |
| futuro | tormenta | SN_prev | 44 | 0.04 | 0.01 | -0.01 | 0.01 |
| futuro | calma | forzantes | 456 | 1.87 | 0.11 | 0.52 | 0.07 |
| futuro | calma | Kp_prev | 456 | 1.83 | 0.11 | 0.51 | 0.07 |
| futuro | calma | F107P_prev | 456 | 0.02 | 0 | -0 | 0 |
| futuro | calma | Dst_prev | 456 | 0.03 | 0 | -0.01 | 0 |
| futuro | calma | SN_prev | 456 | 0.01 | 0 | 0 | 0 |
| ambas | todos | forzantes | 2000 | 0.67 | 0.02 | 0.35 | 0.03 |
| ambas | todos | Kp_prev | 2000 | 0.67 | 0.02 | 0.31 | 0.03 |
| ambas | todos | F107P_prev | 2000 | -0.01 | 0 | 0.04 | 0 |
| ambas | todos | Dst_prev | 2000 | 0 | 0 | 0 | 0 |
| ambas | todos | SN_prev | 2000 | -0.01 | 0 | -0 | 0 |
| ambas | tormenta | forzantes | 97 | 7.44 | 0.25 | 3.38 | 0.12 |
| ambas | tormenta | Kp_prev | 97 | 7.17 | 0.23 | 2.92 | 0.11 |
| ambas | tormenta | F107P_prev | 97 | 0.07 | 0.02 | 0.06 | 0.01 |
| ambas | tormenta | Dst_prev | 97 | 0.25 | 0.01 | 0.33 | 0.01 |
| ambas | tormenta | SN_prev | 97 | 0.05 | 0.01 | 0.02 | 0 |
| ambas | calma | forzantes | 1903 | 0.22 | 0.03 | 0.15 | 0.03 |
| ambas | calma | Kp_prev | 1903 | 0.24 | 0.03 | 0.13 | 0.03 |
| ambas | calma | F107P_prev | 1903 | -0.02 | 0 | 0.04 | 0 |
| ambas | calma | Dst_prev | 1903 | -0.02 | 0 | -0.02 | 0 |
| ambas | calma | SN_prev | 1903 | -0.01 | 0 | -0 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 14 | 10.15 | 0.73 | 11.14 |
| EGLI | Zero-shot | Kp_prev | 14 | 9.33 | 0.73 | 10.08 |
| EGLI | Zero-shot | F107P_prev | 14 | -0.12 | 0.01 | -0.02 |
| EGLI | Zero-shot | Dst_prev | 14 | 1.05 | 0.03 | 0.92 |
| EGLI | Zero-shot | SN_prev | 14 | 0.18 | 0.01 | 0.19 |
| GRAH | Entrenamiento | forzantes | 18 | -2.08 | 0.39 | 0.87 |
| GRAH | Entrenamiento | Kp_prev | 18 | -2.24 | 0.37 | 0.5 |
| GRAH | Entrenamiento | F107P_prev | 18 | 0.06 | 0.01 | 0.07 |
| GRAH | Entrenamiento | Dst_prev | 18 | -0.34 | 0.04 | -0.1 |
| GRAH | Entrenamiento | SN_prev | 18 | 0.03 | 0 | 0.07 |
| JICA | Entrenamiento | forzantes | 31 | 5.75 | 0.59 | -0.2 |
| JICA | Entrenamiento | Kp_prev | 31 | 5.63 | 0.51 | -0.27 |
| JICA | Entrenamiento | F107P_prev | 31 | 0.1 | 0.05 | 0.14 |
| JICA | Entrenamiento | Dst_prev | 31 | 0.16 | 0.01 | 0.08 |
| JICA | Entrenamiento | SN_prev | 31 | -0.06 | 0.02 | -0.03 |
| MILL | Entrenamiento | forzantes | 13 | 12 | 0.36 | 4.97 |
| MILL | Entrenamiento | Kp_prev | 13 | 11.4 | 0.36 | 4.39 |
| MILL | Entrenamiento | F107P_prev | 13 | 0.04 | 0.01 | 0.04 |
| MILL | Entrenamiento | Dst_prev | 13 | 0.51 | 0.03 | 0.43 |
| MILL | Entrenamiento | SN_prev | 13 | 0.02 | 0.01 | 0.05 |
| PRUH | Zero-shot | forzantes | 21 | 10.38 | 0.23 | 4.63 |
| PRUH | Zero-shot | Kp_prev | 21 | 10.21 | 0.23 | 4.03 |
| PRUH | Zero-shot | F107P_prev | 21 | 0.13 | 0.01 | 0.01 |
| PRUH | Zero-shot | Dst_prev | 21 | 0.24 | 0.02 | 0.5 |
| PRUH | Zero-shot | SN_prev | 21 | 0.11 | 0.01 | -0.01 |
