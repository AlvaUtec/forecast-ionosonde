# Evaluación TFT_v5_Helio_hmF2_E6 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'CHIL', 'ASCE', 'HERM', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 360638 | 16.602 | 23.301 | 21.26 | -1.32 |
| test | Entrenamiento | Pers | 360638 | 33.755 | 46.205 | 40.248 | 0.253 |
| test | Entrenamiento | PersDiurna | 360638 | 22.37 | 31.399 | 28.791 | -0.01 |
| test | Entrenamiento | Clim | 360638 | 27.868 | 36.127 | 33.253 | -4.162 |
| test | Entrenamiento | IRI | 360638 | 27.522 | 35.747 | 32.518 | 14.773 |
| test | Entrenamiento | IRI81 | 360638 | 28.334 | 36.462 | 33.268 | 16.339 |
| test | Zero-shot | TFT | 125433 | 22.117 | 29.819 | 27.37 | -0.391 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 144540 | 17.268 | 24.136 | 22.49 | 0.031 |
| test_futuro | Entrenamiento | Pers | 144540 | 33.613 | 45.55 | 40.348 | -2.25 |
| test_futuro | Entrenamiento | PersDiurna | 144540 | 22.648 | 31.825 | 29.673 | -0.097 |
| test_futuro | Entrenamiento | Clim | 144540 | 33.471 | 41.59 | 38.675 | -26.703 |
| test_futuro | Entrenamiento | IRI | 144540 | 30.114 | 38.606 | 36.422 | 19.133 |
| test_futuro | Entrenamiento | IRI81 | 144540 | 31.473 | 39.826 | 37.525 | 20.807 |
| test_futuro | Zero-shot | TFT | 99448 | 23.806 | 33.368 | 28.351 | 0.207 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 392361 | 39.42 | 34.63 | 34.42 | [38.7, 40.1] | [33.9, 35.3] | [33.8, 34.7] | 16.866 | 23.685 | 21.548 | 27.839 | 36.232 | 32.858 | 80.645 | 80.368 | 0.645 | 52.733 |
| test | Entrenamiento | ASCE | todas | todos | 44192 | 36.08 | 33.23 | 32.58 | [34.7, 37.6] | [31.6, 35.0] | [31.9, 34.0] | 17.042 | 23.253 | 21.874 | 26.662 | 34.827 | 32.443 | 80.825 | 80.361 | 0.825 | 54.169 |
| test | Entrenamiento | CHIL | todas | todos | 75996 | 35.59 | 29.22 | 30.92 | [34.5, 36.7] | [28.1, 30.4] | [30.0, 31.7] | 16.688 | 22.999 | 21.539 | 25.91 | 32.492 | 31.18 | 81.974 | 81.825 | 1.974 | 54.211 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 42.75 | 35.48 | 37.07 | [41.6, 43.8] | [34.2, 36.8] | [35.8, 37.4] | 14.59 | 20.583 | 18.621 | 25.482 | 31.903 | 29.591 | 80.367 | 80.543 | 0.367 | 45.08 |
| test | Entrenamiento | HERM | todas | todos | 63046 | 44.81 | 37.18 | 38.55 | [43.7, 46.0] | [36.0, 38.5] | [37.5, 39.3] | 13.935 | 19.24 | 17.831 | 25.248 | 30.629 | 29.015 | 81.525 | 81.419 | 1.525 | 44.968 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.35 | 38.61 | 36.96 | [40.1, 42.6] | [37.3, 40.0] | [35.9, 37.7] | 25.035 | 33.599 | 30.641 | 42.687 | 54.732 | 48.607 | 75.462 | 74.804 | -4.538 | 71.599 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.39 | 31.6 | 30.47 | [34.1, 36.5] | [30.2, 33.0] | [29.2, 30.9] | 16.297 | 22.964 | 21.113 | 25.226 | 33.571 | 30.364 | 82.178 | 81.812 | 2.178 | 52.222 |
| test | Entrenamiento | todas | alta | todos | 121707 | 39.56 | 35.46 | 34.75 | [38.4, 40.7] | [34.2, 36.8] | [33.9, 35.5] | 17.62 | 24.714 | 21.896 | 29.155 | 38.289 | 33.555 | 80.686 | 80.706 | 0.686 | 55.277 |
| test | Entrenamiento | todas | baja | todos | 129576 | 39.58 | 35.35 | 34.34 | [38.7, 40.5] | [34.5, 36.1] | [33.5, 34.7] | 16.463 | 22.864 | 21.566 | 27.247 | 35.366 | 32.846 | 79.941 | 79.416 | -0.059 | 50.613 |
| test | Entrenamiento | todas | moderada | todos | 141078 | 39.14 | 33.14 | 34.16 | [38.0, 40.5] | [32.0, 34.4] | [33.1, 34.8] | 16.584 | 23.519 | 21.187 | 27.248 | 35.178 | 32.181 | 81.256 | 80.958 | 1.256 | 52.485 |
| test | Entrenamiento | todas | todas | calma | 383473 | 39.92 | 35.16 | 34.76 | [39.2, 40.5] | [34.5, 35.8] | [34.2, 35.0] | 16.642 | 23.336 | 21.311 | 27.698 | 35.992 | 32.667 | 80.957 | 80.616 | 0.957 | 52.507 |
| test | Entrenamiento | todas | todas | tormenta | 8888 | 21.77 | 21.53 | 21.33 | [17.6, 25.6] | [16.9, 25.8] | [18.4, 23.6] | 26.534 | 35.633 | 30.822 | 33.918 | 45.412 | 39.18 | 67.192 | 68.435 | -12.808 | 62.502 |
| test | Zero-shot | todas | todas | todos | 139255 | 1.29 | -2.99 | -0.47 | [-0.2, 2.6] | [-4.4, -1.6] | [-1.3, 0.6] | 22.356 | 30.127 | 27.647 | 22.649 | 29.252 | 27.517 | 67.228 | 67.34 | -12.772 | 51.228 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.23 | 16.32 | 16.08 | [18.0, 20.5] | [15.1, 17.7] | [14.8, 16.5] | 19.328 | 26.29 | 24.376 | 23.929 | 31.418 | 29.046 | 73.236 | 73.358 | -6.764 | 50.402 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -15.73 | -21.24 | -16.56 | [-18.0, -13.4] | [-23.4, -19.1] | [-17.5, -14.5] | 24.945 | 33.056 | 30.512 | 21.554 | 27.265 | 26.177 | 62.093 | 62.07 | -17.907 | 51.934 |
| test | Zero-shot | todas | alta | todos | 38861 | -2.7 | -11.17 | -4.81 | [-5.6, 0.3] | [-13.9, -8.5] | [-6.8, -3.2] | 21.763 | 29.852 | 26.492 | 21.191 | 26.853 | 25.277 | 71.661 | 71.937 | -8.339 | 53.449 |
| test | Zero-shot | todas | baja | todos | 44574 | 2.37 | 1.14 | 3.24 | [0.3, 4.3] | [-1.1, 3.1] | [1.9, 4.8] | 24.165 | 32.391 | 30.113 | 24.752 | 32.763 | 31.12 | 63.508 | 63.954 | -16.492 | 51.769 |
| test | Zero-shot | todas | moderada | todos | 55820 | 3 | -1.95 | -1.39 | [0.8, 5.3] | [-4.2, 0.4] | [-2.6, 0.7] | 21.325 | 28.391 | 26.28 | 21.984 | 27.848 | 25.919 | 67.114 | 67.034 | -12.886 | 49.249 |
| test | Zero-shot | todas | todas | calma | 136306 | 1.53 | -2.72 | -0.3 | [0.2, 3.0] | [-4.0, -1.4] | [-1.0, 0.8] | 22.117 | 29.743 | 27.399 | 22.46 | 28.954 | 27.317 | 67.42 | 67.493 | -12.58 | 50.933 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -6.45 | -9.06 | -8.28 | [-16.5, 2.3] | [-20.8, 1.3] | [-15.0, -2.0] | 33.417 | 44.391 | 38.191 | 31.392 | 40.703 | 35.27 | 58.359 | 59.682 | -21.641 | 64.843 |
| test_futuro | Entrenamiento | todas | todas | todos | 173918 | 42.62 | 37.05 | 37.66 | [41.6, 43.7] | [36.0, 38.1] | [36.7, 38.2] | 17.813 | 25.059 | 23.088 | 31.044 | 39.809 | 37.035 | 78.7 | 77.905 | -1.3 | 53.411 |
| test_futuro | Entrenamiento | ASCE | todas | todos | 40008 | 46.93 | 44.21 | 43.79 | [45.5, 48.3] | [42.6, 45.7] | [44.3, 46.3] | 19.721 | 26.82 | 25.609 | 37.163 | 48.074 | 45.558 | 75.82 | 75.373 | -4.18 | 55.777 |
| test_futuro | Entrenamiento | CHIL | todas | todos | 5622 | 63.47 | 57.55 | 60.33 | [59.7, 67.4] | [54.1, 61.2] | [58.1, 62.6] | 20.834 | 27.544 | 25.088 | 57.039 | 64.888 | 63.244 | 79.669 | 79.648 | -0.331 | 65.7 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 40.71 | 31.8 | 35.96 | [39.5, 42.0] | [30.5, 33.1] | [33.3, 35.1] | 16.205 | 23.005 | 20.393 | 27.33 | 33.732 | 31.844 | 76.86 | 76.188 | -3.14 | 46.151 |
| test_futuro | Entrenamiento | HERM | todas | todos | 23414 | 42.12 | 33.82 | 35.41 | [40.5, 43.7] | [32.1, 35.6] | [32.2, 34.9] | 15.552 | 21.428 | 19.954 | 26.868 | 32.381 | 30.892 | 80.546 | 79.588 | 0.546 | 49.162 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 40.13 | 33.09 | 30.13 | [37.6, 42.7] | [30.1, 35.9] | [26.5, 31.1] | 24.163 | 33.906 | 32.634 | 40.357 | 50.677 | 46.71 | 74.523 | 72.903 | -5.477 | 65.12 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 35.36 | 27.61 | 28.66 | [33.6, 37.0] | [25.9, 29.3] | [27.6, 29.7] | 16.882 | 24.089 | 22.26 | 26.115 | 33.275 | 31.204 | 82.727 | 82.191 | 2.727 | 55.752 |
| test_futuro | Entrenamiento | todas | alta | todos | 173918 | 42.62 | 37.05 | 37.66 | [41.6, 43.6] | [36.0, 38.1] | [36.6, 38.1] | 17.813 | 25.059 | 23.088 | 31.044 | 39.809 | 37.035 | 78.7 | 77.905 | -1.3 | 53.411 |
| test_futuro | Entrenamiento | todas | todas | calma | 166778 | 43.66 | 38.41 | 38.41 | [42.6, 44.7] | [37.4, 39.4] | [37.5, 38.9] | 17.355 | 24.297 | 22.595 | 30.806 | 39.451 | 36.685 | 79.299 | 78.358 | -0.701 | 53.023 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 7140 | 22.1 | 18.1 | 22.42 | [18.9, 25.1] | [15.1, 21.0] | [19.8, 24.3] | 28.509 | 38.821 | 33.993 | 36.598 | 47.401 | 43.817 | 64.706 | 65.484 | -15.294 | 62.475 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -2.32 | -12.4 | -3.56 | [-4.3, -0.4] | [-14.3, -10.4] | [-4.2, -1.9] | 23.793 | 33.294 | 28.559 | 23.254 | 29.623 | 27.577 | 68.664 | 69.282 | -11.336 | 54.907 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 28.68 | 20.44 | 21.83 | [27.1, 30.2] | [18.9, 22.0] | [20.9, 23.1] | 17.756 | 24.626 | 22.542 | 24.896 | 30.954 | 28.837 | 78.212 | 78.433 | -1.788 | 52.725 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -27.85 | -34.22 | -27.18 | [-31.2, -24.8] | [-37.4, -31.3] | [-28.2, -24.3] | 28.198 | 38.404 | 33.703 | 22.056 | 28.612 | 26.5 | 61.696 | 61.46 | -18.304 | 56.499 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -2.32 | -12.4 | -3.56 | [-4.2, -0.4] | [-14.3, -10.5] | [-4.2, -2.0] | 23.793 | 33.294 | 28.559 | 23.254 | 29.623 | 27.577 | 68.664 | 69.282 | -11.336 | 54.907 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -1.76 | -12.24 | -3.51 | [-3.9, 0.2] | [-14.2, -10.3] | [-4.4, -1.8] | 23.207 | 32.334 | 28.023 | 22.804 | 28.808 | 27.073 | 69.273 | 69.7 | -10.727 | 54.495 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -11.39 | -13.93 | -11.68 | [-19.3, -5.0] | [-22.5, -7.3] | [-16.8, -7.2] | 38.321 | 51.664 | 42.25 | 34.403 | 45.348 | 37.83 | 53.576 | 56.684 | -26.424 | 65.107 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 392361 | 16.866 | 23.685 | 80.645 | 80.368 | 0.645 | 52.733 |
| test | Entrenamiento | ASCE | todas | todos | 44192 | 17.042 | 23.253 | 80.825 | 80.361 | 0.825 | 54.169 |
| test | Entrenamiento | CHIL | todas | todos | 75996 | 16.688 | 22.999 | 81.974 | 81.825 | 1.974 | 54.211 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.59 | 20.583 | 80.367 | 80.543 | 0.367 | 45.08 |
| test | Entrenamiento | HERM | todas | todos | 63046 | 13.935 | 19.24 | 81.525 | 81.419 | 1.525 | 44.968 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.035 | 33.599 | 75.462 | 74.804 | -4.538 | 71.599 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.297 | 22.964 | 82.178 | 81.812 | 2.178 | 52.222 |
| test | Entrenamiento | todas | alta | todos | 121707 | 17.62 | 24.714 | 80.686 | 80.706 | 0.686 | 55.277 |
| test | Entrenamiento | todas | baja | todos | 129576 | 16.463 | 22.864 | 79.941 | 79.416 | -0.059 | 50.613 |
| test | Entrenamiento | todas | moderada | todos | 141078 | 16.584 | 23.519 | 81.256 | 80.958 | 1.256 | 52.485 |
| test | Entrenamiento | todas | todas | calma | 383473 | 16.642 | 23.336 | 80.957 | 80.616 | 0.957 | 52.507 |
| test | Entrenamiento | todas | todas | tormenta | 8888 | 26.534 | 35.633 | 67.192 | 68.435 | -12.808 | 62.502 |
| test | Zero-shot | todas | todas | todos | 139255 | 22.356 | 30.127 | 67.228 | 67.34 | -12.772 | 51.228 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.328 | 26.29 | 73.236 | 73.358 | -6.764 | 50.402 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 24.945 | 33.056 | 62.093 | 62.07 | -17.907 | 51.934 |
| test | Zero-shot | todas | alta | todos | 38861 | 21.763 | 29.852 | 71.661 | 71.937 | -8.339 | 53.449 |
| test | Zero-shot | todas | baja | todos | 44574 | 24.165 | 32.391 | 63.508 | 63.954 | -16.492 | 51.769 |
| test | Zero-shot | todas | moderada | todos | 55820 | 21.325 | 28.391 | 67.114 | 67.034 | -12.886 | 49.249 |
| test | Zero-shot | todas | todas | calma | 136306 | 22.117 | 29.743 | 67.42 | 67.493 | -12.58 | 50.933 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 33.417 | 44.391 | 58.359 | 59.682 | -21.641 | 64.843 |
| test_futuro | Entrenamiento | todas | todas | todos | 173918 | 17.813 | 25.059 | 78.7 | 77.905 | -1.3 | 53.411 |
| test_futuro | Entrenamiento | ASCE | todas | todos | 40008 | 19.721 | 26.82 | 75.82 | 75.373 | -4.18 | 55.777 |
| test_futuro | Entrenamiento | CHIL | todas | todos | 5622 | 20.834 | 27.544 | 79.669 | 79.648 | -0.331 | 65.7 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.205 | 23.005 | 76.86 | 76.188 | -3.14 | 46.151 |
| test_futuro | Entrenamiento | HERM | todas | todos | 23414 | 15.552 | 21.428 | 80.546 | 79.588 | 0.546 | 49.162 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.163 | 33.906 | 74.523 | 72.903 | -5.477 | 65.12 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 16.882 | 24.089 | 82.727 | 82.191 | 2.727 | 55.752 |
| test_futuro | Entrenamiento | todas | alta | todos | 173918 | 17.813 | 25.059 | 78.7 | 77.905 | -1.3 | 53.411 |
| test_futuro | Entrenamiento | todas | todas | calma | 166778 | 17.355 | 24.297 | 79.299 | 78.358 | -0.701 | 53.023 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 7140 | 28.509 | 38.821 | 64.706 | 65.484 | -15.294 | 62.475 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 23.793 | 33.294 | 68.664 | 69.282 | -11.336 | 54.907 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 17.756 | 24.626 | 78.212 | 78.433 | -1.788 | 52.725 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 28.198 | 38.404 | 61.696 | 61.46 | -18.304 | 56.499 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 23.793 | 33.294 | 68.664 | 69.282 | -11.336 | 54.907 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 23.207 | 32.334 | 69.273 | 69.7 | -10.727 | 54.495 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 38.321 | 51.664 | 53.576 | 56.684 | -26.424 | 65.107 |

Tiempo: 1239 s.
