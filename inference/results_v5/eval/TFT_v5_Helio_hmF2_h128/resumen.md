# Evaluación TFT_v5_Helio_hmF2_h128 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.826 | 25.327 | 22.461 | -0.731 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 25.165 | 33.774 | 30.418 | 0.108 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.697 | 25.033 | 22.767 | -1.981 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.284 | 35.83 | 30.929 | -2.004 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 38.98 | 34.62 | 34.12 | [38.3, 39.7] | [33.8, 35.5] | [33.2, 34.2] | 18.043 | 25.658 | 22.76 | 29.57 | 39.246 | 34.547 | 73.292 | 73.11 | -6.708 | 48.625 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.28 | 34.21 | 35.75 | [40.2, 42.4] | [33.0, 35.4] | [34.5, 36.1] | 14.963 | 20.99 | 19.012 | 25.482 | 31.903 | 29.591 | 74.528 | 74.572 | -5.472 | 41.583 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 39.89 | 36.85 | 35.6 | [38.7, 41.1] | [35.6, 38.2] | [34.3, 36.1] | 25.66 | 34.561 | 31.303 | 42.687 | 54.732 | 48.607 | 66.178 | 65.929 | -13.822 | 60.997 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35.68 | 31.34 | 30.63 | [34.5, 36.8] | [29.8, 32.9] | [29.4, 31.1] | 16.227 | 23.052 | 21.063 | 25.226 | 33.571 | 30.364 | 76.63 | 76.474 | -3.37 | 47.713 |
| test | Entrenamiento | todas | alta | todos | 68108 | 38.83 | 35.07 | 33.99 | [37.5, 40.2] | [33.6, 36.6] | [32.8, 34.6] | 19.048 | 26.945 | 23.131 | 31.141 | 41.502 | 35.043 | 71.871 | 71.939 | -8.129 | 50.182 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40.03 | 36.78 | 34.74 | [39.0, 41.0] | [35.7, 37.8] | [33.7, 35.0] | 16.968 | 23.739 | 22.127 | 28.295 | 37.55 | 33.905 | 74.781 | 74.237 | -5.219 | 47.319 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.15 | 32.23 | 33.65 | [36.8, 39.5] | [30.7, 33.7] | [32.3, 34.1] | 18.129 | 26.188 | 23 | 29.313 | 38.642 | 34.665 | 73.202 | 73.228 | -6.798 | 48.409 |
| test | Entrenamiento | todas | todas | calma | 204534 | 39.42 | 35.09 | 34.41 | [38.7, 40.1] | [34.3, 35.9] | [33.6, 34.6] | 17.804 | 25.288 | 22.526 | 29.391 | 38.958 | 34.346 | 73.582 | 73.335 | -6.418 | 48.412 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 23.65 | 23.25 | 22.13 | [18.3, 28.8] | [17.5, 28.8] | [17.9, 25.3] | 28.686 | 38.711 | 32.79 | 37.573 | 50.436 | 42.107 | 60.396 | 62.259 | -19.604 | 58.126 |
| test | Zero-shot | todas | todas | todos | 139255 | -12 | -16.23 | -11.46 | [-13.4, -10.5] | [-17.8, -14.7] | [-12.1, -10.1] | 25.366 | 33.999 | 30.671 | 22.649 | 29.252 | 27.517 | 56.723 | 57.175 | -23.277 | 48.251 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 15.1 | 11.08 | 11.95 | [13.9, 16.3] | [9.8, 12.4] | [10.9, 12.6] | 20.316 | 27.938 | 25.575 | 23.929 | 31.418 | 29.046 | 67.535 | 67.898 | -12.465 | 48.014 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -37.71 | -40.95 | -34.22 | [-40.3, -35.2] | [-43.4, -38.8] | [-35.3, -31.7] | 29.682 | 38.429 | 35.135 | 21.554 | 27.265 | 26.177 | 47.482 | 47.784 | -32.518 | 48.453 |
| test | Zero-shot | todas | alta | todos | 38861 | -14.6 | -23.4 | -16 | [-17.1, -12.1] | [-25.7, -20.9] | [-17.7, -14.4] | 24.284 | 33.138 | 29.32 | 21.191 | 26.853 | 25.277 | 58.287 | 58.761 | -21.713 | 47.279 |
| test | Zero-shot | todas | baja | todos | 44574 | -7.77 | -7.73 | -4.19 | [-10.1, -5.5] | [-10.0, -5.5] | [-5.5, -2.4] | 26.675 | 35.295 | 32.426 | 24.752 | 32.763 | 31.12 | 56.659 | 57.566 | -23.341 | 51.122 |
| test | Zero-shot | todas | moderada | todos | 55820 | -14.06 | -20.42 | -16.06 | [-16.6, -11.4] | [-23.0, -17.8] | [-16.9, -13.7] | 25.074 | 33.533 | 30.082 | 21.984 | 27.848 | 25.919 | 55.686 | 55.673 | -24.314 | 46.635 |
| test | Zero-shot | todas | todas | calma | 136306 | -11.95 | -16.3 | -11.42 | [-13.5, -10.5] | [-17.8, -14.9] | [-12.1, -10.0] | 25.144 | 33.673 | 30.437 | 22.46 | 28.954 | 27.317 | 56.791 | 57.256 | -23.209 | 47.921 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -13.53 | -14.59 | -13.2 | [-22.3, -5.3] | [-25.0, -5.4] | [-18.4, -8.1] | 35.641 | 46.64 | 39.925 | 31.392 | 40.703 | 35.27 | 53.577 | 54.457 | -26.423 | 63.49 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 35.76 | 28.22 | 30.11 | [34.5, 37.0] | [27.0, 29.3] | [28.4, 30.0] | 18.145 | 25.747 | 23.25 | 28.248 | 35.87 | 33.266 | 72.02 | 71.065 | -7.98 | 47.766 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 40.15 | 31.49 | 35.67 | [39.0, 41.3] | [30.2, 32.8] | [33.1, 34.7] | 16.357 | 23.109 | 20.484 | 27.33 | 33.732 | 31.844 | 70.992 | 69.627 | -9.008 | 41.938 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 38.28 | 32.74 | 29.39 | [35.7, 41.0] | [30.1, 35.5] | [26.0, 30.3] | 24.908 | 34.087 | 32.982 | 40.357 | 50.677 | 46.71 | 64.662 | 63.152 | -15.338 | 55.85 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 30.7 | 22.99 | 24.4 | [28.7, 32.6] | [21.2, 24.8] | [23.3, 25.6] | 18.099 | 25.626 | 23.59 | 26.115 | 33.275 | 31.204 | 74.737 | 74.679 | -5.263 | 51.019 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 35.76 | 28.22 | 30.11 | [34.5, 37.0] | [27.0, 29.4] | [28.4, 29.9] | 18.145 | 25.747 | 23.25 | 28.248 | 35.87 | 33.266 | 72.02 | 71.065 | -7.98 | 47.766 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 36.8 | 29.45 | 30.84 | [35.5, 38.0] | [28.2, 30.7] | [29.3, 30.9] | 17.603 | 24.83 | 22.658 | 27.853 | 35.194 | 32.762 | 72.67 | 71.655 | -7.33 | 47.317 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 17.22 | 14.62 | 17.8 | [13.4, 21.2] | [11.1, 18.2] | [14.8, 19.4] | 31.288 | 42.253 | 36.687 | 37.797 | 49.49 | 44.634 | 56.274 | 56.748 | -23.726 | 58.633 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -12.83 | -20.56 | -12.93 | [-14.8, -10.6] | [-22.3, -18.5] | [-13.9, -11.4] | 26.237 | 35.713 | 31.142 | 23.254 | 29.623 | 27.577 | 57.808 | 59.076 | -22.192 | 51.617 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 21.05 | 11.77 | 14.68 | [19.1, 22.9] | [9.9, 13.5] | [14.0, 16.4] | 19.654 | 27.31 | 24.604 | 24.896 | 30.954 | 28.837 | 71.817 | 72.662 | -8.183 | 51.608 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -40.73 | -42.48 | -38.6 | [-43.9, -37.8] | [-45.3, -40.0] | [-40.3, -36.3] | 31.04 | 40.766 | 36.731 | 22.056 | 28.612 | 26.5 | 47.585 | 47.464 | -32.415 | 51.624 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -12.83 | -20.56 | -12.93 | [-14.9, -10.7] | [-22.5, -18.6] | [-13.9, -11.3] | 26.237 | 35.713 | 31.142 | 23.254 | 29.623 | 27.577 | 57.808 | 59.076 | -22.192 | 51.617 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -12.54 | -20.62 | -13.22 | [-14.6, -10.5] | [-22.5, -18.7] | [-14.2, -11.7] | 25.664 | 34.75 | 30.651 | 22.804 | 28.808 | 27.073 | 58.1 | 59.292 | -21.9 | 51.066 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -17.54 | -19.92 | -15.57 | [-26.0, -10.4] | [-27.3, -14.0] | [-20.5, -11.0] | 40.438 | 54.381 | 43.719 | 34.403 | 45.348 | 37.83 | 50.574 | 53.609 | -29.426 | 65.266 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.043 | 25.658 | 73.292 | 73.11 | -6.708 | 48.625 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.963 | 20.99 | 74.528 | 74.572 | -5.472 | 41.583 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.66 | 34.561 | 66.178 | 65.929 | -13.822 | 60.997 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.227 | 23.052 | 76.63 | 76.474 | -3.37 | 47.713 |
| test | Entrenamiento | todas | alta | todos | 68108 | 19.048 | 26.945 | 71.871 | 71.939 | -8.129 | 50.182 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.968 | 23.739 | 74.781 | 74.237 | -5.219 | 47.319 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.129 | 26.188 | 73.202 | 73.228 | -6.798 | 48.409 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.804 | 25.288 | 73.582 | 73.335 | -6.418 | 48.412 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.686 | 38.711 | 60.396 | 62.259 | -19.604 | 58.126 |
| test | Zero-shot | todas | todas | todos | 139255 | 25.366 | 33.999 | 56.723 | 57.175 | -23.277 | 48.251 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 20.316 | 27.938 | 67.535 | 67.898 | -12.465 | 48.014 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 29.682 | 38.429 | 47.482 | 47.784 | -32.518 | 48.453 |
| test | Zero-shot | todas | alta | todos | 38861 | 24.284 | 33.138 | 58.287 | 58.761 | -21.713 | 47.279 |
| test | Zero-shot | todas | baja | todos | 44574 | 26.675 | 35.295 | 56.659 | 57.566 | -23.341 | 51.122 |
| test | Zero-shot | todas | moderada | todos | 55820 | 25.074 | 33.533 | 55.686 | 55.673 | -24.314 | 46.635 |
| test | Zero-shot | todas | todas | calma | 136306 | 25.144 | 33.673 | 56.791 | 57.256 | -23.209 | 47.921 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 35.641 | 46.64 | 53.577 | 54.457 | -26.423 | 63.49 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.145 | 25.747 | 72.02 | 71.065 | -7.98 | 47.766 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.357 | 23.109 | 70.992 | 69.627 | -9.008 | 41.938 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.908 | 34.087 | 64.662 | 63.152 | -15.338 | 55.85 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 18.099 | 25.626 | 74.737 | 74.679 | -5.263 | 51.019 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.145 | 25.747 | 72.02 | 71.065 | -7.98 | 47.766 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.603 | 24.83 | 72.67 | 71.655 | -7.33 | 47.317 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.288 | 42.253 | 56.274 | 56.748 | -23.726 | 58.633 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.237 | 35.713 | 57.808 | 59.076 | -22.192 | 51.617 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 19.654 | 27.31 | 71.817 | 72.662 | -8.183 | 51.608 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 31.04 | 40.766 | 47.585 | 47.464 | -32.415 | 51.624 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.237 | 35.713 | 57.808 | 59.076 | -22.192 | 51.617 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 25.664 | 34.75 | 58.1 | 59.292 | -21.9 | 51.066 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 40.438 | 54.381 | 50.574 | 53.609 | -29.426 | 65.266 |

Tiempo: 1005 s.
