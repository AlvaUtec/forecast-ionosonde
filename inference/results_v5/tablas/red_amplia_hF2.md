# Red amplia, validación cruzada por estaciones (hF2)


red_amplia_v5.py (E25, 28-nov): consolida la validación cruzada por estaciones de la red amplia.

Tres modelos TFT_v5_Helio_LST_<T>_cv{A,B,C}, cada uno entrenado con 14 estaciones y evaluado con --zero_shot_all en las 7
que no vio (eval/<modelo>_cv21/predicciones.parquet). Se juntan las filas zero-shot de los tres: cada una de las 21 estaciones
queda evaluada una vez como no vista. Por set (test = bloques 2000 a 2023; test_futuro = 2024 a 2025), en todas, por banda de
latitud geomagnética (|QD| < 20 baja, 20 a 60 media, como la Tabla 4 de LIFT) y por estación: MAE del TFT y de IRI, habilidad
100·(1 − TFT/IRI) en MAE con IC 95 % por bootstrap de días, RMSE estilo LIFT (media del RMSE por ventana), PICP80 por ventana,
y la comparación pareada con el modelo de 3 estaciones con hora local (--ref, sus filas zero-shot o de entrenamiento en las
mismas ventanas y pasos): mejora % del MAE de la red amplia sobre el de 3 estaciones, con IC por días.
Ámbito no_vistas_18 (y _baja, _media): solo las estaciones que tampoco vio el modelo de 3 estaciones (las 18 fuera de
MILL, JICA y GRAH; en 2024 a 2025, las que tengan datos), filas pareadas, con MAE de ambos modelos, mejora % e IC por días.
Solo pasos observados con la referencia externa: IRI en foF2 y hmF2; climatología de la estación en h'F2, que IRI no modela (--externa). Los grupos que falten se saltan y se declara en la salida.
Con --horizonte_tag _H96 (24 h) agrega, como lift_por_banda.csv: IC de la habilidad en RMSE estilo LIFT por bootstrap de
ventanas enteras agrupadas por día de origen, RMSE de LIFT por banda (Tabla 4) y RMSE estilo LIFT pareado contra el modelo de
3 estaciones de 24 h con su IC. En 6 h no hace nada de eso, así que la tabla de 6 h sale igual que en el commit 3af83ac.
Salida: results_v5/tablas/red_amplia_<T>.csv y .md (6 h) o red_amplia_<T>_H96.csv y .md (24 h)
Uso: python inference/scripts/red_amplia_v5.py --target hmF2 [--horizonte_tag ''|'_H96'] [--out_suffix '']

Grupos evaluados: ['A', 'B', 'C']; faltan: ninguno. Referencia de 3 estaciones: TFT_v5_Helio_LST_hF2_zs18.

## Agregados

