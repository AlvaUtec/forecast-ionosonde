# Evaluación Transformer_v5_Helio_LST_hmF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.94 | 25.511 | 22.572 | 0.025 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 16.24 | 22.329 | 20.872 | -1.954 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.558 | 24.689 | 22.543 | -0.532 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 17.235 | 23.609 | 21.569 | -2.815 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 38.54 | 34.14 | 33.8 | [37.8, 39.2] | [33.3, 35.0] | [32.8, 33.9] | 18.174 | 25.846 | 22.871 | 29.57 | 39.246 | 34.547 | 75.8 | 75.726 | -4.2 | 51.382 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.25 | 34.05 | 35.67 | [40.1, 42.5] | [32.8, 35.4] | [34.3, 36.0] | 14.971 | 21.038 | 19.037 | 25.482 | 31.903 | 29.591 | 75.944 | 75.962 | -4.056 | 42.676 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 40.47 | 36.62 | 36.19 | [39.2, 41.8] | [35.2, 38.1] | [34.9, 36.7] | 25.411 | 34.687 | 31.017 | 42.687 | 54.732 | 48.607 | 73.131 | 73.146 | -6.869 | 68.385 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 33.7 | 30.19 | 29.02 | [32.4, 35.0] | [28.7, 31.7] | [27.7, 29.6] | 16.725 | 23.438 | 21.553 | 25.226 | 33.571 | 30.364 | 77.372 | 77.268 | -2.628 | 49.156 |
| test | Entrenamiento | todas | alta | todos | 68108 | 38.27 | 34.02 | 33.62 | [36.9, 39.7] | [32.4, 35.6] | [32.3, 34.2] | 19.224 | 27.384 | 23.262 | 31.141 | 41.502 | 35.043 | 75.247 | 75.228 | -4.753 | 53.943 |
| test | Entrenamiento | todas | baja | todos | 69399 | 39.43 | 36.55 | 34.38 | [38.3, 40.5] | [35.3, 37.8] | [33.3, 34.9] | 17.139 | 23.826 | 22.248 | 28.295 | 37.55 | 33.905 | 76.285 | 76.034 | -3.715 | 49.051 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 37.98 | 32.15 | 33.42 | [36.6, 39.3] | [30.7, 33.7] | [32.0, 33.8] | 18.179 | 26.218 | 23.08 | 29.313 | 38.642 | 34.665 | 75.856 | 75.949 | -4.144 | 51.204 |
| test | Entrenamiento | todas | todas | calma | 204534 | 38.93 | 34.54 | 34.03 | [38.2, 39.7] | [33.6, 35.5] | [33.1, 34.2] | 17.95 | 25.501 | 22.657 | 29.391 | 38.958 | 34.346 | 76.09 | 75.931 | -3.91 | 51.139 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 25.04 | 24.34 | 24 | [19.1, 30.8] | [18.3, 29.9] | [19.3, 27.3] | 28.165 | 38.162 | 32.003 | 37.573 | 50.436 | 42.107 | 62.9 | 65.347 | -17.1 | 62.177 |
| test | Zero-shot | todas | todas | todos | 139255 | 27.1 | 22.4 | 23.36 | [26.1, 28.1] | [21.5, 23.4] | [22.6, 23.9] | 16.512 | 22.7 | 21.089 | 22.649 | 29.252 | 27.517 | 76.201 | 76.045 | -3.799 | 47.089 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 28.06 | 24.52 | 24.55 | [26.9, 29.1] | [23.3, 25.6] | [23.4, 25.1] | 17.215 | 23.715 | 21.917 | 23.929 | 31.418 | 29.046 | 74.483 | 74.425 | -5.517 | 47.121 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 26.18 | 20.06 | 22.21 | [24.6, 27.6] | [18.5, 21.4] | [21.1, 23.2] | 15.911 | 21.794 | 20.365 | 21.554 | 27.265 | 26.177 | 77.67 | 77.463 | -2.33 | 47.061 |
| test | Zero-shot | todas | alta | todos | 38861 | 23.45 | 17.28 | 19.71 | [21.4, 25.5] | [15.5, 19.0] | [18.3, 21.0] | 16.222 | 22.214 | 20.294 | 21.191 | 26.853 | 25.277 | 78.39 | 78.159 | -1.61 | 49.042 |
| test | Zero-shot | todas | baja | todos | 44574 | 28.41 | 25.44 | 25.82 | [27.0, 29.8] | [23.8, 27.0] | [24.3, 26.4] | 17.721 | 24.427 | 23.087 | 24.752 | 32.763 | 31.12 | 75.084 | 74.934 | -4.916 | 48.786 |
| test | Zero-shot | todas | moderada | todos | 55820 | 28.36 | 22.53 | 23.3 | [26.8, 30.0] | [20.9, 24.1] | [22.4, 24.4] | 15.748 | 21.575 | 19.879 | 21.984 | 27.848 | 25.919 | 75.57 | 75.503 | -4.43 | 44.373 |
| test | Zero-shot | todas | todas | calma | 136306 | 27.59 | 23.01 | 23.66 | [26.6, 28.5] | [22.1, 23.9] | [22.8, 24.3] | 16.264 | 22.291 | 20.854 | 22.46 | 28.954 | 27.317 | 76.499 | 76.298 | -3.501 | 46.824 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 10.89 | 9.25 | 8.93 | [6.7, 15.3] | [4.7, 13.4] | [5.2, 12.2] | 27.975 | 36.94 | 32.12 | 31.392 | 40.703 | 35.27 | 62.428 | 64.199 | -17.572 | 59.34 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 36.21 | 28.89 | 30.61 | [35.0, 37.5] | [27.7, 30.1] | [28.9, 30.5] | 18.018 | 25.508 | 23.082 | 28.248 | 35.87 | 33.266 | 75.165 | 74.49 | -4.835 | 50.751 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.66 | 31.43 | 35.3 | [38.4, 40.9] | [30.3, 32.7] | [32.8, 34.5] | 16.491 | 23.13 | 20.603 | 27.33 | 33.732 | 31.844 | 73.728 | 72.798 | -6.272 | 45.097 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 38.2 | 31.14 | 28.55 | [35.5, 40.7] | [28.1, 34.0] | [24.9, 29.3] | 24.942 | 34.896 | 33.375 | 40.357 | 50.677 | 46.71 | 69.555 | 68.787 | -10.445 | 60.832 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 32.23 | 25.41 | 26.38 | [30.2, 33.9] | [23.5, 27.0] | [25.3, 27.6] | 17.698 | 24.819 | 22.972 | 26.115 | 33.275 | 31.204 | 77.824 | 77.786 | -2.176 | 53.361 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 36.21 | 28.89 | 30.61 | [35.0, 37.3] | [27.7, 30.0] | [28.9, 30.4] | 18.018 | 25.508 | 23.082 | 28.248 | 35.87 | 33.266 | 75.165 | 74.49 | -4.835 | 50.751 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 37.16 | 29.92 | 31.19 | [35.9, 38.3] | [28.7, 31.1] | [29.6, 31.3] | 17.502 | 24.663 | 22.543 | 27.853 | 35.194 | 32.762 | 75.768 | 74.984 | -4.232 | 50.172 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 19.28 | 17.24 | 20.1 | [15.3, 23.7] | [13.4, 21.2] | [16.8, 22.1] | 30.51 | 40.956 | 35.664 | 37.797 | 49.49 | 44.634 | 60.577 | 60.961 | -19.423 | 64.766 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 24.84 | 19.24 | 20.8 | [23.4, 26.4] | [17.9, 20.6] | [20.0, 21.7] | 17.477 | 23.923 | 21.841 | 23.254 | 29.623 | 27.577 | 78.326 | 78.464 | -1.674 | 53.783 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 32.35 | 25.47 | 26.35 | [30.7, 33.9] | [23.8, 27.1] | [25.4, 27.7] | 16.842 | 23.072 | 21.238 | 24.896 | 30.954 | 28.837 | 78.271 | 78.622 | -1.729 | 51.344 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 18.66 | 14.28 | 15.64 | [16.7, 20.5] | [12.4, 16.1] | [14.4, 16.8] | 17.941 | 24.526 | 22.357 | 22.056 | 28.612 | 26.5 | 78.367 | 78.328 | -1.633 | 55.563 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 24.84 | 19.24 | 20.8 | [23.4, 26.3] | [17.8, 20.7] | [19.9, 21.8] | 17.477 | 23.923 | 21.841 | 23.254 | 29.623 | 27.577 | 78.326 | 78.464 | -1.674 | 53.783 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 25.84 | 20.51 | 21.22 | [24.4, 27.2] | [19.2, 21.8] | [20.3, 22.2] | 16.913 | 22.899 | 21.328 | 22.804 | 28.808 | 27.073 | 78.8 | 78.784 | -1.2 | 52.91 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 8.57 | 7.47 | 10.11 | [3.1, 13.7] | [0.7, 13.2] | [6.5, 13.5] | 31.455 | 41.963 | 34.007 | 34.403 | 45.348 | 37.83 | 66.585 | 69.182 | -13.415 | 75.405 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.174 | 25.846 | 75.8 | 75.726 | -4.2 | 51.382 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.971 | 21.038 | 75.944 | 75.962 | -4.056 | 42.676 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.411 | 34.687 | 73.131 | 73.146 | -6.869 | 68.385 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.725 | 23.438 | 77.372 | 77.268 | -2.628 | 49.156 |
| test | Entrenamiento | todas | alta | todos | 68108 | 19.224 | 27.384 | 75.247 | 75.228 | -4.753 | 53.943 |
| test | Entrenamiento | todas | baja | todos | 69399 | 17.139 | 23.826 | 76.285 | 76.034 | -3.715 | 49.051 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.179 | 26.218 | 75.856 | 75.949 | -4.144 | 51.204 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.95 | 25.501 | 76.09 | 75.931 | -3.91 | 51.139 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.165 | 38.162 | 62.9 | 65.347 | -17.1 | 62.177 |
| test | Zero-shot | todas | todas | todos | 139255 | 16.512 | 22.7 | 76.201 | 76.045 | -3.799 | 47.089 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.215 | 23.715 | 74.483 | 74.425 | -5.517 | 47.121 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 15.911 | 21.794 | 77.67 | 77.463 | -2.33 | 47.061 |
| test | Zero-shot | todas | alta | todos | 38861 | 16.222 | 22.214 | 78.39 | 78.159 | -1.61 | 49.042 |
| test | Zero-shot | todas | baja | todos | 44574 | 17.721 | 24.427 | 75.084 | 74.934 | -4.916 | 48.786 |
| test | Zero-shot | todas | moderada | todos | 55820 | 15.748 | 21.575 | 75.57 | 75.503 | -4.43 | 44.373 |
| test | Zero-shot | todas | todas | calma | 136306 | 16.264 | 22.291 | 76.499 | 76.298 | -3.501 | 46.824 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 27.975 | 36.94 | 62.428 | 64.199 | -17.572 | 59.34 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.018 | 25.508 | 75.165 | 74.49 | -4.835 | 50.751 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.491 | 23.13 | 73.728 | 72.798 | -6.272 | 45.097 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.942 | 34.896 | 69.555 | 68.787 | -10.445 | 60.832 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.698 | 24.819 | 77.824 | 77.786 | -2.176 | 53.361 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.018 | 25.508 | 75.165 | 74.49 | -4.835 | 50.751 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.502 | 24.663 | 75.768 | 74.984 | -4.232 | 50.172 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.51 | 40.956 | 60.577 | 60.961 | -19.423 | 64.766 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 17.477 | 23.923 | 78.326 | 78.464 | -1.674 | 53.783 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 16.842 | 23.072 | 78.271 | 78.622 | -1.729 | 51.344 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 17.941 | 24.526 | 78.367 | 78.328 | -1.633 | 55.563 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 17.477 | 23.923 | 78.326 | 78.464 | -1.674 | 53.783 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 16.913 | 22.899 | 78.8 | 78.784 | -1.2 | 52.91 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 31.455 | 41.963 | 66.585 | 69.182 | -13.415 | 75.405 |

Tiempo: 829 s.
