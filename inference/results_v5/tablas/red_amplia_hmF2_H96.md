# Red amplia, validación cruzada por estaciones (hmF2_H96)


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
Solo pasos observados con IRI. Los grupos que falten se saltan y se declara en la salida.
Con --horizonte_tag _H96 (24 h) agrega, como lift_por_banda.csv: IC de la habilidad en RMSE estilo LIFT por bootstrap de
ventanas enteras agrupadas por día de origen, RMSE de LIFT por banda (Tabla 4) y RMSE estilo LIFT pareado contra el modelo de
3 estaciones de 24 h con su IC. En 6 h no hace nada de eso, así que la tabla de 6 h sale igual que en el commit 3af83ac.
Salida: results_v5/tablas/red_amplia_<T>.csv y .md (6 h) o red_amplia_<T>_H96.csv y .md (24 h)
Uso: python inference/scripts/red_amplia_v5.py --target hmF2 [--horizonte_tag ''|'_H96'] [--out_suffix '']

Grupos evaluados: ['A', 'B', 'C']; faltan: ninguno. Referencia de 3 estaciones: TFT_v5_Helio_LST_H96_hmF2_zs18.

## Agregados

| set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi | hab_RMSE_LIFT_lo | hab_RMSE_LIFT_hi | LIFT_RMSE | RMSE_LIFT_ref_3est | RMSE_LIFT_TFT_pareado | mejora_RMSE_LIFT_vs_3est_pct | mejora_RMSE_LIFT_lo | mejora_RMSE_LIFT_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | todas | A B C | 21 | 12321 | 19.58 | 27.75 | 29.45 | 28.81 | 30.08 | 26.07 | 24.88 | 75.68 | 19.87 | 19.58 | 22.24 | 11.96 | 11.56 | 12.33 | 24.37 | 25.45 | 21.81 | 29.05 | 26.07 | 10.28 | 9.92 | 10.66 |
| test | baja | A B C | 6 | 2736 | 26.86 | 35 | 23.26 | 22.38 | 24.14 | 34.69 | 20.84 | 70.19 | 2.5 | 26.86 | 34.12 | 21.3 | 20.39 | 22.17 | 20.09 | 21.63 | 26.47 | 43.01 | 34.69 | 19.34 | 18.36 | 20.29 |
| test | media | A B C | 15 | 9585 | 17.42 | 25.61 | 31.96 | 31.18 | 32.66 | 23.6 | 26.45 | 77.25 | 26.9 | 17.42 | 18.72 | 6.92 | 6.61 | 7.23 | 25.82 | 27.12 | 19.69 | 25.07 | 23.6 | 5.85 | 5.58 | 6.12 |
| test | no_vistas_18 | A B C | 18 | 9730 | 19.48 | 27.29 | 28.6 | 27.91 | 29.31 | 25.96 | 24.26 | 74.37 | 15.31 | 19.48 | 23.11 | 15.69 | 15.3 | 16.06 | 23.63 | 24.83 | 21.81 | 30.12 | 25.96 | 13.81 | 13.4 | 14.18 |
| test | no_vistas_18_baja | A B C | 5 | 2106 | 25.54 | 32.84 | 22.22 | 21.17 | 23.29 | 32.85 | 20.74 | 69.68 | -10.33 | 25.54 | 36.23 | 29.5 | 28.72 | 30.25 | 19.84 | 21.73 | 26.47 | 45.61 | 32.85 | 27.97 | 27.11 | 28.79 |
| test | no_vistas_18_media | A B C | 13 | 7624 | 17.72 | 25.67 | 30.97 | 30.21 | 31.71 | 24.05 | 25.5 | 75.66 | 24.85 | 17.72 | 19.29 | 8.15 | 7.81 | 8.49 | 24.81 | 26.17 | 19.69 | 25.84 | 24.05 | 6.9 | 6.59 | 7.2 |
| test_futuro | todas | A B C | 16 | 6483 | 20.38 | 30.12 | 32.33 | 31.33 | 33.28 | 26.85 | 27.46 | 73.5 |  |  |  |  |  |  | 26.49 | 28.38 | 21.81 |  |  |  |  |  |
| test_futuro | baja | A B C | 4 | 939 | 27.27 | 38.46 | 29.09 | 27.57 | 30.47 | 34.77 | 27.52 | 63.94 |  |  |  |  |  |  | 26.23 | 28.84 | 26.47 |  |  |  |  |  |
| test_futuro | media | A B C | 12 | 5544 | 19.3 | 28.82 | 33.01 | 31.99 | 34.02 | 25.51 | 27.45 | 75.12 |  |  |  |  |  |  | 26.38 | 28.45 | 19.69 |  |  |  |  |  |

