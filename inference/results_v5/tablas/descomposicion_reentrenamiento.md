# Descomposición por reentrenamiento (E1)


descomposicion_reentrenamiento_v5.py (E1, 22-nov): descomposición de la predictibilidad por REENTRENAMIENTO con Ridge y LightGBM.

Pregunta: ¿cuánta precisión se pierde cuando el modelo no tiene un grupo de entradas y se vuelve a entrenar sin él? Es la
descomposición a nivel de información (no depende del barajado ni del TFT). Lee las corridas de baselines_ml_v5.py hechas con
--sin <grupo> / --solo <grupo> (carpetas baselines_ml/<T>_helio_sin_<grupo>/ y _solo_<grupo>/) y las compara con el modelo
completo (<T>_helio/) sobre las mismas filas (solo observados), por conjunto, grupo de estaciones y estación, y por régimen
(todos / tormenta, Kp >= 5 en el instante pronosticado). Cambio porcentual del MAE respecto del modelo completo con IC 95 %
por bootstrap de días. Incluye como referencia el TFT Helio, la persistencia diurna e IRI sobre las mismas filas.
Salida: results_v5/tablas/descomposicion_reentrenamiento.csv y .md
Uso: python inference/scripts/descomposicion_reentrenamiento_v5.py [--targets hmF2 foF2 hF2] [--n_boot 500]

## Estaciones de entrenamiento y zero-shot, régimen todos, bloques y 2024 a 2025

### hmF2

