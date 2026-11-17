# Evaluación TFT_v5_Helio_hmF2_s44 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.829 | 25.112 | 22.395 | 1.232 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 25.167 | 33.727 | 30.522 | -0.499 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.678 | 24.952 | 22.773 | -1.445 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.817 | 36.901 | 31.365 | -1.75 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 38.94 | 35.16 | 34.28 | [38.3, 39.6] | [34.4, 35.9] | [33.4, 34.4] | 18.054 | 25.447 | 22.705 | 29.57 | 39.246 | 34.547 | 77.19 | 77.059 | -2.81 | 53.048 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 40.3 | 33.67 | 35.2 | [39.2, 41.5] | [32.5, 34.9] | [34.0, 35.6] | 15.212 | 21.161 | 19.175 | 25.482 | 31.903 | 29.591 | 77.197 | 77.468 | -2.803 | 44.486 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.39 | 38.72 | 37.11 | [40.2, 42.5] | [37.6, 39.9] | [36.0, 37.6] | 25.02 | 33.538 | 30.567 | 42.687 | 54.732 | 48.607 | 74.068 | 73.902 | -5.932 | 70.462 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 34.92 | 30.75 | 30.06 | [33.7, 36.0] | [29.3, 32.3] | [28.8, 30.4] | 16.418 | 23.248 | 21.238 | 25.226 | 33.571 | 30.364 | 79.189 | 78.807 | -0.811 | 50.415 |
| test | Entrenamiento | todas | alta | todos | 68108 | 39.47 | 35.92 | 34.74 | [38.2, 40.8] | [34.6, 37.4] | [33.5, 35.3] | 18.85 | 26.594 | 22.87 | 31.141 | 41.502 | 35.043 | 76.912 | 77.091 | -3.088 | 54.731 |
| test | Entrenamiento | todas | baja | todos | 69399 | 38.84 | 36.21 | 33.92 | [37.9, 39.7] | [35.3, 37.1] | [33.1, 34.3] | 17.305 | 23.951 | 22.404 | 28.295 | 37.55 | 33.905 | 77.724 | 77.177 | -2.276 | 51.974 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.51 | 33.4 | 34.14 | [37.2, 39.7] | [32.0, 34.8] | [32.9, 34.6] | 18.024 | 25.737 | 22.831 | 29.313 | 38.642 | 34.665 | 76.937 | 76.906 | -3.063 | 52.489 |
| test | Entrenamiento | todas | todas | calma | 204534 | 39.35 | 35.58 | 34.5 | [38.6, 40.0] | [34.8, 36.3] | [33.7, 34.7] | 17.827 | 25.097 | 22.496 | 29.391 | 38.958 | 34.346 | 77.478 | 77.266 | -2.522 | 52.813 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 24.96 | 24.88 | 24.28 | [19.9, 29.9] | [19.5, 29.8] | [20.6, 27.1] | 28.195 | 37.888 | 31.885 | 37.573 | 50.436 | 42.107 | 64.359 | 66.384 | -15.641 | 63.527 |
| test | Zero-shot | todas | todas | todos | 139255 | -12.07 | -16.25 | -12 | [-13.5, -10.6] | [-17.8, -14.7] | [-12.9, -10.8] | 25.383 | 34.006 | 30.818 | 22.649 | 29.252 | 27.517 | 60.269 | 60.529 | -19.731 | 50.732 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.85 | 14.22 | 14.57 | [16.7, 19.0] | [13.0, 15.4] | [13.4, 15.0] | 19.658 | 26.951 | 24.813 | 23.929 | 31.418 | 29.046 | 70.841 | 71.048 | -9.159 | 49.788 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -40.47 | -43.18 | -37.82 | [-43.2, -37.7] | [-45.5, -40.9] | [-39.2, -35.5] | 30.277 | 39.039 | 36.078 | 21.554 | 27.265 | 26.177 | 51.231 | 51.317 | -28.769 | 51.539 |
| test | Zero-shot | todas | alta | todos | 38861 | -17.66 | -26.84 | -18.18 | [-20.7, -14.7] | [-29.4, -24.1] | [-20.3, -16.6] | 24.934 | 34.061 | 29.872 | 21.191 | 26.853 | 25.277 | 64.01 | 64.275 | -15.99 | 52.981 |
| test | Zero-shot | todas | baja | todos | 44574 | -7.33 | -7.92 | -4.95 | [-9.5, -5.2] | [-10.1, -5.8] | [-6.4, -3.5] | 26.566 | 35.357 | 32.661 | 24.752 | 32.763 | 31.12 | 58.797 | 59.428 | -21.203 | 52.316 |
| test | Zero-shot | todas | moderada | todos | 55820 | -12.59 | -17.96 | -15.19 | [-15.2, -9.9] | [-20.7, -15.3] | [-16.3, -12.9] | 24.751 | 32.848 | 29.856 | 21.984 | 27.848 | 25.919 | 58.839 | 58.795 | -21.161 | 47.902 |
| test | Zero-shot | todas | todas | calma | 136306 | -12.08 | -16.38 | -12.06 | [-13.7, -10.6] | [-18.0, -14.8] | [-13.0, -10.8] | 25.172 | 33.698 | 30.612 | 22.46 | 28.954 | 27.317 | 60.38 | 60.646 | -19.62 | 50.447 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -11.87 | -13.13 | -12.13 | [-20.7, -4.4] | [-22.1, -4.1] | [-17.6, -7.4] | 35.119 | 46.049 | 39.55 | 31.392 | 40.703 | 35.27 | 55.137 | 56.445 | -24.863 | 63.916 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 35.9 | 28.63 | 30.18 | [34.7, 37.1] | [27.4, 29.8] | [28.5, 30.2] | 18.107 | 25.599 | 23.228 | 28.248 | 35.87 | 33.266 | 76.11 | 74.976 | -3.89 | 51.938 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 38.16 | 30.14 | 33.88 | [37.0, 39.3] | [29.0, 31.3] | [31.5, 33.1] | 16.9 | 23.566 | 21.055 | 27.33 | 33.732 | 31.844 | 72.217 | 71.166 | -7.783 | 44.377 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 39.25 | 34.2 | 30.47 | [37.0, 41.6] | [31.8, 36.6] | [27.4, 31.2] | 24.515 | 33.346 | 32.479 | 40.357 | 50.677 | 46.71 | 73.595 | 72.008 | -6.405 | 66.086 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 32.51 | 24.36 | 26.07 | [30.6, 34.4] | [22.6, 26.2] | [24.9, 27.2] | 17.626 | 25.168 | 23.069 | 26.115 | 33.275 | 31.204 | 80.216 | 79.782 | 0.216 | 55.267 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 35.9 | 28.63 | 30.18 | [34.7, 37.0] | [27.4, 29.8] | [28.6, 30.1] | 18.107 | 25.599 | 23.228 | 28.248 | 35.87 | 33.266 | 76.11 | 74.976 | -3.89 | 51.938 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 37 | 30.05 | 30.9 | [35.8, 38.1] | [28.8, 31.2] | [29.3, 31.0] | 17.548 | 24.617 | 22.639 | 27.853 | 35.194 | 32.762 | 76.816 | 75.561 | -3.184 | 51.515 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 16.31 | 13.14 | 17.12 | [12.5, 20.4] | [9.6, 16.4] | [14.2, 18.8] | 31.633 | 42.989 | 36.995 | 37.797 | 49.49 | 44.634 | 59.038 | 60.635 | -20.962 | 62.19 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -14.98 | -24.05 | -14.58 | [-17.0, -12.8] | [-25.9, -21.9] | [-15.8, -13.2] | 26.739 | 36.747 | 31.597 | 23.254 | 29.623 | 27.577 | 62.413 | 63.582 | -17.587 | 55.157 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 22.72 | 13.87 | 16.27 | [20.9, 24.5] | [12.2, 15.6] | [15.6, 17.9] | 19.24 | 26.662 | 24.145 | 24.896 | 30.954 | 28.837 | 77.662 | 78.087 | -2.338 | 56.83 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -46.04 | -48.98 | -43.27 | [-49.2, -43.0] | [-52.0, -46.2] | [-45.6, -41.5] | 32.211 | 42.627 | 37.966 | 22.056 | 28.612 | 26.5 | 51.285 | 51.184 | -28.715 | 53.937 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -14.98 | -24.05 | -14.58 | [-17.1, -12.8] | [-26.0, -22.0] | [-15.9, -13.2] | 26.739 | 36.747 | 31.597 | 23.254 | 29.623 | 27.577 | 62.413 | 63.582 | -17.587 | 55.157 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -14.72 | -24.56 | -14.78 | [-16.8, -12.7] | [-26.7, -22.5] | [-16.1, -13.5] | 26.162 | 35.883 | 31.074 | 22.804 | 28.808 | 27.073 | 62.852 | 63.968 | -17.148 | 54.626 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -19.27 | -18.87 | -17.59 | [-27.1, -12.8] | [-26.3, -13.0] | [-22.6, -13.3] | 41.031 | 53.904 | 44.482 | 34.403 | 45.348 | 37.83 | 51.526 | 54.825 | -28.474 | 68.334 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.054 | 25.447 | 77.19 | 77.059 | -2.81 | 53.048 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 15.212 | 21.161 | 77.197 | 77.468 | -2.803 | 44.486 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.02 | 33.538 | 74.068 | 73.902 | -5.932 | 70.462 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.418 | 23.248 | 79.189 | 78.807 | -0.811 | 50.415 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.85 | 26.594 | 76.912 | 77.091 | -3.088 | 54.731 |
| test | Entrenamiento | todas | baja | todos | 69399 | 17.305 | 23.951 | 77.724 | 77.177 | -2.276 | 51.974 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.024 | 25.737 | 76.937 | 76.906 | -3.063 | 52.489 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.827 | 25.097 | 77.478 | 77.266 | -2.522 | 52.813 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.195 | 37.888 | 64.359 | 66.384 | -15.641 | 63.527 |
| test | Zero-shot | todas | todas | todos | 139255 | 25.383 | 34.006 | 60.269 | 60.529 | -19.731 | 50.732 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.658 | 26.951 | 70.841 | 71.048 | -9.159 | 49.788 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 30.277 | 39.039 | 51.231 | 51.317 | -28.769 | 51.539 |
| test | Zero-shot | todas | alta | todos | 38861 | 24.934 | 34.061 | 64.01 | 64.275 | -15.99 | 52.981 |
| test | Zero-shot | todas | baja | todos | 44574 | 26.566 | 35.357 | 58.797 | 59.428 | -21.203 | 52.316 |
| test | Zero-shot | todas | moderada | todos | 55820 | 24.751 | 32.848 | 58.839 | 58.795 | -21.161 | 47.902 |
| test | Zero-shot | todas | todas | calma | 136306 | 25.172 | 33.698 | 60.38 | 60.646 | -19.62 | 50.447 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 35.119 | 46.049 | 55.137 | 56.445 | -24.863 | 63.916 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.107 | 25.599 | 76.11 | 74.976 | -3.89 | 51.938 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.9 | 23.566 | 72.217 | 71.166 | -7.783 | 44.377 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.515 | 33.346 | 73.595 | 72.008 | -6.405 | 66.086 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.626 | 25.168 | 80.216 | 79.782 | 0.216 | 55.267 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.107 | 25.599 | 76.11 | 74.976 | -3.89 | 51.938 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.548 | 24.617 | 76.816 | 75.561 | -3.184 | 51.515 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.633 | 42.989 | 59.038 | 60.635 | -20.962 | 62.19 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.739 | 36.747 | 62.413 | 63.582 | -17.587 | 55.157 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 19.24 | 26.662 | 77.662 | 78.087 | -2.338 | 56.83 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 32.211 | 42.627 | 51.285 | 51.184 | -28.715 | 53.937 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.739 | 36.747 | 62.413 | 63.582 | -17.587 | 55.157 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 26.162 | 35.883 | 62.852 | 63.968 | -17.148 | 54.626 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 41.031 | 53.904 | 51.526 | 54.825 | -28.474 | 68.334 |

Tiempo: 825 s.
