# Red amplia, validación cruzada por estaciones (hmF2)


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
Salida: results_v5/tablas/red_amplia[<sufijo>].csv y .md
Uso: python inference/scripts/red_amplia_v5.py --target hmF2 [--horizonte_tag ''|'_H96'] [--out_suffix '']

Grupos evaluados: ['A', 'B', 'C']; faltan: ninguno. Referencia de 3 estaciones: TFT_v5_Helio_LST_hmF2_zs18.

## Agregados

| set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | todas | A B C | 21 | 50117 | 18.63 | 27.8 | 33.01 | 32.43 | 33.57 | 23.82 | 28.68 | 75.8 | 20.87 | 18.63 | 22 | 15.34 | 14.9 | 15.75 |
| test | baja | A B C | 6 | 11230 | 24.8 | 35.04 | 29.23 | 28.5 | 29.93 | 30.66 | 26.27 | 72.47 | 4.08 | 24.8 | 33.61 | 26.22 | 25.38 | 26.99 |
| test | media | A B C | 15 | 38887 | 16.78 | 25.64 | 34.55 | 33.89 | 35.12 | 21.84 | 29.61 | 76.76 | 27.74 | 16.78 | 18.52 | 9.43 | 9.08 | 9.81 |
| test | no_vistas_18 | A B C | 18 | 39544 | 18.52 | 27.33 | 32.24 | 31.61 | 32.83 | 23.82 | 28.01 | 75.26 | 15.47 | 18.52 | 23.1 | 19.84 | 19.39 | 20.25 |
| test | no_vistas_18_baja | A B C | 5 | 8625 | 23.58 | 32.83 | 28.18 | 27.35 | 29.01 | 29.44 | 25.38 | 72.99 | -9.47 | 23.58 | 35.94 | 34.4 | 33.77 | 35.08 |
| test | no_vistas_18_media | A B C | 13 | 30919 | 17.03 | 25.71 | 33.77 | 33.13 | 34.46 | 22.25 | 28.93 | 75.89 | 24.84 | 17.03 | 19.32 | 11.87 | 11.48 | 12.29 |
| test_futuro | todas | A B C | 16 | 26161 | 19.14 | 30.14 | 36.49 | 35.55 | 37.45 | 24.29 | 31.93 | 73.48 | 22.34 | 19.14 | 23.41 | 18.21 | 17.56 | 18.82 |
| test_futuro | baja | A B C | 4 | 3806 | 24.08 | 38.49 | 37.43 | 36.14 | 38.54 | 30.83 | 33.61 | 70.92 | 10.92 | 24.08 | 34.28 | 29.75 | 28.56 | 30.94 |
| test_futuro | media | A B C | 12 | 22355 | 18.36 | 28.83 | 36.29 | 35.36 | 37.29 | 23.17 | 31.54 | 73.92 | 24.75 | 18.36 | 21.69 | 15.34 | 14.77 | 15.9 |
| test_futuro | no_vistas_18 | A B C | 13 | 20286 | 19.51 | 30.6 | 36.24 | 35.35 | 37.16 | 24.74 | 31.99 | 72.22 | 19.12 | 19.51 | 24.75 | 21.17 | 20.54 | 21.81 |
| test_futuro | no_vistas_18_baja | B C | 3 | 3135 | 24.06 | 38.12 | 36.9 | 35.5 | 38.36 | 30.64 | 33.95 | 69.46 | 4.99 | 24.06 | 36.22 | 33.58 | 32.41 | 34.63 |
| test_futuro | no_vistas_18_media | A B C | 10 | 17151 | 18.76 | 29.36 | 36.1 | 35.15 | 37.06 | 23.66 | 31.51 | 72.73 | 22.14 | 18.76 | 22.86 | 17.93 | 17.34 | 18.62 |

## Por estación (cada una evaluada como no vista)

