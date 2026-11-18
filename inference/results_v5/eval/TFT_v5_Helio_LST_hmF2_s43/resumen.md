# Evaluación TFT_v5_Helio_LST_hmF2_s43 (checkpoint last-epoch=0.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.603 | 25.019 | 22.244 | -1.306 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 16.251 | 22.375 | 20.82 | -3.255 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.195 | 24.344 | 22.254 | -1.151 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 17.227 | 23.62 | 21.626 | -2.999 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.66 | 35.34 | 34.71 | [39.0, 40.4] | [34.6, 36.2] | [33.9, 34.9] | 17.844 | 25.375 | 22.555 | 29.57 | 39.246 | 34.547 | 80.701 | 80.479 | 0.701 | 56.983 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.19 | 34.06 | 35.72 | [40.1, 42.3] | [32.9, 35.3] | [34.5, 36.1] | 14.986 | 21.035 | 19.021 | 25.482 | 31.903 | 29.591 | 80.375 | 80.741 | 0.375 | 46.919 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.99 | 38.51 | 37.55 | [41.0, 43.1] | [37.4, 39.8] | [36.6, 38.3] | 24.763 | 33.652 | 30.353 | 42.687 | 54.732 | 48.607 | 79.494 | 78.822 | -0.506 | 77.977 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.57 | 31.35 | 30.39 | [34.4, 36.7] | [30.0, 32.9] | [29.1, 30.8] | 16.253 | 23.047 | 21.138 | 25.226 | 33.571 | 30.364 | 81.804 | 81.342 | 1.804 | 53.549 |
| test | Entrenamiento | todas | alta | todos | 68108 | 40.32 | 36.82 | 35.46 | [39.1, 41.7] | [35.4, 38.4] | [34.4, 36.1] | 18.584 | 26.222 | 22.616 | 31.141 | 41.502 | 35.043 | 81.267 | 81.359 | 1.267 | 60.5 |
| test | Entrenamiento | todas | baja | todos | 69399 | 39.93 | 36.85 | 34.6 | [38.9, 40.9] | [35.8, 37.9] | [33.6, 35.0] | 16.996 | 23.713 | 22.173 | 28.295 | 37.55 | 33.905 | 79.184 | 78.594 | -0.816 | 52.888 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.73 | 32.45 | 34.01 | [37.4, 40.0] | [31.0, 33.9] | [32.7, 34.5] | 17.961 | 26.103 | 22.876 | 29.313 | 38.642 | 34.665 | 81.634 | 81.433 | 1.634 | 57.605 |
| test | Entrenamiento | todas | todas | calma | 204534 | 40.1 | 35.81 | 35.01 | [39.3, 40.8] | [35.0, 36.6] | [34.2, 35.3] | 17.606 | 25.008 | 22.322 | 29.391 | 38.958 | 34.346 | 80.988 | 80.658 | 0.988 | 56.723 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 24.34 | 24.07 | 23.87 | [19.5, 29.2] | [19.1, 28.9] | [20.0, 26.8] | 28.426 | 38.298 | 32.058 | 37.573 | 50.436 | 42.107 | 67.908 | 70.257 | -12.092 | 68.543 |
| test | Zero-shot | todas | todas | todos | 139255 | 27.32 | 22.51 | 23.54 | [26.3, 28.3] | [21.6, 23.4] | [22.7, 24.0] | 16.461 | 22.668 | 21.038 | 22.649 | 29.252 | 27.517 | 80.577 | 80.394 | 0.577 | 52.658 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 26.28 | 23.11 | 23.05 | [25.1, 27.5] | [21.9, 24.3] | [21.9, 23.5] | 17.639 | 24.156 | 22.352 | 23.929 | 31.418 | 29.046 | 77.987 | 78.018 | -2.013 | 52.428 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 28.3 | 21.82 | 24.03 | [26.8, 29.7] | [20.3, 23.1] | [23.0, 24.9] | 15.454 | 21.315 | 19.887 | 21.554 | 27.265 | 26.177 | 82.79 | 82.476 | 2.79 | 52.854 |
| test | Zero-shot | todas | alta | todos | 38861 | 22.51 | 16.47 | 19.07 | [20.3, 24.8] | [14.6, 18.4] | [17.5, 20.4] | 16.421 | 22.43 | 20.455 | 21.191 | 26.853 | 25.277 | 84.128 | 84.099 | 4.128 | 57.09 |
| test | Zero-shot | todas | baja | todos | 44574 | 29.98 | 26.33 | 26.99 | [28.5, 31.4] | [24.9, 27.8] | [25.5, 27.5] | 17.331 | 24.136 | 22.72 | 24.752 | 32.763 | 31.12 | 77.272 | 77.008 | -2.728 | 51.03 |
| test | Zero-shot | todas | moderada | todos | 55820 | 28.15 | 22.44 | 23.01 | [26.6, 29.7] | [21.0, 23.9] | [22.0, 24.0] | 15.794 | 21.598 | 19.956 | 21.984 | 27.848 | 25.919 | 80.743 | 80.735 | 0.743 | 50.872 |
| test | Zero-shot | todas | todas | calma | 136306 | 27.81 | 23.02 | 23.86 | [26.8, 28.8] | [22.1, 24.0] | [23.0, 24.4] | 16.214 | 22.288 | 20.798 | 22.46 | 28.954 | 27.317 | 80.883 | 80.636 | 0.883 | 52.36 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 11.14 | 11.29 | 9.36 | [6.3, 15.5] | [6.1, 16.7] | [5.5, 12.3] | 27.895 | 36.109 | 31.969 | 31.392 | 40.703 | 35.27 | 66.429 | 68.719 | -13.571 | 66.43 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 37.54 | 30.05 | 31.57 | [36.4, 38.6] | [28.9, 31.1] | [29.9, 31.5] | 17.643 | 25.09 | 22.764 | 28.248 | 35.87 | 33.266 | 81.155 | 80.31 | 1.155 | 56.981 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.76 | 31.65 | 35.33 | [38.5, 40.9] | [30.5, 32.8] | [32.9, 34.5] | 16.464 | 23.056 | 20.593 | 27.33 | 33.732 | 31.844 | 78.474 | 77.968 | -1.526 | 49.591 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 39.79 | 32.95 | 30.49 | [37.5, 42.1] | [30.5, 35.4] | [27.0, 31.2] | 24.299 | 33.98 | 32.466 | 40.357 | 50.677 | 46.71 | 79.475 | 78.116 | -0.525 | 73.462 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 34.61 | 27.06 | 27.94 | [32.8, 36.3] | [25.4, 28.6] | [26.9, 29.0] | 17.076 | 24.272 | 22.484 | 26.115 | 33.275 | 31.204 | 83.969 | 83.363 | 3.969 | 59.586 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 37.54 | 30.05 | 31.57 | [36.4, 38.6] | [29.0, 31.1] | [29.9, 31.4] | 17.643 | 25.09 | 22.764 | 28.248 | 35.87 | 33.266 | 81.155 | 80.31 | 1.155 | 56.981 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 38.62 | 31.37 | 32.27 | [37.5, 39.7] | [30.3, 32.5] | [30.7, 32.4] | 17.097 | 24.153 | 22.189 | 27.853 | 35.194 | 32.762 | 81.822 | 80.807 | 1.822 | 56.514 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 18.32 | 15.57 | 18.32 | [14.5, 22.4] | [12.2, 18.8] | [15.4, 20.4] | 30.873 | 41.785 | 36.456 | 37.797 | 49.49 | 44.634 | 65 | 66.389 | -15 | 68.282 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 25.04 | 19.41 | 20.76 | [23.5, 26.6] | [18.1, 20.8] | [19.7, 21.5] | 17.432 | 23.874 | 21.852 | 23.254 | 29.623 | 27.577 | 83.16 | 83.118 | 3.16 | 59.654 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 33.07 | 26.2 | 26.54 | [31.5, 34.5] | [24.7, 27.7] | [25.5, 27.7] | 16.663 | 22.844 | 21.185 | 24.896 | 30.954 | 28.837 | 84.43 | 84.257 | 4.43 | 57.966 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 18.42 | 14.03 | 15.39 | [16.3, 20.3] | [12.3, 15.7] | [13.7, 16.1] | 17.994 | 24.598 | 22.422 | 22.056 | 28.612 | 26.5 | 82.232 | 82.144 | 2.232 | 60.885 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 25.04 | 19.41 | 20.76 | [23.6, 26.5] | [18.1, 20.7] | [19.6, 21.5] | 17.432 | 23.874 | 21.852 | 23.254 | 29.623 | 27.577 | 83.16 | 83.118 | 3.16 | 59.654 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 25.8 | 20.29 | 21.09 | [24.3, 27.2] | [19.0, 21.5] | [19.9, 21.9] | 16.92 | 22.963 | 21.364 | 22.804 | 28.808 | 27.073 | 83.723 | 83.524 | 3.723 | 58.982 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 12.46 | 11.07 | 12.81 | [7.5, 16.6] | [5.2, 15.5] | [9.2, 15.6] | 30.116 | 40.329 | 32.982 | 34.403 | 45.348 | 37.83 | 69.197 | 72.672 | -10.803 | 76.287 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.844 | 25.375 | 80.701 | 80.479 | 0.701 | 56.983 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.986 | 21.035 | 80.375 | 80.741 | 0.375 | 46.919 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 24.763 | 33.652 | 79.494 | 78.822 | -0.506 | 77.977 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.253 | 23.047 | 81.804 | 81.342 | 1.804 | 53.549 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.584 | 26.222 | 81.267 | 81.359 | 1.267 | 60.5 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.996 | 23.713 | 79.184 | 78.594 | -0.816 | 52.888 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.961 | 26.103 | 81.634 | 81.433 | 1.634 | 57.605 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.606 | 25.008 | 80.988 | 80.658 | 0.988 | 56.723 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.426 | 38.298 | 67.908 | 70.257 | -12.092 | 68.543 |
| test | Zero-shot | todas | todas | todos | 139255 | 16.461 | 22.668 | 80.577 | 80.394 | 0.577 | 52.658 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.639 | 24.156 | 77.987 | 78.018 | -2.013 | 52.428 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 15.454 | 21.315 | 82.79 | 82.476 | 2.79 | 52.854 |
| test | Zero-shot | todas | alta | todos | 38861 | 16.421 | 22.43 | 84.128 | 84.099 | 4.128 | 57.09 |
| test | Zero-shot | todas | baja | todos | 44574 | 17.331 | 24.136 | 77.272 | 77.008 | -2.728 | 51.03 |
| test | Zero-shot | todas | moderada | todos | 55820 | 15.794 | 21.598 | 80.743 | 80.735 | 0.743 | 50.872 |
| test | Zero-shot | todas | todas | calma | 136306 | 16.214 | 22.288 | 80.883 | 80.636 | 0.883 | 52.36 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 27.895 | 36.109 | 66.429 | 68.719 | -13.571 | 66.43 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.643 | 25.09 | 81.155 | 80.31 | 1.155 | 56.981 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.464 | 23.056 | 78.474 | 77.968 | -1.526 | 49.591 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.299 | 33.98 | 79.475 | 78.116 | -0.525 | 73.462 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.076 | 24.272 | 83.969 | 83.363 | 3.969 | 59.586 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.643 | 25.09 | 81.155 | 80.31 | 1.155 | 56.981 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.097 | 24.153 | 81.822 | 80.807 | 1.822 | 56.514 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.873 | 41.785 | 65 | 66.389 | -15 | 68.282 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 17.432 | 23.874 | 83.16 | 83.118 | 3.16 | 59.654 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 16.663 | 22.844 | 84.43 | 84.257 | 4.43 | 57.966 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 17.994 | 24.598 | 82.232 | 82.144 | 2.232 | 60.885 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 17.432 | 23.874 | 83.16 | 83.118 | 3.16 | 59.654 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 16.92 | 22.963 | 83.723 | 83.524 | 3.723 | 58.982 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 30.116 | 40.329 | 69.197 | 72.672 | -10.803 | 76.287 |

Tiempo: 1146 s.
