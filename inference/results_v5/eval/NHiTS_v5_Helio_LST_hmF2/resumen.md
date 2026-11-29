# Evaluación NHiTS_v5_Helio_LST_hmF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 18.987 | 26.482 | 23.732 | -2.007 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 17.181 | 23.212 | 21.738 | -1.263 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 18.607 | 25.786 | 23.74 | -0.182 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 17.795 | 24.406 | 22.252 | -1.38 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 34.94 | 31.63 | 30.38 | [34.2, 35.6] | [30.9, 32.4] | [29.5, 30.5] | 19.238 | 26.833 | 24.051 | 29.57 | 39.246 | 34.547 | 79.073 | 78.702 | -0.927 | 58.274 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 36.45 | 30.05 | 31.1 | [35.2, 37.7] | [28.9, 31.3] | [29.8, 31.5] | 16.195 | 22.316 | 20.387 | 25.482 | 31.903 | 29.591 | 80.951 | 80.816 | 0.951 | 51.363 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 37.82 | 35.37 | 33.79 | [36.7, 38.9] | [34.3, 36.5] | [32.5, 34.2] | 26.544 | 35.373 | 32.184 | 42.687 | 54.732 | 48.607 | 75.336 | 74.78 | -4.664 | 75.923 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 30.29 | 27.01 | 25.75 | [29.1, 31.5] | [25.5, 28.5] | [24.5, 26.3] | 17.585 | 24.503 | 22.545 | 25.226 | 33.571 | 30.364 | 79.596 | 79.028 | -0.404 | 53.838 |
| test | Entrenamiento | todas | alta | todos | 68108 | 34.79 | 32.05 | 30.16 | [33.6, 36.2] | [30.8, 33.4] | [28.9, 30.7] | 20.305 | 28.199 | 24.474 | 31.141 | 41.502 | 35.043 | 79.271 | 79.28 | -0.729 | 62.41 |
| test | Entrenamiento | todas | baja | todos | 69399 | 35.7 | 33.62 | 31.03 | [34.6, 36.7] | [32.7, 34.6] | [30.1, 31.5] | 18.193 | 24.924 | 23.385 | 28.295 | 37.55 | 33.905 | 78.642 | 77.883 | -1.358 | 54.394 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 34.37 | 29.4 | 29.99 | [33.0, 35.7] | [28.0, 30.7] | [28.6, 30.4] | 19.237 | 27.28 | 24.267 | 29.313 | 38.642 | 34.665 | 79.3 | 78.907 | -0.7 | 58.099 |
| test | Entrenamiento | todas | todas | calma | 204534 | 35.39 | 32.14 | 30.67 | [34.7, 36.1] | [31.4, 32.9] | [29.8, 30.9] | 18.988 | 26.437 | 23.811 | 29.391 | 38.958 | 34.346 | 79.424 | 78.973 | -0.576 | 58.088 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 19.13 | 19.27 | 18.21 | [14.6, 23.5] | [14.6, 23.5] | [14.3, 20.6] | 30.384 | 40.716 | 34.439 | 37.573 | 50.436 | 42.107 | 63.423 | 65.527 | -16.577 | 66.554 |
| test | Zero-shot | todas | todas | todos | 139255 | 23.23 | 19.61 | 20.26 | [22.2, 24.2] | [18.7, 20.6] | [19.4, 20.7] | 17.388 | 23.515 | 21.943 | 22.649 | 29.252 | 27.517 | 78.99 | 78.68 | -1.01 | 53.133 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 23.42 | 21.37 | 20.94 | [22.3, 24.5] | [20.3, 22.4] | [19.9, 21.3] | 18.325 | 24.705 | 22.964 | 23.929 | 31.418 | 29.046 | 76.002 | 75.858 | -3.998 | 52.435 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 23.04 | 17.67 | 19.59 | [21.4, 24.5] | [16.2, 19.0] | [18.4, 20.4] | 16.588 | 22.448 | 21.049 | 21.554 | 27.265 | 26.177 | 81.545 | 81.151 | 1.545 | 53.73 |
| test | Zero-shot | todas | alta | todos | 38861 | 19.63 | 13.85 | 16.15 | [17.8, 21.5] | [12.3, 15.6] | [14.6, 17.0] | 17.031 | 23.133 | 21.194 | 21.191 | 26.853 | 25.277 | 81.339 | 81.008 | 1.339 | 54.886 |
| test | Zero-shot | todas | baja | todos | 44574 | 27.04 | 24.8 | 24.67 | [25.8, 28.3] | [23.5, 26.0] | [23.3, 25.0] | 18.06 | 24.64 | 23.444 | 24.752 | 32.763 | 31.12 | 78.351 | 77.862 | -1.649 | 53.836 |
| test | Zero-shot | todas | moderada | todos | 55820 | 22.21 | 17.95 | 18.42 | [20.6, 24.0] | [16.4, 19.6] | [17.4, 19.5] | 17.101 | 22.85 | 21.144 | 21.984 | 27.848 | 25.919 | 77.866 | 77.721 | -2.134 | 51.352 |
| test | Zero-shot | todas | todas | calma | 136306 | 23.73 | 20.29 | 20.58 | [22.7, 24.7] | [19.4, 21.2] | [19.7, 21.0] | 17.129 | 23.079 | 21.695 | 22.46 | 28.954 | 27.317 | 79.357 | 78.952 | -0.643 | 52.956 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 6.49 | 5.08 | 6.22 | [2.8, 10.3] | [0.6, 9.5] | [3.0, 8.6] | 29.356 | 38.635 | 33.077 | 31.392 | 40.703 | 35.27 | 62.021 | 64.472 | -17.979 | 61.341 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 32.5 | 26.33 | 27.37 | [31.3, 33.6] | [25.2, 27.3] | [25.5, 27.1] | 19.068 | 26.424 | 24.161 | 28.248 | 35.87 | 33.266 | 78.785 | 78.217 | -1.215 | 57.409 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 33.9 | 26.45 | 29.78 | [32.7, 35.2] | [25.3, 27.6] | [27.2, 28.9] | 18.064 | 24.809 | 22.361 | 27.33 | 33.732 | 31.844 | 78.636 | 78.295 | -1.364 | 54.314 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 37.76 | 33.25 | 30.65 | [35.5, 40.2] | [31.0, 35.7] | [26.9, 30.1] | 25.117 | 33.828 | 32.395 | 40.357 | 50.677 | 46.71 | 76.422 | 75.358 | -3.578 | 72.67 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 29.19 | 22.59 | 23.48 | [27.5, 31.0] | [21.0, 24.2] | [22.5, 24.6] | 18.491 | 25.76 | 23.878 | 26.115 | 33.275 | 31.204 | 79.496 | 78.893 | -0.504 | 56.459 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 32.5 | 26.33 | 27.37 | [31.3, 33.6] | [25.3, 27.4] | [25.6, 27.0] | 19.068 | 26.424 | 24.161 | 28.248 | 35.87 | 33.266 | 78.785 | 78.217 | -1.215 | 57.409 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 33.44 | 27.53 | 27.99 | [32.3, 34.5] | [26.4, 28.6] | [26.3, 27.8] | 18.539 | 25.505 | 23.593 | 27.853 | 35.194 | 32.762 | 79.454 | 78.772 | -0.546 | 57.056 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 15.7 | 12.99 | 16.54 | [11.5, 20.2] | [9.5, 16.4] | [13.3, 18.6] | 31.863 | 43.059 | 37.252 | 37.797 | 49.49 | 44.634 | 62.596 | 65.019 | -17.404 | 65.953 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 22.44 | 16.58 | 18.39 | [21.1, 24.0] | [15.3, 17.9] | [17.0, 18.8] | 18.037 | 24.712 | 22.507 | 23.254 | 29.623 | 27.577 | 81.433 | 81.276 | 1.433 | 58.18 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 28.86 | 22.53 | 23.3 | [27.2, 30.3] | [21.0, 23.9] | [22.4, 24.4] | 17.711 | 23.981 | 22.119 | 24.896 | 30.954 | 28.837 | 80.978 | 80.962 | 0.978 | 56.402 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 17.15 | 11.81 | 13.82 | [15.3, 18.8] | [10.2, 13.3] | [11.7, 14.1] | 18.274 | 25.233 | 22.838 | 22.056 | 28.612 | 26.5 | 81.765 | 81.545 | 1.765 | 59.477 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 22.44 | 16.58 | 18.39 | [20.9, 23.9] | [15.2, 17.9] | [17.0, 18.8] | 18.037 | 24.712 | 22.507 | 23.254 | 29.623 | 27.577 | 81.433 | 81.276 | 1.433 | 58.18 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 23.48 | 17.9 | 18.89 | [22.1, 24.9] | [16.6, 19.1] | [17.5, 19.3] | 17.45 | 23.652 | 21.959 | 22.804 | 28.808 | 27.073 | 82.128 | 81.744 | 2.128 | 57.67 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 5.35 | 4.36 | 6.78 | [0.8, 9.4] | [-0.7, 8.4] | [3.4, 9.2] | 32.562 | 43.372 | 35.266 | 34.403 | 45.348 | 37.83 | 64.218 | 67.515 | -15.782 | 70.811 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 19.238 | 26.833 | 79.073 | 78.702 | -0.927 | 58.274 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 16.195 | 22.316 | 80.951 | 80.816 | 0.951 | 51.363 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 26.544 | 35.373 | 75.336 | 74.78 | -4.664 | 75.923 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 17.585 | 24.503 | 79.596 | 79.028 | -0.404 | 53.838 |
| test | Entrenamiento | todas | alta | todos | 68108 | 20.305 | 28.199 | 79.271 | 79.28 | -0.729 | 62.41 |
| test | Entrenamiento | todas | baja | todos | 69399 | 18.193 | 24.924 | 78.642 | 77.883 | -1.358 | 54.394 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 19.237 | 27.28 | 79.3 | 78.907 | -0.7 | 58.099 |
| test | Entrenamiento | todas | todas | calma | 204534 | 18.988 | 26.437 | 79.424 | 78.973 | -0.576 | 58.088 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 30.384 | 40.716 | 63.423 | 65.527 | -16.577 | 66.554 |
| test | Zero-shot | todas | todas | todos | 139255 | 17.388 | 23.515 | 78.99 | 78.68 | -1.01 | 53.133 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 18.325 | 24.705 | 76.002 | 75.858 | -3.998 | 52.435 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 16.588 | 22.448 | 81.545 | 81.151 | 1.545 | 53.73 |
| test | Zero-shot | todas | alta | todos | 38861 | 17.031 | 23.133 | 81.339 | 81.008 | 1.339 | 54.886 |
| test | Zero-shot | todas | baja | todos | 44574 | 18.06 | 24.64 | 78.351 | 77.862 | -1.649 | 53.836 |
| test | Zero-shot | todas | moderada | todos | 55820 | 17.101 | 22.85 | 77.866 | 77.721 | -2.134 | 51.352 |
| test | Zero-shot | todas | todas | calma | 136306 | 17.129 | 23.079 | 79.357 | 78.952 | -0.643 | 52.956 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 29.356 | 38.635 | 62.021 | 64.472 | -17.979 | 61.341 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 19.068 | 26.424 | 78.785 | 78.217 | -1.215 | 57.409 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 18.064 | 24.809 | 78.636 | 78.295 | -1.364 | 54.314 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 25.117 | 33.828 | 76.422 | 75.358 | -3.578 | 72.67 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 18.491 | 25.76 | 79.496 | 78.893 | -0.504 | 56.459 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 19.068 | 26.424 | 78.785 | 78.217 | -1.215 | 57.409 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 18.539 | 25.505 | 79.454 | 78.772 | -0.546 | 57.056 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.863 | 43.059 | 62.596 | 65.019 | -17.404 | 65.953 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 18.037 | 24.712 | 81.433 | 81.276 | 1.433 | 58.18 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 17.711 | 23.981 | 80.978 | 80.962 | 0.978 | 56.402 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 18.274 | 25.233 | 81.765 | 81.545 | 1.765 | 59.477 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 18.037 | 24.712 | 81.433 | 81.276 | 1.433 | 58.18 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 17.45 | 23.652 | 82.128 | 81.744 | 2.128 | 57.67 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 32.562 | 43.372 | 64.218 | 67.515 | -15.782 | 70.811 |

Tiempo: 763 s.
