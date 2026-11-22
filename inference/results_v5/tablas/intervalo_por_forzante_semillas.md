# Qué forzante lleva la ganancia del intervalo en tormenta, por semilla (E3)


intervalo_semillas_v5.py (E3, 22-nov): consolida las ablaciones por forzante con interval score (ablacion_v5 --solo_intervalo) de
las semillas 42, 43 y 44 en una tabla con columna `semilla`, para responder si "Kp lleva la mejora del intervalo en tormenta" se
sostiene entre semillas o si alguna usa Dst. Lee results_v5/ablacion/TFT_v5_Helio_<T>[_s43|_s44]_intervalo/por_variable_intervalo.csv.
Salida: results_v5/tablas/intervalo_por_forzante_semillas.csv y .md

## Tormenta, estaciones de entrenamiento y zero-shot juntas (station = todas), bloques y futuro juntos

| target | variable | delta_IS_pct_42 | delta_IS_pct_43 | delta_IS_pct_44 | delta_MAE_pct_42 | delta_MAE_pct_43 | delta_MAE_pct_44 |
|---|---|---|---|---|---|---|---|
| foF2 | Dst_prev | 0.02 | 1.83 | -0.02 | -0 | 1.17 | -0.01 |
| foF2 | F107P_prev | 0.27 | -0.05 | -0.53 | 0.11 | -0.05 | -0.31 |
| foF2 | Kp_prev | 9.55 | 9.23 | 5.65 | 4.87 | 1.78 | 3.52 |
| foF2 | SN_prev | 0 | -0.12 | -0.19 | -0.1 | 0.1 | -0.11 |
| foF2 | forzantes | 9.58 | 9.41 | 5.62 | 4.76 | 1.72 | 3.49 |
| hF2 | Dst_prev | -0 | 0.25 | 0.73 | -0.01 | 0.33 | 0.29 |
| hF2 | F107P_prev | 0.21 | 0.07 | -0.36 | 0.1 | 0.06 | -0.25 |
| hF2 | Kp_prev | 5.94 | 7.17 | 6.56 | 3.61 | 2.92 | 1.71 |
| hF2 | SN_prev | 0.01 | 0.05 | -0.04 | -0.03 | 0.02 | 0.01 |
| hF2 | forzantes | 6.13 | 7.44 | 7.39 | 3.6 | 3.38 | 2.32 |
| hmF2 | Dst_prev | 0.85 | 0.06 | 1.12 | 0.46 | 0.01 | 0.51 |
| hmF2 | F107P_prev | -0.05 | -0.16 | 0.04 | -0.05 | -0.2 | -0.07 |
| hmF2 | Kp_prev | 14.79 | 14.88 | 15.11 | 6.79 | 7.34 | 7.75 |
| hmF2 | SN_prev | 0.14 | -0.01 | 0.04 | 0.07 | 0 | 0.05 |
| hmF2 | forzantes | 16.3 | 14.81 | 16.04 | 7.37 | 7.17 | 7.79 |

## Calma

| target | variable | 42 | 43 | 44 |
|---|---|---|---|---|
| foF2 | Dst_prev | -0 | 0.07 | 0.01 |
| foF2 | F107P_prev | 0.11 | 0.05 | 0.04 |
| foF2 | Kp_prev | 1.5 | 0.97 | 0.07 |
| foF2 | SN_prev | 0.03 | 0.16 | 0.04 |
| foF2 | forzantes | 1.6 | 1.16 | 0.27 |
| hF2 | Dst_prev | -0 | -0.02 | -0.05 |
| hF2 | F107P_prev | -0 | -0.02 | 0.06 |
| hF2 | Kp_prev | 0.64 | 0.24 | 0.4 |
| hF2 | SN_prev | -0.04 | -0.01 | 0.01 |
| hF2 | forzantes | 0.59 | 0.22 | 0.44 |
| hmF2 | Dst_prev | -0.03 | 0 | 0.05 |
| hmF2 | F107P_prev | 0.03 | 0.05 | 0.12 |
| hmF2 | Kp_prev | 1.02 | 1.03 | 0.6 |
| hmF2 | SN_prev | 0.01 | 0.02 | -0.01 |
| hmF2 | forzantes | 1.08 | 1.09 | 0.71 |