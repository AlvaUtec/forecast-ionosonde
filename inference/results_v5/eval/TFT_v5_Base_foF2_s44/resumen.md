# Evaluación TFT_v5_Base_foF2_s44 (checkpoint last-epoch=4.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.49 | 0.711 | 0.591 | -0.002 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.879 | 1.266 | 1.001 | -0.002 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.567 | 0.806 | 0.679 | -0.02 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 1.188 | 1.693 | 1.299 | 0.2 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 34.25 | 29.73 | 30.46 | [33.0, 35.4] | [28.3, 31.0] | [29.9, 31.5] | 0.487 | 0.707 | 0.593 | 0.741 | 1.006 | 0.853 | 71.811 | 71.529 | -8.189 | 1.236 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 34.42 | 31.91 | 31.67 | [32.5, 36.4] | [29.5, 34.4] | [30.4, 33.0] | 0.404 | 0.581 | 0.504 | 0.616 | 0.853 | 0.738 | 72.102 | 71.994 | -7.898 | 1.026 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 27.57 | 23.06 | 23.74 | [25.4, 29.6] | [20.7, 25.2] | [22.5, 25.4] | 0.711 | 0.983 | 0.851 | 0.982 | 1.277 | 1.116 | 66.596 | 66.328 | -13.404 | 1.691 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 40.01 | 36.45 | 35.76 | [38.2, 41.8] | [34.6, 38.3] | [35.1, 37.5] | 0.427 | 0.603 | 0.514 | 0.712 | 0.949 | 0.8 | 74.868 | 74.647 | -5.132 | 1.154 |
| test | Entrenamiento | todas | alta | todos | 68109 | 40.41 | 34.76 | 36.37 | [38.6, 42.1] | [32.9, 36.6] | [35.0, 37.6] | 0.581 | 0.83 | 0.689 | 0.974 | 1.272 | 1.083 | 70.029 | 70.271 | -9.971 | 1.418 |
| test | Entrenamiento | todas | baja | todos | 69871 | 25.81 | 21.72 | 22.64 | [24.3, 27.5] | [19.9, 23.6] | [21.8, 24.1] | 0.363 | 0.516 | 0.453 | 0.489 | 0.659 | 0.585 | 74.089 | 73.501 | -5.911 | 0.982 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 32.07 | 25.98 | 27.97 | [29.9, 34.4] | [23.5, 28.4] | [27.0, 30.2] | 0.52 | 0.741 | 0.634 | 0.766 | 1.001 | 0.88 | 71.286 | 70.875 | -8.714 | 1.311 |
| test | Entrenamiento | todas | todas | calma | 205300 | 34.46 | 30.13 | 30.7 | [33.2, 35.6] | [28.7, 31.5] | [30.2, 31.8] | 0.48 | 0.694 | 0.587 | 0.733 | 0.993 | 0.847 | 72.21 | 71.774 | -7.79 | 1.233 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 28.25 | 22.36 | 25.19 | [20.9, 34.6] | [13.9, 29.3] | [20.0, 28.7] | 0.818 | 1.173 | 0.903 | 1.14 | 1.511 | 1.208 | 53.596 | 55.214 | -26.404 | 1.394 |
| test | Zero-shot | todas | todas | todos | 139287 | -29.32 | -41.13 | -30.85 | [-32.3, -26.1] | [-44.8, -37.0] | [-32.4, -28.2] | 0.874 | 1.259 | 1.006 | 0.676 | 0.892 | 0.769 | 50.428 | 50.847 | -29.572 | 1.246 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 26.58 | 24.08 | 22.72 | [24.7, 28.4] | [22.0, 26.2] | [21.6, 24.2] | 0.559 | 0.742 | 0.67 | 0.761 | 0.978 | 0.867 | 63.271 | 63.458 | -16.729 | 1.209 |
| test | Zero-shot | PRUH | todas | todos | 75103 | -89.54 | -93.5 | -90.77 | [-95.7, -83.7] | [-100.3, -86.7] | [-95.8, -87.7] | 1.144 | 1.572 | 1.301 | 0.604 | 0.812 | 0.682 | 39.452 | 39.758 | -40.548 | 1.276 |
| test | Zero-shot | todas | alta | todos | 38772 | -26.62 | -38.83 | -28.32 | [-33.0, -20.8] | [-46.6, -32.2] | [-31.7, -23.4] | 1.046 | 1.488 | 1.207 | 0.826 | 1.072 | 0.94 | 49.059 | 49.422 | -30.941 | 1.433 |
| test | Zero-shot | todas | baja | todos | 44726 | -33.79 | -38.36 | -32.79 | [-37.7, -30.0] | [-42.3, -34.6] | [-36.6, -31.3] | 0.678 | 0.916 | 0.781 | 0.507 | 0.662 | 0.589 | 52.006 | 52.729 | -27.994 | 1.077 |
| test | Zero-shot | todas | moderada | todos | 55789 | -28.95 | -44.41 | -31.73 | [-34.2, -23.9] | [-50.9, -38.5] | [-34.3, -27.3] | 0.912 | 1.322 | 1.061 | 0.707 | 0.916 | 0.805 | 50.116 | 50.192 | -29.884 | 1.25 |
| test | Zero-shot | todas | todas | calma | 136524 | -30.04 | -42.53 | -31.45 | [-33.1, -26.6] | [-46.1, -38.4] | [-33.0, -28.7] | 0.872 | 1.257 | 1.004 | 0.67 | 0.882 | 0.764 | 50.603 | 50.929 | -29.397 | 1.244 |
| test | Zero-shot | todas | todas | tormenta | 2763 | -4.47 | -3.94 | -9.75 | [-20.9, 9.8] | [-25.2, 13.9] | [-22.3, -1.3] | 1.002 | 1.346 | 1.098 | 0.959 | 1.295 | 1 | 41.802 | 42.103 | -38.198 | 1.306 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 39.67 | 35.02 | 35.66 | [38.0, 41.3] | [32.9, 36.9] | [34.7, 36.8] | 0.573 | 0.82 | 0.693 | 0.95 | 1.262 | 1.077 | 68.475 | 68.747 | -11.525 | 1.344 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 45.44 | 43.25 | 41.93 | [42.9, 47.9] | [40.0, 46.3] | [40.2, 43.4] | 0.477 | 0.678 | 0.569 | 0.875 | 1.195 | 0.979 | 70.713 | 71.644 | -9.287 | 1.186 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 21.65 | 17.09 | 19.44 | [17.4, 25.4] | [13.0, 20.9] | [16.4, 21.7] | 0.909 | 1.246 | 1.149 | 1.16 | 1.503 | 1.427 | 55.137 | 54.631 | -24.863 | 1.628 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 40.4 | 36.09 | 35.55 | [38.4, 42.4] | [33.8, 38.4] | [34.8, 37.7] | 0.575 | 0.802 | 0.699 | 0.964 | 1.255 | 1.085 | 69.8 | 69.558 | -10.2 | 1.413 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 39.67 | 35.02 | 35.66 | [38.1, 41.2] | [33.1, 36.9] | [34.7, 36.7] | 0.573 | 0.82 | 0.693 | 0.95 | 1.262 | 1.077 | 68.475 | 68.747 | -11.525 | 1.344 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 39.9 | 35.32 | 35.78 | [38.2, 41.6] | [33.4, 37.4] | [34.8, 37.1] | 0.558 | 0.796 | 0.681 | 0.929 | 1.23 | 1.06 | 69.3 | 69.219 | -10.7 | 1.341 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 36.01 | 31.97 | 34.65 | [31.0, 41.4] | [26.2, 37.6] | [30.7, 37.8] | 0.936 | 1.282 | 1.009 | 1.463 | 1.885 | 1.543 | 48.214 | 51.707 | -31.786 | 1.401 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | -40.83 | -50.85 | -39.24 | [-46.0, -35.9] | [-57.4, -45.1] | [-41.0, -34.3] | 1.167 | 1.668 | 1.302 | 0.829 | 1.105 | 0.935 | 44.848 | 46.116 | -35.152 | 1.462 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 14.18 | 13 | 11.46 | [11.2, 16.9] | [9.9, 15.9] | [10.6, 14.4] | 0.72 | 0.95 | 0.841 | 0.839 | 1.092 | 0.95 | 56.943 | 57.842 | -23.057 | 1.388 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | -81.55 | -82.54 | -83.56 | [-91.2, -71.9] | [-93.9, -71.7] | [-88.9, -75.8] | 1.492 | 2.035 | 1.694 | 0.822 | 1.115 | 0.923 | 36.082 | 36.156 | -43.918 | 1.515 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | -40.83 | -50.85 | -39.24 | [-45.7, -35.5] | [-56.8, -44.5] | [-41.0, -34.2] | 1.167 | 1.668 | 1.302 | 0.829 | 1.105 | 0.935 | 44.848 | 46.116 | -35.152 | 1.462 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | -43.96 | -55.38 | -41.35 | [-48.5, -39.4] | [-61.1, -49.8] | [-43.4, -36.8] | 1.16 | 1.66 | 1.297 | 0.806 | 1.068 | 0.917 | 45.168 | 46.267 | -34.832 | 1.46 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 3.36 | -3.19 | 2.45 | [-10.0, 13.4] | [-20.3, 9.2] | [-7.0, 10.6] | 1.358 | 1.854 | 1.431 | 1.406 | 1.797 | 1.467 | 36.954 | 39.216 | -43.046 | 1.506 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.487 | 0.707 | 71.811 | 71.529 | -8.189 | 1.236 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.404 | 0.581 | 72.102 | 71.994 | -7.898 | 1.026 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.711 | 0.983 | 66.596 | 66.328 | -13.404 | 1.691 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.427 | 0.603 | 74.868 | 74.647 | -5.132 | 1.154 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.581 | 0.83 | 70.029 | 70.271 | -9.971 | 1.418 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.363 | 0.516 | 74.089 | 73.501 | -5.911 | 0.982 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.52 | 0.741 | 71.286 | 70.875 | -8.714 | 1.311 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.48 | 0.694 | 72.21 | 71.774 | -7.79 | 1.233 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.818 | 1.173 | 53.596 | 55.214 | -26.404 | 1.394 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.874 | 1.259 | 50.428 | 50.847 | -29.572 | 1.246 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.559 | 0.742 | 63.271 | 63.458 | -16.729 | 1.209 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 1.144 | 1.572 | 39.452 | 39.758 | -40.548 | 1.276 |
| test | Zero-shot | todas | alta | todos | 38772 | 1.046 | 1.488 | 49.059 | 49.422 | -30.941 | 1.433 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.678 | 0.916 | 52.006 | 52.729 | -27.994 | 1.077 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.912 | 1.322 | 50.116 | 50.192 | -29.884 | 1.25 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.872 | 1.257 | 50.603 | 50.929 | -29.397 | 1.244 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 1.002 | 1.346 | 41.802 | 42.103 | -38.198 | 1.306 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.573 | 0.82 | 68.475 | 68.747 | -11.525 | 1.344 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.477 | 0.678 | 70.713 | 71.644 | -9.287 | 1.186 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.909 | 1.246 | 55.137 | 54.631 | -24.863 | 1.628 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.575 | 0.802 | 69.8 | 69.558 | -10.2 | 1.413 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.573 | 0.82 | 68.475 | 68.747 | -11.525 | 1.344 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.558 | 0.796 | 69.3 | 69.219 | -10.7 | 1.341 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.936 | 1.282 | 48.214 | 51.707 | -31.786 | 1.401 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 1.167 | 1.668 | 44.848 | 46.116 | -35.152 | 1.462 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.72 | 0.95 | 56.943 | 57.842 | -23.057 | 1.388 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 1.492 | 2.035 | 36.082 | 36.156 | -43.918 | 1.515 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 1.167 | 1.668 | 44.848 | 46.116 | -35.152 | 1.462 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 1.16 | 1.66 | 45.168 | 46.267 | -34.832 | 1.46 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 1.358 | 1.854 | 36.954 | 39.216 | -43.046 | 1.506 |

Tiempo: 852 s.
