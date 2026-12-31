# Red amplia, validación cruzada por estaciones (foF2)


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

Grupos evaluados: ['A', 'B', 'C']; faltan: ninguno. Referencia de 3 estaciones: TFT_v5_Helio_LST_foF2_zs18.

## Agregados

| referencia | set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IRI | test | todas | A B C | 21 | 49982 | 0.58 | 0.85 | 31.45 | 30.59 | 32.31 | 0.71 | 27.21 | 71.98 | 16.03 | 0.58 | 0.71 | 18.36 | 17.82 | 18.86 |
| IRI | test | baja | A B C | 6 | 11248 | 0.88 | 1.18 | 25.35 | 24.21 | 26.58 | 1.06 | 22.57 | 67.65 | 5.36 | 0.88 | 1.12 | 21.13 | 20.21 | 22.12 |
| IRI | test | media | A B C | 15 | 38734 | 0.49 | 0.75 | 34.36 | 33.35 | 35.26 | 0.61 | 29.35 | 73.23 | 21.12 | 0.49 | 0.59 | 16.78 | 16.22 | 17.27 |
| IRI | test | no_vistas_18 | A B C | 18 | 39421 | 0.59 | 0.88 | 32.44 | 31.59 | 33.37 | 0.73 | 27.84 | 71.06 | 11.5 | 0.59 | 0.77 | 23.66 | 23.17 | 24.14 |
| IRI | test | no_vistas_18_baja | A B C | 5 | 8639 | 0.88 | 1.24 | 29.1 | 27.84 | 30.25 | 1.07 | 26.08 | 68.22 | -0.06 | 0.88 | 1.24 | 29.15 | 28.28 | 30 |
| IRI | test | no_vistas_18_media | A B C | 13 | 30782 | 0.51 | 0.77 | 34.03 | 33.01 | 35.05 | 0.64 | 28.65 | 71.86 | 17.03 | 0.51 | 0.64 | 20.49 | 19.94 | 21.05 |
| IRI | test_futuro | todas | A B C | 16 | 26102 | 0.73 | 1.2 | 39.59 | 38.49 | 40.72 | 0.88 | 35.44 | 68.69 | 24.06 | 0.73 | 0.91 | 20.46 | 19.87 | 21.08 |
| IRI | test_futuro | baja | A B C | 4 | 3832 | 1.13 | 1.69 | 33.23 | 31.63 | 34.86 | 1.41 | 28.46 | 63.35 | 13.29 | 1.13 | 1.47 | 23 | 21.48 | 24.38 |
| IRI | test_futuro | media | A B C | 12 | 22270 | 0.66 | 1.12 | 41.12 | 39.92 | 42.31 | 0.79 | 37.31 | 69.61 | 26.64 | 0.66 | 0.82 | 19.74 | 19.09 | 20.44 |
| IRI | test_futuro | no_vistas_18 | A B C | 13 | 20255 | 0.76 | 1.26 | 39.89 | 38.75 | 41.03 | 0.93 | 35.76 | 66.54 | 20.97 | 0.76 | 1 | 23.94 | 23.29 | 24.6 |
| IRI | test_futuro | no_vistas_18_baja | B C | 3 | 3147 | 1.15 | 1.8 | 35.78 | 34.15 | 37.23 | 1.44 | 31.04 | 63.08 | 11.73 | 1.15 | 1.59 | 27.25 | 25.92 | 28.45 |
| IRI | test_futuro | no_vistas_18_media | A B C | 10 | 17108 | 0.69 | 1.17 | 40.93 | 39.67 | 42.24 | 0.84 | 37.12 | 67.17 | 23.31 | 0.69 | 0.9 | 22.97 | 22.26 | 23.73 |

## Por estación (cada una evaluada como no vista)

