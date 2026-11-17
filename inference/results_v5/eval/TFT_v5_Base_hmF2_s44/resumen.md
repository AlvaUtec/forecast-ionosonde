# Evaluación TFT_v5_Base_hmF2_s44 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.648 | 25.132 | 22.305 | -0.09 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 26.143 | 35.499 | 31.735 | 2.491 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.506 | 25.039 | 22.605 | -2.005 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 24.606 | 34.65 | 29.275 | 1.826 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.54 | 35.09 | 34.55 | [38.8, 40.3] | [34.2, 36.0] | [33.7, 34.8] | 17.879 | 25.476 | 22.612 | 29.57 | 39.246 | 34.547 | 78.569 | 78.282 | -1.431 | 54.328 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.18 | 33.68 | 35.54 | [40.1, 42.3] | [32.5, 35.0] | [34.3, 36.0] | 14.989 | 21.159 | 19.075 | 25.482 | 31.903 | 29.591 | 79.886 | 79.827 | -0.114 | 47.473 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.53 | 38.34 | 37.18 | [40.3, 42.8] | [37.0, 39.7] | [35.9, 37.8] | 24.957 | 33.746 | 30.534 | 42.687 | 54.732 | 48.607 | 74.585 | 74.112 | -5.415 | 71.5 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.71 | 31.07 | 30.48 | [34.5, 36.9] | [29.6, 32.7] | [29.2, 31.0] | 16.217 | 23.14 | 21.109 | 25.226 | 33.571 | 30.364 | 79.815 | 79.438 | -0.185 | 50.144 |
| test | Entrenamiento | todas | alta | todos | 68108 | 39.85 | 35.97 | 34.88 | [38.5, 41.3] | [34.5, 37.6] | [33.8, 35.7] | 18.732 | 26.575 | 22.819 | 31.141 | 41.502 | 35.043 | 77.756 | 77.808 | -2.244 | 55.975 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40.07 | 36.81 | 34.72 | [39.1, 41.1] | [35.7, 37.9] | [33.7, 35.2] | 16.958 | 23.726 | 22.131 | 28.295 | 37.55 | 33.905 | 78.873 | 78.259 | -1.127 | 52.365 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.73 | 32.61 | 34.02 | [37.4, 40.0] | [31.1, 34.0] | [32.6, 34.5] | 17.959 | 26.04 | 22.872 | 29.313 | 38.642 | 34.665 | 79.049 | 78.812 | -0.951 | 54.665 |
| test | Entrenamiento | todas | todas | calma | 204534 | 40.04 | 35.69 | 34.89 | [39.3, 40.8] | [34.8, 36.5] | [34.1, 35.2] | 17.623 | 25.054 | 22.363 | 29.391 | 38.958 | 34.346 | 78.942 | 78.518 | -1.058 | 54.209 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 22.15 | 20.71 | 21.46 | [17.2, 27.1] | [15.4, 26.2] | [17.4, 24.4] | 29.252 | 39.993 | 33.072 | 37.573 | 50.436 | 42.107 | 61.964 | 64.554 | -18.036 | 59.637 |
| test | Zero-shot | todas | todas | todos | 139255 | -16.51 | -22.32 | -16.32 | [-18.1, -14.9] | [-24.0, -20.6] | [-16.8, -14.7] | 26.388 | 35.781 | 32.009 | 22.649 | 29.252 | 27.517 | 64.452 | 64.543 | -15.548 | 56.888 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 18.46 | 15.05 | 15.16 | [17.4, 19.6] | [13.8, 16.4] | [13.9, 15.5] | 19.513 | 26.69 | 24.644 | 23.929 | 31.418 | 29.046 | 73.811 | 73.971 | -6.189 | 52.601 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -49.69 | -54.12 | -46.92 | [-52.5, -46.8] | [-56.7, -51.5] | [-47.6, -43.8] | 32.265 | 42.02 | 38.459 | 21.554 | 27.265 | 26.177 | 56.453 | 56.287 | -23.547 | 60.552 |
| test | Zero-shot | todas | alta | todos | 38861 | -14.79 | -27.29 | -16.48 | [-17.9, -11.7] | [-30.6, -24.1] | [-18.3, -14.5] | 24.326 | 34.183 | 29.441 | 21.191 | 26.853 | 25.277 | 68.192 | 68.407 | -11.808 | 55.938 |
| test | Zero-shot | todas | baja | todos | 44574 | -13.47 | -14.28 | -10.39 | [-16.0, -11.1] | [-16.9, -12.0] | [-11.6, -8.3] | 28.086 | 37.441 | 34.355 | 24.752 | 32.763 | 31.12 | 62.714 | 62.926 | -17.286 | 58.929 |
| test | Zero-shot | todas | moderada | todos | 55820 | -20.4 | -27.52 | -22.59 | [-23.1, -17.6] | [-30.3, -24.6] | [-23.4, -20.0] | 26.467 | 35.511 | 31.773 | 21.984 | 27.848 | 25.919 | 63.237 | 63.185 | -16.763 | 55.919 |
| test | Zero-shot | todas | todas | calma | 136306 | -16.59 | -22.6 | -16.44 | [-18.3, -14.9] | [-24.3, -20.9] | [-17.1, -14.7] | 26.185 | 35.499 | 31.808 | 22.46 | 28.954 | 27.317 | 64.648 | 64.685 | -15.352 | 56.753 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -14.02 | -15.41 | -15.32 | [-22.9, -6.1] | [-26.0, -6.0] | [-20.9, -10.3] | 35.792 | 46.976 | 40.672 | 31.392 | 40.703 | 35.27 | 55.409 | 57.072 | -24.591 | 63.131 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 36.38 | 28.12 | 30.51 | [35.1, 37.6] | [26.9, 29.4] | [28.8, 30.5] | 17.97 | 25.782 | 23.117 | 28.248 | 35.87 | 33.266 | 76.343 | 75.752 | -3.657 | 51.367 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.22 | 30.01 | 34.95 | [37.9, 40.6] | [28.7, 31.4] | [32.4, 34.2] | 16.612 | 23.608 | 20.713 | 27.33 | 33.732 | 31.844 | 76.86 | 76.269 | -3.14 | 48.755 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 39.4 | 32.56 | 29.84 | [37.0, 41.9] | [29.9, 35.3] | [26.6, 30.9] | 24.457 | 34.175 | 32.773 | 40.357 | 50.677 | 46.71 | 69.898 | 68.913 | -10.102 | 60.976 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 32.59 | 24.08 | 25.99 | [30.8, 34.5] | [22.4, 25.8] | [25.0, 27.3] | 17.605 | 25.262 | 23.095 | 26.115 | 33.275 | 31.204 | 77.452 | 77.02 | -2.548 | 51.365 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 36.38 | 28.12 | 30.51 | [35.2, 37.6] | [26.9, 29.3] | [28.8, 30.5] | 17.97 | 25.782 | 23.117 | 28.248 | 35.87 | 33.266 | 76.343 | 75.752 | -3.657 | 51.367 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 37.67 | 29.79 | 31.37 | [36.5, 38.8] | [28.6, 31.0] | [29.8, 31.6] | 17.36 | 24.709 | 22.483 | 27.853 | 35.194 | 32.762 | 77.205 | 76.365 | -2.795 | 51.088 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 13.41 | 10.17 | 14.52 | [9.6, 17.5] | [6.7, 13.7] | [11.2, 16.7] | 32.729 | 44.457 | 38.153 | 37.797 | 49.49 | 44.634 | 55.481 | 57.846 | -24.519 | 58.13 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -5.69 | -16.56 | -6.98 | [-7.6, -3.6] | [-18.5, -14.4] | [-7.7, -5.2] | 24.577 | 34.528 | 29.502 | 23.254 | 29.623 | 27.577 | 67.59 | 68.101 | -12.41 | 56.454 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 26.71 | 17.82 | 19.98 | [25.1, 28.3] | [16.1, 19.5] | [19.1, 21.2] | 18.248 | 25.439 | 23.077 | 24.896 | 30.954 | 28.837 | 74.636 | 74.925 | -5.364 | 50.565 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -32.37 | -39.36 | -32.05 | [-35.4, -29.5] | [-42.4, -36.5] | [-32.9, -29.0] | 29.196 | 39.874 | 34.995 | 22.056 | 28.612 | 26.5 | 62.448 | 62.267 | -17.552 | 60.752 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -5.69 | -16.56 | -6.98 | [-7.7, -3.7] | [-18.6, -14.4] | [-7.7, -5.2] | 24.577 | 34.528 | 29.502 | 23.254 | 29.623 | 27.577 | 67.59 | 68.101 | -12.41 | 56.454 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -5.55 | -16.94 | -7.28 | [-7.5, -3.6] | [-19.1, -14.9] | [-8.1, -5.6] | 24.069 | 33.689 | 29.043 | 22.804 | 28.808 | 27.073 | 68.102 | 68.449 | -11.898 | 56.202 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -8.04 | -12.66 | -8.6 | [-15.0, -2.1] | [-19.6, -7.0] | [-13.0, -4.4] | 37.168 | 51.089 | 41.084 | 34.403 | 45.348 | 37.83 | 54.894 | 57.628 | -25.106 | 62.708 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.879 | 25.476 | 78.569 | 78.282 | -1.431 | 54.328 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.989 | 21.159 | 79.886 | 79.827 | -0.114 | 47.473 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 24.957 | 33.746 | 74.585 | 74.112 | -5.415 | 71.5 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.217 | 23.14 | 79.815 | 79.438 | -0.185 | 50.144 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.732 | 26.575 | 77.756 | 77.808 | -2.244 | 55.975 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.958 | 23.726 | 78.873 | 78.259 | -1.127 | 52.365 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.959 | 26.04 | 79.049 | 78.812 | -0.951 | 54.665 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.623 | 25.054 | 78.942 | 78.518 | -1.058 | 54.209 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 29.252 | 39.993 | 61.964 | 64.554 | -18.036 | 59.637 |
| test | Zero-shot | todas | todas | todos | 139255 | 26.388 | 35.781 | 64.452 | 64.543 | -15.548 | 56.888 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.513 | 26.69 | 73.811 | 73.971 | -6.189 | 52.601 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 32.265 | 42.02 | 56.453 | 56.287 | -23.547 | 60.552 |
| test | Zero-shot | todas | alta | todos | 38861 | 24.326 | 34.183 | 68.192 | 68.407 | -11.808 | 55.938 |
| test | Zero-shot | todas | baja | todos | 44574 | 28.086 | 37.441 | 62.714 | 62.926 | -17.286 | 58.929 |
| test | Zero-shot | todas | moderada | todos | 55820 | 26.467 | 35.511 | 63.237 | 63.185 | -16.763 | 55.919 |
| test | Zero-shot | todas | todas | calma | 136306 | 26.185 | 35.499 | 64.648 | 64.685 | -15.352 | 56.753 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 35.792 | 46.976 | 55.409 | 57.072 | -24.591 | 63.131 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.97 | 25.782 | 76.343 | 75.752 | -3.657 | 51.367 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.612 | 23.608 | 76.86 | 76.269 | -3.14 | 48.755 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.457 | 34.175 | 69.898 | 68.913 | -10.102 | 60.976 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.605 | 25.262 | 77.452 | 77.02 | -2.548 | 51.365 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.97 | 25.782 | 76.343 | 75.752 | -3.657 | 51.367 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.36 | 24.709 | 77.205 | 76.365 | -2.795 | 51.088 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 32.729 | 44.457 | 55.481 | 57.846 | -24.519 | 58.13 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 24.577 | 34.528 | 67.59 | 68.101 | -12.41 | 56.454 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 18.248 | 25.439 | 74.636 | 74.925 | -5.364 | 50.565 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 29.196 | 39.874 | 62.448 | 62.267 | -17.552 | 60.752 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 24.577 | 34.528 | 67.59 | 68.101 | -12.41 | 56.454 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 24.069 | 33.689 | 68.102 | 68.449 | -11.898 | 56.202 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 37.168 | 51.089 | 54.894 | 57.628 | -25.106 | 62.708 |

Tiempo: 804 s.
