# Evaluación TFT_v5_Helio_LST_H96_foF2 (checkpoint last-epoch=0.ckpt)

Contexto 288, horizonte 96, orígenes cada 96 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 187256 | 0.558 | 0.797 | 0.714 | 0.087 |
| test | Entrenamiento | Pers | 187256 | 2.04 | 2.687 | 2.51 | 0.202 |
| test | Entrenamiento | PersDiurna | 187256 | 0.684 | 0.997 | 0.891 | -0.001 |
| test | Entrenamiento | Clim | 187256 | 1.223 | 1.56 | 1.457 | -0.124 |
| test | Entrenamiento | IRI | 187256 | 0.742 | 1.008 | 0.904 | 0.19 |
| test | Entrenamiento | IRI81 | 187256 | 0.759 | 1.022 | 0.926 | 0.28 |
| test | Zero-shot | TFT | 124449 | 0.603 | 0.794 | 0.745 | 0.034 |
| test | Zero-shot | Pers | 124449 | 1.803 | 2.416 | 2.171 | 0.057 |
| test | Zero-shot | PersDiurna | 124449 | 0.573 | 0.788 | 0.724 | 0 |
| test | Zero-shot | Clim | 124449 | 1.077 | 1.397 | 1.286 | -0.154 |
| test | Zero-shot | IRI | 124449 | 0.677 | 0.893 | 0.823 | 0.145 |
| test | Zero-shot | IRI81 | 124449 | 0.685 | 0.898 | 0.835 | 0.235 |
| test_futuro | Entrenamiento | TFT | 83375 | 0.673 | 0.947 | 0.837 | 0.196 |
| test_futuro | Entrenamiento | Pers | 83375 | 2.572 | 3.364 | 3.235 | 0.269 |
| test_futuro | Entrenamiento | PersDiurna | 83375 | 0.811 | 1.141 | 1.008 | -0.006 |
| test_futuro | Entrenamiento | Clim | 83375 | 1.972 | 2.386 | 2.314 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83375 | 0.948 | 1.257 | 1.138 | 0.273 |
| test_futuro | Entrenamiento | IRI81 | 83375 | 0.949 | 1.257 | 1.144 | 0.402 |
| test_futuro | Zero-shot | TFT | 97841 | 0.733 | 0.981 | 0.896 | 0.228 |
| test_futuro | Zero-shot | Pers | 97841 | 2.54 | 3.49 | 3.108 | 1.412 |
| test_futuro | Zero-shot | PersDiurna | 97841 | 0.759 | 1.05 | 0.954 | -0.002 |
| test_futuro | Zero-shot | Clim | 97841 | 2.107 | 2.541 | 2.417 | -2.034 |
| test_futuro | Zero-shot | IRI | 97841 | 0.827 | 1.103 | 1.009 | 0.243 |
| test_futuro | Zero-shot | IRI81 | 97841 | 0.859 | 1.14 | 1.045 | 0.374 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205967 | 24.87 | 21.03 | 21.2 | [23.5, 26.2] | [19.3, 22.6] | [21.2, 23.1] | 0.555 | 0.793 | 0.715 | 0.739 | 1.004 | 0.907 | 77.766 | 77.51 | -2.234 | 1.633 |
| test | Entrenamiento | GRAH | todas | todos | 78056 | 22.01 | 18.47 | 19.65 | [20.1, 23.7] | [15.9, 20.7] | [19.2, 21.9] | 0.479 | 0.693 | 0.636 | 0.614 | 0.85 | 0.792 | 76.933 | 76.735 | -3.067 | 1.366 |
| test | Entrenamiento | JICA | todas | todos | 49469 | 21.15 | 18.68 | 17.07 | [18.8, 23.2] | [16.4, 20.8] | [16.8, 20.3] | 0.773 | 1.037 | 0.989 | 0.981 | 1.276 | 1.193 | 77.382 | 77.158 | -2.618 | 2.296 |
| test | Entrenamiento | MILL | todas | todos | 78442 | 30.56 | 25.98 | 26.91 | [28.3, 32.8] | [22.3, 29.3] | [26.2, 29.1] | 0.494 | 0.702 | 0.615 | 0.711 | 0.949 | 0.841 | 78.838 | 78.634 | -1.162 | 1.482 |
| test | Entrenamiento | todas | alta | todos | 66604 | 28.02 | 23.04 | 23.85 | [25.7, 30.4] | [20.2, 25.7] | [22.6, 25.8] | 0.698 | 0.975 | 0.876 | 0.969 | 1.267 | 1.15 | 76.216 | 76.042 | -3.784 | 1.946 |
| test | Entrenamiento | todas | baja | todos | 68622 | 17.4 | 14.15 | 14.93 | [15.8, 19.0] | [12.5, 15.9] | [14.6, 17.1] | 0.403 | 0.565 | 0.528 | 0.488 | 0.658 | 0.621 | 77.829 | 77.707 | -2.171 | 1.212 |
| test | Entrenamiento | todas | moderada | todos | 70741 | 25.73 | 21.05 | 21.95 | [23.7, 27.9] | [18.9, 23.3] | [22.2, 25.4] | 0.569 | 0.79 | 0.732 | 0.766 | 1.001 | 0.938 | 79.165 | 78.861 | -0.835 | 1.748 |
| test | Entrenamiento | todas | todas | calma | 201649 | 25.28 | 21.73 | 21.27 | [23.9, 26.7] | [20.2, 23.3] | [21.2, 23.3] | 0.546 | 0.775 | 0.712 | 0.73 | 0.99 | 0.905 | 78.195 | 77.539 | -1.805 | 1.629 |
| test | Entrenamiento | todas | todas | tormenta | 4318 | 12.5 | 8.2 | 14.76 | [5.5, 19.9] | [1.2, 15.5] | [9.9, 18.9] | 1 | 1.394 | 1.019 | 1.143 | 1.518 | 1.195 | 57.735 | 63.528 | -22.265 | 1.839 |
| test | Zero-shot | todas | todas | todos | 137911 | 10.95 | 11.17 | 9.5 | [9.1, 12.9] | [9.1, 13.5] | [7.9, 10.7] | 0.602 | 0.792 | 0.746 | 0.676 | 0.891 | 0.824 | 67.369 | 67.046 | -12.631 | 1.473 |
| test | Zero-shot | EGLI | todas | todos | 63649 | 18.08 | 17.8 | 17.18 | [16.0, 20.2] | [15.6, 20.0] | [15.5, 18.9] | 0.623 | 0.802 | 0.767 | 0.76 | 0.976 | 0.927 | 66.71 | 66.642 | -13.29 | 1.53 |
| test | Zero-shot | PRUH | todas | todos | 74262 | 3.25 | 3.6 | 0.95 | [0.5, 6.1] | [0.4, 7.0] | [-2.0, 1.6] | 0.584 | 0.783 | 0.727 | 0.604 | 0.812 | 0.734 | 67.934 | 67.401 | -12.066 | 1.425 |
| test | Zero-shot | todas | alta | todos | 38268 | 12.33 | 11.61 | 11.03 | [8.6, 16.1] | [7.4, 15.6] | [9.1, 14.1] | 0.721 | 0.943 | 0.892 | 0.823 | 1.067 | 1.003 | 69.079 | 68.74 | -10.921 | 1.779 |
| test | Zero-shot | todas | baja | todos | 44291 | 3.2 | 3.43 | 2.1 | [0.9, 5.4] | [1.1, 5.7] | [-2.0, 2.7] | 0.492 | 0.641 | 0.618 | 0.508 | 0.663 | 0.632 | 66.092 | 65.613 | -13.908 | 1.179 |
| test | Zero-shot | todas | moderada | todos | 55352 | 14.28 | 14.2 | 13.04 | [11.2, 17.2] | [10.9, 17.5] | [11.4, 15.6] | 0.607 | 0.787 | 0.754 | 0.709 | 0.917 | 0.867 | 67.208 | 67.1 | -12.792 | 1.498 |
| test | Zero-shot | todas | todas | calma | 135304 | 11.25 | 11.42 | 9.47 | [9.4, 13.2] | [9.3, 13.8] | [7.8, 10.6] | 0.595 | 0.781 | 0.744 | 0.67 | 0.882 | 0.821 | 67.733 | 67.142 | -12.267 | 1.471 |
| test | Zero-shot | todas | todas | tormenta | 2607 | -0.2 | 5.57 | -5.54 | [-10.1, 8.7] | [-5.4, 14.0] | [-12.4, 0.2] | 0.96 | 1.226 | 0.971 | 0.958 | 1.299 | 0.92 | 48.446 | 52.67 | -31.554 | 1.581 |
| test_futuro | Entrenamiento | todas | todas | todos | 104011 | 28.79 | 24.13 | 26.2 | [26.8, 30.6] | [22.1, 26.0] | [25.5, 27.8] | 0.677 | 0.959 | 0.848 | 0.951 | 1.264 | 1.148 | 75.763 | 75.891 | -4.237 | 1.845 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43268 | 38.41 | 35.95 | 35.55 | [36.0, 40.6] | [32.9, 38.9] | [33.9, 37.0] | 0.539 | 0.765 | 0.684 | 0.875 | 1.195 | 1.061 | 77.882 | 78.493 | -2.118 | 1.543 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11992 | 14.19 | 11.15 | 11.32 | [10.2, 18.2] | [7.6, 14.6] | [8.7, 14.4] | 0.999 | 1.34 | 1.295 | 1.165 | 1.508 | 1.46 | 67.929 | 67.638 | -12.071 | 2.36 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48751 | 25.38 | 20.47 | 22.32 | [22.7, 27.9] | [17.9, 22.9] | [21.5, 25.1] | 0.721 | 1 | 0.898 | 0.966 | 1.257 | 1.155 | 75.81 | 75.4 | -4.19 | 1.985 |
| test_futuro | Entrenamiento | todas | alta | todos | 104011 | 28.79 | 24.13 | 26.2 | [27.1, 30.5] | [22.3, 26.1] | [25.5, 27.7] | 0.677 | 0.959 | 0.848 | 0.951 | 1.264 | 1.148 | 75.763 | 75.891 | -4.237 | 1.845 |
| test_futuro | Entrenamiento | todas | todas | calma | 99961 | 29.49 | 25.09 | 26.72 | [27.6, 31.4] | [23.1, 27.2] | [26.0, 28.3] | 0.656 | 0.923 | 0.834 | 0.93 | 1.232 | 1.139 | 76.759 | 76.28 | -3.241 | 1.84 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4050 | 17.68 | 14.71 | 16.68 | [12.9, 22.0] | [9.3, 19.5] | [12.7, 21.1] | 1.204 | 1.607 | 1.283 | 1.462 | 1.884 | 1.54 | 51.185 | 56.239 | -28.815 | 1.947 |
| test_futuro | Zero-shot | todas | todas | todos | 103922 | 11.67 | 11.33 | 10.89 | [9.4, 13.9] | [9.2, 13.5] | [9.6, 12.6] | 0.73 | 0.976 | 0.897 | 0.826 | 1.101 | 1.006 | 71.906 | 72.01 | -8.094 | 1.886 |
| test_futuro | Zero-shot | EGLI | todas | todos | 43610 | 21.7 | 21.06 | 20.49 | [18.9, 24.3] | [18.4, 23.6] | [19.5, 23.3] | 0.653 | 0.855 | 0.808 | 0.834 | 1.083 | 1.017 | 73.917 | 73.868 | -6.083 | 1.881 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60312 | 4.3 | 5.26 | 2.59 | [0.6, 7.8] | [1.6, 8.4] | [-0.3, 4.2] | 0.786 | 1.055 | 0.971 | 0.821 | 1.114 | 0.997 | 70.452 | 70.437 | -9.548 | 1.889 |
| test_futuro | Zero-shot | todas | alta | todos | 103922 | 11.67 | 11.33 | 10.89 | [9.2, 14.0] | [9.1, 13.6] | [9.5, 12.7] | 0.73 | 0.976 | 0.897 | 0.826 | 1.101 | 1.006 | 71.906 | 72.01 | -8.094 | 1.886 |
| test_futuro | Zero-shot | todas | todas | calma | 99990 | 11.27 | 11.23 | 11.2 | [8.9, 13.6] | [8.9, 13.5] | [9.8, 12.8] | 0.714 | 0.947 | 0.889 | 0.805 | 1.066 | 1.001 | 72.573 | 72.303 | -7.427 | 1.881 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3932 | 17.51 | 12.29 | 13.55 | [10.1, 25.1] | [6.4, 19.4] | [9.4, 18.3] | 1.139 | 1.548 | 1.191 | 1.381 | 1.765 | 1.378 | 54.934 | 57.562 | -25.066 | 2.013 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205967 | 0.555 | 0.793 | 77.766 | 77.51 | -2.234 | 1.633 |
| test | Entrenamiento | GRAH | todas | todos | 78056 | 0.479 | 0.693 | 76.933 | 76.735 | -3.067 | 1.366 |
| test | Entrenamiento | JICA | todas | todos | 49469 | 0.773 | 1.037 | 77.382 | 77.158 | -2.618 | 2.296 |
| test | Entrenamiento | MILL | todas | todos | 78442 | 0.494 | 0.702 | 78.838 | 78.634 | -1.162 | 1.482 |
| test | Entrenamiento | todas | alta | todos | 66604 | 0.698 | 0.975 | 76.216 | 76.042 | -3.784 | 1.946 |
| test | Entrenamiento | todas | baja | todos | 68622 | 0.403 | 0.565 | 77.829 | 77.707 | -2.171 | 1.212 |
| test | Entrenamiento | todas | moderada | todos | 70741 | 0.569 | 0.79 | 79.165 | 78.861 | -0.835 | 1.748 |
| test | Entrenamiento | todas | todas | calma | 201649 | 0.546 | 0.775 | 78.195 | 77.539 | -1.805 | 1.629 |
| test | Entrenamiento | todas | todas | tormenta | 4318 | 1 | 1.394 | 57.735 | 63.528 | -22.265 | 1.839 |
| test | Zero-shot | todas | todas | todos | 137911 | 0.602 | 0.792 | 67.369 | 67.046 | -12.631 | 1.473 |
| test | Zero-shot | EGLI | todas | todos | 63649 | 0.623 | 0.802 | 66.71 | 66.642 | -13.29 | 1.53 |
| test | Zero-shot | PRUH | todas | todos | 74262 | 0.584 | 0.783 | 67.934 | 67.401 | -12.066 | 1.425 |
| test | Zero-shot | todas | alta | todos | 38268 | 0.721 | 0.943 | 69.079 | 68.74 | -10.921 | 1.779 |
| test | Zero-shot | todas | baja | todos | 44291 | 0.492 | 0.641 | 66.092 | 65.613 | -13.908 | 1.179 |
| test | Zero-shot | todas | moderada | todos | 55352 | 0.607 | 0.787 | 67.208 | 67.1 | -12.792 | 1.498 |
| test | Zero-shot | todas | todas | calma | 135304 | 0.595 | 0.781 | 67.733 | 67.142 | -12.267 | 1.471 |
| test | Zero-shot | todas | todas | tormenta | 2607 | 0.96 | 1.226 | 48.446 | 52.67 | -31.554 | 1.581 |
| test_futuro | Entrenamiento | todas | todas | todos | 104011 | 0.677 | 0.959 | 75.763 | 75.891 | -4.237 | 1.845 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43268 | 0.539 | 0.765 | 77.882 | 78.493 | -2.118 | 1.543 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11992 | 0.999 | 1.34 | 67.929 | 67.638 | -12.071 | 2.36 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48751 | 0.721 | 1 | 75.81 | 75.4 | -4.19 | 1.985 |
| test_futuro | Entrenamiento | todas | alta | todos | 104011 | 0.677 | 0.959 | 75.763 | 75.891 | -4.237 | 1.845 |
| test_futuro | Entrenamiento | todas | todas | calma | 99961 | 0.656 | 0.923 | 76.759 | 76.28 | -3.241 | 1.84 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4050 | 1.204 | 1.607 | 51.185 | 56.239 | -28.815 | 1.947 |
| test_futuro | Zero-shot | todas | todas | todos | 103922 | 0.73 | 0.976 | 71.906 | 72.01 | -8.094 | 1.886 |
| test_futuro | Zero-shot | EGLI | todas | todos | 43610 | 0.653 | 0.855 | 73.917 | 73.868 | -6.083 | 1.881 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60312 | 0.786 | 1.055 | 70.452 | 70.437 | -9.548 | 1.889 |
| test_futuro | Zero-shot | todas | alta | todos | 103922 | 0.73 | 0.976 | 71.906 | 72.01 | -8.094 | 1.886 |
| test_futuro | Zero-shot | todas | todas | calma | 99990 | 0.714 | 0.947 | 72.573 | 72.303 | -7.427 | 1.881 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3932 | 1.139 | 1.548 | 54.934 | 57.562 | -25.066 | 2.013 |

Tiempo: 728 s.
