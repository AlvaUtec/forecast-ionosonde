# Evaluación TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.606 | 25.143 | 22.215 | -0.234 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 25.217 | 33.816 | 30.709 | -0.784 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.287 | 24.528 | 22.309 | -1.546 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.774 | 37.38 | 31.354 | -0.435 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.71 | 35.05 | 34.85 | [39.0, 40.4] | [34.3, 35.9] | [34.0, 35.0] | 17.829 | 25.492 | 22.509 | 29.57 | 39.246 | 34.547 | 73.326 | 73.228 | -6.674 | 48.621 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.96 | 34.94 | 36.68 | [40.9, 43.1] | [33.7, 36.2] | [35.5, 37.1] | 14.79 | 20.755 | 18.737 | 25.482 | 31.903 | 29.591 | 74.198 | 74.472 | -5.802 | 41.386 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 40.9 | 37.34 | 36.51 | [39.7, 42.1] | [36.1, 38.6] | [35.5, 37.2] | 25.226 | 34.297 | 30.862 | 42.687 | 54.732 | 48.607 | 68.289 | 67.771 | -11.711 | 62.811 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 36.13 | 31.4 | 30.92 | [35.0, 37.3] | [29.9, 33.0] | [29.8, 31.4] | 16.111 | 23.031 | 20.975 | 25.226 | 33.571 | 30.364 | 75.693 | 75.631 | -4.307 | 46.732 |
| test | Entrenamiento | todas | alta | todos | 68108 | 40.13 | 35.68 | 35.36 | [38.8, 41.6] | [34.1, 37.3] | [34.2, 36.1] | 18.644 | 26.696 | 22.653 | 31.141 | 41.502 | 35.043 | 72.732 | 73.086 | -7.268 | 50.122 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40.18 | 37.07 | 34.94 | [39.2, 41.1] | [36.0, 38.1] | [34.1, 35.4] | 16.926 | 23.63 | 22.06 | 28.295 | 37.55 | 33.905 | 74.687 | 74.06 | -5.313 | 47.751 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.84 | 32.58 | 34.21 | [37.5, 40.1] | [31.1, 34.0] | [32.8, 34.6] | 17.928 | 26.052 | 22.807 | 29.313 | 38.642 | 34.665 | 72.573 | 72.542 | -7.427 | 48.036 |
| test | Entrenamiento | todas | todas | calma | 204534 | 40.12 | 35.49 | 35.1 | [39.4, 40.8] | [34.7, 36.2] | [34.3, 35.4] | 17.601 | 25.131 | 22.29 | 29.391 | 38.958 | 34.346 | 73.565 | 73.374 | -6.435 | 48.379 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 25.49 | 24.18 | 24.58 | [21.2, 29.7] | [19.1, 29.3] | [21.1, 27.2] | 27.996 | 38.239 | 31.758 | 37.573 | 50.436 | 42.107 | 62.682 | 64.439 | -17.318 | 59.38 |
| test | Zero-shot | todas | todas | todos | 139255 | -12.45 | -16.66 | -12.65 | [-14.0, -11.0] | [-18.2, -15.0] | [-13.6, -11.6] | 25.469 | 34.127 | 30.998 | 22.649 | 29.252 | 27.517 | 55.683 | 56.159 | -24.317 | 46.791 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.78 | 13.78 | 14.3 | [16.7, 18.8] | [12.6, 15.0] | [13.0, 14.6] | 19.676 | 27.088 | 24.893 | 23.929 | 31.418 | 29.046 | 66.925 | 67.39 | -13.075 | 46.487 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -41.14 | -43.6 | -38.84 | [-43.8, -38.5] | [-46.0, -41.4] | [-40.3, -36.7] | 30.422 | 39.152 | 36.344 | 21.554 | 27.265 | 26.177 | 46.074 | 46.324 | -33.926 | 47.051 |
| test | Zero-shot | todas | alta | todos | 38861 | -15.78 | -26.55 | -17.32 | [-18.7, -12.8] | [-29.3, -23.6] | [-19.6, -16.0] | 24.535 | 33.982 | 29.653 | 21.191 | 26.853 | 25.277 | 59.579 | 60.172 | -20.421 | 48.07 |
| test | Zero-shot | todas | baja | todos | 44574 | -11.07 | -10.3 | -7.79 | [-13.2, -9.0] | [-12.6, -8.3] | [-9.2, -6.3] | 27.492 | 36.138 | 33.546 | 24.752 | 32.763 | 31.12 | 54.617 | 55.526 | -25.383 | 49.44 |
| test | Zero-shot | todas | moderada | todos | 55820 | -11.47 | -16.83 | -14.56 | [-14.0, -9.0] | [-19.4, -14.3] | [-15.8, -12.5] | 24.505 | 32.536 | 29.694 | 21.984 | 27.848 | 25.919 | 53.823 | 53.812 | -26.177 | 43.785 |
| test | Zero-shot | todas | todas | calma | 136306 | -12.5 | -16.82 | -12.71 | [-14.1, -11.0] | [-18.4, -15.3] | [-13.7, -11.7] | 25.268 | 33.824 | 30.79 | 22.46 | 28.954 | 27.317 | 55.728 | 56.212 | -24.272 | 46.464 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -10.86 | -12.98 | -13.21 | [-20.4, -2.8] | [-22.8, -3.1] | [-19.0, -8.3] | 34.801 | 45.985 | 39.929 | 31.392 | 40.703 | 35.27 | 53.611 | 55.386 | -26.389 | 61.888 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 37.28 | 29.75 | 31.48 | [36.1, 38.5] | [28.6, 30.9] | [29.8, 31.4] | 17.718 | 25.199 | 22.795 | 28.248 | 35.87 | 33.266 | 71.103 | 70.006 | -8.897 | 46.283 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 40.36 | 31.96 | 36 | [39.2, 41.6] | [30.8, 33.2] | [33.5, 35.1] | 16.298 | 22.953 | 20.381 | 27.33 | 33.732 | 31.844 | 68.375 | 66.863 | -11.625 | 39.918 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 40.09 | 34.17 | 30.79 | [37.8, 42.3] | [31.7, 36.6] | [27.9, 31.8] | 24.179 | 33.358 | 32.326 | 40.357 | 50.677 | 46.71 | 64.955 | 63.72 | -15.045 | 54.852 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 33.32 | 25.45 | 26.88 | [31.4, 35.1] | [23.7, 27.1] | [25.7, 27.9] | 17.414 | 24.807 | 22.816 | 26.115 | 33.275 | 31.204 | 75.052 | 74.989 | -4.948 | 49.9 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 37.28 | 29.75 | 31.48 | [36.1, 38.4] | [28.6, 30.8] | [29.8, 31.3] | 17.718 | 25.199 | 22.795 | 28.248 | 35.87 | 33.266 | 71.103 | 70.006 | -8.897 | 46.283 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 38.23 | 30.85 | 32.08 | [37.0, 39.4] | [29.7, 32.0] | [30.5, 32.1] | 17.206 | 24.338 | 22.253 | 27.853 | 35.194 | 32.762 | 71.722 | 70.475 | -8.278 | 45.886 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 20.31 | 17.48 | 20.1 | [16.8, 24.3] | [14.6, 20.5] | [17.2, 21.8] | 30.12 | 40.838 | 35.663 | 37.797 | 49.49 | 44.634 | 56.13 | 56.536 | -23.87 | 55.896 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -14.64 | -25.47 | -14.47 | [-16.7, -12.4] | [-27.3, -23.3] | [-16.5, -13.9] | 26.659 | 37.168 | 31.568 | 23.254 | 29.623 | 27.577 | 58.37 | 59.58 | -21.63 | 50.299 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 25.08 | 16.4 | 18.13 | [23.3, 26.9] | [14.7, 18.2] | [17.2, 19.5] | 18.651 | 25.877 | 23.61 | 24.896 | 30.954 | 28.837 | 73.404 | 73.993 | -6.596 | 50.778 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -47.36 | -52.38 | -44.79 | [-50.7, -44.2] | [-55.5, -49.4] | [-48.4, -44.0] | 32.503 | 43.599 | 38.369 | 22.056 | 28.612 | 26.5 | 47.4 | 47.261 | -32.6 | 49.949 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -14.64 | -25.47 | -14.47 | [-16.7, -12.4] | [-27.5, -23.5] | [-16.5, -13.9] | 26.659 | 37.168 | 31.568 | 23.254 | 29.623 | 27.577 | 58.37 | 59.58 | -21.63 | 50.299 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -14.65 | -26.24 | -14.88 | [-16.8, -12.5] | [-28.5, -24.1] | [-16.9, -14.2] | 26.144 | 36.368 | 31.102 | 22.804 | 28.808 | 27.073 | 58.687 | 59.797 | -21.313 | 49.788 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -14.59 | -17.48 | -15.24 | [-22.1, -8.2] | [-23.9, -12.1] | [-20.0, -11.2] | 39.424 | 53.275 | 43.597 | 34.403 | 45.348 | 37.83 | 50.525 | 53.125 | -29.475 | 62.969 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.829 | 25.492 | 73.326 | 73.228 | -6.674 | 48.621 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.79 | 20.755 | 74.198 | 74.472 | -5.802 | 41.386 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.226 | 34.297 | 68.289 | 67.771 | -11.711 | 62.811 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.111 | 23.031 | 75.693 | 75.631 | -4.307 | 46.732 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.644 | 26.696 | 72.732 | 73.086 | -7.268 | 50.122 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.926 | 23.63 | 74.687 | 74.06 | -5.313 | 47.751 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.928 | 26.052 | 72.573 | 72.542 | -7.427 | 48.036 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.601 | 25.131 | 73.565 | 73.374 | -6.435 | 48.379 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 27.996 | 38.239 | 62.682 | 64.439 | -17.318 | 59.38 |
| test | Zero-shot | todas | todas | todos | 139255 | 25.469 | 34.127 | 55.683 | 56.159 | -24.317 | 46.791 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.676 | 27.088 | 66.925 | 67.39 | -13.075 | 46.487 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 30.422 | 39.152 | 46.074 | 46.324 | -33.926 | 47.051 |
| test | Zero-shot | todas | alta | todos | 38861 | 24.535 | 33.982 | 59.579 | 60.172 | -20.421 | 48.07 |
| test | Zero-shot | todas | baja | todos | 44574 | 27.492 | 36.138 | 54.617 | 55.526 | -25.383 | 49.44 |
| test | Zero-shot | todas | moderada | todos | 55820 | 24.505 | 32.536 | 53.823 | 53.812 | -26.177 | 43.785 |
| test | Zero-shot | todas | todas | calma | 136306 | 25.268 | 33.824 | 55.728 | 56.212 | -24.272 | 46.464 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 34.801 | 45.985 | 53.611 | 55.386 | -26.389 | 61.888 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.718 | 25.199 | 71.103 | 70.006 | -8.897 | 46.283 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.298 | 22.953 | 68.375 | 66.863 | -11.625 | 39.918 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.179 | 33.358 | 64.955 | 63.72 | -15.045 | 54.852 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.414 | 24.807 | 75.052 | 74.989 | -4.948 | 49.9 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.718 | 25.199 | 71.103 | 70.006 | -8.897 | 46.283 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.206 | 24.338 | 71.722 | 70.475 | -8.278 | 45.886 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.12 | 40.838 | 56.13 | 56.536 | -23.87 | 55.896 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.659 | 37.168 | 58.37 | 59.58 | -21.63 | 50.299 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 18.651 | 25.877 | 73.404 | 73.993 | -6.596 | 50.778 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 32.503 | 43.599 | 47.4 | 47.261 | -32.6 | 49.949 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.659 | 37.168 | 58.37 | 59.58 | -21.63 | 50.299 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 26.144 | 36.368 | 58.687 | 59.797 | -21.313 | 49.788 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 39.424 | 53.275 | 50.525 | 53.125 | -29.475 | 62.969 |

Tiempo: 806 s.
