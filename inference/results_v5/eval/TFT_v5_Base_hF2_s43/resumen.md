# Evaluación TFT_v5_Base_hF2_s43 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.586 | 35.018 | 29.693 | -6.652 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 24.904 | 37.508 | 33.229 | -1.815 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 20.322 | 33.933 | 27.589 | -5.426 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 29.402 | 44.453 | 36.921 | -3.751 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 22.051 | 35.946 | 76.734 | 76.407 | -3.266 | 61.622 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.67 | 33.16 | 77.705 | 77.623 | -2.295 | 61.182 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.677 | 41.992 | 73.927 | 73.728 | -6.073 | 67.311 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.455 | 34.373 | 77.569 | 76.892 | -2.431 | 58.401 |
| test | Entrenamiento | todas | alta | todos | 68169 | 22.378 | 35.939 | 77.101 | 76.947 | -2.899 | 61.184 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.354 | 37.127 | 75.827 | 75.325 | -4.173 | 63.865 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.446 | 34.771 | 77.263 | 76.917 | -2.737 | 59.867 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.801 | 35.553 | 77.041 | 76.655 | -2.959 | 61.663 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 33.353 | 50.638 | 62.834 | 64.077 | -17.166 | 59.784 |
| test | Zero-shot | todas | todas | todos | 138860 | 25.511 | 38.652 | 66.985 | 66.682 | -13.015 | 59.607 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 21.118 | 33.474 | 73.405 | 73.161 | -6.595 | 57.434 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 29.25 | 42.565 | 61.523 | 61.031 | -18.477 | 61.457 |
| test | Zero-shot | todas | alta | todos | 38811 | 27.208 | 40.854 | 66.476 | 66.568 | -13.524 | 58.963 |
| test | Zero-shot | todas | baja | todos | 44275 | 27.871 | 43.897 | 68.21 | 67.622 | -11.79 | 69.837 |
| test | Zero-shot | todas | moderada | todos | 55774 | 22.456 | 32.069 | 66.368 | 65.927 | -13.632 | 51.935 |
| test | Zero-shot | todas | todas | calma | 135955 | 25.328 | 38.441 | 67.188 | 66.902 | -12.812 | 59.566 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 34.082 | 47.469 | 57.487 | 58.506 | -22.513 | 61.545 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.571 | 34.426 | 78.178 | 77.793 | -1.822 | 58.529 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 20.897 | 35.126 | 78.436 | 78.296 | -1.564 | 61.944 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.705 | 34.953 | 73.425 | 72.614 | -6.575 | 55.949 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.762 | 33.652 | 79.092 | 78.616 | -0.908 | 56.073 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.571 | 34.426 | 78.178 | 77.793 | -1.822 | 58.529 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 20.162 | 33.832 | 78.704 | 78.106 | -1.296 | 58.516 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 30.734 | 46.841 | 65.083 | 63.944 | -14.917 | 58.853 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 29.336 | 44.482 | 64.931 | 65.305 | -15.069 | 61.431 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 20.771 | 33.456 | 74.215 | 73.891 | -5.785 | 54.775 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 35.536 | 50.997 | 58.21 | 58.039 | -21.79 | 66.249 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 29.336 | 44.482 | 64.931 | 65.305 | -15.069 | 61.431 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 28.698 | 43.328 | 65.274 | 65.574 | -14.726 | 61.134 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 45.38 | 67.267 | 56.298 | 57.409 | -23.702 | 68.89 |

Tiempo: 207 s.
