# Evaluación TFT_v5_Helio_foF2_s43 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.486 | 0.698 | 0.585 | 0.069 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 1.01 | 1.498 | 1.143 | -0.014 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.561 | 0.787 | 0.673 | 0.035 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 1.354 | 2.002 | 1.475 | 0.003 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 34.74 | 31.04 | 31.15 | [33.5, 35.8] | [29.7, 32.3] | [30.5, 32.1] | 0.484 | 0.694 | 0.588 | 0.741 | 1.006 | 0.853 | 80.861 | 80.504 | 0.861 | 1.482 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 36.55 | 35.02 | 34.04 | [34.7, 38.3] | [32.8, 37.2] | [32.7, 35.3] | 0.391 | 0.554 | 0.487 | 0.616 | 0.853 | 0.738 | 81.646 | 81.443 | 1.646 | 1.221 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 27.36 | 23.16 | 23.75 | [25.4, 29.2] | [21.0, 25.2] | [22.8, 25.4] | 0.713 | 0.981 | 0.851 | 0.982 | 1.277 | 1.116 | 75.331 | 74.999 | -4.669 | 1.963 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 39.7 | 37.97 | 35.35 | [38.1, 41.5] | [36.2, 39.9] | [34.7, 37.2] | 0.429 | 0.588 | 0.517 | 0.712 | 0.949 | 0.8 | 83.627 | 83.296 | 3.627 | 1.433 |
| test | Entrenamiento | todas | alta | todos | 68109 | 40.01 | 35.44 | 36.62 | [38.2, 41.7] | [33.5, 37.4] | [35.3, 37.8] | 0.585 | 0.821 | 0.686 | 0.974 | 1.272 | 1.083 | 78.514 | 78.881 | -1.486 | 1.7 |
| test | Entrenamiento | todas | baja | todos | 69871 | 26.17 | 21.6 | 22.83 | [24.6, 27.9] | [19.7, 23.6] | [22.0, 24.2] | 0.361 | 0.517 | 0.452 | 0.489 | 0.659 | 0.585 | 83.11 | 82.48 | 3.11 | 1.183 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 33.69 | 28.81 | 29.57 | [31.6, 35.7] | [26.4, 31.1] | [28.7, 31.6] | 0.508 | 0.712 | 0.62 | 0.766 | 1.001 | 0.88 | 80.898 | 80.234 | 0.898 | 1.566 |
| test | Entrenamiento | todas | todas | calma | 205300 | 34.81 | 31.09 | 31.29 | [33.7, 35.9] | [29.8, 32.4] | [30.8, 32.3] | 0.478 | 0.684 | 0.582 | 0.733 | 0.993 | 0.847 | 81.138 | 80.689 | 1.138 | 1.475 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 32.7 | 30.12 | 30.7 | [25.5, 38.6] | [22.0, 36.7] | [25.3, 34.0] | 0.767 | 1.056 | 0.837 | 1.14 | 1.511 | 1.208 | 68.181 | 69.476 | -11.819 | 1.791 |
| test | Zero-shot | todas | todas | todos | 139287 | -48.56 | -67.31 | -49.36 | [-52.0, -44.8] | [-72.0, -62.3] | [-51.0, -45.9] | 1.004 | 1.493 | 1.148 | 0.676 | 0.892 | 0.769 | 53.95 | 54.444 | -26.05 | 1.42 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 26.63 | 24.91 | 22.82 | [24.6, 28.7] | [22.9, 27.2] | [21.6, 24.2] | 0.558 | 0.734 | 0.669 | 0.761 | 0.978 | 0.867 | 71.68 | 71.824 | -8.32 | 1.498 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -129.55 | -135.94 | -130.09 | [-137.1, -122.6] | [-144.3, -127.4] | [-135.8, -125.8] | 1.386 | 1.916 | 1.569 | 0.604 | 0.812 | 0.682 | 38.799 | 39.161 | -41.201 | 1.353 |
| test | Zero-shot | todas | alta | todos | 38772 | -45.31 | -67.6 | -46.77 | [-52.8, -38.3] | [-77.4, -58.8] | [-50.7, -40.6] | 1.201 | 1.796 | 1.38 | 0.826 | 1.072 | 0.94 | 54.71 | 55.345 | -25.29 | 1.644 |
| test | Zero-shot | todas | baja | todos | 44726 | -49.53 | -56.53 | -47.35 | [-54.3, -45.2] | [-61.4, -51.8] | [-51.9, -45.6] | 0.758 | 1.036 | 0.867 | 0.507 | 0.662 | 0.589 | 53.982 | 54.746 | -26.018 | 1.219 |
| test | Zero-shot | todas | moderada | todos | 55789 | -50.63 | -71.35 | -52.87 | [-56.9, -45.0] | [-79.3, -64.3] | [-55.3, -47.1] | 1.065 | 1.569 | 1.231 | 0.707 | 0.916 | 0.805 | 53.398 | 53.517 | -26.602 | 1.425 |
| test | Zero-shot | todas | todas | calma | 136524 | -49.42 | -69.01 | -50.09 | [-53.1, -45.5] | [-73.5, -64.1] | [-51.8, -46.6] | 1.002 | 1.491 | 1.146 | 0.67 | 0.882 | 0.764 | 54.059 | 54.466 | -25.941 | 1.415 |
| test | Zero-shot | todas | todas | tormenta | 2763 | -18.94 | -21.86 | -21.11 | [-38.6, -2.5] | [-50.3, -0.0] | [-35.5, -10.4] | 1.141 | 1.578 | 1.212 | 0.959 | 1.295 | 1 | 48.607 | 50.602 | -31.393 | 1.645 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 40.45 | 36.62 | 36.33 | [38.8, 42.0] | [34.7, 38.5] | [35.2, 37.3] | 0.566 | 0.8 | 0.686 | 0.95 | 1.262 | 1.077 | 79.531 | 79.299 | -0.469 | 1.703 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 46.8 | 46.11 | 43.35 | [44.4, 49.1] | [43.2, 48.8] | [41.7, 44.6] | 0.465 | 0.644 | 0.555 | 0.875 | 1.195 | 0.979 | 79.968 | 80.209 | -0.032 | 1.414 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 23.06 | 18.53 | 19.95 | [19.4, 26.5] | [15.2, 21.8] | [16.7, 21.3] | 0.893 | 1.225 | 1.142 | 1.16 | 1.503 | 1.427 | 68.489 | 66.777 | -11.511 | 2.06 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 40.53 | 36.92 | 35.56 | [38.5, 42.6] | [34.6, 39.3] | [34.7, 37.6] | 0.573 | 0.792 | 0.699 | 0.964 | 1.255 | 1.085 | 81.882 | 81.742 | 1.882 | 1.871 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 40.45 | 36.62 | 36.33 | [38.9, 41.9] | [34.8, 38.4] | [35.2, 37.3] | 0.566 | 0.8 | 0.686 | 0.95 | 1.262 | 1.077 | 79.531 | 79.299 | -0.469 | 1.703 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 40.63 | 36.87 | 36.47 | [39.0, 42.2] | [35.0, 38.8] | [35.4, 37.5] | 0.552 | 0.777 | 0.673 | 0.929 | 1.23 | 1.06 | 80.162 | 79.672 | 0.162 | 1.694 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 37.55 | 34.09 | 34.85 | [32.4, 42.4] | [28.5, 39.1] | [30.4, 37.8] | 0.914 | 1.242 | 1.006 | 1.463 | 1.885 | 1.543 | 64.017 | 65.604 | -15.983 | 1.928 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -60.18 | -78.17 | -57.79 | [-66.6, -54.3] | [-86.1, -71.0] | [-59.8, -51.7] | 1.328 | 1.97 | 1.476 | 0.829 | 1.105 | 0.935 | 52.763 | 54.141 | -27.237 | 1.789 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 12.62 | 11.15 | 9.56 | [9.4, 15.5] | [7.9, 14.3] | [7.8, 12.1] | 0.733 | 0.971 | 0.859 | 0.839 | 1.092 | 0.95 | 70.087 | 70.356 | -9.913 | 1.888 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -114.06 | -119.86 | -116.66 | [-125.5, -102.7] | [-133.7, -106.0] | [-122.4, -106.7] | 1.759 | 2.451 | 1.999 | 0.822 | 1.115 | 0.923 | 40.207 | 40.369 | -39.793 | 1.718 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -60.18 | -78.17 | -57.79 | [-65.7, -53.9] | [-85.4, -70.4] | [-59.5, -51.4] | 1.328 | 1.97 | 1.476 | 0.829 | 1.105 | 0.935 | 52.763 | 54.141 | -27.237 | 1.789 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -63.99 | -84.09 | -60.37 | [-69.4, -58.5] | [-91.1, -77.1] | [-62.5, -54.4] | 1.321 | 1.966 | 1.471 | 0.806 | 1.068 | 0.917 | 52.953 | 54.241 | -27.047 | 1.773 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -6.25 | -14.2 | -6.53 | [-20.8, 5.4] | [-33.4, 0.1] | [-18.0, 2.9] | 1.493 | 2.052 | 1.563 | 1.406 | 1.797 | 1.467 | 48.06 | 50.592 | -31.94 | 2.179 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.484 | 0.694 | 80.861 | 80.504 | 0.861 | 1.482 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.391 | 0.554 | 81.646 | 81.443 | 1.646 | 1.221 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.713 | 0.981 | 75.331 | 74.999 | -4.669 | 1.963 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.429 | 0.588 | 83.627 | 83.296 | 3.627 | 1.433 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.585 | 0.821 | 78.514 | 78.881 | -1.486 | 1.7 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.361 | 0.517 | 83.11 | 82.48 | 3.11 | 1.183 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.508 | 0.712 | 80.898 | 80.234 | 0.898 | 1.566 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.478 | 0.684 | 81.138 | 80.689 | 1.138 | 1.475 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.767 | 1.056 | 68.181 | 69.476 | -11.819 | 1.791 |
| test | Zero-shot | todas | todas | todos | 139287 | 1.004 | 1.493 | 53.95 | 54.444 | -26.05 | 1.42 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.558 | 0.734 | 71.68 | 71.824 | -8.32 | 1.498 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 1.386 | 1.916 | 38.799 | 39.161 | -41.201 | 1.353 |
| test | Zero-shot | todas | alta | todos | 38772 | 1.201 | 1.796 | 54.71 | 55.345 | -25.29 | 1.644 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.758 | 1.036 | 53.982 | 54.746 | -26.018 | 1.219 |
| test | Zero-shot | todas | moderada | todos | 55789 | 1.065 | 1.569 | 53.398 | 53.517 | -26.602 | 1.425 |
| test | Zero-shot | todas | todas | calma | 136524 | 1.002 | 1.491 | 54.059 | 54.466 | -25.941 | 1.415 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 1.141 | 1.578 | 48.607 | 50.602 | -31.393 | 1.645 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.566 | 0.8 | 79.531 | 79.299 | -0.469 | 1.703 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.465 | 0.644 | 79.968 | 80.209 | -0.032 | 1.414 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.893 | 1.225 | 68.489 | 66.777 | -11.511 | 2.06 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.573 | 0.792 | 81.882 | 81.742 | 1.882 | 1.871 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.566 | 0.8 | 79.531 | 79.299 | -0.469 | 1.703 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.552 | 0.777 | 80.162 | 79.672 | 0.162 | 1.694 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.914 | 1.242 | 64.017 | 65.604 | -15.983 | 1.928 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 1.328 | 1.97 | 52.763 | 54.141 | -27.237 | 1.789 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.733 | 0.971 | 70.087 | 70.356 | -9.913 | 1.888 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.759 | 2.451 | 40.207 | 40.369 | -39.793 | 1.718 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 1.328 | 1.97 | 52.763 | 54.141 | -27.237 | 1.789 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 1.321 | 1.966 | 52.953 | 54.241 | -27.047 | 1.773 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.493 | 2.052 | 48.06 | 50.592 | -31.94 | 2.179 |

Tiempo: 863 s.