| set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | MAE_TFT_pareado | MAE_ref_3est | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | ASCE | C | 1 | 2184 | 20.09 | 26.66 | 24.64 | 23.03 | 26.34 | 24.97 | 23.03 | 75.19 | -14.77 | 20.09 | 30.6 | 34.34 | 33.01 | 35.69 |
| test | BOA_ | C | 1 | 1296 | 25.38 | 37.57 | 32.46 | 30.96 | 33.89 | 31.97 | 29.7 | 65.91 | -11.29 | 25.38 | 41.81 | 39.31 | 37.89 | 40.57 |
| test | CACH | C | 1 | 2049 | 22.2 | 31.14 | 28.73 | 27.23 | 30.09 | 28.36 | 24.44 | 71.09 | -3.55 | 22.2 | 32.25 | 31.17 | 29.81 | 32.5 |
| test | CHIL | C | 1 | 3774 | 16.98 | 25.91 | 34.48 | 33.35 | 35.71 | 21.91 | 29.73 | 75.2 | 29.71 | 16.98 | 18.21 | 6.79 | 6.12 | 7.45 |
| test | EGLI | B | 1 | 3089 | 16.38 | 23.93 | 31.54 | 30.52 | 32.57 | 21 | 27.69 | 77.04 | 25.99 | 16.38 | 17.71 | 7.5 | 6.82 | 8.17 |
| test | FORT | B | 1 | 2086 | 27.99 | 33.79 | 17.17 | 15.69 | 18.71 | 34.57 | 16.18 | 68.11 | -1.32 | 27.99 | 34.23 | 18.24 | 16.73 | 19.73 |
| test | GRAH | A | 1 | 4260 | 15 | 25.48 | 41.14 | 40.02 | 42.25 | 19.11 | 35.4 | 79.82 | 41.58 | 15 | 14.89 | -0.75 | -1.54 | 0 |
| test | GUAM | B | 1 | 1741 | 20.58 | 35.51 | 42.06 | 40.08 | 43.97 | 25.73 | 36.98 | 78.84 | -2.49 | 20.58 | 36.4 | 43.47 | 42 | 44.97 |
| test | HERM | B | 1 | 2766 | 13.98 | 25.25 | 44.64 | 43.42 | 45.92 | 17.82 | 38.59 | 76.68 | 43.29 | 13.98 | 14.32 | 2.38 | 1.75 | 3.02 |
| test | JEJU | A | 1 | 2100 | 17.34 | 22.86 | 24.14 | 22.95 | 25.38 | 22.85 | 19.78 | 73.75 | 19.24 | 17.34 | 18.46 | 6.08 | 5.2 | 7.06 |
| test | JICA | A | 1 | 2605 | 29.02 | 42.69 | 32.02 | 30.98 | 33.06 | 34.69 | 28.64 | 70.75 | 40.1 | 29.02 | 25.57 | -13.49 | -15.45 | -11.5 |
| test | KWAJ | A | 1 | 1318 | 24.14 | 33.41 | 27.75 | 25.95 | 29.7 | 31.14 | 23.14 | 76.27 | -22.67 | 24.14 | 40.98 | 41.1 | 39.55 | 42.51 |
| test | LEAR | C | 1 | 2402 | 18.29 | 24.79 | 26.24 | 24.8 | 27.71 | 23.21 | 22.03 | 71.67 | 18.05 | 18.29 | 20.32 | 9.99 | 9.11 | 10.88 |
| test | LOUI | C | 1 | 1487 | 13.84 | 27.71 | 50.07 | 48.3 | 51.89 | 17.94 | 47.94 | 76.27 | 47 | 13.84 | 14.69 | 5.8 | 4.64 | 6.94 |
| test | LUAL | B | 1 | 966 | 22.61 | 31.94 | 29.21 | 27.1 | 31.22 | 27.98 | 27.15 | 73.39 | 8 | 22.61 | 29.39 | 23.05 | 20.93 | 25.11 |
| test | MADI | A | 1 | 1501 | 18.4 | 31.78 | 42.09 | 39.89 | 44.19 | 25.03 | 38.81 | 78.99 | 38.26 | 18.4 | 19.62 | 6.2 | 4.61 | 7.78 |
| test | MILL | A | 1 | 3708 | 16.66 | 25.23 | 33.96 | 32.83 | 35.12 | 21.57 | 28.97 | 80.49 | 36.1 | 16.66 | 16.12 | -3.35 | -4.07 | -2.58 |
| test | MOSC | C | 1 | 2525 | 13.56 | 26.38 | 48.58 | 47.46 | 49.66 | 17.54 | 42.79 | 83.44 | 44.08 | 13.56 | 14.75 | 8.05 | 7.11 | 8.99 |
| test | NICO | A | 1 | 1627 | 18.19 | 26.59 | 31.58 | 29.93 | 33.18 | 23.06 | 28.81 | 65.85 | 30.82 | 18.19 | 18.39 | 1.1 | 0 | 2.24 |
| test | PORT | B | 1 | 3106 | 23.31 | 26.17 | 10.91 | 9.23 | 12.44 | 28.97 | 10.08 | 75.25 | -16.49 | 23.31 | 30.49 | 23.52 | 21.94 | 25.34 |
| test | PRUH | B | 1 | 3527 | 14.42 | 21.55 | 33.08 | 31.67 | 34.4 | 18.8 | 28.18 | 80.96 | 27.15 | 14.42 | 15.7 | 8.14 | 7.41 | 8.86 |
| test_futuro | ASCE | C | 1 | 2106 | 22.36 | 37.16 | 39.84 | 38.2 | 41.27 | 28.12 | 38.27 | 70.99 | 0.62 | 22.36 | 36.93 | 39.47 | 38.09 | 40.89 |
| test_futuro | BOA_ | C | 1 | 167 | 27.6 | 58.47 | 52.8 | 48.91 | 56.69 | 34.24 | 46.74 | 66.83 | 23.98 | 27.6 | 44.45 | 37.91 | 34.98 | 40.87 |
| test_futuro | CACH | C | 1 | 2399 | 22.1 | 34.31 | 35.59 | 34.14 | 36.81 | 27.46 | 32.3 | 68.52 | -10.56 | 22.1 | 37.94 | 41.74 | 40.55 | 42.95 |
| test_futuro | CHIL | C | 1 | 401 | 22.22 | 57.04 | 61.04 | 56.3 | 65.38 | 26.26 | 58.48 | 69.59 | 55.87 | 22.22 | 25.17 | 11.72 | 8.55 | 14.66 |
| test_futuro | EGLI | B | 1 | 2218 | 15.52 | 24.9 | 37.68 | 36.32 | 39.04 | 19.82 | 31.27 | 79.06 | 31.71 | 15.52 | 17 | 8.74 | 7.67 | 9.83 |
| test_futuro | FORT | B | 1 | 862 | 27.22 | 36.53 | 25.48 | 23.45 | 27.34 | 36.07 | 19.69 | 66.21 | 9.36 | 27.22 | 33.11 | 17.79 | 15.9 | 19.53 |
| test_futuro | GRAH | A | 1 | 2672 | 16.39 | 27.33 | 40.05 | 38.72 | 41.32 | 20.46 | 35.76 | 76.44 | 39.49 | 16.39 | 16.54 | 0.92 | 0.08 | 1.8 |
| test_futuro | HERM | B | 1 | 1028 | 15.38 | 26.87 | 42.77 | 41.15 | 44.51 | 19.54 | 36.74 | 77.96 | 41.82 | 15.38 | 15.63 | 1.63 | 0.49 | 2.68 |
| test_futuro | JEJU | A | 1 | 2623 | 17.38 | 24.62 | 29.4 | 27.89 | 30.76 | 22.56 | 23.78 | 70.92 | 24.01 | 17.38 | 18.71 | 7.09 | 6.02 | 8.1 |
| test_futuro | JICA | A | 1 | 671 | 24.22 | 40.36 | 39.98 | 37.55 | 42.31 | 31.74 | 32.05 | 77.74 | 39.58 | 24.22 | 24.38 | 0.67 | -2.21 | 3.5 |
| test_futuro | LEAR | C | 1 | 1372 | 16.47 | 26.64 | 38.16 | 36.02 | 40.2 | 21.12 | 31.81 | 71.38 | 30.81 | 16.47 | 18.43 | 10.62 | 9.25 | 11.9 |
| test_futuro | LOUI | C | 1 | 87 | 14.59 | 25.82 | 43.5 | 37.8 | 48.86 | 18.04 | 39.33 | 75.66 | 41.88 | 14.59 | 15.01 | 2.79 | -2.07 | 7.63 |
| test_futuro | LUAL | B | 1 | 2504 | 24.13 | 35.31 | 31.66 | 30.31 | 33.08 | 29.92 | 27.58 | 70.87 | 14.71 | 24.13 | 30.12 | 19.87 | 18.54 | 21.11 |
| test_futuro | MILL | A | 1 | 2532 | 17.15 | 26.12 | 34.34 | 32.66 | 36.1 | 22.73 | 27.16 | 79.35 | 33.06 | 17.15 | 17.48 | 1.91 | 0.83 | 2.99 |
| test_futuro | NICO | A | 1 | 1924 | 19.46 | 36.33 | 46.44 | 45.19 | 47.61 | 24.15 | 41.35 | 65.33 | 47.06 | 19.46 | 19.23 | -1.17 | -2.44 | 0 |
| test_futuro | PRUH | B | 1 | 2595 | 16.46 | 22.06 | 25.36 | 23.77 | 26.99 | 20.91 | 21.11 | 79.32 | 15.72 | 16.46 | 18.59 | 11.44 | 10.44 | 12.44 |
