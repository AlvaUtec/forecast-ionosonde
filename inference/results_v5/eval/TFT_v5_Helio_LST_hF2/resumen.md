# Evaluación TFT_v5_Helio_LST_hF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.409 | 34.843 | 29.583 | -1.606 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 20.498 | 33.043 | 28.976 | 0.488 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 19.938 | 33.774 | 27.322 | -2.739 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 23.55 | 39.245 | 31.99 | -4.971 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.918 | 35.88 | 72.905 | 72.645 | -7.095 | 60.278 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.27 | 32.669 | 73.269 | 73.402 | -6.731 | 58.117 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 27.208 | 43.158 | 69.254 | 68.781 | -10.746 | 66.431 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.162 | 33.727 | 74.89 | 74.491 | -5.11 | 58.48 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.824 | 35.405 | 74.326 | 74.241 | -5.674 | 60.987 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.428 | 37.225 | 71.675 | 71.244 | -8.325 | 62.131 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.513 | 34.991 | 72.745 | 72.35 | -7.255 | 57.809 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.745 | 35.61 | 73.063 | 72.775 | -6.937 | 60.188 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 29.746 | 46.481 | 65.753 | 66.669 | -14.247 | 64.343 |
| test | Zero-shot | todas | todas | todos | 138860 | 21.189 | 34.407 | 71.809 | 71.531 | -8.191 | 59.286 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 20.933 | 33.276 | 70.637 | 70.283 | -9.363 | 57.934 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 21.407 | 35.341 | 72.807 | 72.619 | -7.193 | 60.437 |
| test | Zero-shot | todas | alta | todos | 38811 | 22.817 | 36.675 | 71.395 | 71.249 | -8.605 | 60.479 |
| test | Zero-shot | todas | baja | todos | 44275 | 24.62 | 41.683 | 73.394 | 72.985 | -6.606 | 71.834 |
| test | Zero-shot | todas | moderada | todos | 55774 | 17.333 | 25.144 | 70.839 | 70.441 | -9.161 | 48.496 |
| test | Zero-shot | todas | todas | calma | 135955 | 21.057 | 34.273 | 71.925 | 71.651 | -8.075 | 59.131 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 27.399 | 40.197 | 66.403 | 66.239 | -13.597 | 66.574 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.226 | 34.224 | 74.649 | 74.307 | -5.351 | 56.327 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.99 | 34.584 | 74.296 | 74.504 | -5.704 | 56.238 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.676 | 35.15 | 70.134 | 68.444 | -9.866 | 54.586 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.847 | 33.667 | 76.056 | 75.632 | -3.944 | 56.827 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.226 | 34.224 | 74.649 | 74.307 | -5.351 | 56.327 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.887 | 33.74 | 75.022 | 74.64 | -4.978 | 56.15 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 28.667 | 44.61 | 65.357 | 64.848 | -14.643 | 60.741 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 23.772 | 39.588 | 71.948 | 71.617 | -8.052 | 60.612 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 20.906 | 34.001 | 73.007 | 72.399 | -6.993 | 56.404 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 25.846 | 43.184 | 71.182 | 70.954 | -8.818 | 63.658 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 23.772 | 39.588 | 71.948 | 71.617 | -8.052 | 60.612 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 23.183 | 38.525 | 72.339 | 71.97 | -7.661 | 60.104 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 38.562 | 60.43 | 62.137 | 62.85 | -17.863 | 73.381 |

Tiempo: 219 s.
