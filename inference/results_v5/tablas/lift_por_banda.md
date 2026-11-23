# Comparación con LIFT por banda de latitud geomagnética (modelos de 24 h con hora solar local, 18 estaciones no vistas)


lift_por_banda_v5.py (22-nov): comparación con LIFT por banda de latitud geomagnética, solo inferencia existente.

LIFT (Alford-Lago et al., arXiv 2502.15093v2, Tabla 4) estratifica su conjunto de prueba (estaciones enteras retenidas,
2000 a 2022) por latitud geomagnética: baja |lat| 0 a 20°, media 20 a 60°, alta 60 a 90°, y reporta la media sobre
pronósticos de 24 h del RMSE de cada pronóstico (RMSE "estilo LIFT"): hmF2 19.687 km (media), 26.466 (baja), 16.267 (alta),
21.810 (todo); foF2 0.528 / 0.760 / 0.319 / 0.600 MHz; PyIRI 33.241 km y 1.341 MHz en todo el conjunto.
Aquí: los modelos de 24 h con hora solar local, evaluados en las 18 estaciones no vistas (eval/<modelo>_zs18, set test =
bloques 2000 a 2023), agrupados por |latitud QD| (datos_v5.COORD) con los mismos umbrales. Por banda: RMSE_LIFT del TFT y
de nuestra IRI (PyIRI, hmF2 por BSE-1979, la única opción que trae PyIRI 0.1.7; LIFT dice usar SHU2015), habilidad
100·(1 − TFT/IRI) con IC 95 % por bootstrap de ventanas enteras agrupadas por el día de origen (como X2), PICP80 por ventana,
número de ventanas y de estaciones. También las estaciones de entrenamiento y el zero-shot completo.
Salida: results_v5/tablas/lift_por_banda.csv y .md
Uso: python inference/scripts/lift_por_banda_v5.py [--modelos TFT_v5_Helio_LST_H96_hmF2_zs18 TFT_v5_Helio_LST_H96_foF2_zs18]

## Por banda

| modelo | ambito | n_ventanas | n_estaciones | qd_min | qd_max | RMSE_LIFT_TFT | RMSE_LIFT_IRI | habilidad_pct | hab_lo | hab_hi | PICP80_por_ventana | LIFT_RMSE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, todas | 9730 | 18 | -42.3 | 51.8 | 30.12 | 34.27 | 12.12 | 11.42 | 12.87 | 68.25 | 21.81 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, baja | 2106 | 5 | -19.6 | 8.9 | 45.61 | 41.45 | -10.04 | -11.51 | -8.69 | 52.17 | 26.47 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, media | 7624 | 13 | -42.3 | 51.8 | 25.84 | 32.29 | 19.98 | 19.29 | 20.69 | 72.69 | 19.69 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Entrenamiento | 2591 | 3 | -41.5 | 50.6 | 25.06 | 36.3 | 30.96 | 30.15 | 31.68 | 77.89 |  |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, BOA_ | 314 | 1 | 8.9 | 8.9 | 50.36 | 47.44 | -6.15 | -9.45 | -2.72 | 41.73 |  |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, todas | 9699 | 18 | -42.3 | 51.8 | 1.16 | 1.08 | -7.07 | -8.34 | -5.8 | 56.68 | 0.6 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, baja | 2110 | 5 | -19.6 | 8.9 | 1.8 | 1.55 | -16.02 | -18.21 | -13.99 | 44.18 | 0.76 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, media | 7589 | 13 | -42.3 | 51.8 | 0.98 | 0.95 | -3 | -4.33 | -1.59 | 60.15 | 0.53 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Entrenamiento | 2588 | 3 | -41.5 | 50.6 | 0.71 | 0.91 | 21.2 | 19.95 | 22.46 | 77.51 |  |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, BOA_ | 314 | 1 | 8.9 | 8.9 | 2.36 | 1.56 | -51.05 | -55.55 | -46.7 | 34.42 |  |

## Por estación (zero-shot)