| referencia | set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_Clim | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Clim | test | todas | A B C | 21 | 50090 | 24.04 | 27.7 | 13.2 | 12.77 | 13.64 | 33.2 | 6.99 | 74.59 | 6.73 | 24.04 | 25.84 | 6.94 | 6.57 | 7.29 |
| Clim | test | baja | A B C | 6 | 11242 | 30.24 | 35.47 | 14.75 | 13.82 | 15.54 | 40.41 | 7.53 | 72.22 | 7.36 | 30.24 | 32.86 | 7.97 | 7.14 | 8.8 |
| Clim | test | media | A B C | 15 | 38848 | 22.18 | 25.36 | 12.55 | 12.08 | 13.03 | 31.11 | 6.78 | 75.27 | 6.46 | 22.18 | 23.73 | 6.51 | 6.19 | 6.87 |
| Clim | test | no_vistas_18 | A B C | 18 | 39517 | 24.21 | 27.65 | 12.42 | 11.9 | 12.86 | 33.54 | 6 | 74.22 | 2.7 | 24.21 | 26.9 | 9.99 | 9.56 | 10.37 |
| Clim | test | no_vistas_18_baja | A B C | 5 | 8637 | 29.54 | 34.58 | 14.58 | 13.69 | 15.43 | 40.15 | 6.59 | 72.52 | 0.25 | 29.54 | 34.49 | 14.36 | 13.54 | 15.17 |
| Clim | test | no_vistas_18_media | A B C | 13 | 30880 | 22.64 | 25.6 | 11.55 | 11.02 | 12.02 | 31.69 | 5.79 | 74.7 | 3.67 | 22.64 | 24.66 | 8.18 | 7.81 | 8.58 |
| Clim | test_futuro | todas | A B C | 16 | 26095 | 23.43 | 28.55 | 17.91 | 17.27 | 18.52 | 31.63 | 11.91 | 73.24 | 8.29 | 23.43 | 26.18 | 10.49 | 10.04 | 10.96 |
| Clim | test_futuro | baja | A B C | 4 | 3793 | 25.42 | 30.59 | 16.91 | 15.67 | 18.2 | 34.29 | 11.29 | 70.91 | -2.3 | 25.42 | 31.3 | 18.78 | 17.7 | 19.71 |
| Clim | test_futuro | media | A B C | 12 | 22302 | 23.12 | 28.23 | 18.08 | 17.38 | 18.84 | 31.18 | 12.02 | 73.63 | 10.1 | 23.12 | 25.38 | 8.88 | 8.45 | 9.31 |
| Clim | test_futuro | no_vistas_18 | A B C | 13 | 20260 | 24.18 | 29.74 | 18.7 | 17.98 | 19.36 | 32.56 | 12.4 | 72.28 | 7.13 | 24.18 | 27.62 | 12.46 | 11.97 | 12.97 |
| Clim | test_futuro | no_vistas_18_baja | B C | 3 | 3135 | 25.28 | 31.4 | 19.51 | 18.04 | 21.13 | 33.73 | 14.13 | 70.05 | -4.94 | 25.28 | 32.95 | 23.3 | 22.36 | 24.13 |
| Clim | test_futuro | no_vistas_18_media | A B C | 10 | 17125 | 24 | 29.47 | 18.56 | 17.81 | 19.38 | 32.35 | 12.06 | 72.68 | 9.25 | 24 | 26.74 | 10.26 | 9.77 | 10.76 |

## Por estación (cada una evaluada como no vista)

