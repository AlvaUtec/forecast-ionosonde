# Evaluación TFT_v5_Helio_LST_H96_hmF2 (checkpoint last-epoch=0.ckpt)

Contexto 288, horizonte 96, orígenes cada 96 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 186193 | 18.751 | 26.492 | 24.766 | -3.752 |
| test | Entrenamiento | Pers | 186193 | 46.516 | 60.627 | 55.892 | 5.373 |
| test | Entrenamiento | PersDiurna | 186193 | 23.618 | 33.477 | 31.505 | -0.087 |
| test | Entrenamiento | Clim | 186193 | 29.021 | 37.967 | 35.993 | -3.228 |
| test | Entrenamiento | IRI | 186193 | 29.256 | 38.761 | 35.922 | 13.529 |
| test | Entrenamiento | IRI81 | 186193 | 30.041 | 39.406 | 36.626 | 15.343 |
| test | Zero-shot | TFT | 124259 | 17.223 | 23.521 | 22.708 | -4.971 |
| test | Zero-shot | Pers | 124259 | 47.345 | 59.525 | 56.437 | 9.49 |
| test | Zero-shot | PersDiurna | 124259 | 20.555 | 28.507 | 27.7 | 0.061 |
| test | Zero-shot | Clim | 124259 | 24.588 | 31.346 | 30.234 | -4.248 |
| test | Zero-shot | IRI | 124259 | 22.32 | 28.699 | 28.153 | 8.542 |
| test | Zero-shot | IRI81 | 124259 | 23.164 | 29.421 | 28.92 | 10.059 |
| test_futuro | Entrenamiento | TFT | 83447 | 18.506 | 26.339 | 24.855 | -4.398 |
| test_futuro | Entrenamiento | Pers | 83447 | 44.709 | 57.835 | 53.479 | -9.316 |
| test_futuro | Entrenamiento | PersDiurna | 83447 | 23.121 | 32.701 | 31.242 | -0.138 |
| test_futuro | Entrenamiento | Clim | 83447 | 36.115 | 44.706 | 43.374 | -32.442 |
| test_futuro | Entrenamiento | IRI | 83447 | 27.959 | 35.491 | 34.485 | 14.06 |
| test_futuro | Entrenamiento | IRI81 | 83447 | 29.119 | 36.609 | 35.553 | 15.814 |
| test_futuro | Zero-shot | TFT | 98266 | 18.949 | 25.792 | 24.501 | -6.651 |
| test_futuro | Zero-shot | Pers | 98266 | 43.687 | 58.413 | 55.361 | -25.994 |
| test_futuro | Zero-shot | PersDiurna | 98266 | 21.843 | 30.379 | 28.881 | 0.023 |
| test_futuro | Zero-shot | Clim | 98266 | 38.497 | 45.849 | 42.817 | -36.231 |
| test_futuro | Zero-shot | IRI | 98266 | 23.12 | 29.407 | 28.624 | 8.647 |
| test_futuro | Zero-shot | IRI81 | 98266 | 24.207 | 30.44 | 29.684 | 10.434 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205333 | 35.55 | 31.28 | 30.96 | [34.7, 36.4] | [30.4, 32.1] | [29.7, 30.9] | 18.995 | 26.869 | 25.064 | 29.471 | 39.098 | 36.301 | 77.969 | 77.89 | -2.031 | 56.002 |
| test | Entrenamiento | GRAH | todas | todos | 78094 | 37.55 | 29.92 | 30.85 | [36.2, 38.8] | [28.5, 31.3] | [29.3, 31.2] | 15.919 | 22.359 | 21.268 | 25.492 | 31.906 | 30.758 | 77.272 | 77.56 | -2.728 | 45.36 |
| test | Entrenamiento | JICA | todas | todos | 49289 | 37 | 34.19 | 33.7 | [35.7, 38.4] | [33.0, 35.5] | [31.4, 33.8] | 26.779 | 35.89 | 34.314 | 42.506 | 54.536 | 51.752 | 75.552 | 75.399 | -4.448 | 76.695 |
| test | Entrenamiento | MILL | todas | todos | 77950 | 31.97 | 27.85 | 28.01 | [30.5, 33.2] | [26.3, 29.3] | [26.7, 28.6] | 17.155 | 24.215 | 23.041 | 25.216 | 33.56 | 32.003 | 80.195 | 79.991 | 0.195 | 53.58 |
| test | Entrenamiento | todas | alta | todos | 66614 | 35.17 | 31.44 | 29.93 | [33.5, 36.9] | [29.7, 33.1] | [28.5, 30.8] | 20.029 | 28.194 | 25.635 | 30.894 | 41.126 | 36.582 | 77.542 | 77.674 | -2.458 | 58.512 |
| test | Entrenamiento | todas | baja | todos | 68135 | 37.28 | 33.86 | 33.31 | [36.0, 38.5] | [32.7, 35.0] | [31.8, 33.7] | 17.65 | 24.7 | 23.808 | 28.142 | 37.344 | 35.699 | 78.852 | 78.635 | -1.148 | 53.373 |
| test | Entrenamiento | todas | moderada | todos | 70584 | 34.32 | 28.88 | 29.75 | [32.8, 35.9] | [27.5, 30.5] | [27.7, 29.7] | 19.318 | 27.586 | 25.714 | 29.412 | 38.789 | 36.604 | 77.519 | 77.375 | -2.481 | 56.172 |
| test | Entrenamiento | todas | todas | calma | 200885 | 36.18 | 32 | 31.3 | [35.4, 37.0] | [31.1, 32.8] | [30.1, 31.3] | 18.696 | 26.39 | 24.821 | 29.294 | 38.811 | 36.13 | 78.433 | 78.077 | -1.567 | 55.975 |
| test | Entrenamiento | todas | todas | tormenta | 4448 | 13.31 | 14.1 | 12.15 | [7.9, 18.8] | [8.6, 19.2] | [8.1, 15.7] | 32.497 | 43.282 | 36.109 | 37.485 | 50.388 | 41.102 | 56.992 | 61.608 | -23.008 | 57.24 |
| test | Zero-shot | todas | todas | todos | 137926 | 22.76 | 18.31 | 19.22 | [21.5, 24.0] | [17.2, 19.5] | [18.0, 19.7] | 17.454 | 23.83 | 22.997 | 22.598 | 29.172 | 28.468 | 77.947 | 77.972 | -2.053 | 51.659 |
| test | Zero-shot | EGLI | todas | todos | 63642 | 21.75 | 19.1 | 19.74 | [20.4, 23.0] | [17.8, 20.4] | [17.7, 19.7] | 18.68 | 25.325 | 24.296 | 23.872 | 31.305 | 30.271 | 75.802 | 76.005 | -4.198 | 52.476 |
| test | Zero-shot | PRUH | todas | todos | 74284 | 23.73 | 17.42 | 18.7 | [22.0, 25.5] | [15.8, 19.0] | [17.7, 20.0] | 16.402 | 22.471 | 21.859 | 21.506 | 27.211 | 26.887 | 79.784 | 79.697 | -0.216 | 50.959 |
| test | Zero-shot | todas | alta | todos | 38349 | 16.34 | 10.72 | 12.13 | [13.8, 19.0] | [8.7, 12.9] | [10.6, 13.7] | 17.609 | 23.836 | 22.891 | 21.049 | 26.697 | 26.051 | 79.47 | 79.463 | -0.53 | 54.322 |
| test | Zero-shot | todas | baja | todos | 44138 | 26.73 | 23.51 | 24.6 | [25.0, 28.3] | [21.8, 25.0] | [21.8, 24.5] | 18.116 | 25.03 | 24.307 | 24.726 | 32.723 | 32.236 | 77.568 | 77.714 | -2.432 | 51.588 |
| test | Zero-shot | todas | moderada | todos | 55439 | 23.46 | 17.83 | 18.43 | [21.5, 25.4] | [16.0, 19.7] | [17.3, 19.9] | 16.819 | 22.825 | 21.908 | 21.975 | 27.778 | 26.859 | 77.195 | 77.121 | -2.805 | 49.873 |
| test | Zero-shot | todas | todas | calma | 135105 | 23.47 | 19.22 | 19.58 | [22.2, 24.6] | [18.1, 20.3] | [18.4, 20.0] | 17.165 | 23.363 | 22.766 | 22.43 | 28.922 | 28.308 | 78.426 | 78.207 | -1.574 | 51.646 |
| test | Zero-shot | todas | todas | tormenta | 2821 | -2.02 | -2.5 | -2.37 | [-6.8, 2.8] | [-6.5, 1.6] | [-6.9, 0.6] | 31.27 | 40.29 | 34.585 | 30.651 | 39.309 | 33.783 | 54.981 | 58.51 | -25.019 | 52.287 |
| test_futuro | Entrenamiento | todas | todas | todos | 104228 | 32.75 | 24.12 | 26.28 | [31.3, 34.1] | [22.7, 25.5] | [22.8, 24.7] | 18.993 | 27.213 | 25.558 | 28.242 | 35.862 | 34.669 | 77.927 | 77.556 | -2.073 | 55.673 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43734 | 35.67 | 25.54 | 28.81 | [34.2, 37.2] | [23.9, 27.1] | [23.6, 25.8] | 17.587 | 25.126 | 23.529 | 27.339 | 33.742 | 33.051 | 75.356 | 75.386 | -4.644 | 47.521 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11759 | 35.25 | 27.87 | 29.12 | [32.2, 37.8] | [24.3, 31.0] | [23.4, 29.2] | 26.126 | 36.566 | 35.477 | 40.346 | 50.691 | 50.05 | 72.846 | 72.396 | -7.154 | 68.833 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48735 | 29.08 | 20.85 | 22.4 | [26.9, 31.1] | [19.0, 22.8] | [20.5, 22.9] | 18.534 | 26.355 | 25.102 | 26.132 | 33.299 | 32.349 | 81.461 | 81.199 | 1.461 | 59.814 |
| test_futuro | Entrenamiento | todas | alta | todos | 104228 | 32.75 | 24.12 | 26.28 | [31.3, 34.1] | [22.7, 25.5] | [22.8, 24.7] | 18.993 | 27.213 | 25.558 | 28.242 | 35.862 | 34.669 | 77.927 | 77.556 | -2.073 | 55.673 |
| test_futuro | Entrenamiento | todas | todas | calma | 100079 | 34.29 | 26.18 | 27.39 | [33.0, 35.6] | [24.9, 27.5] | [23.9, 26.0] | 18.296 | 25.971 | 24.856 | 27.844 | 35.181 | 34.23 | 78.979 | 78.187 | -1.021 | 55.658 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4149 | 5.42 | 2.48 | 4.67 | [0.8, 10.4] | [-1.3, 6.2] | [1.4, 7.3] | 35.791 | 48.309 | 43.408 | 37.841 | 49.536 | 45.535 | 52.567 | 54.461 | -27.433 | 56.039 |
| test_futuro | Zero-shot | todas | todas | todos | 104335 | 17.54 | 11.95 | 13.43 | [15.7, 19.4] | [10.4, 13.5] | [13.4, 15.4] | 19.151 | 26.048 | 24.84 | 23.224 | 29.583 | 28.694 | 79.039 | 79.148 | -0.961 | 58.708 |
| test_futuro | Zero-shot | EGLI | todas | todos | 43994 | 27.31 | 20.51 | 22.04 | [25.3, 29.3] | [18.7, 22.2] | [22.7, 25.3] | 18.054 | 24.549 | 23.458 | 24.837 | 30.882 | 30.09 | 80.911 | 81 | 0.911 | 58.271 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60341 | 9.51 | 5.28 | 5.39 | [7.2, 11.6] | [3.3, 7.2] | [4.1, 6.7] | 19.951 | 27.088 | 26.02 | 22.047 | 28.598 | 27.504 | 77.674 | 77.566 | -2.326 | 59.026 |
| test_futuro | Zero-shot | todas | alta | todos | 104335 | 17.54 | 11.95 | 13.43 | [15.8, 19.4] | [10.5, 13.6] | [13.2, 15.3] | 19.151 | 26.048 | 24.84 | 23.224 | 29.583 | 28.694 | 79.039 | 79.148 | -0.961 | 58.708 |
| test_futuro | Zero-shot | todas | todas | calma | 100383 | 18.58 | 13.31 | 14.16 | [16.7, 20.3] | [11.7, 14.8] | [13.8, 16.0] | 18.548 | 24.949 | 24.286 | 22.782 | 28.78 | 28.293 | 79.957 | 79.693 | -0.043 | 58.654 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3952 | -0.07 | -0.88 | 1.62 | [-6.0, 4.0] | [-6.0, 2.6] | [-2.3, 5.4] | 34.477 | 45.841 | 36.691 | 34.453 | 45.441 | 37.295 | 55.719 | 59.893 | -24.281 | 60.089 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205333 | 18.995 | 26.869 | 77.969 | 77.89 | -2.031 | 56.002 |
| test | Entrenamiento | GRAH | todas | todos | 78094 | 15.919 | 22.359 | 77.272 | 77.56 | -2.728 | 45.36 |
| test | Entrenamiento | JICA | todas | todos | 49289 | 26.779 | 35.89 | 75.552 | 75.399 | -4.448 | 76.695 |
| test | Entrenamiento | MILL | todas | todos | 77950 | 17.155 | 24.215 | 80.195 | 79.991 | 0.195 | 53.58 |
| test | Entrenamiento | todas | alta | todos | 66614 | 20.029 | 28.194 | 77.542 | 77.674 | -2.458 | 58.512 |
| test | Entrenamiento | todas | baja | todos | 68135 | 17.65 | 24.7 | 78.852 | 78.635 | -1.148 | 53.373 |
| test | Entrenamiento | todas | moderada | todos | 70584 | 19.318 | 27.586 | 77.519 | 77.375 | -2.481 | 56.172 |
| test | Entrenamiento | todas | todas | calma | 200885 | 18.696 | 26.39 | 78.433 | 78.077 | -1.567 | 55.975 |
| test | Entrenamiento | todas | todas | tormenta | 4448 | 32.497 | 43.282 | 56.992 | 61.608 | -23.008 | 57.24 |
| test | Zero-shot | todas | todas | todos | 137926 | 17.454 | 23.83 | 77.947 | 77.972 | -2.053 | 51.659 |
| test | Zero-shot | EGLI | todas | todos | 63642 | 18.68 | 25.325 | 75.802 | 76.005 | -4.198 | 52.476 |
| test | Zero-shot | PRUH | todas | todos | 74284 | 16.402 | 22.471 | 79.784 | 79.697 | -0.216 | 50.959 |
| test | Zero-shot | todas | alta | todos | 38349 | 17.609 | 23.836 | 79.47 | 79.463 | -0.53 | 54.322 |
| test | Zero-shot | todas | baja | todos | 44138 | 18.116 | 25.03 | 77.568 | 77.714 | -2.432 | 51.588 |
| test | Zero-shot | todas | moderada | todos | 55439 | 16.819 | 22.825 | 77.195 | 77.121 | -2.805 | 49.873 |
| test | Zero-shot | todas | todas | calma | 135105 | 17.165 | 23.363 | 78.426 | 78.207 | -1.574 | 51.646 |
| test | Zero-shot | todas | todas | tormenta | 2821 | 31.27 | 40.29 | 54.981 | 58.51 | -25.019 | 52.287 |
| test_futuro | Entrenamiento | todas | todas | todos | 104228 | 18.993 | 27.213 | 77.927 | 77.556 | -2.073 | 55.673 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43734 | 17.587 | 25.126 | 75.356 | 75.386 | -4.644 | 47.521 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11759 | 26.126 | 36.566 | 72.846 | 72.396 | -7.154 | 68.833 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48735 | 18.534 | 26.355 | 81.461 | 81.199 | 1.461 | 59.814 |
| test_futuro | Entrenamiento | todas | alta | todos | 104228 | 18.993 | 27.213 | 77.927 | 77.556 | -2.073 | 55.673 |
| test_futuro | Entrenamiento | todas | todas | calma | 100079 | 18.296 | 25.971 | 78.979 | 78.187 | -1.021 | 55.658 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4149 | 35.791 | 48.309 | 52.567 | 54.461 | -27.433 | 56.039 |
| test_futuro | Zero-shot | todas | todas | todos | 104335 | 19.151 | 26.048 | 79.039 | 79.148 | -0.961 | 58.708 |
| test_futuro | Zero-shot | EGLI | todas | todos | 43994 | 18.054 | 24.549 | 80.911 | 81 | 0.911 | 58.271 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60341 | 19.951 | 27.088 | 77.674 | 77.566 | -2.326 | 59.026 |
| test_futuro | Zero-shot | todas | alta | todos | 104335 | 19.151 | 26.048 | 79.039 | 79.148 | -0.961 | 58.708 |
| test_futuro | Zero-shot | todas | todas | calma | 100383 | 18.548 | 24.949 | 79.957 | 79.693 | -0.043 | 58.654 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3952 | 34.477 | 45.841 | 55.719 | 59.893 | -24.281 | 60.089 |

Tiempo: 691 s.
