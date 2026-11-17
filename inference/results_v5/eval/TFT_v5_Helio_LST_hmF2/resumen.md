# Evaluación TFT_v5_Helio_LST_hmF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.726 | 25.254 | 22.319 | -0.101 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 16.386 | 22.467 | 20.991 | -2.005 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.407 | 24.734 | 22.602 | -0.597 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 17.682 | 24.465 | 22.125 | -2.931 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 39.29 | 34.82 | 34.51 | [38.6, 40.0] | [34.0, 35.6] | [33.7, 34.7] | 17.952 | 25.58 | 22.623 | 29.57 | 39.246 | 34.547 | 76.672 | 76.644 | -3.328 | 51.722 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.58 | 34.21 | 36.1 | [40.5, 42.7] | [33.0, 35.5] | [34.9, 36.6] | 14.888 | 20.99 | 18.909 | 25.482 | 31.903 | 29.591 | 77.489 | 77.612 | -2.511 | 43.67 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 40.1 | 36.95 | 35.97 | [38.9, 41.3] | [35.8, 38.1] | [35.0, 36.7] | 25.57 | 34.509 | 31.125 | 42.687 | 54.732 | 48.607 | 71.816 | 71.871 | -8.184 | 67.944 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 36.1 | 31.87 | 31.11 | [34.9, 37.3] | [30.4, 33.5] | [29.8, 31.6] | 16.118 | 22.873 | 20.918 | 25.226 | 33.571 | 30.364 | 78.977 | 78.886 | -1.023 | 49.344 |
| test | Entrenamiento | todas | alta | todos | 68108 | 39.35 | 35.03 | 34.55 | [38.0, 40.8] | [33.6, 36.6] | [33.4, 35.3] | 18.888 | 26.964 | 22.936 | 31.141 | 41.502 | 35.043 | 74.849 | 75.094 | -5.151 | 52.187 |
| test | Entrenamiento | todas | baja | todos | 69399 | 40.2 | 37.04 | 35.02 | [39.1, 41.2] | [35.9, 38.1] | [34.0, 35.4] | 16.922 | 23.641 | 22.03 | 28.295 | 37.55 | 33.905 | 78.776 | 78.418 | -1.224 | 51.515 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.39 | 32.63 | 33.98 | [37.1, 39.6] | [31.3, 34.0] | [32.7, 34.5] | 18.06 | 26.032 | 22.886 | 29.313 | 38.642 | 34.665 | 76.367 | 76.517 | -3.633 | 51.479 |
| test | Entrenamiento | todas | todas | calma | 204534 | 39.72 | 35.28 | 34.78 | [39.0, 40.4] | [34.5, 36.1] | [34.0, 35.1] | 17.716 | 25.215 | 22.4 | 29.391 | 38.958 | 34.346 | 77.009 | 76.877 | -2.991 | 51.54 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 24.22 | 23.72 | 23.34 | [19.0, 29.1] | [18.2, 29.0] | [19.5, 26.2] | 28.474 | 38.475 | 32.278 | 37.573 | 50.436 | 42.107 | 61.681 | 64.14 | -18.319 | 59.814 |
| test | Zero-shot | todas | todas | todos | 139255 | 26.59 | 22.05 | 22.88 | [25.6, 27.6] | [21.2, 23.0] | [21.9, 23.3] | 16.627 | 22.803 | 21.221 | 22.649 | 29.252 | 27.517 | 74.379 | 74.474 | -5.621 | 46.926 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 25.99 | 23.11 | 22.81 | [24.9, 27.1] | [21.9, 24.3] | [21.5, 23.1] | 17.71 | 24.158 | 22.421 | 23.929 | 31.418 | 29.046 | 72.632 | 72.843 | -7.368 | 48.422 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 27.15 | 20.86 | 22.94 | [25.5, 28.5] | [19.3, 22.1] | [21.9, 23.8] | 15.702 | 21.578 | 20.171 | 21.554 | 27.265 | 26.177 | 75.872 | 75.903 | -4.128 | 45.647 |
| test | Zero-shot | todas | alta | todos | 38861 | 21.39 | 15.62 | 17.91 | [19.4, 23.4] | [13.9, 17.3] | [16.3, 18.9] | 16.657 | 22.658 | 20.75 | 21.191 | 26.853 | 25.277 | 73.534 | 73.666 | -6.466 | 46.636 |
| test | Zero-shot | todas | baja | todos | 44574 | 29.06 | 25.68 | 26.17 | [27.6, 30.5] | [24.2, 27.1] | [24.6, 26.6] | 17.56 | 24.349 | 22.977 | 24.752 | 32.763 | 31.12 | 75.923 | 76.048 | -4.077 | 51.075 |
| test | Zero-shot | todas | moderada | todos | 55820 | 27.85 | 22.45 | 22.86 | [26.3, 29.4] | [21.1, 23.9] | [21.7, 23.8] | 15.861 | 21.596 | 19.992 | 21.984 | 27.848 | 25.919 | 73.733 | 73.654 | -6.267 | 43.814 |
| test | Zero-shot | todas | todas | calma | 136306 | 27.04 | 22.57 | 23.16 | [26.1, 28.1] | [21.7, 23.5] | [22.2, 23.6] | 16.386 | 22.42 | 20.991 | 22.46 | 28.954 | 27.317 | 74.724 | 74.728 | -5.276 | 46.745 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 11.5 | 10.7 | 10.14 | [7.1, 15.6] | [6.0, 15.6] | [6.2, 13.1] | 27.783 | 36.348 | 31.693 | 31.392 | 40.703 | 35.27 | 58.427 | 60.931 | -21.573 | 55.279 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 36.73 | 28.99 | 30.71 | [35.6, 37.8] | [27.8, 30.1] | [29.0, 30.6] | 17.873 | 25.472 | 23.051 | 28.248 | 35.87 | 33.266 | 74.942 | 74.058 | -5.058 | 50.584 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 39.49 | 30.79 | 34.87 | [38.3, 40.7] | [29.6, 32.0] | [32.4, 34.0] | 16.537 | 23.347 | 20.739 | 27.33 | 33.732 | 31.844 | 72.51 | 71.306 | -7.49 | 43.221 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 39.58 | 33.37 | 30.51 | [37.3, 41.8] | [31.0, 35.8] | [27.4, 31.4] | 24.384 | 33.765 | 32.457 | 40.357 | 50.677 | 46.71 | 69.346 | 68.592 | -10.654 | 60.351 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 33.06 | 25.05 | 26.3 | [31.2, 34.8] | [23.3, 26.6] | [25.1, 27.4] | 17.482 | 24.939 | 22.997 | 26.115 | 33.275 | 31.204 | 78.489 | 78.411 | -1.511 | 54.805 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 36.73 | 28.99 | 30.71 | [35.6, 37.9] | [27.9, 30.1] | [29.0, 30.6] | 17.873 | 25.472 | 23.051 | 28.248 | 35.87 | 33.266 | 74.942 | 74.058 | -5.058 | 50.584 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 37.82 | 30.4 | 31.52 | [36.6, 38.9] | [29.2, 31.6] | [30.0, 31.5] | 17.319 | 24.495 | 22.435 | 27.853 | 35.194 | 32.762 | 75.686 | 74.616 | -4.314 | 50.228 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 17.19 | 13.54 | 17.26 | [13.3, 21.2] | [10.1, 16.9] | [14.1, 19.3] | 31.299 | 42.788 | 36.931 | 37.797 | 49.49 | 44.634 | 56.947 | 57.709 | -23.053 | 59.221 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 22.94 | 16.43 | 18.88 | [21.4, 24.6] | [15.0, 18.1] | [17.8, 19.7] | 17.919 | 24.756 | 22.371 | 23.254 | 29.623 | 27.577 | 73.832 | 74.176 | -6.168 | 51.246 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 31.71 | 24.31 | 25.45 | [30.1, 33.3] | [22.7, 25.9] | [24.4, 26.5] | 17.001 | 23.43 | 21.498 | 24.896 | 30.954 | 28.837 | 77.613 | 77.902 | -2.387 | 52.518 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 15.72 | 10.25 | 12.77 | [13.5, 17.6] | [8.4, 11.9] | [11.3, 13.7] | 18.589 | 25.68 | 23.117 | 22.056 | 28.612 | 26.5 | 71.072 | 70.991 | -8.928 | 50.318 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 22.94 | 16.43 | 18.88 | [21.4, 24.5] | [15.0, 17.9] | [17.8, 19.6] | 17.919 | 24.756 | 22.371 | 23.254 | 29.623 | 27.577 | 73.832 | 74.176 | -6.168 | 51.246 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 23.92 | 17.73 | 19.27 | [22.3, 25.5] | [16.3, 19.1] | [18.2, 20.1] | 17.35 | 23.701 | 21.857 | 22.804 | 28.808 | 27.073 | 74.483 | 74.53 | -5.517 | 50.762 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 6.94 | 4.42 | 9.49 | [2.8, 10.8] | [-0.4, 8.2] | [6.2, 12.2] | 32.017 | 43.346 | 34.24 | 34.403 | 45.348 | 37.83 | 57.701 | 62.239 | -22.299 | 63.253 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 17.952 | 25.58 | 76.672 | 76.644 | -3.328 | 51.722 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.888 | 20.99 | 77.489 | 77.612 | -2.511 | 43.67 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.57 | 34.509 | 71.816 | 71.871 | -8.184 | 67.944 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.118 | 22.873 | 78.977 | 78.886 | -1.023 | 49.344 |
| test | Entrenamiento | todas | alta | todos | 68108 | 18.888 | 26.964 | 74.849 | 75.094 | -5.151 | 52.187 |
| test | Entrenamiento | todas | baja | todos | 69399 | 16.922 | 23.641 | 78.776 | 78.418 | -1.224 | 51.515 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.06 | 26.032 | 76.367 | 76.517 | -3.633 | 51.479 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.716 | 25.215 | 77.009 | 76.877 | -2.991 | 51.54 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.474 | 38.475 | 61.681 | 64.14 | -18.319 | 59.814 |
| test | Zero-shot | todas | todas | todos | 139255 | 16.627 | 22.803 | 74.379 | 74.474 | -5.621 | 46.926 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.71 | 24.158 | 72.632 | 72.843 | -7.368 | 48.422 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 15.702 | 21.578 | 75.872 | 75.903 | -4.128 | 45.647 |
| test | Zero-shot | todas | alta | todos | 38861 | 16.657 | 22.658 | 73.534 | 73.666 | -6.466 | 46.636 |
| test | Zero-shot | todas | baja | todos | 44574 | 17.56 | 24.349 | 75.923 | 76.048 | -4.077 | 51.075 |
| test | Zero-shot | todas | moderada | todos | 55820 | 15.861 | 21.596 | 73.733 | 73.654 | -6.267 | 43.814 |
| test | Zero-shot | todas | todas | calma | 136306 | 16.386 | 22.42 | 74.724 | 74.728 | -5.276 | 46.745 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 27.783 | 36.348 | 58.427 | 60.931 | -21.573 | 55.279 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 17.873 | 25.472 | 74.942 | 74.058 | -5.058 | 50.584 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.537 | 23.347 | 72.51 | 71.306 | -7.49 | 43.221 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.384 | 33.765 | 69.346 | 68.592 | -10.654 | 60.351 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.482 | 24.939 | 78.489 | 78.411 | -1.511 | 54.805 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 17.873 | 25.472 | 74.942 | 74.058 | -5.058 | 50.584 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.319 | 24.495 | 75.686 | 74.616 | -4.314 | 50.228 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 31.299 | 42.788 | 56.947 | 57.709 | -23.053 | 59.221 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 17.919 | 24.756 | 73.832 | 74.176 | -6.168 | 51.246 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 17.001 | 23.43 | 77.613 | 77.902 | -2.387 | 52.518 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 18.589 | 25.68 | 71.072 | 70.991 | -8.928 | 50.318 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 17.919 | 24.756 | 73.832 | 74.176 | -6.168 | 51.246 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 17.35 | 23.701 | 74.483 | 74.53 | -5.517 | 50.762 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 32.017 | 43.346 | 57.701 | 62.239 | -22.299 | 63.253 |

Tiempo: 801 s.
