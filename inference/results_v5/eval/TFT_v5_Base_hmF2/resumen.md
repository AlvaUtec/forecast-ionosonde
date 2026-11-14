# Evaluación TFT_v5_Base_hmF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 18.073 | 25.432 | 22.695 | 2.898 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 27.205 | 36.297 | 32.653 | 5.318 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 18.074 | 25.367 | 23.251 | 2.707 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.296 | 36.493 | 30.618 | 3.933 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 38.16 | 34.34 | 33.43 | [37.4, 38.9] | [33.5, 35.1] | [32.6, 33.6] | 18.287 | 25.769 | 22.997 | 29.57 | 39.246 | 34.547 | 74.63 | 74.464 | -5.37 | 51.152 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 40.54 | 33.61 | 35.04 | [39.5, 41.7] | [32.5, 34.8] | [33.7, 35.3] | 15.152 | 21.181 | 19.223 | 25.482 | 31.903 | 29.591 | 73.766 | 74.174 | -6.234 | 41.106 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 40.59 | 37.44 | 36.28 | [39.4, 41.9] | [36.2, 38.8] | [35.3, 37.0] | 25.359 | 34.239 | 30.972 | 42.687 | 54.732 | 48.607 | 71.532 | 71.223 | -8.468 | 67.905 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 33.11 | 29.97 | 28.44 | [31.9, 34.3] | [28.5, 31.5] | [27.2, 28.9] | 16.874 | 23.509 | 21.729 | 25.226 | 33.571 | 30.364 | 77.485 | 77.074 | -2.515 | 50.427 |
| test | Entrenamiento | todas | alta | todos | 68108 | 37.92 | 34.31 | 33.24 | [36.6, 39.4] | [32.8, 35.9] | [32.0, 33.9] | 19.331 | 27.262 | 23.394 | 31.141 | 41.502 | 35.043 | 74.209 | 74.364 | -5.791 | 53.34 |
| test | Entrenamiento | todas | baja | todos | 69399 | 39.04 | 36.33 | 33.91 | [38.1, 39.9] | [35.3, 37.3] | [33.0, 34.3] | 17.249 | 23.907 | 22.409 | 28.295 | 37.55 | 33.905 | 73.697 | 73.114 | -6.303 | 47.381 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 37.57 | 32.6 | 33.18 | [36.3, 38.8] | [31.3, 33.9] | [31.9, 33.6] | 18.299 | 26.046 | 23.163 | 29.313 | 38.642 | 34.665 | 75.934 | 75.927 | -4.066 | 52.726 |
| test | Entrenamiento | todas | todas | calma | 204534 | 38.6 | 34.89 | 33.72 | [37.9, 39.3] | [34.1, 35.7] | [32.9, 34.0] | 18.045 | 25.364 | 22.763 | 29.391 | 38.958 | 34.346 | 74.995 | 74.712 | -5.005 | 51.039 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 22.63 | 21.02 | 21.71 | [17.6, 27.9] | [14.9, 26.8] | [17.3, 24.5] | 29.068 | 39.834 | 32.967 | 37.573 | 50.436 | 42.107 | 58.35 | 60.173 | -21.65 | 56.165 |
| test | Zero-shot | todas | todas | todos | 139255 | -21.22 | -25.21 | -19.62 | [-22.8, -19.6] | [-26.8, -23.5] | [-20.5, -18.4] | 27.456 | 36.626 | 32.916 | 22.649 | 29.252 | 27.517 | 58.581 | 58.757 | -21.419 | 52.778 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 15.71 | 13.81 | 13.06 | [14.5, 16.9] | [12.5, 15.1] | [10.9, 12.7] | 20.171 | 27.08 | 25.253 | 23.929 | 31.418 | 29.046 | 72.613 | 72.816 | -7.387 | 54.839 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -56.27 | -58.23 | -51.38 | [-59.0, -53.4] | [-60.6, -55.7] | [-52.0, -48.4] | 33.683 | 43.142 | 39.628 | 21.554 | 27.265 | 26.177 | 46.587 | 46.444 | -33.413 | 51.015 |
| test | Zero-shot | todas | alta | todos | 38861 | -21.45 | -31.55 | -21.59 | [-24.7, -18.4] | [-34.4, -28.6] | [-23.8, -20.0] | 25.737 | 35.325 | 30.734 | 21.191 | 26.853 | 25.277 | 64.486 | 64.954 | -15.514 | 55.134 |
| test | Zero-shot | todas | baja | todos | 44574 | -18.72 | -18.22 | -14.06 | [-21.1, -16.4] | [-20.6, -15.9] | [-15.4, -12.2] | 29.385 | 38.732 | 35.495 | 24.752 | 32.763 | 31.12 | 54.191 | 54.618 | -25.809 | 51.609 |
| test | Zero-shot | todas | moderada | todos | 55820 | -23.32 | -28.46 | -24.21 | [-26.3, -20.4] | [-31.5, -25.3] | [-25.6, -21.9] | 27.111 | 35.774 | 32.194 | 21.984 | 27.848 | 25.919 | 57.976 | 57.961 | -22.024 | 52.07 |
| test | Zero-shot | todas | todas | calma | 136306 | -21.4 | -25.57 | -19.71 | [-23.2, -19.7] | [-27.3, -23.9] | [-20.7, -18.5] | 27.266 | 36.358 | 32.702 | 22.46 | 28.954 | 27.317 | 58.755 | 58.916 | -21.245 | 52.627 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -15.4 | -16.36 | -16.99 | [-23.7, -7.5] | [-25.5, -6.9] | [-22.4, -12.3] | 36.228 | 47.361 | 41.264 | 31.392 | 40.703 | 35.27 | 50.526 | 51.868 | -29.474 | 59.74 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 34.4 | 26.94 | 28.6 | [33.2, 35.5] | [25.6, 28.2] | [27.0, 28.6] | 18.53 | 26.206 | 23.752 | 28.248 | 35.87 | 33.266 | 73.274 | 72.614 | -6.726 | 49.911 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 38.35 | 30.01 | 33.94 | [37.1, 39.6] | [28.7, 31.4] | [31.6, 33.3] | 16.849 | 23.608 | 21.035 | 27.33 | 33.732 | 31.844 | 70.762 | 70.316 | -9.238 | 42.59 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 34.01 | 26.95 | 24.09 | [31.1, 37.0] | [23.8, 30.2] | [20.9, 25.7] | 26.633 | 37.022 | 35.459 | 40.357 | 50.677 | 46.71 | 69.17 | 68.08 | -10.83 | 64.732 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 30.84 | 24.21 | 24.63 | [29.1, 32.5] | [22.5, 25.8] | [23.5, 25.5] | 18.061 | 25.219 | 23.517 | 26.115 | 33.275 | 31.204 | 76.528 | 76.239 | -3.472 | 52.86 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 34.4 | 26.94 | 28.6 | [33.3, 35.4] | [25.8, 28.1] | [27.0, 28.5] | 18.53 | 26.206 | 23.752 | 28.248 | 35.87 | 33.266 | 73.274 | 72.614 | -6.726 | 49.911 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 35.46 | 28.34 | 29.28 | [34.3, 36.6] | [27.2, 29.6] | [27.7, 29.4] | 17.976 | 25.219 | 23.169 | 27.853 | 35.194 | 32.762 | 74.122 | 73.225 | -5.878 | 49.749 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 15.47 | 11.54 | 15.48 | [11.4, 19.9] | [7.5, 15.4] | [12.4, 17.8] | 31.951 | 43.778 | 37.723 | 37.797 | 49.49 | 44.634 | 52.74 | 54.105 | -27.26 | 53.833 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -12.67 | -22.58 | -11.74 | [-14.9, -10.5] | [-24.8, -20.3] | [-13.1, -10.5] | 26.201 | 36.31 | 30.815 | 23.254 | 29.623 | 27.577 | 61.647 | 62.671 | -18.353 | 52.677 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 24.77 | 18.8 | 19.07 | [23.3, 26.2] | [17.4, 20.3] | [17.3, 19.4] | 18.73 | 25.136 | 23.339 | 24.896 | 30.954 | 28.837 | 73.37 | 74.026 | -6.63 | 50.853 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -43.5 | -49.08 | -40.39 | [-46.9, -40.2] | [-52.5, -45.9] | [-41.7, -37.3] | 31.652 | 42.656 | 37.205 | 22.056 | 28.612 | 26.5 | 53.092 | 52.967 | -26.908 | 54.008 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -12.67 | -22.58 | -11.74 | [-14.9, -10.6] | [-24.9, -20.4] | [-13.1, -10.4] | 26.201 | 36.31 | 30.815 | 23.254 | 29.623 | 27.577 | 61.647 | 62.671 | -18.353 | 52.677 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -12.63 | -23.33 | -12.05 | [-14.9, -10.5] | [-25.7, -21.2] | [-13.4, -10.8] | 25.684 | 35.529 | 30.335 | 22.804 | 28.808 | 27.073 | 62.289 | 63.067 | -17.711 | 52.563 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -13.34 | -14.8 | -11.09 | [-19.7, -7.9] | [-21.5, -9.3] | [-15.6, -7.3] | 38.993 | 52.059 | 42.025 | 34.403 | 45.348 | 37.83 | 45.741 | 50.545 | -34.259 | 55.506 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.287 | 25.769 | 74.63 | 74.464 | -5.37 | 51.152 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 15.152 | 21.181 | 73.766 | 74.174 | -6.234 | 41.106 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.359 | 34.239 | 71.532 | 71.223 | -8.468 | 67.905 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.874 | 23.509 | 77.485 | 77.074 | -2.515 | 50.427 |
| test | Entrenamiento | todas | alta | todos | 68108 | 19.331 | 27.262 | 74.209 | 74.364 | -5.791 | 53.34 |
| test | Entrenamiento | todas | baja | todos | 69399 | 17.249 | 23.907 | 73.697 | 73.114 | -6.303 | 47.381 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.299 | 26.046 | 75.934 | 75.927 | -4.066 | 52.726 |
| test | Entrenamiento | todas | todas | calma | 204534 | 18.045 | 25.364 | 74.995 | 74.712 | -5.005 | 51.039 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 29.068 | 39.834 | 58.35 | 60.173 | -21.65 | 56.165 |
| test | Zero-shot | todas | todas | todos | 139255 | 27.456 | 36.626 | 58.581 | 58.757 | -21.419 | 52.778 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 20.171 | 27.08 | 72.613 | 72.816 | -7.387 | 54.839 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 33.683 | 43.142 | 46.587 | 46.444 | -33.413 | 51.015 |
| test | Zero-shot | todas | alta | todos | 38861 | 25.737 | 35.325 | 64.486 | 64.954 | -15.514 | 55.134 |
| test | Zero-shot | todas | baja | todos | 44574 | 29.385 | 38.732 | 54.191 | 54.618 | -25.809 | 51.609 |
| test | Zero-shot | todas | moderada | todos | 55820 | 27.111 | 35.774 | 57.976 | 57.961 | -22.024 | 52.07 |
| test | Zero-shot | todas | todas | calma | 136306 | 27.266 | 36.358 | 58.755 | 58.916 | -21.245 | 52.627 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 36.228 | 47.361 | 50.526 | 51.868 | -29.474 | 59.74 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.53 | 26.206 | 73.274 | 72.614 | -6.726 | 49.911 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.849 | 23.608 | 70.762 | 70.316 | -9.238 | 42.59 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 26.633 | 37.022 | 69.17 | 68.08 | -10.83 | 64.732 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 18.061 | 25.219 | 76.528 | 76.239 | -3.472 | 52.86 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.53 | 26.206 | 73.274 | 72.614 | -6.726 | 49.911 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.976 | 25.219 | 74.122 | 73.225 | -5.878 | 49.749 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.951 | 43.778 | 52.74 | 54.105 | -27.26 | 53.833 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.201 | 36.31 | 61.647 | 62.671 | -18.353 | 52.677 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 18.73 | 25.136 | 73.37 | 74.026 | -6.63 | 50.853 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 31.652 | 42.656 | 53.092 | 52.967 | -26.908 | 54.008 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.201 | 36.31 | 61.647 | 62.671 | -18.353 | 52.677 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 25.684 | 35.529 | 62.289 | 63.067 | -17.711 | 52.563 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 38.993 | 52.059 | 45.741 | 50.545 | -34.259 | 55.506 |

Tiempo: 814 s.
