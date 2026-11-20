# Evaluación TFT_v5_Helio_foF2_s44 (checkpoint last-epoch=3.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.485 | 0.703 | 0.583 | -0.053 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 1.011 | 1.472 | 1.147 | -0.097 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.564 | 0.797 | 0.675 | -0.059 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 1.3 | 1.883 | 1.425 | -0.079 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 34.92 | 30.61 | 31.37 | [33.7, 36.0] | [29.2, 32.0] | [30.6, 32.3] | 0.482 | 0.698 | 0.586 | 0.741 | 1.006 | 0.853 | 74.882 | 74.708 | -5.118 | 1.32 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 35.91 | 33.78 | 33.55 | [34.0, 37.7] | [31.4, 36.1] | [32.2, 34.8] | 0.395 | 0.565 | 0.49 | 0.616 | 0.853 | 0.738 | 76.549 | 76.322 | -3.451 | 1.125 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 27.76 | 23.11 | 24.05 | [25.6, 29.6] | [20.8, 25.2] | [22.9, 25.6] | 0.709 | 0.982 | 0.848 | 0.982 | 1.277 | 1.116 | 69.684 | 69.391 | -10.316 | 1.777 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 40.39 | 37.66 | 36.24 | [38.6, 42.3] | [35.7, 39.6] | [35.5, 37.9] | 0.424 | 0.591 | 0.51 | 0.712 | 0.949 | 0.8 | 76.559 | 76.601 | -3.441 | 1.219 |
| test | Entrenamiento | todas | alta | todos | 68109 | 39.98 | 35.05 | 36.4 | [38.1, 41.8] | [33.1, 37.0] | [34.9, 37.5] | 0.585 | 0.826 | 0.689 | 0.974 | 1.272 | 1.083 | 71.653 | 72.217 | -8.347 | 1.516 |
| test | Entrenamiento | todas | baja | todos | 69871 | 26.61 | 21.36 | 23.6 | [24.9, 28.2] | [19.4, 23.5] | [22.7, 25.0] | 0.359 | 0.518 | 0.447 | 0.489 | 0.659 | 0.585 | 78.775 | 78.288 | -1.225 | 1.067 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 33.96 | 28.23 | 30 | [31.8, 36.2] | [25.8, 30.8] | [29.1, 32.1] | 0.506 | 0.718 | 0.616 | 0.766 | 1.001 | 0.88 | 74.157 | 73.741 | -5.843 | 1.379 |
| test | Entrenamiento | todas | todas | calma | 205300 | 34.98 | 30.69 | 31.51 | [33.8, 36.2] | [29.3, 32.0] | [30.9, 32.5] | 0.476 | 0.688 | 0.58 | 0.733 | 0.993 | 0.847 | 75.164 | 74.892 | -4.836 | 1.314 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 32.91 | 29.01 | 28.96 | [25.1, 39.5] | [20.4, 35.6] | [23.4, 32.7] | 0.765 | 1.073 | 0.858 | 1.14 | 1.511 | 1.208 | 62.013 | 63.271 | -17.987 | 1.59 |
| test | Zero-shot | todas | todas | todos | 139287 | -48.7 | -64.38 | -49.84 | [-52.1, -45.0] | [-68.8, -59.2] | [-51.6, -46.7] | 1.005 | 1.467 | 1.152 | 0.676 | 0.892 | 0.769 | 47.331 | 47.912 | -32.669 | 1.258 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 21.95 | 20.09 | 18.5 | [19.7, 24.1] | [17.7, 22.5] | [17.0, 19.9] | 0.594 | 0.781 | 0.707 | 0.761 | 0.978 | 0.867 | 61.274 | 61.718 | -18.726 | 1.293 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -124.81 | -129.27 | -126.28 | [-131.9, -117.8] | [-137.3, -121.3] | [-132.1, -122.5] | 1.357 | 1.862 | 1.543 | 0.604 | 0.812 | 0.682 | 35.415 | 35.772 | -44.585 | 1.228 |
| test | Zero-shot | todas | alta | todos | 38772 | -43.94 | -62.72 | -46.4 | [-51.2, -37.1] | [-72.0, -54.4] | [-50.4, -40.4] | 1.19 | 1.744 | 1.377 | 0.826 | 1.072 | 0.94 | 48.54 | 49.004 | -31.46 | 1.464 |
| test | Zero-shot | todas | baja | todos | 44726 | -50.58 | -55.75 | -48.37 | [-55.4, -46.2] | [-60.5, -51.1] | [-53.5, -47.1] | 0.763 | 1.031 | 0.873 | 0.507 | 0.662 | 0.589 | 48.272 | 49.204 | -31.728 | 1.079 |
| test | Zero-shot | todas | moderada | todos | 55789 | -51.5 | -69.39 | -53.73 | [-57.6, -46.0] | [-76.7, -62.7] | [-56.6, -48.3] | 1.071 | 1.551 | 1.238 | 0.707 | 0.916 | 0.805 | 45.737 | 45.956 | -34.263 | 1.258 |
| test | Zero-shot | todas | todas | calma | 136524 | -49.62 | -66.15 | -50.59 | [-53.3, -46.0] | [-70.5, -61.6] | [-52.6, -47.5] | 1.003 | 1.466 | 1.15 | 0.67 | 0.882 | 0.764 | 47.456 | 47.966 | -32.544 | 1.255 |
| test | Zero-shot | todas | todas | tormenta | 2763 | -17.08 | -16.55 | -19.5 | [-36.6, 0.5] | [-43.1, 4.6] | [-33.9, -9.1] | 1.123 | 1.51 | 1.195 | 0.959 | 1.295 | 1 | 41.151 | 43.045 | -38.849 | 1.435 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 39.91 | 35.75 | 36.08 | [38.2, 41.4] | [33.7, 37.5] | [35.0, 37.1] | 0.571 | 0.811 | 0.689 | 0.95 | 1.262 | 1.077 | 72.566 | 72.599 | -7.434 | 1.497 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 47.19 | 45.83 | 43.48 | [44.8, 49.6] | [42.9, 48.5] | [41.7, 44.7] | 0.462 | 0.647 | 0.554 | 0.875 | 1.195 | 0.979 | 76.245 | 76.561 | -3.755 | 1.319 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 19.48 | 14.8 | 17.76 | [15.5, 23.3] | [11.0, 18.5] | [14.7, 19.8] | 0.934 | 1.281 | 1.173 | 1.16 | 1.503 | 1.427 | 60.224 | 59.174 | -19.776 | 1.841 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 40.16 | 36.97 | 35.66 | [38.1, 42.1] | [34.5, 39.3] | [35.0, 37.8] | 0.577 | 0.791 | 0.698 | 0.964 | 1.255 | 1.085 | 72.367 | 72.115 | -7.633 | 1.57 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 39.91 | 35.75 | 36.08 | [38.4, 41.3] | [33.9, 37.5] | [35.0, 37.1] | 0.571 | 0.811 | 0.689 | 0.95 | 1.262 | 1.077 | 72.566 | 72.599 | -7.434 | 1.497 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 40.04 | 36.13 | 36.21 | [38.4, 41.7] | [34.3, 38.1] | [35.2, 37.4] | 0.557 | 0.786 | 0.676 | 0.929 | 1.23 | 1.06 | 73.166 | 72.962 | -6.834 | 1.49 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 37.89 | 31.87 | 34.87 | [32.6, 42.9] | [26.2, 37.4] | [30.8, 38.0] | 0.909 | 1.284 | 1.005 | 1.463 | 1.885 | 1.543 | 57.828 | 60.294 | -22.172 | 1.674 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -54.09 | -67.79 | -52.56 | [-60.2, -48.7] | [-75.1, -61.1] | [-53.9, -46.2] | 1.277 | 1.855 | 1.427 | 0.829 | 1.105 | 0.935 | 46.759 | 47.68 | -33.241 | 1.575 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 9.96 | 10.21 | 6.97 | [6.8, 12.7] | [7.0, 13.4] | [5.3, 9.4] | 0.755 | 0.981 | 0.884 | 0.839 | 1.092 | 0.95 | 57.52 | 57.871 | -22.48 | 1.608 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -101.5 | -105.26 | -104.61 | [-111.8, -91.1] | [-117.5, -92.7] | [-108.4, -94.3] | 1.656 | 2.288 | 1.888 | 0.822 | 1.115 | 0.923 | 38.96 | 39.025 | -41.04 | 1.55 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -54.09 | -67.79 | -52.56 | [-59.4, -48.2] | [-74.3, -60.6] | [-53.6, -46.1] | 1.277 | 1.855 | 1.427 | 0.829 | 1.105 | 0.935 | 46.759 | 47.68 | -33.241 | 1.575 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -58.09 | -73.51 | -55.14 | [-63.3, -53.0] | [-80.0, -67.2] | [-56.7, -49.3] | 1.274 | 1.853 | 1.423 | 0.806 | 1.068 | 0.917 | 46.909 | 47.72 | -33.091 | 1.567 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 2.49 | -5.48 | 0.1 | [-11.0, 13.4] | [-22.6, 8.1] | [-9.8, 9.5] | 1.371 | 1.895 | 1.465 | 1.406 | 1.797 | 1.467 | 43.056 | 44.096 | -36.944 | 1.77 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.482 | 0.698 | 74.882 | 74.708 | -5.118 | 1.32 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.395 | 0.565 | 76.549 | 76.322 | -3.451 | 1.125 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.709 | 0.982 | 69.684 | 69.391 | -10.316 | 1.777 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.424 | 0.591 | 76.559 | 76.601 | -3.441 | 1.219 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.585 | 0.826 | 71.653 | 72.217 | -8.347 | 1.516 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.359 | 0.518 | 78.775 | 78.288 | -1.225 | 1.067 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.506 | 0.718 | 74.157 | 73.741 | -5.843 | 1.379 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.476 | 0.688 | 75.164 | 74.892 | -4.836 | 1.314 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.765 | 1.073 | 62.013 | 63.271 | -17.987 | 1.59 |
| test | Zero-shot | todas | todas | todos | 139287 | 1.005 | 1.467 | 47.331 | 47.912 | -32.669 | 1.258 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.594 | 0.781 | 61.274 | 61.718 | -18.726 | 1.293 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 1.357 | 1.862 | 35.415 | 35.772 | -44.585 | 1.228 |
| test | Zero-shot | todas | alta | todos | 38772 | 1.19 | 1.744 | 48.54 | 49.004 | -31.46 | 1.464 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.763 | 1.031 | 48.272 | 49.204 | -31.728 | 1.079 |
| test | Zero-shot | todas | moderada | todos | 55789 | 1.071 | 1.551 | 45.737 | 45.956 | -34.263 | 1.258 |
| test | Zero-shot | todas | todas | calma | 136524 | 1.003 | 1.466 | 47.456 | 47.966 | -32.544 | 1.255 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 1.123 | 1.51 | 41.151 | 43.045 | -38.849 | 1.435 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.571 | 0.811 | 72.566 | 72.599 | -7.434 | 1.497 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.462 | 0.647 | 76.245 | 76.561 | -3.755 | 1.319 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.934 | 1.281 | 60.224 | 59.174 | -19.776 | 1.841 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.577 | 0.791 | 72.367 | 72.115 | -7.633 | 1.57 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.571 | 0.811 | 72.566 | 72.599 | -7.434 | 1.497 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.557 | 0.786 | 73.166 | 72.962 | -6.834 | 1.49 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.909 | 1.284 | 57.828 | 60.294 | -22.172 | 1.674 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 1.277 | 1.855 | 46.759 | 47.68 | -33.241 | 1.575 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.755 | 0.981 | 57.52 | 57.871 | -22.48 | 1.608 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.656 | 2.288 | 38.96 | 39.025 | -41.04 | 1.55 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 1.277 | 1.855 | 46.759 | 47.68 | -33.241 | 1.575 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 1.274 | 1.853 | 46.909 | 47.72 | -33.091 | 1.567 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.371 | 1.895 | 43.056 | 44.096 | -36.944 | 1.77 |

Tiempo: 850 s.
