# Evaluación TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.202 | 34.754 | 29.356 | -5.712 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 25.571 | 38.121 | 33.9 | -3.743 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 19.985 | 33.287 | 27.193 | -5.112 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 30.604 | 45.473 | 38.003 | -8.012 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.678 | 35.739 | 76.519 | 76.235 | -3.481 | 61.394 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.23 | 32.934 | 78.269 | 78.292 | -1.731 | 63.315 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.097 | 41.794 | 73.517 | 73.022 | -6.483 | 67.572 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.283 | 34.176 | 76.698 | 76.129 | -3.302 | 55.495 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.817 | 35.306 | 76.8 | 76.836 | -3.2 | 60.975 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.084 | 37.084 | 74.893 | 74.35 | -5.107 | 62.479 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.152 | 34.811 | 77.826 | 77.488 | -2.174 | 60.743 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.473 | 35.41 | 76.711 | 76.385 | -3.289 | 61.34 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 30.938 | 48.34 | 67.787 | 69.042 | -12.213 | 63.843 |
| test | Zero-shot | todas | todas | todos | 138860 | 26.178 | 39.232 | 63.833 | 63.507 | -16.167 | 57.107 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 21.575 | 33.87 | 69.561 | 69.284 | -10.439 | 52.701 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 30.095 | 43.275 | 58.959 | 58.469 | -21.041 | 60.857 |
| test | Zero-shot | todas | alta | todos | 38811 | 28.001 | 42.179 | 62.56 | 62.545 | -17.44 | 53.32 |
| test | Zero-shot | todas | baja | todos | 44275 | 29.123 | 44.634 | 64.781 | 64.175 | -15.219 | 68.907 |
| test | Zero-shot | todas | moderada | todos | 55774 | 22.572 | 31.821 | 63.967 | 63.612 | -16.033 | 50.375 |
| test | Zero-shot | todas | todas | calma | 135955 | 26.002 | 39.022 | 63.925 | 63.63 | -16.075 | 56.862 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 34.424 | 48.025 | 59.552 | 60.293 | -20.448 | 68.559 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.259 | 33.795 | 77.608 | 77.403 | -2.392 | 57.852 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.915 | 33.205 | 79.861 | 80.04 | -0.139 | 66.798 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 21.566 | 33.46 | 74.482 | 73.269 | -5.518 | 58.521 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 20.254 | 34.397 | 76.332 | 75.698 | -3.668 | 49.625 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.259 | 33.795 | 77.608 | 77.403 | -2.392 | 57.852 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.912 | 33.305 | 77.992 | 77.659 | -2.008 | 57.618 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 28.895 | 44.278 | 68.043 | 67.568 | -11.957 | 63.655 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 30.568 | 45.547 | 59.683 | 60.019 | -20.317 | 54.868 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.979 | 34.713 | 70.057 | 69.576 | -9.943 | 49.631 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 36.786 | 51.999 | 52.173 | 51.932 | -27.827 | 58.659 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 30.568 | 45.547 | 59.683 | 60.019 | -20.317 | 54.868 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 29.96 | 44.502 | 59.907 | 60.209 | -20.093 | 54.393 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 45.836 | 66.609 | 54.037 | 53.56 | -25.963 | 66.802 |

Tiempo: 198 s.