| referencia | set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IRI | test | ASCE | C | 1 | 2184 | 0.88 | 1.26 | 30.24 | 28.54 | 31.83 | 1.03 | 26.76 | 65.56 | -5.06 | 0.88 | 1.32 | 33.6 | 32.16 | 35.02 |
| IRI | test | BOA_ | C | 1 | 1296 | 1.1 | 1.2 | 8.56 | 6.07 | 11.16 | 1.33 | 9.7 | 64.92 | -19.03 | 1.1 | 1.43 | 23.17 | 21.48 | 24.9 |
| IRI | test | CACH | C | 1 | 2038 | 0.81 | 1.13 | 28.39 | 25.7 | 31 | 0.95 | 25.15 | 51.88 | -7.92 | 0.81 | 1.22 | 33.65 | 32.16 | 35.21 |
| IRI | test | CHIL | C | 1 | 3737 | 0.41 | 0.64 | 35.19 | 33.41 | 36.96 | 0.51 | 30.85 | 76.33 | 23.31 | 0.41 | 0.49 | 15.5 | 14.4 | 16.55 |
| IRI | test | EGLI | B | 1 | 3089 | 0.49 | 0.76 | 36.23 | 34.46 | 37.97 | 0.58 | 33.15 | 72.51 | 27.56 | 0.49 | 0.55 | 11.97 | 10.85 | 13.04 |
| IRI | test | FORT | B | 1 | 2086 | 0.98 | 1.34 | 26.92 | 24.49 | 29.32 | 1.2 | 24.12 | 63.02 | 12.19 | 0.98 | 1.18 | 16.78 | 14.78 | 18.72 |
| IRI | test | GRAH | A | 1 | 4230 | 0.38 | 0.62 | 38.88 | 37.01 | 40.75 | 0.47 | 35.87 | 83.31 | 36.37 | 0.38 | 0.39 | 3.95 | 2.67 | 5.25 |
| IRI | test | GUAM | B | 1 | 1755 | 0.8 | 1.11 | 27.84 | 25.11 | 30.37 | 1.01 | 25.63 | 71.72 | -11.84 | 0.8 | 1.25 | 35.48 | 33.91 | 36.95 |
| IRI | test | HERM | B | 1 | 2766 | 0.34 | 0.56 | 38.8 | 36.81 | 40.72 | 0.42 | 35.26 | 77.9 | 32.16 | 0.34 | 0.38 | 9.79 | 8.46 | 11.13 |
| IRI | test | JEJU | A | 1 | 2078 | 0.56 | 1.05 | 47.13 | 45 | 49.31 | 0.71 | 41.14 | 73.36 | 27.33 | 0.56 | 0.77 | 27.25 | 25.45 | 29.12 |
| IRI | test | JICA | A | 1 | 2609 | 0.89 | 0.98 | 8.94 | 6.8 | 11.14 | 1.03 | 7.52 | 65.75 | 29.03 | 0.89 | 0.7 | -28.3 | -30.95 | -25.95 |
| IRI | test | KWAJ | A | 1 | 1318 | 0.62 | 1.25 | 50.4 | 48.31 | 52.63 | 0.76 | 45.98 | 79.47 | 16.89 | 0.62 | 1.04 | 40.32 | 38.34 | 42.27 |
| IRI | test | LEAR | C | 1 | 2388 | 0.49 | 0.9 | 45.57 | 43.45 | 47.57 | 0.59 | 41.52 | 72.16 | 31.38 | 0.49 | 0.62 | 20.68 | 18.75 | 22.4 |
| IRI | test | LOUI | C | 1 | 1485 | 0.43 | 0.71 | 39.05 | 35.67 | 42.13 | 0.53 | 34.56 | 79.01 | 34.58 | 0.43 | 0.46 | 6.84 | 4.51 | 9.03 |
| IRI | test | LUAL | B | 1 | 966 | 0.88 | 1.06 | 16.95 | 12.17 | 21.86 | 1.03 | 14.31 | 56.78 | -0.79 | 0.88 | 1.07 | 17.6 | 14.66 | 20.44 |
| IRI | test | MADI | A | 1 | 1482 | 0.45 | 0.61 | 26.91 | 23.82 | 29.85 | 0.57 | 26.29 | 79.12 | 10.56 | 0.45 | 0.55 | 18.28 | 16.38 | 20.07 |
| IRI | test | MILL | A | 1 | 3722 | 0.48 | 0.71 | 33.12 | 31.19 | 34.86 | 0.57 | 28.94 | 73.15 | 41.06 | 0.48 | 0.42 | -13.47 | -15.06 | -11.78 |
| IRI | test | MOSC | C | 1 | 2525 | 0.42 | 0.59 | 28.24 | 25.69 | 30.59 | 0.51 | 23.33 | 73.14 | 10.3 | 0.42 | 0.53 | 20 | 18.74 | 21.24 |
| IRI | test | NICO | A | 1 | 1636 | 0.55 | 0.83 | 33.52 | 31.03 | 36.16 | 0.68 | 28.61 | 66.29 | 22.2 | 0.55 | 0.65 | 14.56 | 12.16 | 16.86 |
| IRI | test | PORT | B | 1 | 3079 | 0.91 | 0.99 | 7.91 | 5.04 | 10.48 | 1.08 | 6.13 | 63.89 | -21.85 | 0.91 | 1.21 | 24.42 | 22.8 | 26.16 |
| IRI | test | PRUH | B | 1 | 3513 | 0.36 | 0.6 | 40.12 | 38.37 | 41.8 | 0.44 | 35.99 | 79 | 23.37 | 0.36 | 0.46 | 21.85 | 20.75 | 23.16 |
| IRI | test_futuro | ASCE | C | 1 | 2118 | 1.15 | 1.62 | 29.07 | 27.48 | 30.75 | 1.39 | 24.65 | 61.98 | -0.79 | 1.15 | 1.63 | 29.62 | 28.04 | 31.1 |
| IRI | test_futuro | BOA_ | C | 1 | 167 | 1.58 | 2.51 | 36.89 | 28.81 | 44.09 | 1.98 | 31.95 | 59.98 | 25.99 | 1.58 | 1.85 | 14.73 | 10.77 | 18.53 |
| IRI | test_futuro | CACH | C | 1 | 2399 | 0.9 | 1.56 | 42.07 | 39.94 | 43.98 | 1.1 | 37.74 | 51.66 | 15.24 | 0.9 | 1.32 | 31.66 | 30.12 | 33.16 |
| IRI | test_futuro | CHIL | C | 1 | 405 | 0.45 | 1.43 | 68.24 | 64.44 | 71.35 | 0.54 | 65.29 | 77.51 | 65.88 | 0.45 | 0.49 | 6.94 | 1.5 | 12.32 |
| IRI | test_futuro | EGLI | B | 1 | 2204 | 0.56 | 0.84 | 32.66 | 30.25 | 35.17 | 0.67 | 29.76 | 70.39 | 26.87 | 0.56 | 0.61 | 7.92 | 6.17 | 9.72 |
| IRI | test_futuro | FORT | B | 1 | 862 | 1.08 | 2.06 | 47.44 | 44.61 | 50.1 | 1.48 | 42.12 | 66.38 | 30.73 | 1.08 | 1.42 | 24.13 | 22.08 | 26.21 |
| IRI | test_futuro | GRAH | A | 1 | 2630 | 0.44 | 0.87 | 49.35 | 47.11 | 51.29 | 0.54 | 45.3 | 81.64 | 46.01 | 0.44 | 0.47 | 6.2 | 4.14 | 7.97 |
| IRI | test_futuro | HERM | B | 1 | 1022 | 0.4 | 0.84 | 52 | 48.79 | 55.18 | 0.5 | 47.58 | 75.74 | 45.61 | 0.4 | 0.46 | 11.73 | 9.33 | 13.92 |
| IRI | test_futuro | JEJU | A | 1 | 2596 | 0.73 | 1.22 | 40.11 | 37.39 | 42.56 | 0.88 | 36.77 | 66.49 | 17.19 | 0.73 | 1.01 | 27.67 | 25.74 | 29.48 |
| IRI | test_futuro | JICA | A | 1 | 685 | 1.01 | 1.16 | 13.33 | 8.78 | 17.32 | 1.27 | 11.04 | 64.55 | 25.47 | 1.01 | 0.86 | -16.29 | -20.54 | -11.94 |
| IRI | test_futuro | LEAR | C | 1 | 1372 | 0.57 | 1.14 | 50.54 | 47.68 | 53.08 | 0.68 | 46.43 | 68.9 | 35.57 | 0.57 | 0.74 | 23.24 | 20.78 | 25.46 |
| IRI | test_futuro | LOUI | C | 1 | 87 | 0.46 | 0.99 | 53.9 | 41.65 | 62.33 | 0.56 | 48.3 | 78.72 | 51.1 | 0.46 | 0.48 | 5.73 | -0.84 | 11.88 |
| IRI | test_futuro | LUAL | B | 1 | 2504 | 1.05 | 1.48 | 28.79 | 26.52 | 30.95 | 1.28 | 26.27 | 64.85 | 5.83 | 1.05 | 1.39 | 24.38 | 22.98 | 25.8 |
| IRI | test_futuro | MILL | A | 1 | 2532 | 0.61 | 0.96 | 36.22 | 33.88 | 38.32 | 0.74 | 31.41 | 73.61 | 41.6 | 0.61 | 0.56 | -9.22 | -11.41 | -7.27 |
| IRI | test_futuro | NICO | A | 1 | 1924 | 0.71 | 1.26 | 44.14 | 42.02 | 46.17 | 0.86 | 39.09 | 63.74 | 36.77 | 0.71 | 0.8 | 11.65 | 9.89 | 13.53 |
| IRI | test_futuro | PRUH | B | 1 | 2595 | 0.45 | 0.82 | 45.47 | 42.95 | 47.58 | 0.54 | 41.38 | 77.97 | 29.27 | 0.45 | 0.58 | 22.9 | 21.48 | 24.33 |
