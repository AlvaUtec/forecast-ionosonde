# Evaluación TFT_v5_Helio_hmF2_d0.2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.624 | 25.024 | 22.23 | -2.281 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 23.072 | 30.947 | 28.268 | -2.112 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.614 | 24.893 | 22.637 | -4.476 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.424 | 36.747 | 31.019 | -4.838 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.59 | 35.32 | 34.74 | [38.9, 40.3] | [34.6, 36.1] | [33.9, 35.0] | 17.863 | 25.385 | 22.544 | 29.57 | 39.246 | 34.547 | 81.495 | 81.374 | 1.495 | 57.362 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.89 | 34.73 | 36.43 | [40.8, 43.1] | [33.4, 36.1] | [35.2, 36.9] | 14.807 | 20.823 | 18.81 | 25.482 | 31.903 | 29.591 | 83.015 | 83.055 | 3.015 | 49.827 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.55 | 38.31 | 37.19 | [40.5, 42.7] | [37.2, 39.5] | [36.2, 37.9] | 24.95 | 33.763 | 30.529 | 42.687 | 54.732 | 48.607 | 76.24 | 76.232 | -3.76 | 72.377 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.14 | 31 | 30.1 | [33.9, 36.3] | [29.5, 32.6] | [28.9, 30.6] | 16.362 | 23.166 | 21.225 | 25.226 | 33.571 | 30.364 | 83.354 | 83.056 | 3.354 | 55.242 |
| test | Entrenamiento | todas | alta | todos | 68108 | 39.67 | 36.01 | 34.94 | [38.4, 41.1] | [34.6, 37.7] | [33.8, 35.7] | 18.788 | 26.557 | 22.8 | 31.141 | 41.502 | 35.043 | 79.767 | 80.108 | -0.233 | 58.378 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40.05 | 36.74 | 34.7 | [39.0, 41.1] | [35.6, 37.8] | [33.7, 35.2] | 16.963 | 23.754 | 22.138 | 28.295 | 37.55 | 33.905 | 83.075 | 82.599 | 3.075 | 56.568 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 39.09 | 33.31 | 34.57 | [37.7, 40.3] | [32.0, 34.6] | [33.3, 35.0] | 17.855 | 25.772 | 22.68 | 29.313 | 38.642 | 34.665 | 81.607 | 81.495 | 1.607 | 57.164 |
| test | Entrenamiento | todas | todas | calma | 204534 | 40.06 | 35.83 | 35.03 | [39.3, 40.7] | [35.1, 36.6] | [34.3, 35.3] | 17.616 | 24.998 | 22.316 | 29.391 | 38.958 | 34.346 | 81.863 | 81.591 | 1.863 | 57.156 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 23.24 | 22.85 | 22.78 | [18.0, 28.4] | [17.5, 28.3] | [18.7, 25.9] | 28.842 | 38.909 | 32.514 | 37.573 | 50.436 | 42.107 | 65.121 | 67.284 | -14.879 | 66.518 |
| test | Zero-shot | todas | todas | todos | 139255 | -2.83 | -6.72 | -3.78 | [-4.2, -1.4] | [-8.2, -5.2] | [-4.7, -2.8] | 23.29 | 31.218 | 28.557 | 22.649 | 29.252 | 27.517 | 67.247 | 67.485 | -12.753 | 55.174 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 16.39 | 13.03 | 13.23 | [15.2, 17.5] | [11.8, 14.3] | [12.0, 13.8] | 20.007 | 27.323 | 25.202 | 23.929 | 31.418 | 29.046 | 74.648 | 74.805 | -5.352 | 54.945 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -21.07 | -25.43 | -20.31 | [-23.6, -18.6] | [-27.8, -23.2] | [-21.9, -18.5] | 26.096 | 34.198 | 31.495 | 21.554 | 27.265 | 26.177 | 60.921 | 61.075 | -19.079 | 55.368 |
| test | Zero-shot | todas | alta | todos | 38861 | -7.74 | -16.94 | -9.55 | [-11.0, -4.7] | [-19.7, -14.2] | [-11.7, -7.8] | 22.832 | 31.404 | 27.69 | 21.191 | 26.853 | 25.277 | 69.918 | 70.495 | -10.082 | 56.974 |
| test | Zero-shot | todas | baja | todos | 44574 | -0.81 | -0.48 | 0.95 | [-2.8, 1.2] | [-2.6, 1.5] | [-0.5, 2.1] | 24.953 | 32.919 | 30.824 | 24.752 | 32.763 | 31.12 | 63.896 | 64.47 | -16.104 | 55.856 |
| test | Zero-shot | todas | moderada | todos | 55820 | -1.35 | -6.49 | -4.78 | [-3.7, 1.0] | [-8.9, -4.1] | [-6.0, -2.8] | 22.281 | 29.654 | 27.158 | 21.984 | 27.848 | 25.919 | 68.063 | 67.999 | -11.937 | 53.375 |
| test | Zero-shot | todas | todas | calma | 136306 | -2.61 | -6.49 | -3.71 | [-4.1, -1.1] | [-8.0, -5.0] | [-4.7, -2.8] | 23.046 | 30.833 | 28.331 | 22.46 | 28.954 | 27.317 | 67.449 | 67.627 | -12.551 | 54.913 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -10.19 | -12.01 | -9.92 | [-19.0, -1.8] | [-22.5, -1.8] | [-15.7, -4.7] | 34.59 | 45.591 | 38.771 | 31.392 | 40.703 | 35.27 | 57.918 | 59.033 | -22.082 | 67.208 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 36.03 | 28.45 | 30.41 | [34.8, 37.2] | [27.2, 29.6] | [28.6, 30.3] | 18.071 | 25.665 | 23.15 | 28.248 | 35.87 | 33.266 | 79.316 | 78.628 | -0.684 | 55.957 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.31 | 30.26 | 35.04 | [38.0, 40.6] | [29.0, 31.6] | [32.2, 34.0] | 16.588 | 23.525 | 20.687 | 27.33 | 33.732 | 31.844 | 78.271 | 77.507 | -1.729 | 49.018 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 40.37 | 34.1 | 30.7 | [38.2, 42.6] | [31.7, 36.7] | [27.7, 31.7] | 24.064 | 33.394 | 32.368 | 40.357 | 50.677 | 46.71 | 74.49 | 73.165 | -5.51 | 66.792 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 31.31 | 23.87 | 25.31 | [29.4, 33.2] | [22.1, 25.7] | [24.0, 26.5] | 17.938 | 25.331 | 23.307 | 26.115 | 33.275 | 31.204 | 81.431 | 81.26 | 1.431 | 59.536 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 36.03 | 28.45 | 30.41 | [34.7, 37.2] | [27.3, 29.6] | [28.6, 30.2] | 18.071 | 25.665 | 23.15 | 28.248 | 35.87 | 33.266 | 79.316 | 78.628 | -0.684 | 55.957 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 37.13 | 29.79 | 31.12 | [35.9, 38.4] | [28.6, 31.0] | [29.4, 31.1] | 17.511 | 24.71 | 22.566 | 27.853 | 35.194 | 32.762 | 80.094 | 79.207 | 0.094 | 55.562 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 16.34 | 13.73 | 16.96 | [12.1, 20.4] | [10.3, 17.2] | [13.9, 18.8] | 31.623 | 42.695 | 37.064 | 37.797 | 49.49 | 44.634 | 60.481 | 61.765 | -19.519 | 65.532 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -13.41 | -23.53 | -13.4 | [-15.6, -11.0] | [-25.6, -21.1] | [-14.9, -12.2] | 26.373 | 36.592 | 31.272 | 23.254 | 29.623 | 27.577 | 64.641 | 65.742 | -15.359 | 58.205 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 21.72 | 13.01 | 15.25 | [19.7, 23.8] | [11.1, 14.8] | [14.7, 17.3] | 19.488 | 26.928 | 24.44 | 24.896 | 30.954 | 28.837 | 77.626 | 78.291 | -2.374 | 59.028 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -42.35 | -47.74 | -40.04 | [-46.0, -39.1] | [-51.2, -44.6] | [-43.2, -38.4] | 31.397 | 42.272 | 37.111 | 22.056 | 28.612 | 26.5 | 55.166 | 55.015 | -24.834 | 57.604 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -13.41 | -23.53 | -13.4 | [-15.8, -11.2] | [-25.7, -21.3] | [-14.9, -12.1] | 26.373 | 36.592 | 31.272 | 23.254 | 29.623 | 27.577 | 64.641 | 65.742 | -15.359 | 58.205 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -13 | -23.56 | -13.59 | [-15.4, -10.8] | [-25.9, -21.3] | [-15.1, -12.3] | 25.77 | 35.594 | 30.752 | 22.804 | 28.808 | 27.073 | 65.118 | 66.086 | -14.882 | 57.75 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -20.09 | -23.23 | -20.71 | [-28.0, -13.4] | [-31.0, -16.7] | [-25.6, -15.8] | 41.314 | 55.883 | 45.664 | 34.403 | 45.348 | 37.83 | 52.819 | 54.729 | -27.181 | 69.455 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.863 | 25.385 | 81.495 | 81.374 | 1.495 | 57.362 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.807 | 20.823 | 83.015 | 83.055 | 3.015 | 49.827 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 24.95 | 33.763 | 76.24 | 76.232 | -3.76 | 72.377 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.362 | 23.166 | 83.354 | 83.056 | 3.354 | 55.242 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.788 | 26.557 | 79.767 | 80.108 | -0.233 | 58.378 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.963 | 23.754 | 83.075 | 82.599 | 3.075 | 56.568 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.855 | 25.772 | 81.607 | 81.495 | 1.607 | 57.164 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.616 | 24.998 | 81.863 | 81.591 | 1.863 | 57.156 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.842 | 38.909 | 65.121 | 67.284 | -14.879 | 66.518 |
| test | Zero-shot | todas | todas | todos | 139255 | 23.29 | 31.218 | 67.247 | 67.485 | -12.753 | 55.174 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 20.007 | 27.323 | 74.648 | 74.805 | -5.352 | 54.945 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 26.096 | 34.198 | 60.921 | 61.075 | -19.079 | 55.368 |
| test | Zero-shot | todas | alta | todos | 38861 | 22.832 | 31.404 | 69.918 | 70.495 | -10.082 | 56.974 |
| test | Zero-shot | todas | baja | todos | 44574 | 24.953 | 32.919 | 63.896 | 64.47 | -16.104 | 55.856 |
| test | Zero-shot | todas | moderada | todos | 55820 | 22.281 | 29.654 | 68.063 | 67.999 | -11.937 | 53.375 |
| test | Zero-shot | todas | todas | calma | 136306 | 23.046 | 30.833 | 67.449 | 67.627 | -12.551 | 54.913 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 34.59 | 45.591 | 57.918 | 59.033 | -22.082 | 67.208 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.071 | 25.665 | 79.316 | 78.628 | -0.684 | 55.957 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.588 | 23.525 | 78.271 | 77.507 | -1.729 | 49.018 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.064 | 33.394 | 74.49 | 73.165 | -5.51 | 66.792 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.938 | 25.331 | 81.431 | 81.26 | 1.431 | 59.536 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.071 | 25.665 | 79.316 | 78.628 | -0.684 | 55.957 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.511 | 24.71 | 80.094 | 79.207 | 0.094 | 55.562 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.623 | 42.695 | 60.481 | 61.765 | -19.519 | 65.532 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.373 | 36.592 | 64.641 | 65.742 | -15.359 | 58.205 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 19.488 | 26.928 | 77.626 | 78.291 | -2.374 | 59.028 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 31.397 | 42.272 | 55.166 | 55.015 | -24.834 | 57.604 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.373 | 36.592 | 64.641 | 65.742 | -15.359 | 58.205 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 25.77 | 35.594 | 65.118 | 66.086 | -14.882 | 57.75 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 41.314 | 55.883 | 52.819 | 54.729 | -27.181 | 69.455 |

Tiempo: 1159 s.
