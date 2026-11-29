# Red amplia, validación cruzada por estaciones (hmF2)


red_amplia_v5.py (E25, 28-nov): consolida la validación cruzada por estaciones de la red amplia.

Tres modelos TFT_v5_Helio_LST_<T>_cv{A,B,C}, cada uno entrenado con 14 estaciones y evaluado con --zero_shot_all en las 7
que no vio (eval/<modelo>_cv21/predicciones.parquet). Se juntan las filas zero-shot de los tres: cada una de las 21 estaciones
queda evaluada una vez como no vista. Por set (test = bloques 2000 a 2023; test_futuro = 2024 a 2025), en todas, por banda de
latitud geomagnética (|QD| < 20 baja, 20 a 60 media, como la Tabla 4 de LIFT) y por estación: MAE del TFT y de IRI, habilidad
100·(1 − TFT/IRI) en MAE con IC 95 % por bootstrap de días, RMSE estilo LIFT (media del RMSE por ventana), PICP80 por ventana,
y la comparación pareada con el modelo de 3 estaciones con hora local (--ref, sus filas zero-shot o de entrenamiento en las
mismas ventanas y pasos): mejora % del MAE de la red amplia sobre el de 3 estaciones, con IC por días.
Solo pasos observados con IRI. Los grupos que falten se saltan y se declara en la salida.
Salida: results_v5/tablas/red_amplia[<sufijo>].csv y .md
Uso: python inference/scripts/red_amplia_v5.py --target hmF2 [--horizonte_tag ''|'_H96'] [--out_suffix '']

Grupos evaluados: ['A', 'B', 'C']; faltan: ninguno. Referencia de 3 estaciones: TFT_v5_Helio_LST_hmF2_zs18.

## Agregados

| set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | todas | A B C | 21 | 50117 | 18.63 | 27.8 | 33.01 | 32.43 | 33.57 | 23.82 | 28.68 | 75.8 | 20.87 | 15.34 | 14.9 | 15.75 |
| test | baja | A B C | 6 | 11230 | 24.8 | 35.04 | 29.23 | 28.5 | 29.93 | 30.66 | 26.27 | 72.47 | 4.08 | 26.22 | 25.38 | 26.99 |
| test | media | A B C | 15 | 38887 | 16.78 | 25.64 | 34.55 | 33.89 | 35.12 | 21.84 | 29.61 | 76.76 | 27.74 | 9.43 | 9.08 | 9.81 |
| test_futuro | todas | A B C | 16 | 26161 | 19.14 | 30.14 | 36.49 | 35.49 | 37.48 | 24.29 | 31.93 | 73.48 | 22.34 | 18.21 | 17.57 | 18.85 |
| test_futuro | baja | A B C | 4 | 3806 | 24.08 | 38.49 | 37.43 | 36.14 | 38.69 | 30.83 | 33.61 | 70.92 | 10.92 | 29.75 | 28.53 | 31.02 |
| test_futuro | media | A B C | 12 | 22355 | 18.36 | 28.83 | 36.29 | 35.26 | 37.21 | 23.17 | 31.54 | 73.92 | 24.75 | 15.34 | 14.74 | 15.94 |

## Por estación (cada una evaluada como no vista)

