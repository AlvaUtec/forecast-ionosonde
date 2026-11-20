# Evaluación TFT_v5_Helio_hF2_s43 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.654 | 35.417 | 29.954 | -7.32 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 25.523 | 37.923 | 33.824 | -5.176 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 20.741 | 35.361 | 28.426 | -8.732 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 30.213 | 44.957 | 37.421 | -7.974 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 22.109 | 36.369 | 74.271 | 74.023 | -5.729 | 57.706 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.342 | 33.263 | 75.981 | 75.992 | -4.019 | 57.387 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 27.007 | 42.818 | 70.582 | 70.292 | -9.418 | 65.565 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.724 | 34.792 | 74.934 | 74.382 | -5.066 | 52.967 |
| test | Entrenamiento | todas | alta | todos | 68169 | 22.557 | 36.431 | 74.522 | 74.592 | -5.478 | 57.913 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.226 | 37.437 | 73.362 | 72.938 | -6.638 | 59.424 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.568 | 35.242 | 74.913 | 74.505 | -5.087 | 55.846 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.896 | 36.061 | 74.495 | 74.227 | -5.505 | 57.668 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 31.709 | 48.28 | 64.117 | 65.6 | -15.883 | 59.445 |
| test | Zero-shot | todas | todas | todos | 138860 | 26.147 | 39.124 | 64.708 | 64.44 | -15.292 | 58.064 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 21.829 | 34.457 | 68.814 | 68.589 | -11.186 | 52.134 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 29.822 | 42.696 | 61.213 | 60.822 | -18.787 | 63.11 |
| test | Zero-shot | todas | alta | todos | 38811 | 27.583 | 41.525 | 64.85 | 65.037 | -15.15 | 57.447 |
| test | Zero-shot | todas | baja | todos | 44275 | 30.147 | 45.793 | 63.483 | 63.01 | -16.517 | 68.534 |
| test | Zero-shot | todas | moderada | todos | 55774 | 21.973 | 30.764 | 65.581 | 65.28 | -14.419 | 50.181 |
| test | Zero-shot | todas | todas | calma | 135955 | 25.962 | 38.901 | 64.892 | 64.619 | -15.108 | 57.924 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 34.789 | 48.418 | 56.076 | 57.116 | -23.924 | 64.614 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 21.065 | 36.022 | 74.764 | 74.301 | -5.236 | 52.138 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 20.808 | 37.37 | 74.841 | 74.611 | -5.159 | 54.411 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 23.6 | 36.198 | 68.139 | 67.306 | -11.861 | 51.862 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 20.685 | 34.717 | 76.293 | 75.801 | -3.707 | 50.155 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 21.065 | 36.022 | 74.764 | 74.301 | -5.236 | 52.138 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 20.691 | 35.54 | 75.178 | 74.609 | -4.822 | 51.857 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 30.385 | 46.436 | 64.462 | 64.209 | -15.538 | 59.131 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 30.191 | 45.064 | 62.492 | 62.766 | -17.508 | 57.668 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 22.227 | 35.375 | 69.645 | 69.48 | -10.355 | 47.26 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 35.955 | 50.94 | 57.315 | 57.083 | -22.685 | 65.203 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 30.191 | 45.064 | 62.492 | 62.766 | -17.508 | 57.668 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 29.598 | 44.051 | 62.786 | 63.022 | -17.214 | 57.162 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 45.074 | 65.555 | 55.106 | 56.214 | -24.894 | 70.38 |

Tiempo: 202 s.
