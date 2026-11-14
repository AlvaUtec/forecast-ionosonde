# Evaluación TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 22.222 | -0.239 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 30.696 | -0.701 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 22.358 | -1.53 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 31.323 | -0.232 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.65 | 35.11 | 34.82 | [39.0, 40.3] | [34.3, 35.9] | [34.0, 35.0] | 17.847 | 25.467 | 22.519 | 29.57 | 39.246 | 34.547 | 73.306 | 73.21 | -6.694 | 48.661 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.78 | 34.69 | 36.42 | [40.7, 43.0] | [33.5, 36.0] | [35.2, 36.8] | 14.836 | 20.836 | 18.813 | 25.482 | 31.903 | 29.591 | 74.149 | 74.382 | -5.851 | 41.337 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.05 | 37.65 | 36.78 | [39.8, 42.2] | [36.4, 39.0] | [35.8, 37.4] | 25.166 | 34.125 | 30.73 | 42.687 | 54.732 | 48.607 | 68.376 | 67.937 | -11.624 | 62.835 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.97 | 31.34 | 30.81 | [34.8, 37.1] | [29.8, 32.9] | [29.7, 31.3] | 16.153 | 23.05 | 21.01 | 25.226 | 33.571 | 30.364 | 75.633 | 75.568 | -4.367 | 46.873 |
| test | Entrenamiento | todas | alta | todos | 68108 | 40.11 | 35.98 | 35.33 | [38.8, 41.5] | [34.5, 37.6] | [34.3, 36.1] | 18.649 | 26.57 | 22.663 | 31.141 | 41.502 | 35.043 | 72.762 | 73.089 | -7.238 | 50.245 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40 | 36.86 | 34.81 | [39.0, 41.0] | [35.8, 37.9] | [33.9, 35.2] | 16.977 | 23.708 | 22.103 | 28.295 | 37.55 | 33.905 | 74.673 | 74.085 | -5.327 | 47.796 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.84 | 32.63 | 34.27 | [37.5, 40.1] | [31.2, 34.0] | [33.0, 34.7] | 17.927 | 26.035 | 22.785 | 29.313 | 38.642 | 34.665 | 72.499 | 72.461 | -7.501 | 47.994 |
| test | Entrenamiento | todas | todas | calma | 204534 | 40.07 | 35.56 | 35.08 | [39.4, 40.7] | [34.7, 36.4] | [34.3, 35.4] | 17.613 | 25.104 | 22.297 | 29.391 | 38.958 | 34.346 | 73.586 | 73.399 | -6.414 | 48.465 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 24.82 | 24.06 | 23.8 | [20.1, 29.3] | [18.8, 28.9] | [20.0, 26.6] | 28.248 | 38.3 | 32.087 | 37.573 | 50.436 | 42.107 | 60.832 | 63.018 | -19.168 | 57.425 |
| test | Zero-shot | todas | todas | todos | 139255 | -12.52 | -16.66 | -12.63 | [-14.0, -11.0] | [-18.2, -15.1] | [-13.6, -11.6] | 25.485 | 34.125 | 30.993 | 22.649 | 29.252 | 27.517 | 55.709 | 56.197 | -24.291 | 46.853 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.93 | 14.04 | 14.53 | [16.8, 19.0] | [12.9, 15.3] | [13.2, 14.8] | 19.638 | 27.007 | 24.826 | 23.929 | 31.418 | 29.046 | 67.056 | 67.536 | -12.944 | 46.644 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -41.42 | -43.77 | -39.03 | [-44.2, -38.9] | [-46.2, -41.5] | [-40.4, -36.9] | 30.482 | 39.198 | 36.394 | 21.554 | 27.265 | 26.177 | 46.009 | 46.265 | -33.991 | 47.031 |
| test | Zero-shot | todas | alta | todos | 38861 | -15.5 | -26.16 | -16.95 | [-18.5, -12.5] | [-28.9, -23.3] | [-19.3, -15.6] | 24.476 | 33.879 | 29.561 | 21.191 | 26.853 | 25.277 | 59.836 | 60.435 | -20.164 | 48.181 |
| test | Zero-shot | todas | baja | todos | 44574 | -11.34 | -10.47 | -8 | [-13.5, -9.2] | [-12.7, -8.4] | [-9.4, -6.5] | 27.558 | 36.193 | 33.61 | 24.752 | 32.763 | 31.12 | 54.532 | 55.451 | -25.468 | 49.659 |
| test | Zero-shot | todas | moderada | todos | 55820 | -11.59 | -16.91 | -14.56 | [-14.1, -9.1] | [-19.5, -14.4] | [-15.7, -12.5] | 24.531 | 32.558 | 29.692 | 21.984 | 27.848 | 25.919 | 53.775 | 53.786 | -26.225 | 43.686 |
| test | Zero-shot | todas | todas | calma | 136306 | -12.55 | -16.8 | -12.67 | [-14.1, -11.0] | [-18.4, -15.3] | [-13.7, -11.6] | 25.278 | 33.817 | 30.779 | 22.46 | 28.954 | 27.317 | 55.787 | 56.263 | -24.213 | 46.571 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -11.62 | -13.4 | -13.12 | [-20.3, -3.5] | [-23.0, -3.8] | [-18.8, -8.3] | 35.04 | 46.157 | 39.899 | 31.392 | 40.703 | 35.27 | 52.085 | 54.532 | -27.915 | 59.846 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 37.13 | 29.5 | 31.29 | [36.0, 38.3] | [28.3, 30.7] | [29.6, 31.1] | 17.759 | 25.289 | 22.858 | 28.248 | 35.87 | 33.266 | 71.069 | 69.995 | -8.931 | 46.318 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.95 | 31.31 | 35.51 | [38.7, 41.1] | [30.2, 32.6] | [32.9, 34.5] | 16.413 | 23.17 | 20.535 | 27.33 | 33.732 | 31.844 | 68.181 | 66.696 | -11.819 | 39.983 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 40.46 | 34.23 | 31.14 | [38.1, 42.8] | [31.7, 36.8] | [28.0, 32.1] | 24.029 | 33.328 | 32.165 | 40.357 | 50.677 | 46.71 | 65.85 | 64.665 | -14.15 | 55.145 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 33.23 | 25.38 | 26.79 | [31.3, 35.0] | [23.7, 27.0] | [25.6, 27.8] | 17.437 | 24.832 | 22.844 | 26.115 | 33.275 | 31.204 | 74.933 | 74.889 | -5.067 | 49.845 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 37.13 | 29.5 | 31.29 | [35.9, 38.3] | [28.3, 30.6] | [29.6, 31.1] | 17.759 | 25.289 | 22.858 | 28.248 | 35.87 | 33.266 | 71.069 | 69.995 | -8.931 | 46.318 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 38.16 | 30.72 | 31.94 | [36.9, 39.3] | [29.5, 31.8] | [30.4, 31.9] | 17.224 | 24.383 | 22.297 | 27.853 | 35.194 | 32.762 | 71.776 | 70.537 | -8.224 | 46.002 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 18.7 | 15.99 | 19.13 | [15.0, 22.9] | [12.9, 19.1] | [16.2, 20.9] | 30.73 | 41.576 | 36.097 | 37.797 | 49.49 | 44.634 | 53.966 | 54.94 | -26.034 | 53.959 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -14.56 | -25.49 | -14.36 | [-16.5, -12.3] | [-27.4, -23.3] | [-16.3, -13.7] | 26.64 | 37.172 | 31.537 | 23.254 | 29.623 | 27.577 | 58.414 | 59.63 | -21.586 | 50.221 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 24.98 | 16.25 | 18.09 | [23.2, 26.7] | [14.4, 18.1] | [17.1, 19.5] | 18.677 | 25.924 | 23.62 | 24.896 | 30.954 | 28.837 | 73.339 | 73.958 | -6.661 | 50.753 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -47.12 | -52.33 | -44.54 | [-50.5, -44.0] | [-55.5, -49.5] | [-48.0, -43.7] | 32.45 | 43.585 | 38.303 | 22.056 | 28.612 | 26.5 | 47.522 | 47.385 | -32.478 | 49.834 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -14.56 | -25.49 | -14.36 | [-16.7, -12.3] | [-27.4, -23.5] | [-16.4, -13.7] | 26.64 | 37.172 | 31.537 | 23.254 | 29.623 | 27.577 | 58.414 | 59.63 | -21.586 | 50.221 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -14.52 | -26.21 | -14.71 | [-16.7, -12.4] | [-28.5, -24.1] | [-16.6, -14.0] | 26.115 | 36.359 | 31.055 | 22.804 | 28.808 | 27.073 | 58.778 | 59.846 | -21.222 | 49.79 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -15.2 | -18 | -15.79 | [-22.7, -8.9] | [-24.7, -12.4] | [-20.7, -11.9] | 39.632 | 53.51 | 43.803 | 34.403 | 45.348 | 37.83 | 49.378 | 51.863 | -30.622 | 60.92 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.847 | 25.467 | 73.306 | 73.21 | -6.694 | 48.661 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.836 | 20.836 | 74.149 | 74.382 | -5.851 | 41.337 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.166 | 34.125 | 68.376 | 67.937 | -11.624 | 62.835 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.153 | 23.05 | 75.633 | 75.568 | -4.367 | 46.873 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.649 | 26.57 | 72.762 | 73.089 | -7.238 | 50.245 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.977 | 23.708 | 74.673 | 74.085 | -5.327 | 47.796 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 17.927 | 26.035 | 72.499 | 72.461 | -7.501 | 47.994 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.613 | 25.104 | 73.586 | 73.399 | -6.414 | 48.465 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.248 | 38.3 | 60.832 | 63.018 | -19.168 | 57.425 |
| test | Zero-shot | todas | todas | todos | 139255 | 25.485 | 34.125 | 55.709 | 56.197 | -24.291 | 46.853 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.638 | 27.007 | 67.056 | 67.536 | -12.944 | 46.644 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 30.482 | 39.198 | 46.009 | 46.265 | -33.991 | 47.031 |
| test | Zero-shot | todas | alta | todos | 38861 | 24.476 | 33.879 | 59.836 | 60.435 | -20.164 | 48.181 |
| test | Zero-shot | todas | baja | todos | 44574 | 27.558 | 36.193 | 54.532 | 55.451 | -25.468 | 49.659 |
| test | Zero-shot | todas | moderada | todos | 55820 | 24.531 | 32.558 | 53.775 | 53.786 | -26.225 | 43.686 |
| test | Zero-shot | todas | todas | calma | 136306 | 25.278 | 33.817 | 55.787 | 56.263 | -24.213 | 46.571 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 35.04 | 46.157 | 52.085 | 54.532 | -27.915 | 59.846 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.759 | 25.289 | 71.069 | 69.995 | -8.931 | 46.318 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.413 | 23.17 | 68.181 | 66.696 | -11.819 | 39.983 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.029 | 33.328 | 65.85 | 64.665 | -14.15 | 55.145 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.437 | 24.832 | 74.933 | 74.889 | -5.067 | 49.845 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.759 | 25.289 | 71.069 | 69.995 | -8.931 | 46.318 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.224 | 24.383 | 71.776 | 70.537 | -8.224 | 46.002 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.73 | 41.576 | 53.966 | 54.94 | -26.034 | 53.959 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.64 | 37.172 | 58.414 | 59.63 | -21.586 | 50.221 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 18.677 | 25.924 | 73.339 | 73.958 | -6.661 | 50.753 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 32.45 | 43.585 | 47.522 | 47.385 | -32.478 | 49.834 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.64 | 37.172 | 58.414 | 59.63 | -21.586 | 50.221 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 26.115 | 36.359 | 58.778 | 59.846 | -21.222 | 49.79 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 39.632 | 53.51 | 49.378 | 51.863 | -30.622 | 60.92 |

Tiempo: 1032 s.
