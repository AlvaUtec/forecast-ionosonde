# Evaluación TFT_v5_Base_hF2 (checkpoint last-epoch=3.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.388 | 34.832 | 29.54 | -2.288 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 27.383 | 40.161 | 35.724 | -0.036 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 20.092 | 33.934 | 27.323 | -2.359 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 32.17 | 47.579 | 39.232 | -2.243 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.875 | 35.822 | 73.938 | 73.697 | -6.062 | 59.416 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.244 | 32.924 | 75.174 | 75.213 | -4.826 | 57.905 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 27.009 | 42.82 | 67.505 | 67.483 | -12.495 | 62.013 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.204 | 33.592 | 76.841 | 76.321 | -3.159 | 59.257 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.883 | 35.424 | 73.619 | 73.787 | -6.381 | 58.338 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.327 | 37.109 | 73.991 | 73.509 | -6.009 | 63.057 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.431 | 34.918 | 74.19 | 73.789 | -5.81 | 56.914 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.663 | 35.507 | 74.28 | 73.93 | -5.72 | 59.479 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 31.471 | 47.971 | 58.435 | 59.98 | -21.565 | 56.57 |
| test | Zero-shot | todas | todas | todos | 138860 | 28.046 | 41.265 | 60.634 | 60.554 | -19.366 | 58.254 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 22.348 | 34.1 | 69.697 | 69.383 | -10.303 | 59.896 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 32.895 | 46.501 | 52.921 | 52.855 | -27.079 | 56.856 |
| test | Zero-shot | todas | alta | todos | 38811 | 29.882 | 44.374 | 58.295 | 58.504 | -21.705 | 55.448 |
| test | Zero-shot | todas | baja | todos | 44275 | 31.262 | 46.455 | 62.995 | 62.831 | -17.005 | 71.333 |
| test | Zero-shot | todas | moderada | todos | 55774 | 24.215 | 34 | 60.387 | 60.017 | -19.613 | 49.824 |
| test | Zero-shot | todas | todas | calma | 135955 | 27.874 | 41.052 | 60.891 | 60.797 | -19.109 | 58.284 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 36.081 | 50.208 | 48.606 | 49.738 | -31.394 | 56.838 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.329 | 34.37 | 75.567 | 75.205 | -4.433 | 57.557 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 20.355 | 35.204 | 75.811 | 76.064 | -4.189 | 60.939 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.667 | 35.601 | 67.482 | 65.645 | -12.518 | 50.618 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.742 | 33.289 | 77.297 | 76.796 | -2.703 | 56.183 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.329 | 34.37 | 75.567 | 75.205 | -4.433 | 57.557 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.931 | 33.783 | 76.225 | 75.603 | -3.775 | 57.583 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 30.232 | 46.666 | 59.164 | 59.144 | -20.836 | 56.896 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 32.028 | 47.471 | 57.099 | 57.877 | -22.901 | 56.916 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.938 | 33.531 | 69.676 | 69.603 | -10.324 | 55.582 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 39.332 | 55.414 | 47.994 | 47.954 | -32.006 | 57.882 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 32.028 | 47.471 | 57.099 | 57.877 | -22.901 | 56.916 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 31.39 | 46.376 | 57.507 | 58.119 | -22.493 | 56.728 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 48.044 | 69.515 | 46.832 | 48.556 | -33.168 | 61.649 |

Tiempo: 183 s.
