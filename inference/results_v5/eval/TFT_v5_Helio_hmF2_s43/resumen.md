# Evaluación TFT_v5_Helio_hmF2_s43 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.494 | 24.832 | 22.09 | 1.059 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 23.315 | 31.481 | 28.574 | 0.233 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.036 | 24.232 | 22.094 | 0.451 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 25.569 | 35.721 | 30.136 | -0.09 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 40.07 | 35.85 | 35.19 | [39.4, 40.8] | [35.0, 36.7] | [34.4, 35.4] | 17.721 | 25.176 | 22.39 | 29.57 | 39.246 | 34.547 | 74.109 | 73.967 | -5.891 | 48.57 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 42.26 | 35.1 | 36.86 | [41.2, 43.4] | [33.9, 36.3] | [35.6, 37.2] | 14.713 | 20.706 | 18.685 | 25.482 | 31.903 | 29.591 | 74.035 | 74.396 | -5.965 | 40.379 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 42.35 | 39.09 | 37.88 | [41.1, 43.6] | [37.8, 40.4] | [36.8, 38.6] | 24.608 | 33.336 | 30.195 | 42.687 | 54.732 | 48.607 | 70.499 | 70.221 | -9.501 | 63.793 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.38 | 31.3 | 30.31 | [34.2, 36.5] | [29.9, 32.7] | [29.1, 30.7] | 16.301 | 23.065 | 21.162 | 25.226 | 33.571 | 30.364 | 76.504 | 76.107 | -3.496 | 46.975 |
| test | Entrenamiento | todas | alta | todos | 68108 | 40.65 | 36.97 | 35.82 | [39.4, 42.1] | [35.5, 38.6] | [34.6, 36.5] | 18.482 | 26.159 | 22.49 | 31.141 | 41.502 | 35.043 | 73.864 | 74.044 | -6.136 | 50.712 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40.06 | 37.05 | 34.89 | [39.1, 41.0] | [36.0, 38.0] | [34.0, 35.3] | 16.96 | 23.637 | 22.074 | 28.295 | 37.55 | 33.905 | 74.324 | 73.793 | -5.676 | 46.75 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 39.49 | 33.58 | 34.8 | [38.2, 40.8] | [32.2, 35.0] | [33.6, 35.3] | 17.736 | 25.665 | 22.6 | 29.313 | 38.642 | 34.665 | 74.134 | 74.061 | -5.866 | 48.298 |
| test | Entrenamiento | todas | todas | calma | 204534 | 40.45 | 36.21 | 35.42 | [39.7, 41.2] | [35.4, 37.0] | [34.6, 35.7] | 17.501 | 24.85 | 22.179 | 29.391 | 38.958 | 34.346 | 74.382 | 74.144 | -5.618 | 48.33 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 26.76 | 26.84 | 25.67 | [21.9, 31.3] | [21.6, 31.5] | [22.0, 28.6] | 27.517 | 36.9 | 31.296 | 37.573 | 50.436 | 42.107 | 61.942 | 63.887 | -18.058 | 59.266 |
| test | Zero-shot | todas | todas | todos | 139255 | -3.9 | -8.61 | -4.86 | [-5.2, -2.5] | [-10.1, -7.1] | [-5.8, -3.9] | 23.532 | 31.77 | 28.854 | 22.649 | 29.252 | 27.517 | 61.379 | 61.52 | -18.621 | 50.859 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 20.39 | 17.2 | 17 | [19.3, 21.5] | [16.0, 18.4] | [15.6, 17.3] | 19.049 | 26.015 | 24.11 | 23.929 | 31.418 | 29.046 | 69.609 | 69.859 | -10.391 | 47.491 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -26.96 | -31.92 | -26.09 | [-29.5, -24.5] | [-34.1, -29.7] | [-27.4, -24.2] | 27.364 | 35.967 | 33.008 | 21.554 | 27.265 | 26.177 | 54.344 | 54.217 | -25.656 | 53.737 |
| test | Zero-shot | todas | alta | todos | 38861 | -11.13 | -21.68 | -12.34 | [-14.1, -8.1] | [-24.7, -18.6] | [-15.2, -11.4] | 23.55 | 32.676 | 28.395 | 21.191 | 26.853 | 25.277 | 66.218 | 66.515 | -13.782 | 55.778 |
| test | Zero-shot | todas | baja | todos | 44574 | 0.61 | -1.48 | 1.37 | [-1.4, 2.6] | [-3.6, 0.4] | [0.1, 2.9] | 24.602 | 33.249 | 30.694 | 24.752 | 32.763 | 31.12 | 58.433 | 58.741 | -21.567 | 48.864 |
| test | Zero-shot | todas | moderada | todos | 55820 | -3.1 | -7.25 | -6.25 | [-5.3, -0.7] | [-9.5, -5.0] | [-7.2, -4.3] | 22.665 | 29.866 | 27.54 | 21.984 | 27.848 | 25.919 | 60.362 | 60.381 | -19.638 | 49.027 |
| test | Zero-shot | todas | todas | calma | 136306 | -3.88 | -8.69 | -4.9 | [-5.4, -2.5] | [-10.3, -7.3] | [-5.9, -3.9] | 23.332 | 31.47 | 28.656 | 22.46 | 28.954 | 27.317 | 61.438 | 61.568 | -18.562 | 50.516 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -4.48 | -6.75 | -6.74 | [-12.7, 2.7] | [-17.2, 2.7] | [-12.1, -1.8] | 32.798 | 43.449 | 37.647 | 31.392 | 40.703 | 35.27 | 58.63 | 58.994 | -21.37 | 66.682 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 38.23 | 30.53 | 32.18 | [37.1, 39.3] | [29.3, 31.6] | [30.5, 32.1] | 17.449 | 24.92 | 22.56 | 28.248 | 35.87 | 33.266 | 73.403 | 72.368 | -6.597 | 47.207 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 41.3 | 32.93 | 36.92 | [40.1, 42.5] | [31.7, 34.2] | [34.5, 36.1] | 16.043 | 22.624 | 20.086 | 27.33 | 33.732 | 31.844 | 70.48 | 69.442 | -9.52 | 41.011 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 39.69 | 33.62 | 30.46 | [37.2, 42.2] | [30.9, 36.4] | [27.0, 31.1] | 24.339 | 33.639 | 32.481 | 40.357 | 50.677 | 46.71 | 68.275 | 67.202 | -11.725 | 58.282 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 34.8 | 26.74 | 27.76 | [33.0, 36.5] | [25.0, 28.4] | [26.7, 28.8] | 17.028 | 24.378 | 22.543 | 26.115 | 33.275 | 31.204 | 77.277 | 76.826 | -2.723 | 50.062 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 38.23 | 30.53 | 32.18 | [37.1, 39.3] | [29.4, 31.6] | [30.5, 32.0] | 17.449 | 24.92 | 22.56 | 28.248 | 35.87 | 33.266 | 73.403 | 72.368 | -6.597 | 47.207 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 39.27 | 31.82 | 32.92 | [38.2, 40.4] | [30.7, 33.0] | [31.4, 33.0] | 16.915 | 23.995 | 21.976 | 27.853 | 35.194 | 32.762 | 74.046 | 72.877 | -5.954 | 46.743 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 19.68 | 16.27 | 19.94 | [15.8, 23.4] | [12.9, 19.5] | [16.7, 21.6] | 30.36 | 41.437 | 35.734 | 37.797 | 49.49 | 44.634 | 57.837 | 58.686 | -22.163 | 58.441 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -9.67 | -20.11 | -10.1 | [-11.6, -7.5] | [-22.0, -18.0] | [-10.9, -8.4] | 25.503 | 35.579 | 30.362 | 23.254 | 29.623 | 27.577 | 63.244 | 64.041 | -16.756 | 58.976 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 27.93 | 20.24 | 21.11 | [26.3, 29.6] | [18.7, 21.9] | [19.9, 22.1] | 17.943 | 24.688 | 22.749 | 24.896 | 30.954 | 28.837 | 73.889 | 74.185 | -6.111 | 49.49 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -40.64 | -45.99 | -39.13 | [-43.9, -37.8] | [-48.9, -43.4] | [-39.8, -35.9] | 31.019 | 41.771 | 36.869 | 22.056 | 28.612 | 26.5 | 55.477 | 55.37 | -24.523 | 65.898 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -9.67 | -20.11 | -10.1 | [-11.6, -7.7] | [-22.1, -18.2] | [-10.9, -8.5] | 25.503 | 35.579 | 30.362 | 23.254 | 29.623 | 27.577 | 63.244 | 64.041 | -16.756 | 58.976 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -9.49 | -20.37 | -10.31 | [-11.4, -7.5] | [-22.4, -18.3] | [-11.2, -8.7] | 24.968 | 34.678 | 29.863 | 22.804 | 28.808 | 27.073 | 63.619 | 64.298 | -16.381 | 58.485 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -12.67 | -17.4 | -13.95 | [-20.8, -6.0] | [-24.7, -11.3] | [-19.3, -9.4] | 38.761 | 53.238 | 43.108 | 34.403 | 45.348 | 37.83 | 53.966 | 57.11 | -26.034 | 71.126 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.721 | 25.176 | 74.109 | 73.967 | -5.891 | 48.57 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.713 | 20.706 | 74.035 | 74.396 | -5.965 | 40.379 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 24.608 | 33.336 | 70.499 | 70.221 | -9.501 | 63.793 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.301 | 23.065 | 76.504 | 76.107 | -3.496 | 46.975 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.482 | 26.159 | 73.864 | 74.044 | -6.136 | 50.712 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.96 | 23.637 | 74.324 | 73.793 | -5.676 | 46.75 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.736 | 25.665 | 74.134 | 74.061 | -5.866 | 48.298 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.501 | 24.85 | 74.382 | 74.144 | -5.618 | 48.33 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 27.517 | 36.9 | 61.942 | 63.887 | -18.058 | 59.266 |
| test | Zero-shot | todas | todas | todos | 139255 | 23.532 | 31.77 | 61.379 | 61.52 | -18.621 | 50.859 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.049 | 26.015 | 69.609 | 69.859 | -10.391 | 47.491 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 27.364 | 35.967 | 54.344 | 54.217 | -25.656 | 53.737 |
| test | Zero-shot | todas | alta | todos | 38861 | 23.55 | 32.676 | 66.218 | 66.515 | -13.782 | 55.778 |
| test | Zero-shot | todas | baja | todos | 44574 | 24.602 | 33.249 | 58.433 | 58.741 | -21.567 | 48.864 |
| test | Zero-shot | todas | moderada | todos | 55820 | 22.665 | 29.866 | 60.362 | 60.381 | -19.638 | 49.027 |
| test | Zero-shot | todas | todas | calma | 136306 | 23.332 | 31.47 | 61.438 | 61.568 | -18.562 | 50.516 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 32.798 | 43.449 | 58.63 | 58.994 | -21.37 | 66.682 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.449 | 24.92 | 73.403 | 72.368 | -6.597 | 47.207 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.043 | 22.624 | 70.48 | 69.442 | -9.52 | 41.011 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.339 | 33.639 | 68.275 | 67.202 | -11.725 | 58.282 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.028 | 24.378 | 77.277 | 76.826 | -2.723 | 50.062 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.449 | 24.92 | 73.403 | 72.368 | -6.597 | 47.207 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 16.915 | 23.995 | 74.046 | 72.877 | -5.954 | 46.743 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.36 | 41.437 | 57.837 | 58.686 | -22.163 | 58.441 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 25.503 | 35.579 | 63.244 | 64.041 | -16.756 | 58.976 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 17.943 | 24.688 | 73.889 | 74.185 | -6.111 | 49.49 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 31.019 | 41.771 | 55.477 | 55.37 | -24.523 | 65.898 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 25.503 | 35.579 | 63.244 | 64.041 | -16.756 | 58.976 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 24.968 | 34.678 | 63.619 | 64.298 | -16.381 | 58.485 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 38.761 | 53.238 | 53.966 | 57.11 | -26.034 | 71.126 |

Tiempo: 798 s.