| modelo | ambito | n_ventanas | qd_min | RMSE_LIFT_TFT | RMSE_LIFT_IRI | habilidad_pct | hab_lo | hab_hi | PICP80_por_ventana |
|---|---|---|---|---|---|---|---|---|---|
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, ASCE | 535 | -19.6 | 34.02 | 33.95 | -0.23 | -2.31 | 1.66 | 69.58 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, CACH | 503 | -20.6 | 33.35 | 39.16 | 14.84 | 13.51 | 16.1 | 60.05 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, CHIL | 933 | 47.5 | 25.03 | 32.02 | 21.84 | 20.53 | 23.11 | 75.01 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, EGLI | 765 | 40.4 | 24.3 | 30.27 | 19.74 | 18.47 | 21 | 76.01 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, FORT | 507 | -8.7 | 48.27 | 43.9 | -9.94 | -12.64 | -7.12 | 62.76 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, GUAM | 423 | 6 | 47.17 | 42.87 | -10.03 | -14.28 | -5.73 | 38.51 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, HERM | 690 | -42.3 | 19.72 | 29.81 | 33.83 | 32.47 | 35.11 | 78.21 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, JEJU | 519 | 27.3 | 26.93 | 29.65 | 9.16 | 7.86 | 10.51 | 72.76 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, KWAJ | 327 | 3.7 | 53.85 | 42.31 | -27.27 | -30.97 | -23.84 | 34.93 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, LEAR | 594 | -31.7 | 27.27 | 30.5 | 10.59 | 9.18 | 12.17 | 67.19 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, LOUI | 365 | -38 | 20.66 | 35.34 | 41.54 | 39.55 | 43.37 | 76.37 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, LUAL | 235 | 21.1 | 40.57 | 39.81 | -1.91 | -5.9 | 1.7 | 53.81 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, MADI | 360 | -32.3 | 28.73 | 42.03 | 31.64 | 29.24 | 33.97 | 70.15 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, MOSC | 619 | 51.8 | 20.02 | 31.52 | 36.47 | 35.02 | 37.85 | 82.5 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, NICO | 401 | 29.6 | 25.24 | 33.21 | 24 | 22.12 | 25.88 | 72.71 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, PORT | 768 | -39.7 | 33.19 | 33.46 | 0.83 | -1.19 | 2.83 | 63.47 |
| TFT_v5_Helio_LST_H96_hmF2_zs18 | Zero-shot, PRUH | 872 | 45.5 | 21.86 | 26.89 | 18.7 | 17.22 | 20.13 | 79.7 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, ASCE | 535 | -19.6 | 1.74 | 1.54 | -13.41 | -15.79 | -11.06 | 48.06 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, CACH | 500 | -20.6 | 1.54 | 1.35 | -14.18 | -17.23 | -10.71 | 44.68 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, CHIL | 924 | 47.5 | 0.74 | 0.79 | 6.48 | 3.96 | 8.79 | 69.22 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, EGLI | 765 | 40.4 | 0.77 | 0.93 | 17.18 | 15.23 | 19.41 | 66.64 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, FORT | 507 | -8.7 | 1.54 | 1.71 | 10.14 | 7.32 | 12.71 | 54.28 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, GUAM | 427 | 6 | 1.95 | 1.42 | -37.02 | -42.69 | -30.71 | 37.55 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, HERM | 690 | -42.3 | 0.58 | 0.69 | 15.87 | 13.86 | 17.92 | 75.42 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, JEJU | 515 | 27.3 | 1.15 | 1.29 | 10.88 | 7.78 | 14.01 | 52.07 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, KWAJ | 327 | 3.7 | 1.57 | 1.49 | -5.55 | -12.49 | 0.94 | 40.2 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, LEAR | 590 | -31.7 | 0.87 | 1.08 | 18.97 | 15.78 | 22.13 | 58.76 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, LOUI | 364 | -38 | 0.71 | 0.88 | 19.91 | 16.67 | 23 | 76.43 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, LUAL | 235 | 21.1 | 1.64 | 1.32 | -24.18 | -32.28 | -17.31 | 43.15 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, MADI | 354 | -32.3 | 0.82 | 0.82 | 1.04 | -2.97 | 5.15 | 61.62 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, MOSC | 619 | 51.8 | 0.96 | 0.69 | -39.41 | -43.64 | -35.4 | 52.47 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, NICO | 404 | 29.6 | 1.13 | 1 | -12.34 | -16.79 | -8.05 | 50.49 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, PORT | 761 | -39.7 | 1.66 | 1.21 | -36.62 | -40.21 | -33.3 | 45.38 |
| TFT_v5_Helio_LST_H96_foF2_zs18 | Zero-shot, PRUH | 868 | 45.5 | 0.73 | 0.73 | 0.95 | -1.62 | 3.42 | 67.4 |
