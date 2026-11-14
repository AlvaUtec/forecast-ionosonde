# Evaluación TFT_v5_Helio_foF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.482 | 0.689 | 0.579 | -0.008 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.929 | 1.35 | 1.066 | -0.07 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.55 | 0.774 | 0.657 | -0.052 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 1.141 | 1.716 | 1.269 | -0.059 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 35.3 | 31.96 | 31.85 | [34.1, 36.4] | [30.7, 33.2] | [31.2, 32.8] | 0.48 | 0.685 | 0.582 | 0.741 | 1.006 | 0.853 | 74.517 | 74.214 | -5.483 | 1.32 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 34.7 | 33.93 | 32.68 | [32.8, 36.6] | [31.8, 36.2] | [31.3, 34.0] | 0.402 | 0.564 | 0.497 | 0.616 | 0.853 | 0.738 | 74.119 | 74.003 | -5.881 | 1.106 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 28.94 | 25.06 | 25.5 | [27.1, 30.7] | [23.2, 26.9] | [24.5, 27.0] | 0.698 | 0.957 | 0.832 | 0.982 | 1.277 | 1.116 | 71.177 | 70.723 | -8.823 | 1.809 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 41.44 | 39.2 | 37.19 | [39.7, 43.2] | [37.3, 41.0] | [36.5, 38.8] | 0.417 | 0.577 | 0.502 | 0.712 | 0.949 | 0.8 | 77.055 | 76.902 | -2.945 | 1.218 |
| test | Entrenamiento | todas | alta | todos | 68109 | 40.66 | 36.69 | 37.21 | [38.9, 42.4] | [34.8, 38.5] | [35.8, 38.4] | 0.578 | 0.805 | 0.68 | 0.974 | 1.272 | 1.083 | 72.895 | 73.071 | -7.105 | 1.541 |
| test | Entrenamiento | todas | baja | todos | 69871 | 25.83 | 21.49 | 22.82 | [24.3, 27.5] | [19.6, 23.4] | [22.1, 24.2] | 0.363 | 0.517 | 0.452 | 0.489 | 0.659 | 0.585 | 75.439 | 75.098 | -4.561 | 1.02 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 34.71 | 29.75 | 30.9 | [32.6, 36.8] | [27.4, 32.0] | [30.0, 32.9] | 0.5 | 0.703 | 0.608 | 0.766 | 1.001 | 0.88 | 75.158 | 74.537 | -4.842 | 1.401 |
| test | Entrenamiento | todas | todas | calma | 205300 | 35.38 | 32.05 | 32.03 | [34.2, 36.4] | [30.8, 33.3] | [31.4, 33.0] | 0.473 | 0.674 | 0.576 | 0.733 | 0.993 | 0.847 | 74.765 | 74.424 | -5.235 | 1.313 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 33 | 30.12 | 30.26 | [25.7, 38.8] | [22.0, 36.4] | [25.1, 33.7] | 0.764 | 1.056 | 0.842 | 1.14 | 1.511 | 1.208 | 63.171 | 64.197 | -16.829 | 1.648 |
| test | Zero-shot | todas | todas | todos | 139287 | -37.02 | -51.07 | -39.38 | [-40.1, -33.5] | [-55.3, -46.3] | [-41.2, -36.4] | 0.926 | 1.348 | 1.071 | 0.676 | 0.892 | 0.769 | 47.277 | 47.609 | -32.723 | 1.217 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 22.67 | 20.03 | 19.09 | [20.7, 24.8] | [17.8, 22.3] | [17.7, 20.5] | 0.588 | 0.782 | 0.702 | 0.761 | 0.978 | 0.867 | 62.877 | 63.025 | -17.123 | 1.271 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -101.32 | -107.75 | -104.78 | [-108.3, -94.8] | [-115.7, -100.0] | [-110.2, -101.4] | 1.215 | 1.687 | 1.396 | 0.604 | 0.812 | 0.682 | 33.945 | 34.054 | -46.055 | 1.171 |
| test | Zero-shot | todas | alta | todos | 38772 | -29.98 | -48.52 | -33.71 | [-36.6, -24.0] | [-57.5, -40.9] | [-37.4, -28.3] | 1.074 | 1.592 | 1.258 | 0.826 | 1.072 | 0.94 | 49.995 | 50.416 | -30.005 | 1.422 |
| test | Zero-shot | todas | baja | todos | 44726 | -44.67 | -49.21 | -42.86 | [-49.3, -40.5] | [-53.9, -44.8] | [-47.6, -41.6] | 0.733 | 0.987 | 0.841 | 0.507 | 0.662 | 0.589 | 46.425 | 46.81 | -33.575 | 1.022 |
| test | Zero-shot | todas | moderada | todos | 55789 | -38.34 | -54.21 | -41.91 | [-43.8, -33.2] | [-61.3, -48.0] | [-44.4, -36.9] | 0.978 | 1.412 | 1.143 | 0.707 | 0.916 | 0.805 | 46.072 | 46.285 | -33.928 | 1.23 |
| test | Zero-shot | todas | todas | calma | 136524 | -37.78 | -52.53 | -40.09 | [-41.2, -34.2] | [-56.7, -48.1] | [-41.9, -37.2] | 0.924 | 1.346 | 1.07 | 0.67 | 0.882 | 0.764 | 47.322 | 47.583 | -32.678 | 1.212 |
| test | Zero-shot | todas | todas | tormenta | 2763 | -10.77 | -12.37 | -13.68 | [-29.1, 5.1] | [-37.7, 7.6] | [-27.4, -3.6] | 1.062 | 1.455 | 1.137 | 0.959 | 1.295 | 1 | 45.06 | 45.93 | -34.94 | 1.44 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 41.57 | 37.75 | 37.7 | [39.9, 43.0] | [35.8, 39.5] | [36.6, 38.6] | 0.555 | 0.786 | 0.671 | 0.95 | 1.262 | 1.077 | 73.865 | 73.652 | -6.135 | 1.508 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 47.26 | 45.98 | 43.67 | [44.9, 49.6] | [43.3, 48.5] | [41.9, 44.8] | 0.461 | 0.645 | 0.552 | 0.875 | 1.195 | 0.979 | 75.003 | 75.351 | -4.997 | 1.3 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 26.43 | 22.38 | 24.46 | [23.2, 29.5] | [19.1, 25.5] | [21.5, 25.9] | 0.854 | 1.167 | 1.078 | 1.16 | 1.503 | 1.427 | 65.904 | 64.609 | -14.096 | 1.926 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 41.5 | 37.72 | 36.8 | [39.5, 43.5] | [35.1, 40.2] | [36.0, 38.8] | 0.564 | 0.781 | 0.685 | 0.964 | 1.255 | 1.085 | 74.831 | 74.335 | -5.169 | 1.588 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 41.57 | 37.75 | 37.7 | [40.1, 43.0] | [35.9, 39.5] | [36.6, 38.6] | 0.555 | 0.786 | 0.671 | 0.95 | 1.262 | 1.077 | 73.865 | 73.652 | -6.135 | 1.508 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 41.77 | 38.1 | 37.77 | [40.1, 43.3] | [36.4, 39.9] | [36.7, 38.8] | 0.541 | 0.762 | 0.66 | 0.929 | 1.23 | 1.06 | 74.485 | 74.021 | -5.515 | 1.497 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 38.45 | 34.22 | 35.91 | [33.4, 43.2] | [28.6, 39.0] | [31.5, 38.8] | 0.901 | 1.24 | 0.989 | 1.463 | 1.885 | 1.543 | 58.635 | 60.067 | -21.365 | 1.764 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -35.5 | -52.88 | -35.73 | [-41.1, -30.3] | [-60.0, -46.4] | [-36.8, -29.5] | 1.123 | 1.69 | 1.269 | 0.829 | 1.105 | 0.935 | 51.616 | 52.516 | -28.384 | 1.541 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 13.07 | 12.37 | 10.1 | [10.1, 16.1] | [9.4, 15.5] | [7.9, 12.1] | 0.729 | 0.957 | 0.854 | 0.839 | 1.092 | 0.95 | 61.997 | 62.45 | -18.003 | 1.63 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -71.46 | -85.18 | -75.78 | [-80.8, -61.6] | [-96.8, -73.0] | [-78.1, -65.2] | 1.409 | 2.064 | 1.622 | 0.822 | 1.115 | 0.923 | 44.092 | 44.079 | -35.908 | 1.477 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -35.5 | -52.88 | -35.73 | [-40.7, -29.8] | [-59.7, -45.9] | [-36.5, -29.4] | 1.123 | 1.69 | 1.269 | 0.829 | 1.105 | 0.935 | 51.616 | 52.516 | -28.384 | 1.541 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -38.74 | -57.92 | -37.87 | [-43.7, -33.7] | [-64.5, -51.7] | [-39.2, -31.9] | 1.118 | 1.687 | 1.265 | 0.806 | 1.068 | 0.917 | 51.855 | 52.661 | -28.145 | 1.531 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 10.34 | 1.49 | 8.09 | [-2.7, 20.2] | [-15.8, 14.7] | [-1.1, 17.1] | 1.26 | 1.77 | 1.348 | 1.406 | 1.797 | 1.467 | 45.716 | 47.141 | -34.284 | 1.804 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.48 | 0.685 | 74.517 | 74.214 | -5.483 | 1.32 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.402 | 0.564 | 74.119 | 74.003 | -5.881 | 1.106 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.698 | 0.957 | 71.177 | 70.723 | -8.823 | 1.809 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.417 | 0.577 | 77.055 | 76.902 | -2.945 | 1.218 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.578 | 0.805 | 72.895 | 73.071 | -7.105 | 1.541 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.363 | 0.517 | 75.439 | 75.098 | -4.561 | 1.02 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.5 | 0.703 | 75.158 | 74.537 | -4.842 | 1.401 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.473 | 0.674 | 74.765 | 74.424 | -5.235 | 1.313 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.764 | 1.056 | 63.171 | 64.197 | -16.829 | 1.648 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.926 | 1.348 | 47.277 | 47.609 | -32.723 | 1.217 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.588 | 0.782 | 62.877 | 63.025 | -17.123 | 1.271 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 1.215 | 1.687 | 33.945 | 34.054 | -46.055 | 1.171 |
| test | Zero-shot | todas | alta | todos | 38772 | 1.074 | 1.592 | 49.995 | 50.416 | -30.005 | 1.422 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.733 | 0.987 | 46.425 | 46.81 | -33.575 | 1.022 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.978 | 1.412 | 46.072 | 46.285 | -33.928 | 1.23 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.924 | 1.346 | 47.322 | 47.583 | -32.678 | 1.212 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 1.062 | 1.455 | 45.06 | 45.93 | -34.94 | 1.44 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.555 | 0.786 | 73.865 | 73.652 | -6.135 | 1.508 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.461 | 0.645 | 75.003 | 75.351 | -4.997 | 1.3 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.854 | 1.167 | 65.904 | 64.609 | -14.096 | 1.926 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.564 | 0.781 | 74.831 | 74.335 | -5.169 | 1.588 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.555 | 0.786 | 73.865 | 73.652 | -6.135 | 1.508 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.541 | 0.762 | 74.485 | 74.021 | -5.515 | 1.497 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.901 | 1.24 | 58.635 | 60.067 | -21.365 | 1.764 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 1.123 | 1.69 | 51.616 | 52.516 | -28.384 | 1.541 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.729 | 0.957 | 61.997 | 62.45 | -18.003 | 1.63 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.409 | 2.064 | 44.092 | 44.079 | -35.908 | 1.477 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 1.123 | 1.69 | 51.616 | 52.516 | -28.384 | 1.541 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 1.118 | 1.687 | 51.855 | 52.661 | -28.145 | 1.531 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.26 | 1.77 | 45.716 | 47.141 | -34.284 | 1.804 |

Tiempo: 825 s.
