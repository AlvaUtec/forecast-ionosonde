# Qué forzante lleva la ganancia del intervalo — TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin ella, o sea la entrada ayuda). 10 permutaciones; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.

## Por régimen, todas las estaciones

| fuente | regimen | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct | se_MAE |
|---|---|---|---|---|---|---|---|
| bloques | todos | forzantes | 1500 | 0.83 | 0.03 | 0.64 | 0.02 |
| bloques | todos | Kp_prev | 1500 | 0.88 | 0.03 | 0.65 | 0.02 |
| bloques | todos | F107P_prev | 1500 | 0.01 | 0 | 0.01 | 0 |
| bloques | todos | Dst_prev | 1500 | -0 | 0 | -0 | 0 |
| bloques | todos | SN_prev | 1500 | -0.04 | 0 | -0.04 | 0 |
| bloques | tormenta | forzantes | 53 | 7.53 | 0.23 | 5.46 | 0.11 |
| bloques | tormenta | Kp_prev | 53 | 7.18 | 0.23 | 5.27 | 0.11 |
| bloques | tormenta | F107P_prev | 53 | 0.16 | 0.02 | 0.09 | 0.01 |
| bloques | tormenta | Dst_prev | 53 | 0.01 | 0.01 | 0.01 | 0 |
| bloques | tormenta | SN_prev | 53 | 0.01 | 0.01 | -0.04 | 0 |
| bloques | calma | forzantes | 1447 | 0.51 | 0.03 | 0.41 | 0.02 |
| bloques | calma | Kp_prev | 1447 | 0.57 | 0.03 | 0.43 | 0.02 |
| bloques | calma | F107P_prev | 1447 | 0.01 | 0 | 0.01 | 0 |
| bloques | calma | Dst_prev | 1447 | -0 | 0 | -0 | 0 |
| bloques | calma | SN_prev | 1447 | -0.04 | 0 | -0.04 | 0 |
| futuro | todos | forzantes | 500 | 1.31 | 0.07 | 0.27 | 0.04 |
| futuro | todos | Kp_prev | 500 | 1.31 | 0.07 | 0.2 | 0.04 |
| futuro | todos | F107P_prev | 500 | 0 | 0.01 | 0.07 | 0 |
| futuro | todos | Dst_prev | 500 | -0.01 | 0 | -0 | 0 |
| futuro | todos | SN_prev | 500 | -0.03 | 0 | 0.02 | 0 |
| futuro | tormenta | forzantes | 44 | 4.63 | 0.28 | 1.51 | 0.16 |
| futuro | tormenta | Kp_prev | 44 | 4.59 | 0.29 | 1.75 | 0.16 |
| futuro | tormenta | F107P_prev | 44 | 0.27 | 0.02 | 0.11 | 0.01 |
| futuro | tormenta | Dst_prev | 44 | -0.02 | 0.01 | -0.03 | 0 |
| futuro | tormenta | SN_prev | 44 | 0 | 0.02 | -0.01 | 0.01 |
| futuro | calma | forzantes | 456 | 0.85 | 0.05 | 0.1 | 0.03 |
| futuro | calma | Kp_prev | 456 | 0.86 | 0.05 | -0 | 0.03 |
| futuro | calma | F107P_prev | 456 | -0.03 | 0.01 | 0.07 | 0 |
| futuro | calma | Dst_prev | 456 | -0 | 0 | -0 | 0 |
| futuro | calma | SN_prev | 456 | -0.04 | 0 | 0.02 | 0 |
| ambas | todos | forzantes | 2000 | 0.96 | 0.03 | 0.54 | 0.02 |
| ambas | todos | Kp_prev | 2000 | 0.99 | 0.03 | 0.53 | 0.03 |
| ambas | todos | F107P_prev | 2000 | 0.01 | 0 | 0.03 | 0 |
| ambas | todos | Dst_prev | 2000 | -0 | 0 | -0 | 0 |
| ambas | todos | SN_prev | 2000 | -0.04 | 0 | -0.03 | 0 |
| ambas | tormenta | forzantes | 97 | 6.13 | 0.15 | 3.6 | 0.08 |
| ambas | tormenta | Kp_prev | 97 | 5.94 | 0.16 | 3.61 | 0.08 |
| ambas | tormenta | F107P_prev | 97 | 0.21 | 0.01 | 0.1 | 0.01 |
| ambas | tormenta | Dst_prev | 97 | -0 | 0 | -0.01 | 0 |
| ambas | tormenta | SN_prev | 97 | 0.01 | 0.01 | -0.03 | 0.01 |
| ambas | calma | forzantes | 1903 | 0.59 | 0.02 | 0.34 | 0.02 |
| ambas | calma | Kp_prev | 1903 | 0.64 | 0.02 | 0.32 | 0.02 |
| ambas | calma | F107P_prev | 1903 | -0 | 0 | 0.02 | 0 |
| ambas | calma | Dst_prev | 1903 | -0 | 0 | -0 | 0 |
| ambas | calma | SN_prev | 1903 | -0.04 | 0 | -0.03 | 0 |