| referencia | set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_Clim | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Clim | test | ASCE | C | 1 | 2182 | 26.04 | 32.14 | 18.98 | 17.31 | 20.72 | 35.66 | 9.2 | 74.99 | -1.35 | 26.04 | 32.57 | 20.06 | 18.66 | 21.43 |
| Clim | test | BOA_ | C | 1 | 1296 | 31.79 | 34.66 | 8.3 | 6.06 | 10.51 | 43.88 | 0.45 | 73.09 | -8.2 | 31.79 | 37.5 | 15.25 | 13.58 | 16.85 |
| Clim | test | CACH | C | 1 | 2049 | 25.61 | 28.37 | 9.75 | 8.5 | 10.98 | 33.99 | 4.23 | 72.05 | -15.69 | 25.61 | 32.82 | 21.99 | 20.5 | 23.44 |
| Clim | test | CHIL | C | 1 | 3761 | 15.98 | 20.02 | 20.19 | 19.13 | 21.34 | 22.07 | 14.75 | 78.95 | 13.24 | 15.98 | 17.37 | 8.01 | 7.33 | 8.73 |
| Clim | test | EGLI | B | 1 | 3076 | 19.93 | 22.43 | 11.17 | 10.04 | 12.26 | 27.85 | 5.72 | 74.54 | 6.68 | 19.93 | 20.93 | 4.81 | 4.15 | 5.47 |
| Clim | test | FORT | B | 1 | 2086 | 29.58 | 33.95 | 12.89 | 11.08 | 14.66 | 39.59 | 6.71 | 64.23 | 0.24 | 29.58 | 33.87 | 12.68 | 11.05 | 14.29 |
| Clim | test | GRAH | A | 1 | 4260 | 20.28 | 23.81 | 14.81 | 13.88 | 15.71 | 28.03 | 9.76 | 78.36 | 14.85 | 20.28 | 20.27 | -0.05 | -0.67 | 0.59 |
| Clim | test | GUAM | B | 1 | 1755 | 32.45 | 39.82 | 18.51 | 16.31 | 20.49 | 42.98 | 9.37 | 77.96 | 6.47 | 32.45 | 37.24 | 12.88 | 11.06 | 14.71 |
| Clim | test | HERM | B | 1 | 2766 | 22.42 | 26.1 | 14.09 | 12.74 | 15.45 | 30.59 | 6.18 | 80.21 | 8.89 | 22.42 | 23.78 | 5.71 | 4.91 | 6.54 |
| Clim | test | JEJU | A | 1 | 2086 | 25.3 | 25.47 | 0.63 | -0.68 | 1.92 | 34.9 | -2 | 63.79 | 2.11 | 25.3 | 24.93 | -1.51 | -2.73 | -0.25 |
| Clim | test | JICA | A | 1 | 2605 | 32.66 | 38.55 | 15.27 | 12.97 | 17.44 | 41.28 | 10.45 | 71.26 | 29.42 | 32.66 | 27.21 | -20.04 | -22.92 | -17.11 |
| Clim | test | KWAJ | A | 1 | 1318 | 29.37 | 33 | 11.01 | 9.28 | 12.61 | 41.02 | 4.55 | 73.73 | 1.91 | 29.37 | 32.37 | 9.27 | 7.55 | 10.78 |
| Clim | test | LEAR | C | 1 | 2402 | 24.31 | 26.56 | 8.47 | 7.07 | 9.86 | 32.11 | 3.11 | 74.57 | 2.37 | 24.31 | 25.93 | 6.25 | 5.34 | 7.17 |
| Clim | test | LOUI | C | 1 | 1487 | 21.15 | 25.24 | 16.21 | 14.69 | 17.87 | 29.55 | 12.79 | 78.24 | 14.23 | 21.15 | 21.65 | 2.3 | 1.23 | 3.3 |
| Clim | test | LUAL | B | 1 | 966 | 38.54 | 42.17 | 8.59 | 6.23 | 11.03 | 50.14 | 1.12 | 70.91 | 1.27 | 38.54 | 41.63 | 7.42 | 5.71 | 9.11 |
| Clim | test | MADI | A | 1 | 1506 | 26.12 | 30.68 | 14.85 | 12.56 | 16.78 | 39.97 | 11.93 | 74.32 | 14.77 | 26.12 | 26.15 | 0.09 | -2.36 | 2.57 |
| Clim | test | MILL | A | 1 | 3708 | 20.62 | 25.17 | 18.06 | 17.01 | 19.11 | 29.8 | 11.81 | 76.47 | 19.89 | 20.62 | 20.16 | -2.29 | -3.09 | -1.42 |
| Clim | test | MOSC | C | 1 | 2525 | 20.07 | 24.37 | 17.62 | 16.21 | 19.02 | 30.24 | 10.06 | 80.84 | 12.6 | 20.07 | 21.3 | 5.75 | 4.75 | 6.59 |
| Clim | test | NICO | A | 1 | 1637 | 26.79 | 29.29 | 8.53 | 6.47 | 10.66 | 37.16 | 1.12 | 65.56 | 10.27 | 26.79 | 26.28 | -1.94 | -2.97 | -0.96 |
| Clim | test | PORT | B | 1 | 3092 | 28.56 | 28.37 | -0.67 | -1.75 | 0.32 | 36.7 | -2.45 | 70.73 | -38.12 | 28.56 | 39.18 | 27.11 | 25.79 | 28.43 |
| Clim | test | PRUH | B | 1 | 3527 | 20.29 | 23.82 | 14.84 | 13.76 | 15.96 | 29.07 | 8.26 | 77.08 | 10.14 | 20.29 | 21.41 | 5.24 | 4.38 | 6.06 |
| Clim | test_futuro | ASCE | C | 1 | 2106 | 26.62 | 34.09 | 21.92 | 20.03 | 23.63 | 34.9 | 15.37 | 70.66 | -2.79 | 26.62 | 35.04 | 24.03 | 23.05 | 24.97 |
| Clim | test_futuro | BOA_ | C | 1 | 167 | 24.32 | 27.32 | 10.96 | 7.32 | 14.38 | 33.64 | 5.21 | 76.94 | -24.64 | 24.32 | 34.05 | 28.56 | 25.84 | 31.66 |
| Clim | test_futuro | CACH | C | 1 | 2399 | 24.63 | 33.42 | 26.32 | 24.5 | 28.09 | 32.79 | 18.43 | 71.26 | -4.05 | 24.63 | 34.77 | 29.19 | 28.07 | 30.36 |
| Clim | test_futuro | CHIL | C | 1 | 397 | 23.3 | 30.59 | 23.84 | 20.92 | 26.59 | 30.12 | 21.03 | 75.38 | 15.51 | 23.3 | 25.85 | 9.86 | 6.93 | 12.46 |
| Clim | test_futuro | EGLI | B | 1 | 2196 | 19.49 | 23.02 | 15.31 | 13.5 | 16.99 | 27.04 | 10.28 | 78.37 | 9.18 | 19.49 | 20.91 | 6.75 | 5.85 | 7.59 |
| Clim | test_futuro | FORT | B | 1 | 862 | 22.44 | 26.13 | 14.12 | 11.87 | 16.43 | 30.9 | 12.33 | 67.21 | -7.44 | 22.44 | 28.07 | 20.06 | 18.15 | 21.79 |
| Clim | test_futuro | GRAH | A | 1 | 2659 | 19.53 | 23.95 | 18.44 | 17.28 | 19.47 | 26.65 | 14.67 | 77.38 | 16.53 | 19.53 | 19.99 | 2.29 | 1.09 | 3.46 |
| Clim | test_futuro | HERM | B | 1 | 1028 | 19.19 | 29.66 | 35.31 | 32.66 | 37.99 | 26.65 | 28.21 | 79.8 | 27.82 | 19.19 | 21.41 | 10.38 | 8.17 | 12.42 |
| Clim | test_futuro | JEJU | A | 1 | 2623 | 24.12 | 24.51 | 1.61 | -0.08 | 3.3 | 33.01 | -3.37 | 67.63 | 2.72 | 24.12 | 23.84 | -1.14 | -1.95 | -0.41 |
| Clim | test_futuro | JICA | A | 1 | 658 | 26.17 | 26.39 | 0.83 | -1.54 | 3.25 | 36.92 | -3.64 | 75.03 | 14.08 | 26.17 | 22.68 | -15.42 | -19.08 | -11.68 |
| Clim | test_futuro | LEAR | C | 1 | 1372 | 23.44 | 36.4 | 35.62 | 34.28 | 36.93 | 30.77 | 29.09 | 71.38 | 29.28 | 23.44 | 25.74 | 8.96 | 7.52 | 10.46 |
| Clim | test_futuro | LOUI | C | 1 | 87 | 26.3 | 33.44 | 21.34 | 17.28 | 25.12 | 34.8 | 18.43 | 76.74 | 16.17 | 26.3 | 28.03 | 6.17 | -0.83 | 12.13 |
| Clim | test_futuro | LUAL | B | 1 | 2504 | 27.01 | 31.51 | 14.29 | 13.07 | 15.45 | 36.16 | 7.33 | 72.4 | 2.82 | 27.01 | 30.62 | 11.8 | 10.73 | 12.84 |
| Clim | test_futuro | MILL | A | 1 | 2518 | 19.7 | 22.64 | 13 | 11.83 | 14.12 | 28.03 | 8.87 | 76.12 | 12.33 | 19.7 | 19.85 | 0.76 | -0.24 | 1.78 |
| Clim | test_futuro | NICO | A | 1 | 1924 | 25.74 | 28.37 | 9.28 | 7.7 | 10.83 | 33.74 | 5.26 | 66.98 | 7.24 | 25.74 | 26.32 | 2.21 | 0.97 | 3.45 |
| Clim | test_futuro | PRUH | B | 1 | 2595 | 24.88 | 30.32 | 17.94 | 16.5 | 19.45 | 34.4 | 11.43 | 76.13 | 14.74 | 24.88 | 25.85 | 3.75 | 2.71 | 4.69 |
