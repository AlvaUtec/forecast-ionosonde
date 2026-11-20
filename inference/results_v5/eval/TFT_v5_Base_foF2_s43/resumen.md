# Evaluación TFT_v5_Base_foF2_s43 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.493 | 0.712 | 0.592 | 0.016 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.744 | 1.035 | 0.873 | -0.173 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.563 | 0.792 | 0.677 | -0.023 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 0.994 | 1.363 | 1.101 | -0.258 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 33.86 | 29.7 | 30.35 | [32.6, 34.9] | [28.3, 31.0] | [29.8, 31.4] | 0.49 | 0.708 | 0.594 | 0.741 | 1.006 | 0.853 | 79.164 | 79.023 | -0.836 | 1.469 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 34.31 | 31.73 | 31.65 | [32.4, 36.2] | [29.5, 34.1] | [30.4, 33.0] | 0.404 | 0.582 | 0.504 | 0.616 | 0.853 | 0.738 | 80.576 | 80.35 | 0.576 | 1.256 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 27.41 | 23.35 | 24.11 | [25.4, 29.2] | [21.3, 25.4] | [23.0, 25.7] | 0.713 | 0.979 | 0.847 | 0.982 | 1.277 | 1.116 | 74.61 | 74.677 | -5.39 | 1.978 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 39.18 | 36.08 | 35.1 | [37.4, 41.0] | [34.1, 37.9] | [34.6, 36.9] | 0.433 | 0.606 | 0.519 | 0.712 | 0.949 | 0.8 | 80.68 | 80.563 | 0.68 | 1.354 |
| test | Entrenamiento | todas | alta | todos | 68109 | 39.3 | 34.24 | 35.63 | [37.5, 41.1] | [32.3, 36.2] | [34.4, 37.0] | 0.591 | 0.837 | 0.697 | 0.974 | 1.272 | 1.083 | 76.41 | 76.8 | -3.59 | 1.671 |
| test | Entrenamiento | todas | baja | todos | 69871 | 26.26 | 21.47 | 23.06 | [24.7, 27.9] | [19.5, 23.6] | [22.5, 24.5] | 0.361 | 0.517 | 0.45 | 0.489 | 0.659 | 0.585 | 83.278 | 82.897 | 3.278 | 1.219 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 32.02 | 26.69 | 28.35 | [30.0, 34.2] | [24.3, 29.0] | [27.6, 30.5] | 0.521 | 0.734 | 0.631 | 0.766 | 1.001 | 0.88 | 77.772 | 77.474 | -2.228 | 1.522 |
| test | Entrenamiento | todas | todas | calma | 205300 | 34.07 | 29.99 | 30.6 | [32.9, 35.2] | [28.6, 31.3] | [30.1, 31.7] | 0.483 | 0.695 | 0.588 | 0.733 | 0.993 | 0.847 | 79.566 | 79.281 | -0.434 | 1.466 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 27.63 | 24.2 | 26.69 | [21.2, 33.4] | [16.6, 30.4] | [22.0, 30.1] | 0.825 | 1.146 | 0.885 | 1.14 | 1.511 | 1.208 | 60.788 | 63.473 | -19.212 | 1.629 |
| test | Zero-shot | todas | todas | todos | 139287 | -9.99 | -15.96 | -14.25 | [-12.5, -7.2] | [-19.0, -12.7] | [-15.1, -11.6] | 0.744 | 1.035 | 0.878 | 0.676 | 0.892 | 0.769 | 57.754 | 58.036 | -22.246 | 1.325 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 23.28 | 21.47 | 19.71 | [21.4, 25.2] | [19.5, 23.5] | [18.5, 21.2] | 0.584 | 0.768 | 0.696 | 0.761 | 0.978 | 0.867 | 68.542 | 68.78 | -11.458 | 1.437 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -45.83 | -49.87 | -52.24 | [-50.8, -41.4] | [-55.4, -44.7] | [-54.8, -48.4] | 0.88 | 1.217 | 1.038 | 0.604 | 0.812 | 0.682 | 48.535 | 48.588 | -31.465 | 1.229 |
| test | Zero-shot | todas | alta | todos | 38772 | -9.51 | -16.31 | -11.95 | [-15.1, -4.6] | [-22.4, -10.7] | [-14.9, -8.0] | 0.905 | 1.246 | 1.053 | 0.826 | 1.072 | 0.94 | 54.137 | 54.879 | -25.863 | 1.496 |
| test | Zero-shot | todas | baja | todos | 44726 | -21.57 | -27 | -24.73 | [-25.5, -17.7] | [-31.1, -23.1] | [-26.1, -20.8] | 0.616 | 0.84 | 0.734 | 0.507 | 0.662 | 0.589 | 61.747 | 61.534 | -18.253 | 1.225 |
| test | Zero-shot | todas | moderada | todos | 55789 | -3.73 | -10.68 | -9.32 | [-7.5, -0.1] | [-15.4, -6.6] | [-11.2, -6.0] | 0.733 | 1.013 | 0.88 | 0.707 | 0.916 | 0.805 | 57.067 | 57.188 | -22.933 | 1.286 |
| test | Zero-shot | todas | todas | calma | 136524 | -10.47 | -16.84 | -14.61 | [-12.9, -7.8] | [-19.7, -13.7] | [-15.4, -12.0] | 0.74 | 1.031 | 0.875 | 0.67 | 0.882 | 0.764 | 57.924 | 58.136 | -22.076 | 1.324 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 6.62 | 6.37 | -1.72 | [-9.3, 19.3] | [-14.4, 21.7] | [-12.3, 6.6] | 0.896 | 1.213 | 1.018 | 0.959 | 1.295 | 1 | 49.367 | 49.899 | -30.633 | 1.366 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 39.89 | 36.02 | 35.89 | [38.2, 41.5] | [34.2, 37.8] | [34.9, 37.0] | 0.571 | 0.808 | 0.691 | 0.95 | 1.262 | 1.077 | 76.028 | 76.021 | -3.972 | 1.607 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 45.27 | 43.27 | 41.6 | [42.8, 47.8] | [40.2, 46.1] | [40.0, 43.1] | 0.479 | 0.678 | 0.572 | 0.875 | 1.195 | 0.979 | 78.194 | 78.756 | -1.806 | 1.415 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 25.2 | 20.24 | 22.21 | [21.8, 28.8] | [16.4, 23.7] | [18.7, 23.6] | 0.868 | 1.199 | 1.11 | 1.16 | 1.503 | 1.427 | 66.859 | 65.726 | -13.141 | 2.007 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 39.94 | 36.82 | 35.41 | [38.0, 41.9] | [34.6, 39.0] | [34.6, 37.4] | 0.579 | 0.793 | 0.701 | 0.964 | 1.255 | 1.085 | 76.384 | 75.966 | -3.616 | 1.679 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 39.89 | 36.02 | 35.89 | [38.4, 41.4] | [34.2, 37.8] | [34.9, 36.9] | 0.571 | 0.808 | 0.691 | 0.95 | 1.262 | 1.077 | 76.028 | 76.021 | -3.972 | 1.607 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 40.13 | 36.44 | 36.08 | [38.5, 41.9] | [34.6, 38.5] | [35.0, 37.3] | 0.556 | 0.782 | 0.677 | 0.929 | 1.23 | 1.06 | 76.898 | 76.529 | -3.102 | 1.606 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 36.03 | 31.71 | 34.27 | [31.1, 40.6] | [26.4, 36.4] | [30.6, 37.1] | 0.936 | 1.287 | 1.015 | 1.463 | 1.885 | 1.543 | 54.672 | 58.639 | -25.328 | 1.629 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -18.22 | -21.75 | -17.79 | [-22.5, -14.5] | [-26.7, -17.2] | [-19.0, -13.8] | 0.98 | 1.346 | 1.102 | 0.829 | 1.105 | 0.935 | 51.486 | 52.686 | -28.514 | 1.572 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 18.08 | 17.45 | 15.11 | [15.3, 20.7] | [14.8, 20.2] | [13.6, 17.2] | 0.687 | 0.902 | 0.806 | 0.839 | 1.092 | 0.95 | 67.055 | 67.416 | -12.945 | 1.72 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -45.08 | -42.81 | -46.55 | [-52.1, -38.4] | [-50.9, -34.6] | [-49.4, -40.3] | 1.192 | 1.592 | 1.352 | 0.822 | 1.115 | 0.923 | 40.202 | 40.176 | -39.798 | 1.465 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -18.22 | -21.75 | -17.79 | [-22.0, -14.3] | [-26.2, -16.9] | [-18.8, -13.9] | 0.98 | 1.346 | 1.102 | 0.829 | 1.105 | 0.935 | 51.486 | 52.686 | -28.514 | 1.572 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -20.92 | -25.35 | -18.8 | [-24.6, -17.2] | [-29.8, -21.2] | [-20.3, -15.2] | 0.974 | 1.339 | 1.09 | 0.806 | 1.068 | 0.917 | 51.688 | 53.049 | -28.312 | 1.57 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 20.06 | 15.95 | 18.43 | [12.0, 26.4] | [6.4, 23.4] | [13.5, 24.5] | 1.124 | 1.51 | 1.196 | 1.406 | 1.797 | 1.467 | 46.497 | 48.928 | -33.503 | 1.614 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.49 | 0.708 | 79.164 | 79.023 | -0.836 | 1.469 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.404 | 0.582 | 80.576 | 80.35 | 0.576 | 1.256 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.713 | 0.979 | 74.61 | 74.677 | -5.39 | 1.978 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.433 | 0.606 | 80.68 | 80.563 | 0.68 | 1.354 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.591 | 0.837 | 76.41 | 76.8 | -3.59 | 1.671 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.361 | 0.517 | 83.278 | 82.897 | 3.278 | 1.219 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.521 | 0.734 | 77.772 | 77.474 | -2.228 | 1.522 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.483 | 0.695 | 79.566 | 79.281 | -0.434 | 1.466 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.825 | 1.146 | 60.788 | 63.473 | -19.212 | 1.629 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.744 | 1.035 | 57.754 | 58.036 | -22.246 | 1.325 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.584 | 0.768 | 68.542 | 68.78 | -11.458 | 1.437 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 0.88 | 1.217 | 48.535 | 48.588 | -31.465 | 1.229 |
| test | Zero-shot | todas | alta | todos | 38772 | 0.905 | 1.246 | 54.137 | 54.879 | -25.863 | 1.496 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.616 | 0.84 | 61.747 | 61.534 | -18.253 | 1.225 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.733 | 1.013 | 57.067 | 57.188 | -22.933 | 1.286 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.74 | 1.031 | 57.924 | 58.136 | -22.076 | 1.324 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 0.896 | 1.213 | 49.367 | 49.899 | -30.633 | 1.366 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.571 | 0.808 | 76.028 | 76.021 | -3.972 | 1.607 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.479 | 0.678 | 78.194 | 78.756 | -1.806 | 1.415 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.868 | 1.199 | 66.859 | 65.726 | -13.141 | 2.007 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.579 | 0.793 | 76.384 | 75.966 | -3.616 | 1.679 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.571 | 0.808 | 76.028 | 76.021 | -3.972 | 1.607 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.556 | 0.782 | 76.898 | 76.529 | -3.102 | 1.606 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.936 | 1.287 | 54.672 | 58.639 | -25.328 | 1.629 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 0.98 | 1.346 | 51.486 | 52.686 | -28.514 | 1.572 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.687 | 0.902 | 67.055 | 67.416 | -12.945 | 1.72 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.192 | 1.592 | 40.202 | 40.176 | -39.798 | 1.465 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 0.98 | 1.346 | 51.486 | 52.686 | -28.514 | 1.572 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 0.974 | 1.339 | 51.688 | 53.049 | -28.312 | 1.57 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.124 | 1.51 | 46.497 | 48.928 | -33.503 | 1.614 |

Tiempo: 828 s.