## En tormenta, por estación

| station | grupo | variable | n_ventanas | delta_IS_pct | se_IS | delta_MAE_pct |
|---|---|---|---|---|---|---|
| EGLI | Zero-shot | forzantes | 14 | 8.54 | 0.48 | 5.84 |
| EGLI | Zero-shot | Kp_prev | 14 | 8.77 | 0.5 | 5.78 |
| EGLI | Zero-shot | F107P_prev | 14 | 0.23 | 0.02 | 0.15 |
| EGLI | Zero-shot | Dst_prev | 14 | 0.04 | 0 | 0.01 |
| EGLI | Zero-shot | SN_prev | 14 | -0.35 | 0.01 | -0.27 |
| GRAH | Entrenamiento | forzantes | 18 | 5.12 | 0.75 | 7.11 |
| GRAH | Entrenamiento | Kp_prev | 18 | 4.9 | 0.75 | 6.91 |
| GRAH | Entrenamiento | F107P_prev | 18 | 0.13 | 0.01 | 0.02 |
| GRAH | Entrenamiento | Dst_prev | 18 | -0.01 | 0.02 | 0.03 |
| GRAH | Entrenamiento | SN_prev | 18 | 0.1 | 0.01 | 0.02 |
| JICA | Entrenamiento | forzantes | 31 | 4.86 | 0.22 | 3.24 |
| JICA | Entrenamiento | Kp_prev | 31 | 3.99 | 0.24 | 3 |
| JICA | Entrenamiento | F107P_prev | 31 | 0.75 | 0.05 | 0.34 |
| JICA | Entrenamiento | Dst_prev | 31 | -0.15 | 0.01 | -0.09 |
| JICA | Entrenamiento | SN_prev | 31 | 0.12 | 0.02 | 0.02 |
| MILL | Entrenamiento | forzantes | 13 | 9.37 | 0.66 | 2.35 |
| MILL | Entrenamiento | Kp_prev | 13 | 8.76 | 0.64 | 2.17 |
| MILL | Entrenamiento | F107P_prev | 13 | 0.25 | 0.02 | 0.09 |
| MILL | Entrenamiento | Dst_prev | 13 | 0.02 | 0 | 0.02 |
| MILL | Entrenamiento | SN_prev | 13 | 0.38 | 0.02 | 0.23 |
| PRUH | Zero-shot | forzantes | 21 | 5.74 | 0.14 | 2.55 |
| PRUH | Zero-shot | Kp_prev | 21 | 5.98 | 0.13 | 2.89 |
| PRUH | Zero-shot | F107P_prev | 21 | -0.11 | 0.01 | -0.06 |
| PRUH | Zero-shot | Dst_prev | 21 | 0.07 | 0 | 0.03 |
| PRUH | Zero-shot | SN_prev | 21 | -0.11 | 0.01 | -0.11 |