| set | ambito | modelo_cv | n_estaciones | n_ventanas | MAE_TFT | MAE_IRI | habilidad_MAE_pct | hab_lo | hab_hi | RMSE_LIFT_TFT | habilidad_RMSE_LIFT_pct | PICP80_por_ventana | habilidad_ref_3est_pct | mejora_vs_3est_pct | mejora_lo | mejora_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | ASCE | C | 1 | 2184 | 20.09 | 26.66 | 24.64 | 22.95 | 26.2 | 24.97 | 23.03 | 75.19 | -14.77 | 34.34 | 32.96 | 35.74 |
| test | BOA_ | C | 1 | 1296 | 25.38 | 37.57 | 32.46 | 30.89 | 34.08 | 31.97 | 29.7 | 65.91 | -11.29 | 39.31 | 37.78 | 40.68 |
| test | CACH | C | 1 | 2049 | 22.2 | 31.14 | 28.73 | 27.3 | 30.22 | 28.36 | 24.44 | 71.09 | -3.55 | 31.17 | 29.82 | 32.42 |
| test | CHIL | C | 1 | 3774 | 16.98 | 25.91 | 34.48 | 33.39 | 35.54 | 21.91 | 29.73 | 75.2 | 29.71 | 6.79 | 6.16 | 7.41 |
| test | EGLI | B | 1 | 3089 | 16.38 | 23.93 | 31.54 | 30.55 | 32.49 | 21 | 27.69 | 77.04 | 25.99 | 7.5 | 6.8 | 8.19 |
| test | FORT | B | 1 | 2086 | 27.99 | 33.79 | 17.17 | 15.7 | 18.54 | 34.57 | 16.18 | 68.11 | -1.32 | 18.24 | 16.85 | 19.62 |
| test | GRAH | A | 1 | 4260 | 15 | 25.48 | 41.14 | 40.01 | 42.27 | 19.11 | 35.4 | 79.82 | 41.58 | -0.75 | -1.5 | 0.04 |
| test | GUAM | B | 1 | 1741 | 20.58 | 35.51 | 42.06 | 39.98 | 44.08 | 25.73 | 36.98 | 78.84 | -2.49 | 43.47 | 41.99 | 44.92 |
| test | HERM | B | 1 | 2766 | 13.98 | 25.25 | 44.64 | 43.55 | 45.83 | 17.82 | 38.59 | 76.68 | 43.29 | 2.38 | 1.79 | 3 |
| test | JEJU | A | 1 | 2100 | 17.34 | 22.86 | 24.14 | 22.91 | 25.23 | 22.85 | 19.78 | 73.75 | 19.24 | 6.08 | 5.13 | 7.02 |
| test | JICA | A | 1 | 2605 | 29.02 | 42.69 | 32.02 | 30.9 | 33.07 | 34.69 | 28.64 | 70.75 | 40.1 | -13.49 | -15.32 | -11.67 |
| test | KWAJ | A | 1 | 1318 | 24.14 | 33.41 | 27.75 | 25.99 | 29.51 | 31.14 | 23.14 | 76.27 | -22.67 | 41.1 | 39.63 | 42.52 |
| test | LEAR | C | 1 | 2402 | 18.29 | 24.79 | 26.24 | 24.77 | 27.67 | 23.21 | 22.03 | 71.67 | 18.05 | 9.99 | 9.08 | 10.87 |
| test | LOUI | C | 1 | 1487 | 13.84 | 27.71 | 50.07 | 48.34 | 51.82 | 17.94 | 47.94 | 76.27 | 47 | 5.8 | 4.62 | 6.95 |
| test | LUAL | B | 1 | 966 | 22.61 | 31.94 | 29.21 | 27.16 | 31.33 | 27.98 | 27.15 | 73.39 | 8 | 23.05 | 21.02 | 24.97 |
| test | MADI | A | 1 | 1501 | 18.4 | 31.78 | 42.09 | 39.93 | 44.12 | 25.03 | 38.81 | 78.99 | 38.26 | 6.2 | 4.61 | 7.66 |
| test | MILL | A | 1 | 3708 | 16.66 | 25.23 | 33.96 | 32.81 | 35.13 | 21.57 | 28.97 | 80.49 | 36.1 | -3.35 | -4.12 | -2.6 |
| test | MOSC | C | 1 | 2525 | 13.56 | 26.38 | 48.58 | 47.49 | 49.62 | 17.54 | 42.79 | 83.44 | 44.08 | 8.05 | 7.08 | 8.93 |
| test | NICO | A | 1 | 1627 | 18.19 | 26.59 | 31.58 | 29.83 | 33.43 | 23.06 | 28.81 | 65.85 | 30.82 | 1.1 | -0.06 | 2.25 |
| test | PORT | B | 1 | 3106 | 23.31 | 26.17 | 10.91 | 9.29 | 12.45 | 28.97 | 10.08 | 75.25 | -16.49 | 23.52 | 21.87 | 25.28 |
| test | PRUH | B | 1 | 3527 | 14.42 | 21.55 | 33.08 | 31.64 | 34.45 | 18.8 | 28.18 | 80.96 | 27.15 | 8.14 | 7.45 | 8.88 |
| test_futuro | ASCE | C | 1 | 2106 | 22.36 | 37.16 | 39.84 | 38.43 | 41.29 | 28.12 | 38.27 | 70.99 | 0.62 | 39.47 | 37.98 | 41 |
| test_futuro | BOA_ | C | 1 | 167 | 27.6 | 58.47 | 52.8 | 48.61 | 56.61 | 34.24 | 46.74 | 66.83 | 23.98 | 37.91 | 35.02 | 40.99 |
| test_futuro | CACH | C | 1 | 2399 | 22.1 | 34.31 | 35.59 | 34.19 | 36.86 | 27.46 | 32.3 | 68.52 | -10.56 | 41.74 | 40.39 | 42.99 |
| test_futuro | CHIL | C | 1 | 401 | 22.22 | 57.04 | 61.04 | 56.21 | 65.2 | 26.26 | 58.48 | 69.59 | 55.87 | 11.72 | 8.6 | 15.09 |
| test_futuro | EGLI | B | 1 | 2218 | 15.52 | 24.9 | 37.68 | 36.31 | 39.09 | 19.82 | 31.27 | 79.06 | 31.71 | 8.74 | 7.76 | 9.8 |
| test_futuro | FORT | B | 1 | 862 | 27.22 | 36.53 | 25.48 | 23.47 | 27.22 | 36.07 | 19.69 | 66.21 | 9.36 | 17.79 | 15.88 | 19.69 |
| test_futuro | GRAH | A | 1 | 2672 | 16.39 | 27.33 | 40.05 | 38.84 | 41.23 | 20.46 | 35.76 | 76.44 | 39.49 | 0.92 | 0.04 | 1.75 |
| test_futuro | HERM | B | 1 | 1028 | 15.38 | 26.87 | 42.77 | 40.97 | 44.3 | 19.54 | 36.74 | 77.96 | 41.82 | 1.63 | 0.48 | 2.79 |
| test_futuro | JEJU | A | 1 | 2623 | 17.38 | 24.62 | 29.4 | 27.95 | 30.75 | 22.56 | 23.78 | 70.92 | 24.01 | 7.09 | 6.08 | 8.1 |
| test_futuro | JICA | A | 1 | 671 | 24.22 | 40.36 | 39.98 | 37.76 | 42.36 | 31.74 | 32.05 | 77.74 | 39.58 | 0.67 | -2.66 | 3.74 |
| test_futuro | LEAR | C | 1 | 1372 | 16.47 | 26.64 | 38.16 | 36.16 | 40.16 | 21.12 | 31.81 | 71.38 | 30.81 | 10.62 | 9.23 | 11.87 |
| test_futuro | LOUI | C | 1 | 87 | 14.59 | 25.82 | 43.5 | 37.73 | 48.88 | 18.04 | 39.33 | 75.66 | 41.88 | 2.79 | -1.87 | 7.59 |
| test_futuro | LUAL | B | 1 | 2504 | 24.13 | 35.31 | 31.66 | 30.29 | 32.93 | 29.92 | 27.58 | 70.87 | 14.71 | 19.87 | 18.54 | 21.16 |
| test_futuro | MILL | A | 1 | 2532 | 17.15 | 26.12 | 34.34 | 32.65 | 36.03 | 22.73 | 27.16 | 79.35 | 33.06 | 1.91 | 0.76 | 2.97 |
| test_futuro | NICO | A | 1 | 1924 | 19.46 | 36.33 | 46.44 | 45.1 | 47.66 | 24.15 | 41.35 | 65.33 | 47.06 | -1.17 | -2.38 | -0 |
| test_futuro | PRUH | B | 1 | 2595 | 16.46 | 22.06 | 25.36 | 23.73 | 26.96 | 20.91 | 21.11 | 79.32 | 15.72 | 11.44 | 10.47 | 12.38 |