| variante | modelo | set | grupo | n | MAE | MAE_completo | cambio_pct | cambio_lo | cambio_hi | MAE_TFT | MAE_PersDiurna | MAE_IRI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| completo | LightGBM | test | Entrenamiento | 189536 | 17.46 | 17.46 | 0 | 0 | 0 | 17.62 | 23.65 | 29.34 |
| completo | Ridge | test | Entrenamiento | 189536 | 18.31 | 18.31 | 0 | 0 | 0 | 17.62 | 23.65 | 29.34 |
| completo | LightGBM | test | Zero-shot | 125433 | 15.82 | 15.82 | 0 | 0 | 0 | 25.23 | 20.59 | 22.37 |
| completo | Ridge | test | Zero-shot | 125433 | 16.49 | 16.49 | 0 | 0 | 0 | 25.23 | 20.59 | 22.37 |
| completo | LightGBM | test_futuro | Entrenamiento | 83986 | 17.27 | 17.27 | 0 | 0 | 0 | 17.31 | 23.13 | 27.97 |
| completo | Ridge | test_futuro | Entrenamiento | 83986 | 18.04 | 18.04 | 0 | 0 | 0 | 17.31 | 23.13 | 27.97 |
| completo | LightGBM | test_futuro | Zero-shot | 99448 | 16.75 | 16.75 | 0 | 0 | 0 | 26.75 | 21.88 | 23.15 |
| completo | Ridge | test_futuro | Zero-shot | 99448 | 17.54 | 17.54 | 0 | 0 | 0 | 26.75 | 21.88 | 23.15 |
| sin_calendario | LightGBM | test | Entrenamiento | 189536 | 17.63 | 17.46 | 0.92 | 0.8 | 1.02 | 17.62 | 23.65 | 29.34 |
| sin_calendario | Ridge | test | Entrenamiento | 189536 | 18.32 | 18.31 | 0.07 | 0.03 | 0.11 | 17.62 | 23.65 | 29.34 |
| sin_calendario | LightGBM | test | Zero-shot | 125433 | 15.46 | 15.82 | -2.32 | -2.5 | -2.12 | 25.23 | 20.59 | 22.37 |
| sin_calendario | Ridge | test | Zero-shot | 125433 | 16.25 | 16.49 | -1.43 | -1.52 | -1.33 | 25.23 | 20.59 | 22.37 |
| sin_calendario | LightGBM | test_futuro | Entrenamiento | 83986 | 17.37 | 17.27 | 0.62 | 0.47 | 0.76 | 17.31 | 23.13 | 27.97 |
| sin_calendario | Ridge | test_futuro | Entrenamiento | 83986 | 18.04 | 18.04 | -0.02 | -0.09 | 0.05 | 17.31 | 23.13 | 27.97 |
| sin_calendario | LightGBM | test_futuro | Zero-shot | 99448 | 16.52 | 16.75 | -1.33 | -1.57 | -1.12 | 26.75 | 21.88 | 23.15 |
| sin_calendario | Ridge | test_futuro | Zero-shot | 99448 | 17.24 | 17.54 | -1.71 | -1.84 | -1.59 | 26.75 | 21.88 | 23.15 |
| sin_estaticas | LightGBM | test | Entrenamiento | 189536 | 17.47 | 17.46 | 0.05 | -0.03 | 0.14 | 17.62 | 23.65 | 29.34 |
| sin_estaticas | Ridge | test | Entrenamiento | 189536 | 18.32 | 18.31 | 0.06 | -0.02 | 0.13 | 17.62 | 23.65 | 29.34 |
| sin_estaticas | LightGBM | test | Zero-shot | 125433 | 15.52 | 15.82 | -1.95 | -2.16 | -1.75 | 25.23 | 20.59 | 22.37 |
| sin_estaticas | Ridge | test | Zero-shot | 125433 | 15.8 | 16.49 | -4.18 | -4.58 | -3.79 | 25.23 | 20.59 | 22.37 |
| sin_estaticas | LightGBM | test_futuro | Entrenamiento | 83986 | 17.3 | 17.27 | 0.22 | 0.09 | 0.35 | 17.31 | 23.13 | 27.97 |
| sin_estaticas | Ridge | test_futuro | Entrenamiento | 83986 | 18.02 | 18.04 | -0.12 | -0.24 | -0.01 | 17.31 | 23.13 | 27.97 |
| sin_estaticas | LightGBM | test_futuro | Zero-shot | 99448 | 16.52 | 16.75 | -1.36 | -1.59 | -1.13 | 26.75 | 21.88 | 23.15 |
| sin_estaticas | Ridge | test_futuro | Zero-shot | 99448 | 16.72 | 17.54 | -4.7 | -5.18 | -4.16 | 26.75 | 21.88 | 23.15 |
| sin_forzantes | LightGBM | test | Entrenamiento | 189536 | 17.61 | 17.46 | 0.81 | 0.64 | 0.97 | 17.62 | 23.65 | 29.34 |
| sin_forzantes | Ridge | test | Entrenamiento | 189536 | 18.4 | 18.31 | 0.49 | 0.35 | 0.61 | 17.62 | 23.65 | 29.34 |
| sin_forzantes | LightGBM | test | Zero-shot | 125433 | 15.77 | 15.82 | -0.34 | -0.56 | -0.12 | 25.23 | 20.59 | 22.37 |
| sin_forzantes | Ridge | test | Zero-shot | 125433 | 15.92 | 16.49 | -3.46 | -3.76 | -3.14 | 25.23 | 20.59 | 22.37 |
| sin_forzantes | LightGBM | test_futuro | Entrenamiento | 83986 | 17.45 | 17.27 | 1.06 | 0.78 | 1.34 | 17.31 | 23.13 | 27.97 |
| sin_forzantes | Ridge | test_futuro | Entrenamiento | 83986 | 18.11 | 18.04 | 0.34 | 0.07 | 0.61 | 17.31 | 23.13 | 27.97 |
| sin_forzantes | LightGBM | test_futuro | Zero-shot | 99448 | 16.73 | 16.75 | -0.11 | -0.44 | 0.2 | 26.75 | 21.88 | 23.15 |
| sin_forzantes | Ridge | test_futuro | Zero-shot | 99448 | 16.9 | 17.54 | -3.67 | -4.03 | -3.33 | 26.75 | 21.88 | 23.15 |
| sin_medias_72h | LightGBM | test | Entrenamiento | 189536 | 17.85 | 17.46 | 2.22 | 1.82 | 2.61 | 17.62 | 23.65 | 29.34 |
| sin_medias_72h | Ridge | test | Entrenamiento | 189536 | 20.71 | 18.31 | 13.14 | 12.53 | 13.72 | 17.62 | 23.65 | 29.34 |
| sin_medias_72h | LightGBM | test | Zero-shot | 125433 | 23.88 | 15.82 | 50.88 | 49.65 | 52.12 | 25.23 | 20.59 | 22.37 |
| sin_medias_72h | Ridge | test | Zero-shot | 125433 | 23.33 | 16.49 | 41.48 | 40.43 | 42.5 | 25.23 | 20.59 | 22.37 |
| sin_medias_72h | LightGBM | test_futuro | Entrenamiento | 83986 | 17.87 | 17.27 | 3.48 | 2.95 | 4.04 | 17.31 | 23.13 | 27.97 |
| sin_medias_72h | Ridge | test_futuro | Entrenamiento | 83986 | 20.78 | 18.04 | 15.16 | 14.22 | 16.07 | 17.31 | 23.13 | 27.97 |
| sin_medias_72h | LightGBM | test_futuro | Zero-shot | 99448 | 23.62 | 16.75 | 41.03 | 39.64 | 42.54 | 26.75 | 21.88 | 23.15 |
| sin_medias_72h | Ridge | test_futuro | Zero-shot | 99448 | 24.65 | 17.54 | 40.53 | 39.12 | 42.12 | 26.75 | 21.88 | 23.15 |
| sin_otros_iono | LightGBM | test | Entrenamiento | 189536 | 17.58 | 17.46 | 0.68 | 0.56 | 0.81 | 17.62 | 23.65 | 29.34 |
| sin_otros_iono | Ridge | test | Entrenamiento | 189536 | 18.32 | 18.31 | 0.07 | 0 | 0.13 | 17.62 | 23.65 | 29.34 |
| sin_otros_iono | LightGBM | test | Zero-shot | 125433 | 15.85 | 15.82 | 0.17 | -0 | 0.34 | 25.23 | 20.59 | 22.37 |
| sin_otros_iono | Ridge | test | Zero-shot | 125433 | 16.62 | 16.49 | 0.8 | 0.71 | 0.89 | 25.23 | 20.59 | 22.37 |
| sin_otros_iono | LightGBM | test_futuro | Entrenamiento | 83986 | 17.39 | 17.27 | 0.69 | 0.49 | 0.88 | 17.31 | 23.13 | 27.97 |
| sin_otros_iono | Ridge | test_futuro | Entrenamiento | 83986 | 18.08 | 18.04 | 0.17 | 0.09 | 0.26 | 17.31 | 23.13 | 27.97 |
| sin_otros_iono | LightGBM | test_futuro | Zero-shot | 99448 | 16.84 | 16.75 | 0.57 | 0.38 | 0.77 | 26.75 | 21.88 | 23.15 |
| sin_otros_iono | Ridge | test_futuro | Zero-shot | 99448 | 17.67 | 17.54 | 0.75 | 0.64 | 0.85 | 26.75 | 21.88 | 23.15 |
| sin_rezagos_6h | LightGBM | test | Entrenamiento | 189536 | 17.76 | 17.46 | 1.67 | 1.48 | 1.87 | 17.62 | 23.65 | 29.34 |
| sin_rezagos_6h | Ridge | test | Entrenamiento | 189536 | 18.76 | 18.31 | 2.5 | 2.25 | 2.74 | 17.62 | 23.65 | 29.34 |
| sin_rezagos_6h | LightGBM | test | Zero-shot | 125433 | 16.93 | 15.82 | 6.97 | 6.64 | 7.31 | 25.23 | 20.59 | 22.37 |
| sin_rezagos_6h | Ridge | test | Zero-shot | 125433 | 17.17 | 16.49 | 4.13 | 3.84 | 4.46 | 25.23 | 20.59 | 22.37 |
| sin_rezagos_6h | LightGBM | test_futuro | Entrenamiento | 83986 | 17.57 | 17.27 | 1.76 | 1.47 | 2.07 | 17.31 | 23.13 | 27.97 |
| sin_rezagos_6h | Ridge | test_futuro | Entrenamiento | 83986 | 18.46 | 18.04 | 2.27 | 1.91 | 2.6 | 17.31 | 23.13 | 27.97 |
| sin_rezagos_6h | LightGBM | test_futuro | Zero-shot | 99448 | 17.86 | 16.75 | 6.64 | 6.26 | 7.04 | 26.75 | 21.88 | 23.15 |
| sin_rezagos_6h | Ridge | test_futuro | Zero-shot | 99448 | 18.39 | 17.54 | 4.86 | 4.5 | 5.19 | 26.75 | 21.88 | 23.15 |
| sin_y24 | LightGBM | test | Entrenamiento | 189536 | 17.46 | 17.46 | -0.02 | -0.1 | 0.06 | 17.62 | 23.65 | 29.34 |
| sin_y24 | Ridge | test | Entrenamiento | 189536 | 18.31 | 18.31 | 0.03 | 0.02 | 0.04 | 17.62 | 23.65 | 29.34 |
| sin_y24 | LightGBM | test | Zero-shot | 125433 | 15.9 | 15.82 | 0.46 | 0.35 | 0.57 | 25.23 | 20.59 | 22.37 |
| sin_y24 | Ridge | test | Zero-shot | 125433 | 16.49 | 16.49 | 0.02 | 0 | 0.04 | 25.23 | 20.59 | 22.37 |
| sin_y24 | LightGBM | test_futuro | Entrenamiento | 83986 | 17.26 | 17.27 | -0.04 | -0.16 | 0.1 | 17.31 | 23.13 | 27.97 |
| sin_y24 | Ridge | test_futuro | Entrenamiento | 83986 | 18.05 | 18.04 | 0.02 | -0 | 0.04 | 17.31 | 23.13 | 27.97 |
| sin_y24 | LightGBM | test_futuro | Zero-shot | 99448 | 16.82 | 16.75 | 0.42 | 0.28 | 0.54 | 26.75 | 21.88 | 23.15 |
| sin_y24 | Ridge | test_futuro | Zero-shot | 99448 | 17.54 | 17.54 | 0.02 | 0 | 0.04 | 26.75 | 21.88 | 23.15 |
| solo_climatologia | LightGBM | test | Entrenamiento | 189536 | 30.46 | 17.46 | 74.4 | 71.34 | 77.51 | 17.62 | 23.65 | 29.34 |
| solo_climatologia | Ridge | test | Entrenamiento | 189536 | 36.41 | 18.31 | 98.86 | 96.07 | 101.61 | 17.62 | 23.65 | 29.34 |
| solo_climatologia | LightGBM | test | Zero-shot | 125433 | 52.91 | 15.82 | 234.33 | 229.8 | 238.78 | 25.23 | 20.59 | 22.37 |
| solo_climatologia | Ridge | test | Zero-shot | 125433 | 58.72 | 16.49 | 256.1 | 250.09 | 263.5 | 25.23 | 20.59 | 22.37 |
| solo_climatologia | LightGBM | test_futuro | Entrenamiento | 83986 | 39.19 | 17.27 | 126.99 | 122.64 | 132.75 | 17.31 | 23.13 | 27.97 |
| solo_climatologia | Ridge | test_futuro | Entrenamiento | 83986 | 41.15 | 18.04 | 128.07 | 123.68 | 133.28 | 17.31 | 23.13 | 27.97 |
| solo_climatologia | LightGBM | test_futuro | Zero-shot | 99448 | 56 | 16.75 | 234.38 | 228.85 | 240.33 | 26.75 | 21.88 | 23.15 |
| solo_climatologia | Ridge | test_futuro | Zero-shot | 99448 | 83 | 17.54 | 373.17 | 364.05 | 383.58 | 26.75 | 21.88 | 23.15 |
| solo_historia | LightGBM | test | Entrenamiento | 189536 | 17.95 | 17.46 | 2.79 | 2.57 | 3.04 | 17.62 | 23.65 | 29.34 |
| solo_historia | Ridge | test | Entrenamiento | 189536 | 18.41 | 18.31 | 0.56 | 0.39 | 0.72 | 17.62 | 23.65 | 29.34 |
| solo_historia | LightGBM | test | Zero-shot | 125433 | 15.57 | 15.82 | -1.64 | -1.95 | -1.3 | 25.23 | 20.59 | 22.37 |
| solo_historia | Ridge | test | Zero-shot | 125433 | 15.87 | 16.49 | -3.77 | -4.17 | -3.31 | 25.23 | 20.59 | 22.37 |
| solo_historia | LightGBM | test_futuro | Entrenamiento | 83986 | 17.7 | 17.27 | 2.52 | 2.17 | 2.89 | 17.31 | 23.13 | 27.97 |
| solo_historia | Ridge | test_futuro | Entrenamiento | 83986 | 18.12 | 18.04 | 0.41 | 0.11 | 0.67 | 17.31 | 23.13 | 27.97 |
| solo_historia | LightGBM | test_futuro | Zero-shot | 99448 | 16.6 | 16.75 | -0.85 | -1.26 | -0.41 | 26.75 | 21.88 | 23.15 |
| solo_historia | Ridge | test_futuro | Zero-shot | 99448 | 16.78 | 17.54 | -4.31 | -4.82 | -3.74 | 26.75 | 21.88 | 23.15 |

