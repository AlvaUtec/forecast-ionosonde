# Evaluación TFT_v5_Helio_hmF2_h32 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.787 | 25.302 | 22.4 | -0.651 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 29.097 | 38.727 | 34.643 | 1.133 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.571 | 24.797 | 22.601 | 0.323 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 29.843 | 41.298 | 34.339 | 3.694 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.09 | 34.66 | 34.27 | [38.4, 39.8] | [33.9, 35.4] | [33.4, 34.4] | 18.01 | 25.642 | 22.709 | 29.57 | 39.246 | 34.547 | 79.634 | 79.45 | -0.366 | 56.575 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.71 | 34.25 | 36.05 | [40.6, 42.8] | [33.1, 35.5] | [34.8, 36.4] | 14.854 | 20.974 | 18.924 | 25.482 | 31.903 | 29.591 | 80.364 | 80.4 | 0.364 | 47.335 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 40.8 | 37.5 | 36.71 | [39.8, 41.8] | [36.5, 38.6] | [35.8, 37.2] | 25.27 | 34.205 | 30.765 | 42.687 | 54.732 | 48.607 | 76.262 | 76.04 | -3.738 | 74.245 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 34.6 | 30.42 | 29.53 | [33.5, 35.7] | [29.0, 31.9] | [28.3, 29.9] | 16.498 | 23.358 | 21.398 | 25.226 | 33.571 | 30.364 | 81.071 | 80.754 | 1.071 | 54.454 |
| test | Entrenamiento | todas | alta | todos | 68108 | 39.43 | 35.48 | 34.7 | [38.2, 40.8] | [34.2, 36.9] | [33.6, 35.3] | 18.861 | 26.776 | 22.881 | 31.141 | 41.502 | 35.043 | 78.668 | 78.957 | -1.332 | 58.336 |
| test | Entrenamiento | todas | baja | todos | 69399 | 39.97 | 36.76 | 34.65 | [39.0, 40.9] | [35.8, 37.7] | [33.7, 35.0] | 16.986 | 23.747 | 22.155 | 28.295 | 37.55 | 33.905 | 80.936 | 80.308 | 0.936 | 54.511 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 37.94 | 31.94 | 33.42 | [36.7, 39.1] | [30.6, 33.3] | [32.1, 33.8] | 18.193 | 26.3 | 23.081 | 29.313 | 38.642 | 34.665 | 79.291 | 79.115 | -0.709 | 56.9 |
| test | Entrenamiento | todas | todas | calma | 204534 | 39.58 | 35.23 | 34.62 | [38.9, 40.3] | [34.5, 35.9] | [33.8, 34.8] | 17.757 | 25.233 | 22.456 | 29.391 | 38.958 | 34.346 | 79.959 | 79.667 | -0.041 | 56.386 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 22.05 | 21.07 | 21.87 | [18.3, 26.1] | [16.7, 25.4] | [18.6, 24.2] | 29.287 | 39.807 | 32.898 | 37.573 | 50.436 | 42.107 | 65.143 | 67.464 | -14.857 | 64.999 |
| test | Zero-shot | todas | todas | todos | 139255 | -29.39 | -33.16 | -26.99 | [-31.2, -27.5] | [-35.0, -31.3] | [-28.0, -25.5] | 29.305 | 38.953 | 34.945 | 22.649 | 29.252 | 27.517 | 56.794 | 57.082 | -23.206 | 53.803 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 12.22 | 9.11 | 9.42 | [10.9, 13.5] | [7.7, 10.5] | [8.0, 9.8] | 21.005 | 28.555 | 26.309 | 23.929 | 31.418 | 29.046 | 71.217 | 71.456 | -8.783 | 53.662 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -68.88 | -68.77 | -62.38 | [-72.0, -65.7] | [-71.7, -66.1] | [-64.0, -59.5] | 36.4 | 46.015 | 42.508 | 21.554 | 27.265 | 26.177 | 44.465 | 44.494 | -35.535 | 53.924 |
| test | Zero-shot | todas | alta | todos | 38861 | -28.41 | -38.54 | -28.3 | [-31.8, -25.1] | [-41.7, -35.2] | [-30.8, -26.4] | 27.211 | 37.202 | 32.43 | 21.191 | 26.853 | 25.277 | 62.44 | 62.805 | -17.56 | 56.041 |
| test | Zero-shot | todas | baja | todos | 44574 | -24.94 | -23.26 | -18.79 | [-27.7, -22.4] | [-26.1, -20.7] | [-20.4, -16.7] | 30.926 | 40.385 | 36.969 | 24.752 | 32.763 | 31.12 | 55.144 | 55.723 | -24.856 | 54.572 |
| test | Zero-shot | todas | moderada | todos | 55820 | -34.04 | -39.97 | -34.88 | [-37.2, -30.9] | [-43.3, -36.8] | [-36.1, -32.1] | 29.468 | 38.98 | 34.958 | 21.984 | 27.848 | 25.919 | 54.18 | 54.143 | -25.82 | 51.631 |
| test | Zero-shot | todas | todas | calma | 136306 | -29.51 | -33.41 | -27.1 | [-31.4, -27.7] | [-35.3, -31.6] | [-28.2, -25.6] | 29.087 | 38.63 | 34.719 | 22.46 | 28.954 | 27.317 | 56.893 | 57.145 | -23.107 | 53.544 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -25.37 | -27.11 | -25.68 | [-37.0, -15.2] | [-39.4, -15.0] | [-32.6, -19.4] | 39.356 | 51.736 | 44.329 | 31.392 | 40.703 | 35.27 | 52.187 | 54.477 | -27.813 | 65.788 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 36.42 | 29.18 | 30.71 | [35.3, 37.5] | [28.0, 30.2] | [29.0, 30.5] | 17.961 | 25.401 | 23.051 | 28.248 | 35.87 | 33.266 | 78.496 | 77.536 | -1.504 | 55.973 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.8 | 31.5 | 35.37 | [38.6, 41.0] | [30.3, 32.7] | [32.9, 34.6] | 16.452 | 23.105 | 20.579 | 27.33 | 33.732 | 31.844 | 75.567 | 74.461 | -4.433 | 47.534 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 40.81 | 36.01 | 33.34 | [38.6, 43.1] | [33.8, 38.3] | [30.3, 33.8] | 23.889 | 32.429 | 31.135 | 40.357 | 50.677 | 46.71 | 74.724 | 74.094 | -5.276 | 67.709 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 31.58 | 23.62 | 24.63 | [29.9, 33.2] | [22.0, 25.1] | [23.5, 25.6] | 17.868 | 25.415 | 23.517 | 26.115 | 33.275 | 31.204 | 82.043 | 81.692 | 2.043 | 60.678 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 36.42 | 29.18 | 30.71 | [35.3, 37.5] | [28.1, 30.3] | [29.0, 30.5] | 17.961 | 25.401 | 23.051 | 28.248 | 35.87 | 33.266 | 78.496 | 77.536 | -1.504 | 55.973 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 37.43 | 30.59 | 31.44 | [36.2, 38.5] | [29.5, 31.7] | [29.8, 31.4] | 17.427 | 24.429 | 22.462 | 27.853 | 35.194 | 32.762 | 79.171 | 78.044 | -0.829 | 55.679 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 18.26 | 13.84 | 18.32 | [14.5, 22.5] | [10.8, 17.0] | [15.5, 20.2] | 30.895 | 42.641 | 36.458 | 37.797 | 49.49 | 44.634 | 62.163 | 63.646 | -17.837 | 63.102 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -27.52 | -38.45 | -25.23 | [-29.7, -24.9] | [-40.6, -35.9] | [-27.2, -24.3] | 29.653 | 41.014 | 34.534 | 23.254 | 29.623 | 27.577 | 62.669 | 63.702 | -17.331 | 61.494 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 19.84 | 12.58 | 13.45 | [18.1, 21.5] | [11.0, 14.2] | [12.2, 14.3] | 19.956 | 27.062 | 24.958 | 24.896 | 30.954 | 28.837 | 77.581 | 77.769 | -2.419 | 60.251 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -66.53 | -70.33 | -61.2 | [-70.4, -63.1] | [-74.1, -67.0] | [-64.2, -59.3] | 36.73 | 48.736 | 42.719 | 22.056 | 28.612 | 26.5 | 51.788 | 51.678 | -28.212 | 62.401 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -27.52 | -38.45 | -25.23 | [-30.0, -25.1] | [-40.8, -36.0] | [-27.3, -24.3] | 29.653 | 41.014 | 34.534 | 23.254 | 29.623 | 27.577 | 62.669 | 63.702 | -17.331 | 61.494 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -27.83 | -39.58 | -25.88 | [-30.2, -25.5] | [-42.0, -37.2] | [-27.8, -25.0] | 29.151 | 40.212 | 34.08 | 22.804 | 28.808 | 27.073 | 63.041 | 63.964 | -16.959 | 61.11 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -22.36 | -26.59 | -24.45 | [-30.9, -15.3] | [-34.8, -19.7] | [-30.2, -19.4] | 42.094 | 57.405 | 47.078 | 34.403 | 45.348 | 37.83 | 53.454 | 55.697 | -26.546 | 71.015 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.01 | 25.642 | 79.634 | 79.45 | -0.366 | 56.575 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.854 | 20.974 | 80.364 | 80.4 | 0.364 | 47.335 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.27 | 34.205 | 76.262 | 76.04 | -3.738 | 74.245 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.498 | 23.358 | 81.071 | 80.754 | 1.071 | 54.454 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.861 | 26.776 | 78.668 | 78.957 | -1.332 | 58.336 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.986 | 23.747 | 80.936 | 80.308 | 0.936 | 54.511 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.193 | 26.3 | 79.291 | 79.115 | -0.709 | 56.9 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.757 | 25.233 | 79.959 | 79.667 | -0.041 | 56.386 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 29.287 | 39.807 | 65.143 | 67.464 | -14.857 | 64.999 |
| test | Zero-shot | todas | todas | todos | 139255 | 29.305 | 38.953 | 56.794 | 57.082 | -23.206 | 53.803 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 21.005 | 28.555 | 71.217 | 71.456 | -8.783 | 53.662 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 36.4 | 46.015 | 44.465 | 44.494 | -35.535 | 53.924 |
| test | Zero-shot | todas | alta | todos | 38861 | 27.211 | 37.202 | 62.44 | 62.805 | -17.56 | 56.041 |
| test | Zero-shot | todas | baja | todos | 44574 | 30.926 | 40.385 | 55.144 | 55.723 | -24.856 | 54.572 |
| test | Zero-shot | todas | moderada | todos | 55820 | 29.468 | 38.98 | 54.18 | 54.143 | -25.82 | 51.631 |
| test | Zero-shot | todas | todas | calma | 136306 | 29.087 | 38.63 | 56.893 | 57.145 | -23.107 | 53.544 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 39.356 | 51.736 | 52.187 | 54.477 | -27.813 | 65.788 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.961 | 25.401 | 78.496 | 77.536 | -1.504 | 55.973 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.452 | 23.105 | 75.567 | 74.461 | -4.433 | 47.534 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 23.889 | 32.429 | 74.724 | 74.094 | -5.276 | 67.709 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.868 | 25.415 | 82.043 | 81.692 | 2.043 | 60.678 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.961 | 25.401 | 78.496 | 77.536 | -1.504 | 55.973 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.427 | 24.429 | 79.171 | 78.044 | -0.829 | 55.679 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 30.895 | 42.641 | 62.163 | 63.646 | -17.837 | 63.102 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 29.653 | 41.014 | 62.669 | 63.702 | -17.331 | 61.494 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 19.956 | 27.062 | 77.581 | 77.769 | -2.419 | 60.251 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 36.73 | 48.736 | 51.788 | 51.678 | -28.212 | 62.401 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 29.653 | 41.014 | 62.669 | 63.702 | -17.331 | 61.494 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 29.151 | 40.212 | 63.041 | 63.964 | -16.959 | 61.11 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 42.094 | 57.405 | 53.454 | 55.697 | -26.546 | 71.015 |

Tiempo: 1288 s.
