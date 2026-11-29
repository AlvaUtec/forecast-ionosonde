# Evaluación TiDE_v5_Helio_LST_hmF2 (checkpoint last-epoch=5.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 18.038 | 25.573 | 22.799 | -0.07 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 16.739 | 22.715 | 21.367 | 1.102 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.794 | 25.025 | 22.935 | -0.897 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 18.678 | 25.142 | 23.296 | 1.313 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 38.1 | 33.86 | 33.07 | [37.4, 38.8] | [33.0, 34.7] | [32.2, 33.2] | 18.305 | 25.958 | 23.124 | 29.57 | 39.246 | 34.547 | 83.707 | 83.381 | 3.707 | 68.953 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 40.29 | 33.29 | 34.48 | [39.2, 41.5] | [32.1, 34.5] | [33.2, 34.8] | 15.216 | 21.283 | 19.389 | 25.482 | 31.903 | 29.591 | 86.298 | 86.456 | 6.298 | 63.929 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 39.05 | 35.88 | 34.62 | [37.8, 40.3] | [34.6, 37.2] | [33.5, 35.3] | 26.019 | 35.093 | 31.781 | 42.687 | 54.732 | 48.607 | 81.363 | 80.812 | 1.363 | 88.824 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 34.86 | 31.03 | 29.74 | [33.7, 36.1] | [29.6, 32.5] | [28.4, 30.2] | 16.433 | 23.156 | 21.333 | 25.226 | 33.571 | 30.364 | 82.622 | 81.653 | 2.622 | 61.202 |
| test | Entrenamiento | todas | alta | todos | 68108 | 38.11 | 34.45 | 33.12 | [36.8, 39.6] | [32.9, 36.0] | [31.9, 33.8] | 19.273 | 27.206 | 23.436 | 31.141 | 41.502 | 35.043 | 87.079 | 87.035 | 7.079 | 79.916 |
| test | Entrenamiento | todas | baja | todos | 69399 | 39.16 | 36.03 | 33.84 | [38.1, 40.1] | [35.0, 37.1] | [32.8, 34.3] | 17.213 | 24.019 | 22.43 | 28.295 | 37.55 | 33.905 | 78.485 | 77.771 | -1.515 | 55.982 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 37.09 | 31.3 | 32.24 | [35.7, 38.4] | [29.9, 32.8] | [30.8, 32.7] | 18.441 | 26.546 | 23.487 | 29.313 | 38.642 | 34.665 | 85.559 | 85.115 | 5.559 | 71.096 |
| test | Entrenamiento | todas | todas | calma | 204534 | 38.54 | 34.35 | 33.38 | [37.8, 39.3] | [33.6, 35.2] | [32.5, 33.6] | 18.064 | 25.575 | 22.883 | 29.391 | 38.958 | 34.346 | 84.019 | 83.582 | 4.019 | 68.802 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 22.72 | 21.84 | 22.47 | [17.9, 27.8] | [16.4, 26.8] | [18.5, 25.2] | 29.036 | 39.421 | 32.644 | 37.573 | 50.436 | 42.107 | 69.78 | 72.317 | -10.22 | 75.678 |
| test | Zero-shot | todas | todas | todos | 139255 | 24.93 | 21.07 | 21.48 | [23.9, 25.9] | [20.1, 22.1] | [20.5, 21.9] | 17.003 | 23.089 | 21.607 | 22.649 | 29.252 | 27.517 | 85.578 | 84.707 | 5.578 | 63.184 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 24.71 | 22.01 | 21.47 | [23.6, 25.7] | [20.8, 23.0] | [20.2, 21.7] | 18.016 | 24.502 | 22.811 | 23.929 | 31.418 | 29.046 | 83.935 | 83.235 | 3.935 | 64.519 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 25.13 | 20.01 | 21.49 | [23.6, 26.5] | [18.6, 21.2] | [20.4, 22.3] | 16.138 | 21.809 | 20.552 | 21.554 | 27.265 | 26.177 | 86.982 | 85.996 | 6.982 | 62.042 |
| test | Zero-shot | todas | alta | todos | 38861 | 18.75 | 13.23 | 15.11 | [16.6, 20.9] | [11.5, 15.0] | [13.4, 16.3] | 17.217 | 23.3 | 21.458 | 21.191 | 26.853 | 25.277 | 89.643 | 89.323 | 9.643 | 71.319 |
| test | Zero-shot | todas | baja | todos | 44574 | 28.8 | 26.1 | 26.04 | [27.4, 30.2] | [24.7, 27.4] | [24.5, 26.4] | 17.623 | 24.213 | 23.018 | 24.752 | 32.763 | 31.12 | 80.347 | 78.738 | 0.347 | 56.22 |
| test | Zero-shot | todas | moderada | todos | 55820 | 25.58 | 21.01 | 21.09 | [24.1, 27.2] | [19.6, 22.5] | [20.2, 22.2] | 16.36 | 21.996 | 20.453 | 21.984 | 27.848 | 25.919 | 86.924 | 86.698 | 6.924 | 63.08 |
| test | Zero-shot | todas | todas | calma | 136306 | 25.27 | 21.47 | 21.73 | [24.3, 26.2] | [20.6, 22.4] | [20.8, 22.1] | 16.783 | 22.737 | 21.38 | 22.46 | 28.954 | 27.317 | 85.958 | 84.98 | 5.958 | 63.056 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 13.4 | 12.13 | 11.7 | [9.2, 17.4] | [7.4, 16.0] | [8.0, 14.7] | 27.186 | 35.768 | 31.145 | 31.392 | 40.703 | 35.27 | 67.989 | 69.38 | -12.011 | 69.077 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 35.25 | 28.12 | 29.49 | [34.1, 36.4] | [26.9, 29.2] | [28.0, 29.5] | 18.289 | 25.785 | 23.457 | 28.248 | 35.87 | 33.266 | 87.238 | 86.772 | 7.238 | 75.703 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 37.96 | 30.02 | 33.57 | [36.7, 39.2] | [28.7, 31.3] | [31.2, 32.9] | 16.955 | 23.605 | 21.155 | 27.33 | 33.732 | 31.844 | 88.082 | 88.309 | 8.082 | 74.375 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 37.93 | 32.72 | 29.29 | [35.8, 40.3] | [30.6, 35.1] | [26.3, 30.2] | 25.049 | 34.093 | 33.03 | 40.357 | 50.677 | 46.71 | 86.132 | 84.732 | 6.132 | 91.642 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 31.7 | 23.97 | 25.17 | [29.8, 33.5] | [22.3, 25.6] | [24.2, 26.5] | 17.835 | 25.298 | 23.35 | 26.115 | 33.275 | 31.204 | 86.751 | 85.691 | 6.751 | 73.003 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 35.25 | 28.12 | 29.49 | [34.1, 36.4] | [27.0, 29.2] | [27.9, 29.5] | 18.289 | 25.785 | 23.457 | 28.248 | 35.87 | 33.266 | 87.238 | 86.772 | 7.238 | 75.703 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 36.32 | 29.48 | 30.3 | [35.1, 37.4] | [28.3, 30.6] | [28.8, 30.4] | 17.738 | 24.82 | 22.834 | 27.853 | 35.194 | 32.762 | 87.996 | 87.365 | 7.996 | 75.573 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 16.33 | 13.17 | 16.91 | [12.1, 20.6] | [9.4, 16.7] | [13.9, 19.4] | 31.626 | 42.972 | 37.088 | 37.797 | 49.49 | 44.634 | 68.894 | 69.801 | -11.106 | 78.838 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 18.26 | 13.5 | 14.26 | [16.8, 19.8] | [12.1, 14.8] | [13.6, 15.4] | 19.007 | 25.624 | 23.645 | 23.254 | 29.623 | 27.577 | 89.544 | 89.091 | 9.544 | 75.494 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 22.83 | 16.43 | 17.4 | [21.1, 24.4] | [14.8, 18.0] | [16.6, 18.8] | 19.213 | 25.868 | 23.82 | 24.896 | 30.954 | 28.837 | 89.741 | 89.065 | 9.741 | 74.893 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 14.51 | 11.07 | 11.34 | [12.5, 16.4] | [9.4, 12.8] | [10.3, 12.8] | 18.857 | 25.444 | 23.495 | 22.056 | 28.612 | 26.5 | 89.4 | 89.114 | 9.4 | 75.932 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 18.26 | 13.5 | 14.26 | [16.7, 19.8] | [12.1, 14.8] | [13.6, 15.4] | 19.007 | 25.624 | 23.645 | 23.254 | 29.623 | 27.577 | 89.544 | 89.091 | 9.544 | 75.494 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 18.76 | 14.1 | 14.43 | [17.2, 20.3] | [12.7, 15.5] | [13.6, 15.6] | 18.525 | 24.745 | 23.165 | 22.804 | 28.808 | 27.073 | 90.339 | 89.676 | 10.339 | 75.343 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 10.04 | 7.67 | 9.64 | [5.4, 13.8] | [3.4, 10.7] | [6.7, 12.5] | 30.948 | 41.869 | 34.183 | 34.403 | 45.348 | 37.83 | 69.856 | 72.976 | -10.144 | 79.236 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.305 | 25.958 | 83.707 | 83.381 | 3.707 | 68.953 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 15.216 | 21.283 | 86.298 | 86.456 | 6.298 | 63.929 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 26.019 | 35.093 | 81.363 | 80.812 | 1.363 | 88.824 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.433 | 23.156 | 82.622 | 81.653 | 2.622 | 61.202 |
| test | Entrenamiento | todas | alta | todos | 68108 | 19.273 | 27.206 | 87.079 | 87.035 | 7.079 | 79.916 |
| test | Entrenamiento | todas | baja | todos | 69399 | 17.213 | 24.019 | 78.485 | 77.771 | -1.515 | 55.982 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.441 | 26.546 | 85.559 | 85.115 | 5.559 | 71.096 |
| test | Entrenamiento | todas | todas | calma | 204534 | 18.064 | 25.575 | 84.019 | 83.582 | 4.019 | 68.802 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 29.036 | 39.421 | 69.78 | 72.317 | -10.22 | 75.678 |
| test | Zero-shot | todas | todas | todos | 139255 | 17.003 | 23.089 | 85.578 | 84.707 | 5.578 | 63.184 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 18.016 | 24.502 | 83.935 | 83.235 | 3.935 | 64.519 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 16.138 | 21.809 | 86.982 | 85.996 | 6.982 | 62.042 |
| test | Zero-shot | todas | alta | todos | 38861 | 17.217 | 23.3 | 89.643 | 89.323 | 9.643 | 71.319 |
| test | Zero-shot | todas | baja | todos | 44574 | 17.623 | 24.213 | 80.347 | 78.738 | 0.347 | 56.22 |
| test | Zero-shot | todas | moderada | todos | 55820 | 16.36 | 21.996 | 86.924 | 86.698 | 6.924 | 63.08 |
| test | Zero-shot | todas | todas | calma | 136306 | 16.783 | 22.737 | 85.958 | 84.98 | 5.958 | 63.056 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 27.186 | 35.768 | 67.989 | 69.38 | -12.011 | 69.077 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.289 | 25.785 | 87.238 | 86.772 | 7.238 | 75.703 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.955 | 23.605 | 88.082 | 88.309 | 8.082 | 74.375 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 25.049 | 34.093 | 86.132 | 84.732 | 6.132 | 91.642 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.835 | 25.298 | 86.751 | 85.691 | 6.751 | 73.003 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.289 | 25.785 | 87.238 | 86.772 | 7.238 | 75.703 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.738 | 24.82 | 87.996 | 87.365 | 7.996 | 75.573 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.626 | 42.972 | 68.894 | 69.801 | -11.106 | 78.838 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 19.007 | 25.624 | 89.544 | 89.091 | 9.544 | 75.494 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 19.213 | 25.868 | 89.741 | 89.065 | 9.741 | 74.893 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 18.857 | 25.444 | 89.4 | 89.114 | 9.4 | 75.932 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 19.007 | 25.624 | 89.544 | 89.091 | 9.544 | 75.494 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 18.525 | 24.745 | 90.339 | 89.676 | 10.339 | 75.343 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 30.948 | 41.869 | 69.856 | 72.976 | -10.144 | 79.236 |

Tiempo: 771 s.
