# Evaluación TFT_v5_Base_foF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.49 | 0.707 | 0.592 | -0.007 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.951 | 1.365 | 1.08 | -0.039 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.569 | 0.802 | 0.681 | -0.052 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 1.192 | 1.724 | 1.309 | 0.024 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 34.24 | 30.16 | 30.37 | [33.1, 35.3] | [28.8, 31.4] | [29.9, 31.4] | 0.487 | 0.703 | 0.594 | 0.741 | 1.006 | 0.853 | 78.602 | 78.339 | -1.398 | 1.445 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 34.05 | 32.09 | 31.27 | [32.2, 35.9] | [29.7, 34.7] | [29.9, 32.6] | 0.406 | 0.579 | 0.507 | 0.616 | 0.853 | 0.738 | 78.942 | 78.729 | -1.058 | 1.213 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 28.51 | 24.06 | 24.56 | [26.5, 30.4] | [21.9, 26.1] | [23.6, 26.3] | 0.702 | 0.97 | 0.842 | 0.982 | 1.277 | 1.116 | 74.299 | 74.095 | -5.701 | 1.909 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 39.47 | 36.31 | 35.11 | [37.7, 41.3] | [34.4, 38.2] | [34.5, 36.9] | 0.431 | 0.604 | 0.519 | 0.712 | 0.949 | 0.8 | 81.023 | 80.87 | 1.023 | 1.378 |
| test | Entrenamiento | todas | alta | todos | 68109 | 39.57 | 34.73 | 35.57 | [37.8, 41.4] | [32.7, 36.6] | [34.4, 36.9] | 0.589 | 0.83 | 0.698 | 0.974 | 1.272 | 1.083 | 76.987 | 77.076 | -3.013 | 1.691 |
| test | Entrenamiento | todas | baja | todos | 69871 | 26.62 | 22.32 | 23.27 | [25.2, 28.1] | [20.6, 24.0] | [22.6, 24.7] | 0.359 | 0.512 | 0.449 | 0.489 | 0.659 | 0.585 | 80.646 | 80.296 | 0.646 | 1.124 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 32.54 | 26.96 | 28.33 | [30.5, 34.8] | [24.6, 29.3] | [27.5, 30.5] | 0.517 | 0.731 | 0.631 | 0.766 | 1.001 | 0.88 | 78.144 | 77.705 | -1.856 | 1.524 |
| test | Entrenamiento | todas | todas | calma | 205300 | 34.46 | 30.53 | 30.61 | [33.3, 35.6] | [29.3, 31.8] | [30.1, 31.7] | 0.48 | 0.689 | 0.588 | 0.733 | 0.993 | 0.847 | 78.989 | 78.614 | -1.011 | 1.441 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 27.89 | 23.19 | 25.64 | [20.8, 34.1] | [15.8, 30.0] | [20.9, 29.3] | 0.822 | 1.161 | 0.898 | 1.14 | 1.511 | 1.208 | 60.877 | 61.97 | -19.123 | 1.613 |
| test | Zero-shot | todas | todas | todos | 139287 | -40.14 | -52.74 | -41.23 | [-43.3, -36.8] | [-56.9, -48.2] | [-43.3, -38.8] | 0.947 | 1.363 | 1.085 | 0.676 | 0.892 | 0.769 | 52.642 | 53.165 | -27.358 | 1.414 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 25.4 | 23.63 | 21.94 | [23.6, 27.3] | [21.7, 25.7] | [20.7, 23.3] | 0.568 | 0.747 | 0.677 | 0.761 | 0.978 | 0.867 | 70.683 | 70.84 | -9.317 | 1.495 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -110.75 | -112.11 | -111.88 | [-117.5, -104.6] | [-119.3, -104.5] | [-118.1, -109.5] | 1.272 | 1.723 | 1.444 | 0.604 | 0.812 | 0.682 | 37.225 | 37.624 | -42.775 | 1.345 |
| test | Zero-shot | todas | alta | todos | 38772 | -31.72 | -48.1 | -33.93 | [-38.5, -25.6] | [-56.8, -40.6] | [-38.1, -28.9] | 1.089 | 1.587 | 1.26 | 0.826 | 1.072 | 0.94 | 54.245 | 54.891 | -25.755 | 1.638 |
| test | Zero-shot | todas | baja | todos | 44726 | -51.9 | -56.52 | -48.93 | [-56.7, -47.6] | [-61.1, -52.1] | [-54.4, -48.1] | 0.77 | 1.036 | 0.876 | 0.507 | 0.662 | 0.589 | 51.968 | 52.871 | -28.032 | 1.213 |
| test | Zero-shot | todas | moderada | todos | 55789 | -40.23 | -55.46 | -42.37 | [-45.7, -35.0] | [-62.2, -49.0] | [-44.9, -37.5] | 0.992 | 1.423 | 1.146 | 0.707 | 0.916 | 0.805 | 52.069 | 52.174 | -27.931 | 1.42 |
| test | Zero-shot | todas | todas | calma | 136524 | -41.05 | -54.32 | -41.96 | [-44.5, -37.3] | [-58.2, -49.9] | [-44.0, -39.4] | 0.945 | 1.361 | 1.084 | 0.67 | 0.882 | 0.764 | 52.785 | 53.231 | -27.215 | 1.413 |
| test | Zero-shot | todas | todas | tormenta | 2763 | -8.79 | -10.36 | -11.79 | [-25.7, 6.3] | [-35.1, 9.1] | [-24.4, -3.3] | 1.043 | 1.429 | 1.118 | 0.959 | 1.295 | 1 | 45.603 | 48.173 | -34.397 | 1.465 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 39.32 | 35.41 | 35.4 | [37.7, 41.0] | [33.5, 37.3] | [34.4, 36.5] | 0.576 | 0.815 | 0.696 | 0.95 | 1.262 | 1.077 | 76.045 | 76.067 | -3.955 | 1.636 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 44.03 | 42.39 | 40.48 | [41.5, 46.6] | [39.2, 45.5] | [38.7, 42.0] | 0.49 | 0.688 | 0.583 | 0.875 | 1.195 | 0.979 | 76.883 | 77.518 | -3.117 | 1.427 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 23.36 | 18.73 | 20.98 | [19.6, 26.8] | [15.3, 22.1] | [18.2, 22.7] | 0.889 | 1.222 | 1.127 | 1.16 | 1.503 | 1.427 | 66.628 | 65.197 | -13.372 | 2.019 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 40.29 | 36.81 | 35.77 | [38.3, 42.3] | [34.7, 38.9] | [35.1, 37.8] | 0.576 | 0.793 | 0.697 | 0.964 | 1.255 | 1.085 | 77.637 | 77.5 | -2.363 | 1.726 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 39.32 | 35.41 | 35.4 | [37.7, 40.9] | [33.5, 37.4] | [34.4, 36.5] | 0.576 | 0.815 | 0.696 | 0.95 | 1.262 | 1.077 | 76.045 | 76.067 | -3.955 | 1.636 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 39.36 | 35.56 | 35.53 | [37.6, 41.1] | [33.8, 37.5] | [34.5, 36.8] | 0.563 | 0.793 | 0.683 | 0.929 | 1.23 | 1.06 | 76.797 | 76.582 | -3.203 | 1.634 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 38.66 | 33.85 | 36.01 | [33.3, 44.1] | [28.2, 39.4] | [32.0, 39.3] | 0.897 | 1.247 | 0.988 | 1.463 | 1.885 | 1.543 | 57.559 | 59.649 | -22.441 | 1.682 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -41.34 | -53.66 | -40.27 | [-46.7, -36.5] | [-60.2, -47.8] | [-42.3, -35.7] | 1.172 | 1.699 | 1.312 | 0.829 | 1.105 | 0.935 | 51.582 | 52.918 | -28.418 | 1.681 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 17.51 | 17.06 | 14.26 | [14.7, 20.3] | [14.3, 19.7] | [12.8, 16.4] | 0.692 | 0.906 | 0.814 | 0.839 | 1.092 | 0.95 | 67.923 | 68.469 | -12.077 | 1.755 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -84.89 | -87.76 | -87.94 | [-94.1, -75.9] | [-98.8, -76.6] | [-93.8, -81.0] | 1.519 | 2.093 | 1.734 | 0.822 | 1.115 | 0.923 | 39.738 | 39.71 | -40.262 | 1.628 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -41.34 | -53.66 | -40.27 | [-45.9, -36.3] | [-59.7, -47.3] | [-42.2, -35.6] | 1.172 | 1.699 | 1.312 | 0.829 | 1.105 | 0.935 | 51.582 | 52.918 | -28.418 | 1.681 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -44.48 | -58.31 | -42.38 | [-49.1, -40.0] | [-64.3, -52.9] | [-44.6, -38.3] | 1.164 | 1.691 | 1.306 | 0.806 | 1.068 | 0.917 | 51.912 | 53.106 | -28.088 | 1.682 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 3.1 | -4.61 | 2.64 | [-10.0, 12.8] | [-21.8, 7.2] | [-6.2, 10.4] | 1.362 | 1.88 | 1.428 | 1.406 | 1.797 | 1.467 | 43.422 | 45.629 | -36.578 | 1.673 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.487 | 0.703 | 78.602 | 78.339 | -1.398 | 1.445 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.406 | 0.579 | 78.942 | 78.729 | -1.058 | 1.213 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.702 | 0.97 | 74.299 | 74.095 | -5.701 | 1.909 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.431 | 0.604 | 81.023 | 80.87 | 1.023 | 1.378 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.589 | 0.83 | 76.987 | 77.076 | -3.013 | 1.691 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.359 | 0.512 | 80.646 | 80.296 | 0.646 | 1.124 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.517 | 0.731 | 78.144 | 77.705 | -1.856 | 1.524 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.48 | 0.689 | 78.989 | 78.614 | -1.011 | 1.441 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.822 | 1.161 | 60.877 | 61.97 | -19.123 | 1.613 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.947 | 1.363 | 52.642 | 53.165 | -27.358 | 1.414 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.568 | 0.747 | 70.683 | 70.84 | -9.317 | 1.495 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 1.272 | 1.723 | 37.225 | 37.624 | -42.775 | 1.345 |
| test | Zero-shot | todas | alta | todos | 38772 | 1.089 | 1.587 | 54.245 | 54.891 | -25.755 | 1.638 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.77 | 1.036 | 51.968 | 52.871 | -28.032 | 1.213 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.992 | 1.423 | 52.069 | 52.174 | -27.931 | 1.42 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.945 | 1.361 | 52.785 | 53.231 | -27.215 | 1.413 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 1.043 | 1.429 | 45.603 | 48.173 | -34.397 | 1.465 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.576 | 0.815 | 76.045 | 76.067 | -3.955 | 1.636 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.49 | 0.688 | 76.883 | 77.518 | -3.117 | 1.427 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.889 | 1.222 | 66.628 | 65.197 | -13.372 | 2.019 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.576 | 0.793 | 77.637 | 77.5 | -2.363 | 1.726 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.576 | 0.815 | 76.045 | 76.067 | -3.955 | 1.636 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.563 | 0.793 | 76.797 | 76.582 | -3.203 | 1.634 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.897 | 1.247 | 57.559 | 59.649 | -22.441 | 1.682 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 1.172 | 1.699 | 51.582 | 52.918 | -28.418 | 1.681 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.692 | 0.906 | 67.923 | 68.469 | -12.077 | 1.755 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.519 | 2.093 | 39.738 | 39.71 | -40.262 | 1.628 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 1.172 | 1.699 | 51.582 | 52.918 | -28.418 | 1.681 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 1.164 | 1.691 | 51.912 | 53.106 | -28.088 | 1.682 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.362 | 1.88 | 43.422 | 45.629 | -36.578 | 1.673 |

Tiempo: 920 s.
