# Evaluación TFT_v5_Helio_foF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.482 | 0.688 | 0.579 | -0.006 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.929 | 1.351 | 1.065 | -0.069 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.552 | 0.776 | 0.66 | -0.051 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 1.144 | 1.718 | 1.272 | -0.059 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 35.33 | 31.98 | 31.84 | [34.2, 36.4] | [30.7, 33.3] | [31.2, 32.8] | 0.479 | 0.685 | 0.582 | 0.741 | 1.006 | 0.853 | 74.632 | 74.316 | -5.368 | 1.32 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 34.54 | 33.7 | 32.39 | [32.7, 36.5] | [31.5, 36.1] | [31.0, 33.8] | 0.403 | 0.566 | 0.499 | 0.616 | 0.853 | 0.738 | 74.167 | 73.983 | -5.833 | 1.107 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 28.85 | 24.99 | 25.5 | [26.9, 30.6] | [23.0, 26.9] | [24.4, 27.0] | 0.698 | 0.958 | 0.832 | 0.982 | 1.277 | 1.116 | 71.247 | 70.86 | -8.753 | 1.81 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 41.74 | 39.57 | 37.46 | [40.0, 43.5] | [37.6, 41.4] | [36.7, 39.1] | 0.415 | 0.573 | 0.5 | 0.712 | 0.949 | 0.8 | 77.266 | 77.118 | -2.734 | 1.218 |
| test | Entrenamiento | todas | alta | todos | 68109 | 40.62 | 36.68 | 37.12 | [38.9, 42.4] | [34.9, 38.5] | [35.8, 38.3] | 0.579 | 0.806 | 0.681 | 0.974 | 1.272 | 1.083 | 72.882 | 73.02 | -7.118 | 1.539 |
| test | Entrenamiento | todas | baja | todos | 69871 | 25.8 | 21.65 | 22.81 | [24.3, 27.4] | [19.9, 23.5] | [22.1, 24.2] | 0.363 | 0.516 | 0.452 | 0.489 | 0.659 | 0.585 | 75.425 | 75.106 | -4.575 | 1.021 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 34.86 | 29.74 | 31 | [32.7, 37.0] | [27.3, 32.1] | [30.1, 33.0] | 0.499 | 0.703 | 0.608 | 0.766 | 1.001 | 0.88 | 75.522 | 74.897 | -4.478 | 1.402 |
| test | Entrenamiento | todas | todas | calma | 205300 | 35.37 | 32 | 31.97 | [34.2, 36.5] | [30.7, 33.2] | [31.3, 32.9] | 0.473 | 0.675 | 0.576 | 0.733 | 0.993 | 0.847 | 74.818 | 74.472 | -5.182 | 1.311 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 34.3 | 31.56 | 30.43 | [27.0, 40.0] | [23.3, 38.0] | [25.3, 34.1] | 0.749 | 1.034 | 0.84 | 1.14 | 1.511 | 1.208 | 66.132 | 66.349 | -13.868 | 1.713 |
| test | Zero-shot | todas | todas | todos | 139287 | -36.97 | -51.13 | -39.27 | [-40.1, -33.5] | [-55.4, -46.4] | [-41.1, -36.3] | 0.926 | 1.348 | 1.07 | 0.676 | 0.892 | 0.769 | 47.352 | 47.679 | -32.648 | 1.216 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 22.93 | 20.21 | 19.37 | [20.9, 25.0] | [18.0, 22.5] | [18.0, 20.8] | 0.586 | 0.78 | 0.699 | 0.761 | 0.978 | 0.867 | 63.03 | 63.193 | -16.97 | 1.27 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -101.49 | -107.93 | -104.86 | [-108.3, -94.9] | [-116.0, -100.1] | [-110.4, -101.5] | 1.216 | 1.689 | 1.397 | 0.604 | 0.812 | 0.682 | 33.953 | 34.038 | -46.047 | 1.17 |
| test | Zero-shot | todas | alta | todos | 38772 | -29.87 | -48.48 | -33.6 | [-36.6, -23.9] | [-57.4, -40.7] | [-37.3, -28.3] | 1.073 | 1.591 | 1.256 | 0.826 | 1.072 | 0.94 | 50.018 | 50.453 | -29.982 | 1.42 |
| test | Zero-shot | todas | baja | todos | 44726 | -44.64 | -49.17 | -42.77 | [-49.3, -40.5] | [-53.9, -44.8] | [-47.5, -41.5] | 0.733 | 0.987 | 0.84 | 0.507 | 0.662 | 0.589 | 46.282 | 46.691 | -33.718 | 1.022 |
| test | Zero-shot | todas | moderada | todos | 55789 | -38.33 | -54.41 | -41.79 | [-43.9, -33.3] | [-61.5, -48.3] | [-44.2, -36.8] | 0.978 | 1.414 | 1.142 | 0.707 | 0.916 | 0.805 | 46.357 | 46.55 | -33.643 | 1.23 |
| test | Zero-shot | todas | todas | calma | 136524 | -37.64 | -52.51 | -39.95 | [-41.0, -34.1] | [-56.6, -48.1] | [-41.7, -37.1] | 0.923 | 1.345 | 1.069 | 0.67 | 0.882 | 0.764 | 47.403 | 47.664 | -32.597 | 1.211 |
| test | Zero-shot | todas | todas | tormenta | 2763 | -13.94 | -14.99 | -16.9 | [-32.3, 2.5] | [-40.6, 6.2] | [-30.7, -6.4] | 1.093 | 1.489 | 1.169 | 0.959 | 1.295 | 1 | 44.806 | 45.458 | -35.194 | 1.475 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 41.32 | 37.65 | 37.44 | [39.7, 42.7] | [35.8, 39.4] | [36.4, 38.4] | 0.557 | 0.787 | 0.674 | 0.95 | 1.262 | 1.077 | 73.71 | 73.456 | -6.29 | 1.509 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 46.65 | 45.43 | 43.08 | [44.4, 48.9] | [42.7, 48.0] | [41.3, 44.2] | 0.467 | 0.652 | 0.557 | 0.875 | 1.195 | 0.979 | 74.473 | 74.784 | -5.527 | 1.301 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 26.62 | 22.64 | 24.65 | [23.4, 29.7] | [19.4, 25.7] | [21.8, 26.1] | 0.852 | 1.163 | 1.075 | 1.16 | 1.503 | 1.427 | 66.019 | 64.7 | -13.981 | 1.928 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 41.42 | 37.78 | 36.71 | [39.4, 43.4] | [35.2, 40.2] | [35.9, 38.7] | 0.565 | 0.781 | 0.686 | 0.964 | 1.255 | 1.085 | 74.941 | 74.445 | -5.059 | 1.59 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 41.32 | 37.65 | 37.44 | [39.8, 42.7] | [35.8, 39.3] | [36.4, 38.3] | 0.557 | 0.787 | 0.674 | 0.95 | 1.262 | 1.077 | 73.71 | 73.456 | -6.29 | 1.509 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 41.5 | 37.96 | 37.48 | [39.9, 43.0] | [36.2, 39.8] | [36.4, 38.5] | 0.543 | 0.763 | 0.663 | 0.929 | 1.23 | 1.06 | 74.253 | 73.783 | -5.747 | 1.496 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 38.4 | 34.54 | 36.15 | [33.2, 43.3] | [28.7, 39.6] | [31.7, 39.2] | 0.901 | 1.234 | 0.985 | 1.463 | 1.885 | 1.543 | 60.372 | 61.759 | -19.628 | 1.837 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -35.78 | -53.07 | -36.03 | [-41.5, -30.6] | [-60.2, -46.7] | [-37.1, -29.8] | 1.126 | 1.692 | 1.272 | 0.829 | 1.105 | 0.935 | 51.493 | 52.37 | -28.507 | 1.541 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 12.82 | 12.01 | 9.8 | [9.9, 16.0] | [9.1, 15.1] | [7.6, 11.7] | 0.731 | 0.961 | 0.857 | 0.839 | 1.092 | 0.95 | 61.924 | 62.331 | -18.076 | 1.631 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -71.75 | -85.33 | -76.1 | [-81.1, -61.9] | [-97.3, -73.1] | [-78.5, -65.3] | 1.411 | 2.066 | 1.625 | 0.822 | 1.115 | 0.923 | 43.933 | 43.909 | -36.067 | 1.476 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -35.78 | -53.07 | -36.03 | [-40.9, -30.0] | [-59.8, -46.2] | [-36.9, -29.7] | 1.126 | 1.692 | 1.272 | 0.829 | 1.105 | 0.935 | 51.493 | 52.37 | -28.507 | 1.541 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -38.99 | -58.1 | -38.15 | [-44.0, -34.0] | [-64.8, -51.7] | [-39.5, -32.2] | 1.12 | 1.689 | 1.267 | 0.806 | 1.068 | 0.917 | 51.667 | 52.48 | -28.333 | 1.528 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 9.62 | 1.12 | 6.87 | [-3.4, 19.3] | [-15.9, 14.5] | [-2.4, 15.9] | 1.27 | 1.777 | 1.366 | 1.406 | 1.797 | 1.467 | 47.205 | 47.916 | -32.795 | 1.864 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.479 | 0.685 | 74.632 | 74.316 | -5.368 | 1.32 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.403 | 0.566 | 74.167 | 73.983 | -5.833 | 1.107 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.698 | 0.958 | 71.247 | 70.86 | -8.753 | 1.81 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.415 | 0.573 | 77.266 | 77.118 | -2.734 | 1.218 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.579 | 0.806 | 72.882 | 73.02 | -7.118 | 1.539 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.363 | 0.516 | 75.425 | 75.106 | -4.575 | 1.021 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.499 | 0.703 | 75.522 | 74.897 | -4.478 | 1.402 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.473 | 0.675 | 74.818 | 74.472 | -5.182 | 1.311 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.749 | 1.034 | 66.132 | 66.349 | -13.868 | 1.713 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.926 | 1.348 | 47.352 | 47.679 | -32.648 | 1.216 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.586 | 0.78 | 63.03 | 63.193 | -16.97 | 1.27 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 1.216 | 1.689 | 33.953 | 34.038 | -46.047 | 1.17 |
| test | Zero-shot | todas | alta | todos | 38772 | 1.073 | 1.591 | 50.018 | 50.453 | -29.982 | 1.42 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.733 | 0.987 | 46.282 | 46.691 | -33.718 | 1.022 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.978 | 1.414 | 46.357 | 46.55 | -33.643 | 1.23 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.923 | 1.345 | 47.403 | 47.664 | -32.597 | 1.211 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 1.093 | 1.489 | 44.806 | 45.458 | -35.194 | 1.475 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.557 | 0.787 | 73.71 | 73.456 | -6.29 | 1.509 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.467 | 0.652 | 74.473 | 74.784 | -5.527 | 1.301 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.852 | 1.163 | 66.019 | 64.7 | -13.981 | 1.928 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.565 | 0.781 | 74.941 | 74.445 | -5.059 | 1.59 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.557 | 0.787 | 73.71 | 73.456 | -6.29 | 1.509 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.543 | 0.763 | 74.253 | 73.783 | -5.747 | 1.496 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.901 | 1.234 | 60.372 | 61.759 | -19.628 | 1.837 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 1.126 | 1.692 | 51.493 | 52.37 | -28.507 | 1.541 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.731 | 0.961 | 61.924 | 62.331 | -18.076 | 1.631 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.411 | 2.066 | 43.933 | 43.909 | -36.067 | 1.476 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 1.126 | 1.692 | 51.493 | 52.37 | -28.507 | 1.541 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 1.12 | 1.689 | 51.667 | 52.48 | -28.333 | 1.528 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.27 | 1.777 | 47.205 | 47.916 | -32.795 | 1.864 |

Tiempo: 803 s.