### hmF2, tormenta, estaciones de entrenamiento

| variante | modelo | set | n | MAE | MAE_completo | cambio_pct | cambio_lo | cambio_hi |
|---|---|---|---|---|---|---|---|---|
| completo | LightGBM | test | 4207 | 28.71 | 28.71 | 0 | 0 | 0 |
| completo | Ridge | test | 4207 | 29.67 | 29.67 | 0 | 0 | 0 |
| completo | LightGBM | test_futuro | 3333 | 29.94 | 29.94 | 0 | 0 | 0 |
| completo | Ridge | test_futuro | 3333 | 30.13 | 30.13 | 0 | 0 | 0 |
| sin_calendario | LightGBM | test | 4207 | 29.01 | 28.71 | 1.05 | 0.48 | 1.56 |
| sin_calendario | Ridge | test | 4207 | 29.78 | 29.67 | 0.37 | 0.21 | 0.54 |
| sin_calendario | LightGBM | test_futuro | 3333 | 30.23 | 29.94 | 0.98 | 0.49 | 1.45 |
| sin_calendario | Ridge | test_futuro | 3333 | 30.22 | 30.13 | 0.31 | 0.11 | 0.52 |
| sin_estaticas | LightGBM | test | 4207 | 28.59 | 28.71 | -0.43 | -0.8 | -0.06 |
| sin_estaticas | Ridge | test | 4207 | 29.66 | 29.67 | -0.05 | -0.32 | 0.23 |
| sin_estaticas | LightGBM | test_futuro | 3333 | 29.98 | 29.94 | 0.15 | -0.31 | 0.61 |
| sin_estaticas | Ridge | test_futuro | 3333 | 30.1 | 30.13 | -0.11 | -0.38 | 0.13 |
| sin_forzantes | LightGBM | test | 4207 | 29.74 | 28.71 | 3.6 | 2.34 | 4.97 |
| sin_forzantes | Ridge | test | 4207 | 30.24 | 29.67 | 1.91 | 1.1 | 2.71 |
| sin_forzantes | LightGBM | test_futuro | 3333 | 31.03 | 29.94 | 3.66 | 2.21 | 5.15 |
| sin_forzantes | Ridge | test_futuro | 3333 | 30.85 | 30.13 | 2.4 | 1.22 | 3.53 |
| sin_medias_72h | LightGBM | test | 4207 | 28.53 | 28.71 | -0.63 | -2.5 | 1.14 |
| sin_medias_72h | Ridge | test | 4207 | 31.25 | 29.67 | 5.34 | 2.54 | 7.89 |
| sin_medias_72h | LightGBM | test_futuro | 3333 | 30.12 | 29.94 | 0.6 | -0.98 | 2.15 |
| sin_medias_72h | Ridge | test_futuro | 3333 | 31.83 | 30.13 | 5.65 | 3.15 | 8.05 |
| sin_otros_iono | LightGBM | test | 4207 | 28.87 | 28.71 | 0.55 | -0.27 | 1.44 |
| sin_otros_iono | Ridge | test | 4207 | 29.72 | 29.67 | 0.16 | -0.16 | 0.46 |
| sin_otros_iono | LightGBM | test_futuro | 3333 | 30.18 | 29.94 | 0.82 | -0.05 | 1.72 |
| sin_otros_iono | Ridge | test_futuro | 3333 | 30.23 | 30.13 | 0.32 | -0.04 | 0.69 |
| sin_rezagos_6h | LightGBM | test | 4207 | 29.23 | 28.71 | 1.8 | 0.57 | 3.22 |
| sin_rezagos_6h | Ridge | test | 4207 | 30.78 | 29.67 | 3.73 | 1.98 | 5.93 |
| sin_rezagos_6h | LightGBM | test_futuro | 3333 | 30.85 | 29.94 | 3.05 | 1.69 | 4.78 |
| sin_rezagos_6h | Ridge | test_futuro | 3333 | 30.97 | 30.13 | 2.81 | 1.02 | 4.72 |
| sin_y24 | LightGBM | test | 4207 | 28.65 | 28.71 | -0.2 | -0.77 | 0.42 |
| sin_y24 | Ridge | test | 4207 | 29.68 | 29.67 | 0.03 | -0.02 | 0.09 |
| sin_y24 | LightGBM | test_futuro | 3333 | 29.99 | 29.94 | 0.17 | -0.29 | 0.69 |
| sin_y24 | Ridge | test_futuro | 3333 | 30.15 | 30.13 | 0.08 | 0 | 0.15 |
| solo_climatologia | LightGBM | test | 4207 | 42.81 | 28.71 | 49.11 | 38.92 | 60.81 |
| solo_climatologia | Ridge | test | 4207 | 46.17 | 29.67 | 55.6 | 45.74 | 67.71 |
| solo_climatologia | LightGBM | test_futuro | 3333 | 58.77 | 29.94 | 96.29 | 84.86 | 110.65 |
| solo_climatologia | Ridge | test_futuro | 3333 | 58.04 | 30.13 | 92.65 | 81.42 | 106.02 |
| solo_historia | LightGBM | test | 4207 | 30.48 | 28.71 | 6.16 | 4.47 | 7.78 |
| solo_historia | Ridge | test | 4207 | 30.39 | 29.67 | 2.43 | 1.52 | 3.43 |
| solo_historia | LightGBM | test_futuro | 3333 | 31.31 | 29.94 | 4.57 | 3.08 | 6.19 |
| solo_historia | Ridge | test_futuro | 3333 | 30.98 | 30.13 | 2.83 | 1.6 | 4.07 |
