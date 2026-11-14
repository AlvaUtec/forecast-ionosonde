# Evaluación TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.233 | 34.824 | 29.401 | -5.768 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 25.588 | 38.15 | 33.911 | -3.655 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 19.994 | 33.295 | 27.225 | -5.078 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 30.615 | 45.514 | 37.998 | -7.829 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.707 | 35.81 | 76.504 | 76.203 | -3.496 | 61.335 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.238 | 32.96 | 78.185 | 78.235 | -1.815 | 63.106 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.235 | 42.031 | 73.411 | 72.858 | -6.589 | 67.572 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.264 | 34.16 | 76.812 | 76.219 | -3.188 | 55.546 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.829 | 35.35 | 76.797 | 76.812 | -3.203 | 61.006 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.118 | 37.162 | 74.888 | 74.332 | -5.112 | 62.387 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.194 | 34.899 | 77.789 | 77.433 | -2.211 | 60.628 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.494 | 35.464 | 76.711 | 76.378 | -3.289 | 61.315 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 31.354 | 48.967 | 67.124 | 68.615 | -12.876 | 62.203 |
| test | Zero-shot | todas | todas | todos | 138860 | 26.2 | 39.27 | 63.936 | 63.614 | -16.064 | 57.264 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 21.575 | 33.877 | 69.603 | 69.358 | -10.397 | 52.715 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 30.136 | 43.333 | 59.114 | 58.605 | -20.886 | 61.134 |
| test | Zero-shot | todas | alta | todos | 38811 | 28.062 | 42.246 | 62.678 | 62.677 | -17.322 | 53.615 |
| test | Zero-shot | todas | baja | todos | 44275 | 29.124 | 44.64 | 64.863 | 64.237 | -15.137 | 69.013 |
| test | Zero-shot | todas | moderada | todos | 55774 | 22.583 | 31.867 | 64.076 | 63.741 | -15.924 | 50.476 |
| test | Zero-shot | todas | todas | calma | 135955 | 26.018 | 39.049 | 64.049 | 63.752 | -15.951 | 57.057 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 34.709 | 48.478 | 58.657 | 60.58 | -21.343 | 66.951 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.282 | 33.813 | 77.537 | 77.279 | -2.463 | 57.943 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.953 | 33.252 | 79.724 | 79.843 | -0.276 | 66.572 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 21.66 | 33.528 | 74.064 | 72.844 | -5.936 | 58.775 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 20.246 | 34.378 | 76.404 | 75.731 | -3.596 | 49.963 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.282 | 33.813 | 77.537 | 77.279 | -2.463 | 57.943 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.912 | 33.277 | 77.948 | 77.549 | -2.052 | 57.766 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 29.494 | 45.149 | 67.297 | 66.652 | -12.703 | 62.357 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 30.574 | 45.58 | 59.827 | 60.16 | -20.173 | 55.123 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.942 | 34.687 | 70.266 | 69.757 | -9.734 | 49.877 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 36.823 | 52.062 | 52.272 | 52.039 | -27.728 | 58.92 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 30.574 | 45.58 | 59.827 | 60.16 | -20.173 | 55.123 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 29.941 | 44.491 | 60.101 | 60.386 | -19.899 | 54.706 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 46.491 | 67.389 | 52.944 | 52.586 | -27.056 | 65.596 |

Tiempo: 190 s.
