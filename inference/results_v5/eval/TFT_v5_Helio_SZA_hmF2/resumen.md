# Evaluación TFT_v5_Helio_SZA_hmF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.742 | 25.259 | 22.39 | -0.204 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 19.731 | 27.077 | 24.946 | -2.526 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.315 | 24.574 | 22.375 | -1.231 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 21.495 | 29.502 | 25.964 | -5.827 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.26 | 34.8 | 34.36 | [38.6, 40.0] | [34.0, 35.6] | [33.5, 34.5] | 17.961 | 25.589 | 22.678 | 29.57 | 39.246 | 34.547 | 75.565 | 75.498 | -4.435 | 50.914 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.7 | 34.52 | 36.25 | [40.7, 42.8] | [33.3, 35.8] | [35.0, 36.5] | 14.856 | 20.89 | 18.865 | 25.482 | 31.903 | 29.591 | 77.13 | 77.435 | -2.87 | 43.96 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 39.9 | 36.8 | 35.5 | [38.7, 41.0] | [35.7, 38.0] | [34.4, 36.1] | 25.656 | 34.592 | 31.354 | 42.687 | 54.732 | 48.607 | 69.559 | 69.23 | -10.441 | 65.697 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 36.1 | 31.76 | 30.96 | [34.9, 37.3] | [30.3, 33.3] | [29.6, 31.4] | 16.12 | 22.908 | 20.963 | 25.226 | 33.571 | 30.364 | 77.86 | 77.676 | -2.14 | 48.363 |
| test | Entrenamiento | todas | alta | todos | 68108 | 39.19 | 35.24 | 34.35 | [38.0, 40.5] | [34.0, 36.7] | [33.2, 34.9] | 18.935 | 26.876 | 23.005 | 31.141 | 41.502 | 35.043 | 75.285 | 75.651 | -4.715 | 52.954 |
| test | Entrenamiento | todas | baja | todos | 69399 | 39.95 | 36.64 | 34.68 | [39.0, 40.9] | [35.6, 37.6] | [33.7, 35.0] | 16.991 | 23.79 | 22.145 | 28.295 | 37.55 | 33.905 | 76.134 | 75.548 | -3.866 | 49.645 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.68 | 32.69 | 34.04 | [37.4, 40.0] | [31.3, 34.0] | [32.7, 34.5] | 17.976 | 26.012 | 22.864 | 29.313 | 38.642 | 34.665 | 75.279 | 75.285 | -4.721 | 50.204 |
| test | Entrenamiento | todas | todas | calma | 204534 | 39.65 | 35.17 | 34.61 | [38.9, 40.3] | [34.4, 35.9] | [33.7, 34.8] | 17.739 | 25.256 | 22.46 | 29.391 | 38.958 | 34.346 | 75.852 | 75.699 | -4.148 | 50.69 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 25.77 | 25.63 | 24.77 | [20.8, 30.6] | [20.3, 30.8] | [21.2, 27.5] | 27.89 | 37.509 | 31.677 | 37.573 | 50.436 | 42.107 | 62.748 | 65.158 | -17.252 | 60.899 |
| test | Zero-shot | todas | todas | todos | 139255 | 11.84 | 6.32 | 8.54 | [10.7, 13.1] | [5.2, 7.5] | [7.8, 9.3] | 19.968 | 27.404 | 25.166 | 22.649 | 29.252 | 27.517 | 67.217 | 67.312 | -12.783 | 46.851 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 23.59 | 20.3 | 20.45 | [22.4, 24.8] | [19.0, 21.6] | [18.9, 20.6] | 18.285 | 25.039 | 23.108 | 23.929 | 31.418 | 29.046 | 71.323 | 71.566 | -8.677 | 47.478 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 0.68 | -7.37 | -3.02 | [-1.4, 2.5] | [-9.2, -5.7] | [-3.8, -1.3] | 21.407 | 29.275 | 26.968 | 21.554 | 27.265 | 26.177 | 63.708 | 63.586 | -16.292 | 46.316 |
| test | Zero-shot | todas | alta | todos | 38861 | 6.54 | -1.5 | 3.99 | [3.6, 9.3] | [-4.0, 1.1] | [2.2, 5.5] | 19.804 | 27.257 | 24.269 | 21.191 | 26.853 | 25.277 | 69.092 | 69.506 | -10.908 | 47.739 |
| test | Zero-shot | todas | baja | todos | 44574 | 13.02 | 9.59 | 11.35 | [11.2, 14.6] | [7.8, 11.2] | [10.1, 12.3] | 21.53 | 29.623 | 27.59 | 24.752 | 32.763 | 31.12 | 66.397 | 66.368 | -13.603 | 50.541 |
| test | Zero-shot | todas | moderada | todos | 55820 | 14.32 | 8.06 | 8.76 | [12.6, 16.1] | [6.5, 9.8] | [7.8, 10.0] | 18.835 | 25.604 | 23.647 | 21.984 | 27.848 | 25.919 | 66.566 | 66.563 | -13.434 | 43.286 |
| test | Zero-shot | todas | todas | calma | 136306 | 12.2 | 6.67 | 8.66 | [11.0, 13.4] | [5.5, 7.8] | [7.8, 9.4] | 19.72 | 27.023 | 24.95 | 22.46 | 28.954 | 27.317 | 67.43 | 67.456 | -12.57 | 46.555 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -0.16 | -1.58 | -1.26 | [-7.2, 6.5] | [-9.5, 6.1] | [-5.8, 2.5] | 31.443 | 41.345 | 35.715 | 31.392 | 40.703 | 35.27 | 57.375 | 58.542 | -22.625 | 60.547 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 37.2 | 29.69 | 31.36 | [36.0, 38.3] | [28.5, 30.8] | [29.7, 31.2] | 17.738 | 25.22 | 22.833 | 28.248 | 35.87 | 33.266 | 75.481 | 74.686 | -4.519 | 50.561 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 40.43 | 32.28 | 35.89 | [39.2, 41.6] | [31.1, 33.5] | [33.5, 35.2] | 16.28 | 22.842 | 20.414 | 27.33 | 33.732 | 31.844 | 74.083 | 73.109 | -5.917 | 44.685 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 37.86 | 32.74 | 29.95 | [35.2, 40.6] | [30.2, 35.4] | [26.6, 30.7] | 25.078 | 34.085 | 32.719 | 40.357 | 50.677 | 46.71 | 70.224 | 69.174 | -9.776 | 63.649 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 33.93 | 25.76 | 27.04 | [32.1, 35.6] | [24.0, 27.4] | [25.9, 28.1] | 17.255 | 24.704 | 22.766 | 26.115 | 33.275 | 31.204 | 78.018 | 77.81 | -1.982 | 52.637 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 37.2 | 29.69 | 31.36 | [36.1, 38.3] | [28.6, 30.8] | [29.7, 31.2] | 17.738 | 25.22 | 22.833 | 28.248 | 35.87 | 33.266 | 75.481 | 74.686 | -4.519 | 50.561 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 38.15 | 30.81 | 31.99 | [36.9, 39.3] | [29.6, 32.0] | [30.4, 32.0] | 17.227 | 24.351 | 22.283 | 27.853 | 35.194 | 32.762 | 76.066 | 75.172 | -3.934 | 50.05 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 20.36 | 17.2 | 21.03 | [16.7, 24.4] | [13.9, 20.7] | [17.9, 23.0] | 30.102 | 40.975 | 35.246 | 37.797 | 49.49 | 44.634 | 61.322 | 63.04 | -18.678 | 62.939 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 7.16 | 0.11 | 4.94 | [5.5, 9.1] | [-1.5, 1.9] | [4.4, 6.6] | 21.59 | 29.591 | 26.214 | 23.254 | 29.623 | 27.577 | 67.005 | 67.692 | -12.995 | 51.17 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 30.43 | 22.13 | 23.84 | [28.8, 31.9] | [20.6, 23.7] | [22.9, 25.1] | 17.32 | 24.103 | 21.964 | 24.896 | 30.954 | 28.837 | 76.255 | 76.574 | -3.745 | 50.73 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -12.01 | -15.43 | -12.63 | [-14.8, -9.4] | [-18.0, -13.0] | [-13.3, -9.9] | 24.706 | 33.026 | 29.846 | 22.056 | 28.612 | 26.5 | 60.255 | 60.1 | -19.745 | 51.49 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 7.16 | 0.11 | 4.94 | [5.2, 9.0] | [-1.8, 1.9] | [4.4, 6.6] | 21.59 | 29.591 | 26.214 | 23.254 | 29.623 | 27.577 | 67.005 | 67.692 | -12.995 | 51.17 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 8.1 | 1.3 | 5.35 | [6.2, 9.8] | [-0.3, 2.8] | [4.7, 6.9] | 20.956 | 28.434 | 25.623 | 22.804 | 28.808 | 27.073 | 67.518 | 68.062 | -12.482 | 50.592 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -8.4 | -11.12 | -5.32 | [-17.2, -1.5] | [-20.5, -3.5] | [-9.8, -0.9] | 37.294 | 50.392 | 39.842 | 34.403 | 45.348 | 37.83 | 54.284 | 57.859 | -25.716 | 65.469 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.961 | 25.589 | 75.565 | 75.498 | -4.435 | 50.914 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.856 | 20.89 | 77.13 | 77.435 | -2.87 | 43.96 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.656 | 34.592 | 69.559 | 69.23 | -10.441 | 65.697 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.12 | 22.908 | 77.86 | 77.676 | -2.14 | 48.363 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.935 | 26.876 | 75.285 | 75.651 | -4.715 | 52.954 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.991 | 23.79 | 76.134 | 75.548 | -3.866 | 49.645 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.976 | 26.012 | 75.279 | 75.285 | -4.721 | 50.204 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.739 | 25.256 | 75.852 | 75.699 | -4.148 | 50.69 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 27.89 | 37.509 | 62.748 | 65.158 | -17.252 | 60.899 |
| test | Zero-shot | todas | todas | todos | 139255 | 19.968 | 27.404 | 67.217 | 67.312 | -12.783 | 46.851 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 18.285 | 25.039 | 71.323 | 71.566 | -8.677 | 47.478 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 21.407 | 29.275 | 63.708 | 63.586 | -16.292 | 46.316 |
| test | Zero-shot | todas | alta | todos | 38861 | 19.804 | 27.257 | 69.092 | 69.506 | -10.908 | 47.739 |
| test | Zero-shot | todas | baja | todos | 44574 | 21.53 | 29.623 | 66.397 | 66.368 | -13.603 | 50.541 |
| test | Zero-shot | todas | moderada | todos | 55820 | 18.835 | 25.604 | 66.566 | 66.563 | -13.434 | 43.286 |
| test | Zero-shot | todas | todas | calma | 136306 | 19.72 | 27.023 | 67.43 | 67.456 | -12.57 | 46.555 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 31.443 | 41.345 | 57.375 | 58.542 | -22.625 | 60.547 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.738 | 25.22 | 75.481 | 74.686 | -4.519 | 50.561 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.28 | 22.842 | 74.083 | 73.109 | -5.917 | 44.685 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 25.078 | 34.085 | 70.224 | 69.174 | -9.776 | 63.649 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.255 | 24.704 | 78.018 | 77.81 | -1.982 | 52.637 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.738 | 25.22 | 75.481 | 74.686 | -4.519 | 50.561 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.227 | 24.351 | 76.066 | 75.172 | -3.934 | 50.05 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.102 | 40.975 | 61.322 | 63.04 | -18.678 | 62.939 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 21.59 | 29.591 | 67.005 | 67.692 | -12.995 | 51.17 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 17.32 | 24.103 | 76.255 | 76.574 | -3.745 | 50.73 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 24.706 | 33.026 | 60.255 | 60.1 | -19.745 | 51.49 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 21.59 | 29.591 | 67.005 | 67.692 | -12.995 | 51.17 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 20.956 | 28.434 | 67.518 | 68.062 | -12.482 | 50.592 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 37.294 | 50.392 | 54.284 | 57.859 | -25.716 | 65.469 |

Tiempo: 921 s.
