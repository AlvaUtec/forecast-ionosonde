# Evaluación TFT_v5_Helio_LST_foF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.478 | 0.69 | 0.577 | 0.049 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.504 | 0.667 | 0.594 | 0.002 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.552 | 0.782 | 0.667 | 0.051 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 0.592 | 0.797 | 0.697 | 0.055 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 35.71 | 31.75 | 32.09 | [34.5, 36.7] | [30.4, 33.0] | [31.5, 33.0] | 0.477 | 0.687 | 0.58 | 0.741 | 1.006 | 0.853 | 75.898 | 75.498 | -4.102 | 1.348 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 36.37 | 35.09 | 33.8 | [34.5, 38.4] | [32.8, 37.5] | [32.4, 35.1] | 0.392 | 0.554 | 0.489 | 0.616 | 0.853 | 0.738 | 74.847 | 74.631 | -5.153 | 1.098 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 29.03 | 24.38 | 25.48 | [27.2, 30.7] | [22.4, 26.2] | [24.6, 27.0] | 0.697 | 0.966 | 0.832 | 0.982 | 1.277 | 1.116 | 73.329 | 72.905 | -6.671 | 1.854 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 41.06 | 38.49 | 36.75 | [39.4, 42.7] | [36.8, 40.2] | [36.2, 38.4] | 0.42 | 0.584 | 0.506 | 0.712 | 0.949 | 0.8 | 78.59 | 78.299 | -1.41 | 1.272 |
| test | Entrenamiento | todas | alta | todos | 68109 | 41.36 | 36.44 | 37.65 | [39.6, 43.1] | [34.6, 38.2] | [36.3, 38.7] | 0.571 | 0.809 | 0.675 | 0.974 | 1.272 | 1.083 | 75.34 | 75.283 | -4.66 | 1.605 |
| test | Entrenamiento | todas | baja | todos | 69871 | 26.92 | 22.08 | 23.86 | [25.4, 28.4] | [20.2, 23.9] | [23.2, 25.2] | 0.357 | 0.513 | 0.445 | 0.489 | 0.659 | 0.585 | 77.418 | 77.017 | -2.582 | 1.053 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 34.37 | 29.21 | 30.34 | [32.4, 36.3] | [27.0, 31.5] | [29.6, 32.3] | 0.503 | 0.708 | 0.613 | 0.766 | 1.001 | 0.88 | 74.948 | 74.192 | -5.052 | 1.392 |
| test | Entrenamiento | todas | todas | calma | 205300 | 35.8 | 31.89 | 32.24 | [34.7, 36.9] | [30.6, 33.1] | [31.7, 33.2] | 0.47 | 0.676 | 0.574 | 0.733 | 0.993 | 0.847 | 76.181 | 75.677 | -3.819 | 1.342 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 33.01 | 29 | 30.3 | [26.8, 38.6] | [21.9, 35.5] | [25.6, 33.7] | 0.764 | 1.073 | 0.842 | 1.14 | 1.511 | 1.208 | 62.948 | 63.342 | -17.052 | 1.614 |
| test | Zero-shot | todas | todas | todos | 139287 | 25.54 | 25.26 | 22.23 | [23.9, 27.2] | [23.4, 27.2] | [21.0, 23.3] | 0.503 | 0.667 | 0.598 | 0.676 | 0.892 | 0.769 | 71.269 | 71.122 | -8.731 | 1.311 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 27.56 | 25.67 | 24.35 | [25.6, 29.5] | [23.5, 27.8] | [22.8, 25.4] | 0.551 | 0.727 | 0.656 | 0.761 | 0.978 | 0.867 | 68.372 | 68.517 | -11.628 | 1.353 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 23.37 | 24.76 | 19.86 | [21.3, 25.5] | [22.5, 27.3] | [18.3, 21.2] | 0.463 | 0.611 | 0.546 | 0.604 | 0.812 | 0.682 | 73.745 | 73.411 | -6.255 | 1.274 |
| test | Zero-shot | todas | alta | todos | 38772 | 30.6 | 30.02 | 27.3 | [27.7, 33.4] | [26.9, 33.2] | [25.4, 29.5] | 0.574 | 0.75 | 0.684 | 0.826 | 1.072 | 0.94 | 73.158 | 73.159 | -6.842 | 1.546 |
| test | Zero-shot | todas | baja | todos | 44726 | 16.66 | 15.46 | 14.07 | [14.6, 18.7] | [13.3, 17.6] | [12.0, 15.2] | 0.422 | 0.559 | 0.506 | 0.507 | 0.662 | 0.589 | 71.916 | 71.47 | -8.084 | 1.117 |
| test | Zero-shot | todas | moderada | todos | 55789 | 26.54 | 25.24 | 23.28 | [24.1, 29.3] | [22.2, 28.2] | [21.5, 24.8] | 0.519 | 0.685 | 0.618 | 0.707 | 0.916 | 0.805 | 69.438 | 69.325 | -10.562 | 1.303 |
| test | Zero-shot | todas | todas | calma | 136524 | 25.51 | 25.07 | 22.07 | [24.0, 27.2] | [23.4, 27.0] | [21.0, 23.1] | 0.499 | 0.661 | 0.595 | 0.67 | 0.882 | 0.764 | 71.506 | 71.232 | -8.494 | 1.306 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 26.5 | 29.73 | 22.58 | [15.2, 36.3] | [15.7, 40.8] | [13.7, 29.5] | 0.705 | 0.91 | 0.774 | 0.959 | 1.295 | 1 | 59.573 | 60.507 | -20.427 | 1.531 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 41 | 36.73 | 36.78 | [39.3, 42.5] | [34.7, 38.5] | [35.7, 37.7] | 0.56 | 0.799 | 0.681 | 0.95 | 1.262 | 1.077 | 75.799 | 75.472 | -4.201 | 1.585 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 46.01 | 44.75 | 42.62 | [43.4, 48.6] | [41.4, 47.7] | [40.5, 43.6] | 0.472 | 0.66 | 0.562 | 0.875 | 1.195 | 0.979 | 75.6 | 75.896 | -4.4 | 1.358 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 25.47 | 20.19 | 21.61 | [21.9, 28.9] | [16.7, 23.6] | [18.8, 23.5] | 0.865 | 1.2 | 1.118 | 1.16 | 1.503 | 1.427 | 65.822 | 64.173 | -14.178 | 1.922 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 41.6 | 37.35 | 36.71 | [39.6, 43.4] | [35.0, 39.6] | [36.0, 38.7] | 0.563 | 0.786 | 0.686 | 0.964 | 1.255 | 1.085 | 78.449 | 78.089 | -1.551 | 1.702 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 41 | 36.73 | 36.78 | [39.4, 42.4] | [34.8, 38.4] | [35.7, 37.7] | 0.56 | 0.799 | 0.681 | 0.95 | 1.262 | 1.077 | 75.799 | 75.472 | -4.201 | 1.585 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 41.22 | 37.13 | 36.97 | [39.5, 42.9] | [35.2, 39.2] | [35.8, 38.0] | 0.546 | 0.774 | 0.668 | 0.929 | 1.23 | 1.06 | 76.526 | 75.9 | -3.474 | 1.578 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 37.53 | 32.7 | 33.97 | [32.5, 42.4] | [27.7, 37.3] | [30.2, 36.9] | 0.914 | 1.268 | 1.019 | 1.463 | 1.885 | 1.543 | 57.926 | 58.954 | -22.074 | 1.743 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 28.25 | 27.63 | 25.03 | [26.0, 30.2] | [25.3, 29.7] | [24.1, 26.9] | 0.595 | 0.8 | 0.701 | 0.829 | 1.105 | 0.935 | 74.109 | 74.231 | -5.891 | 1.637 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 26.87 | 25.45 | 24.09 | [24.2, 29.5] | [22.9, 28.2] | [23.4, 26.8] | 0.614 | 0.814 | 0.721 | 0.839 | 1.092 | 0.95 | 71.22 | 72.031 | -8.78 | 1.629 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 29.27 | 29.19 | 25.85 | [26.2, 32.3] | [25.7, 32.5] | [24.0, 28.1] | 0.581 | 0.789 | 0.684 | 0.822 | 1.115 | 0.923 | 76.204 | 76.101 | -3.796 | 1.643 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 28.25 | 27.63 | 25.03 | [26.4, 30.4] | [25.6, 29.9] | [24.3, 27.0] | 0.595 | 0.8 | 0.701 | 0.829 | 1.105 | 0.935 | 74.109 | 74.231 | -5.891 | 1.637 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 27.73 | 27.32 | 24.94 | [25.7, 29.7] | [25.2, 29.3] | [24.0, 26.8] | 0.582 | 0.776 | 0.689 | 0.806 | 1.068 | 0.917 | 74.668 | 74.657 | -5.332 | 1.631 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 35.68 | 30.36 | 34.95 | [29.2, 41.3] | [21.8, 38.0] | [30.5, 39.2] | 0.904 | 1.251 | 0.954 | 1.406 | 1.797 | 1.467 | 60.312 | 63.507 | -19.688 | 1.789 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.477 | 0.687 | 75.898 | 75.498 | -4.102 | 1.348 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.392 | 0.554 | 74.847 | 74.631 | -5.153 | 1.098 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.697 | 0.966 | 73.329 | 72.905 | -6.671 | 1.854 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.42 | 0.584 | 78.59 | 78.299 | -1.41 | 1.272 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.571 | 0.809 | 75.34 | 75.283 | -4.66 | 1.605 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.357 | 0.513 | 77.418 | 77.017 | -2.582 | 1.053 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.503 | 0.708 | 74.948 | 74.192 | -5.052 | 1.392 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.47 | 0.676 | 76.181 | 75.677 | -3.819 | 1.342 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.764 | 1.073 | 62.948 | 63.342 | -17.052 | 1.614 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.503 | 0.667 | 71.269 | 71.122 | -8.731 | 1.311 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.551 | 0.727 | 68.372 | 68.517 | -11.628 | 1.353 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 0.463 | 0.611 | 73.745 | 73.411 | -6.255 | 1.274 |
| test | Zero-shot | todas | alta | todos | 38772 | 0.574 | 0.75 | 73.158 | 73.159 | -6.842 | 1.546 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.422 | 0.559 | 71.916 | 71.47 | -8.084 | 1.117 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.519 | 0.685 | 69.438 | 69.325 | -10.562 | 1.303 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.499 | 0.661 | 71.506 | 71.232 | -8.494 | 1.306 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 0.705 | 0.91 | 59.573 | 60.507 | -20.427 | 1.531 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.56 | 0.799 | 75.799 | 75.472 | -4.201 | 1.585 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.472 | 0.66 | 75.6 | 75.896 | -4.4 | 1.358 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.865 | 1.2 | 65.822 | 64.173 | -14.178 | 1.922 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.563 | 0.786 | 78.449 | 78.089 | -1.551 | 1.702 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.56 | 0.799 | 75.799 | 75.472 | -4.201 | 1.585 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.546 | 0.774 | 76.526 | 75.9 | -3.474 | 1.578 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.914 | 1.268 | 57.926 | 58.954 | -22.074 | 1.743 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 0.595 | 0.8 | 74.109 | 74.231 | -5.891 | 1.637 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.614 | 0.814 | 71.22 | 72.031 | -8.78 | 1.629 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 0.581 | 0.789 | 76.204 | 76.101 | -3.796 | 1.643 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 0.595 | 0.8 | 74.109 | 74.231 | -5.891 | 1.637 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 0.582 | 0.776 | 74.668 | 74.657 | -5.332 | 1.631 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 0.904 | 1.251 | 60.312 | 63.507 | -19.688 | 1.789 |

Tiempo: 977 s.