## Por estación (cada una evaluada como no vista)

| set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi | hab_RMSE_LIFT_lo | hab_RMSE_LIFT_hi | LIFT_RMSE | RMSE_LIFT_ref_3est | RMSE_LIFT_TFT_pareado | mejora_RMSE_LIFT_vs_3est_pct | mejora_RMSE_LIFT_lo | mejora_RMSE_LIFT_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | ASCE | C | 1 | 535 | 25.11 | 26.72 | 6 | 4.05 | 8.15 | 31.31 | 7.77 | 65.23 | 1.82 | 25.11 | 26.23 | 4.26 | 2.79 | 5.86 | 5.99 | 9.53 |  | 34.02 | 31.31 | 7.98 | 6.53 | 9.45 |
| test | BOA_ | C | 1 | 314 | 25.69 | 37.44 | 31.36 | 29.68 | 32.86 | 33.56 | 29.27 | 72.87 | -9.84 | 25.69 | 41.12 | 37.51 | 36.04 | 39.07 | 27.66 | 30.76 |  | 50.36 | 33.56 | 33.36 | 31.48 | 35.2 |
| test | CACH | C | 1 | 503 | 22.34 | 31.17 | 28.32 | 26.73 | 29.65 | 29.7 | 24.15 | 69.56 | 18.74 | 22.34 | 25.32 | 11.78 | 10.55 | 12.95 | 22.79 | 25.36 |  | 33.35 | 29.7 | 10.94 | 9.83 | 12.07 |
| test | CHIL | C | 1 | 933 | 17.73 | 25.88 | 31.49 | 30.31 | 32.64 | 23.69 | 26 | 75.81 | 27.35 | 17.73 | 18.8 | 5.71 | 5.07 | 6.34 | 24.73 | 27.2 |  | 25.03 | 23.69 | 5.33 | 4.69 | 5.98 |
| test | EGLI | B | 1 | 765 | 17.13 | 23.87 | 28.26 | 27.11 | 29.38 | 22.69 | 25.05 | 75.7 | 21.75 | 17.13 | 18.68 | 8.32 | 7.63 | 9.01 | 23.93 | 26.09 |  | 24.3 | 22.69 | 6.61 | 5.98 | 7.23 |
| test | FORT | B | 1 | 507 | 27.48 | 34.03 | 19.24 | 17.9 | 20.42 | 35.68 | 18.73 | 65.92 | -7.9 | 27.48 | 36.72 | 25.15 | 23.29 | 26.85 | 17.42 | 19.91 |  | 48.27 | 35.68 | 26.08 | 23.88 | 28.15 |
| test | GRAH | A | 1 | 1049 | 15.55 | 25.49 | 38.99 | 37.73 | 40.14 | 20.96 | 31.86 | 82.78 | 37.55 | 15.55 | 15.92 | 2.31 | 1.63 | 2.98 | 30.61 | 33.11 |  | 21.27 | 20.96 | 1.46 | 0.76 | 2.12 |
| test | GUAM | B | 1 | 423 | 22.53 | 35.42 | 36.38 | 34.07 | 38.53 | 28.64 | 33.19 | 73.21 | -9.54 | 22.53 | 38.79 | 41.92 | 40.32 | 43.62 | 31.12 | 35.19 |  | 47.17 | 28.64 | 39.28 | 37.59 | 40.99 |
| test | HERM | B | 1 | 690 | 14.35 | 25.24 | 43.12 | 41.9 | 44.49 | 18.97 | 36.36 | 76.25 | 40.53 | 14.35 | 15.01 | 4.36 | 3.65 | 5.07 | 35.09 | 37.68 |  | 19.72 | 18.97 | 3.82 | 3.17 | 4.45 |
| test | JEJU | A | 1 | 519 | 18.78 | 22.8 | 17.65 | 16.33 | 18.95 | 26.48 | 10.7 | 80.4 | 15.51 | 18.78 | 19.27 | 2.53 | 1.4 | 3.72 | 9.46 | 11.92 |  | 26.93 | 26.48 | 1.69 | 0.64 | 2.73 |
| test | JICA | A | 1 | 630 | 31.43 | 42.51 | 26.06 | 24.74 | 27.46 | 40.84 | 21.08 | 71.9 | 37 | 31.43 | 26.78 | -17.37 | -19.58 | -15.03 | 19.57 | 22.53 |  | 34.31 | 40.84 | -19.03 | -21.24 | -16.73 |
| test | KWAJ | A | 1 | 327 | 26.68 | 33.37 | 20.04 | 17.19 | 22.77 | 35.75 | 15.52 | 75.18 | -30.76 | 26.68 | 43.64 | 38.85 | 37.52 | 40.25 | 13.22 | 17.58 |  | 53.85 | 35.75 | 33.62 | 32.26 | 35 |
| test | LEAR | C | 1 | 594 | 18.7 | 24.79 | 24.56 | 23.12 | 26.04 | 24.46 | 19.78 | 73.72 | 15.52 | 18.7 | 20.95 | 10.7 | 9.72 | 11.68 | 18.54 | 21.08 |  | 27.27 | 24.46 | 10.27 | 9.48 | 11.09 |
| test | LOUI | C | 1 | 365 | 14.94 | 27.67 | 45.98 | 44.12 | 47.81 | 19.99 | 43.42 | 77.83 | 43.9 | 14.94 | 15.52 | 3.7 | 1.99 | 5.25 | 41.36 | 45.26 |  | 20.66 | 19.99 | 3.22 | 2 | 4.41 |
| test | LUAL | B | 1 | 235 | 24.8 | 31.94 | 22.35 | 19.76 | 24.8 | 31.77 | 20.2 | 68.88 | -1.8 | 24.8 | 32.52 | 23.73 | 21.96 | 25.46 | 17.45 | 22.77 |  | 40.57 | 31.77 | 21.69 | 19.94 | 23.39 |
| test | MADI | A | 1 | 360 | 18.16 | 31.6 | 42.52 | 40.2 | 44.9 | 25.98 | 38.18 | 80.74 | 34.57 | 18.16 | 20.68 | 12.16 | 10.74 | 13.49 | 35.85 | 40.4 |  | 28.73 | 25.98 | 9.56 | 8.21 | 10.83 |
| test | MILL | A | 1 | 912 | 17.04 | 25.22 | 32.43 | 31.25 | 33.7 | 22.89 | 28.47 | 84.17 | 31.97 | 17.04 | 17.16 | 0.67 | -0.08 | 1.46 | 27.13 | 29.7 |  | 23.04 | 22.89 | 0.64 | 0.05 | 1.32 |
| test | MOSC | C | 1 | 619 | 14.05 | 26.41 | 46.79 | 45.46 | 47.94 | 18.58 | 41.06 | 81.61 | 41.52 | 14.05 | 15.44 | 9.01 | 8.08 | 9.96 | 39.8 | 42.29 |  | 20.02 | 18.58 | 7.22 | 6.35 | 8.09 |
| test | NICO | A | 1 | 401 | 18.94 | 26.58 | 28.73 | 27.01 | 30.5 | 24.77 | 25.41 | 70.01 | 26.93 | 18.94 | 19.42 | 2.47 | 1.36 | 3.7 | 23.78 | 27 |  | 25.24 | 24.77 | 1.85 | 0.83 | 2.89 |
| test | PORT | B | 1 | 768 | 24.92 | 26.19 | 4.84 | 2.95 | 6.94 | 31.86 | 4.8 | 74.69 | 0.01 | 24.92 | 26.19 | 4.83 | 3.72 | 5.92 | 3.19 | 6.37 |  | 33.19 | 31.86 | 4 | 2.95 | 5.01 |
| test | PRUH | B | 1 | 872 | 14.86 | 21.51 | 30.9 | 29.47 | 32.27 | 20.18 | 24.94 | 75.06 | 23.73 | 14.86 | 16.4 | 9.4 | 8.64 | 10.24 | 23.72 | 26.17 |  | 21.86 | 20.18 | 7.68 | 7 | 8.42 |
| test_futuro | ASCE | C | 1 | 520 | 28.04 | 37.15 | 24.52 | 22.51 | 26.28 | 35.39 | 23.87 | 58.58 |  |  |  |  |  |  | 22.19 | 25.47 |  |  |  |  |  |  |
| test_futuro | BOA_ | C | 1 | 41 | 26.11 | 57.99 | 54.97 | 51.27 | 58.46 | 32.97 | 51.29 | 71.23 |  |  |  |  |  |  | 47.66 | 54.43 |  |  |  |  |  |  |
| test_futuro | CACH | C | 1 | 597 | 23.19 | 34.31 | 32.41 | 30.77 | 33.94 | 29.98 | 31.68 | 68.09 |  |  |  |  |  |  | 30.11 | 33.11 |  |  |  |  |  |  |
| test_futuro | CHIL | C | 1 | 96 | 24.08 | 57.53 | 58.16 | 53.68 | 62.22 | 28.98 | 55.36 | 67.32 |  |  |  |  |  |  | 51.6 | 58.92 |  |  |  |  |  |  |
| test_futuro | EGLI | B | 1 | 547 | 16.39 | 24.84 | 34.03 | 32.35 | 35.49 | 21.68 | 27.94 | 78.8 |  |  |  |  |  |  | 26.37 | 29.55 |  |  |  |  |  |  |
| test_futuro | FORT | B | 1 | 213 | 26.48 | 36.56 | 27.57 | 25.72 | 29.45 | 33.42 | 27.68 | 64.45 |  |  |  |  |  |  | 26.03 | 29.34 |  |  |  |  |  |  |
| test_futuro | GRAH | A | 1 | 665 | 17.37 | 27.34 | 36.48 | 35.13 | 37.73 | 23.18 | 29.87 | 79.86 |  |  |  |  |  |  | 28.35 | 31.36 |  |  |  |  |  |  |
| test_futuro | HERM | B | 1 | 254 | 15.99 | 26.87 | 40.5 | 38.51 | 42.45 | 21.38 | 32.92 | 75.17 |  |  |  |  |  |  | 31.01 | 34.94 |  |  |  |  |  |  |
| test_futuro | JEJU | A | 1 | 654 | 18.79 | 24.62 | 23.7 | 22.1 | 25.36 | 25.52 | 16.26 | 79.49 |  |  |  |  |  |  | 14.84 | 17.65 |  |  |  |  |  |  |
| test_futuro | JICA | A | 1 | 165 | 26.18 | 40.35 | 35.1 | 32.59 | 37.34 | 35.03 | 30.01 | 78.39 |  |  |  |  |  |  | 27.45 | 32.52 |  |  |  |  |  |  |
| test_futuro | LEAR | C | 1 | 339 | 17.48 | 26.61 | 34.32 | 32.14 | 36.3 | 23.05 | 27.49 | 75.7 |  |  |  |  |  |  | 25.36 | 29.67 |  |  |  |  |  |  |
| test_futuro | LOUI | C | 1 | 21 | 16.22 | 25.82 | 37.18 | 33.88 | 40.7 | 20.52 | 34.78 | 72.2 |  |  |  |  |  |  | 30.71 | 39.24 |  |  |  |  |  |  |
| test_futuro | LUAL | B | 1 | 621 | 24.97 | 35.29 | 29.25 | 27.79 | 30.66 | 32.67 | 23.38 | 70.24 |  |  |  |  |  |  | 21.98 | 24.65 |  |  |  |  |  |  |
| test_futuro | MILL | A | 1 | 630 | 18.45 | 26.13 | 29.4 | 27.42 | 31.2 | 25.11 | 22.37 | 80.13 |  |  |  |  |  |  | 20.51 | 24.09 |  |  |  |  |  |  |
| test_futuro | NICO | A | 1 | 479 | 19.62 | 36.3 | 45.94 | 44.73 | 47.11 | 25.56 | 39.12 | 72.2 |  |  |  |  |  |  | 37.71 | 40.32 |  |  |  |  |  |  |
| test_futuro | PRUH | B | 1 | 641 | 17.21 | 22.05 | 21.93 | 20.2 | 23.69 | 23.01 | 16.33 | 72.03 |  |  |  |  |  |  | 14.75 | 17.87 |  |  |  |  |  |  |
