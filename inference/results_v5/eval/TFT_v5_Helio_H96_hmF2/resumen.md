# Evaluación TFT_v5_Helio_H96_hmF2 (checkpoint last-epoch=0.ckpt)

Contexto 288, horizonte 96, orígenes cada 96 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 186193 | 18.582 | 26.309 | 24.533 | -2.863 |
| test | Entrenamiento | Pers | 186193 | 46.516 | 60.627 | 55.892 | 5.373 |
| test | Entrenamiento | PersDiurna | 186193 | 23.618 | 33.477 | 31.505 | -0.087 |
| test | Entrenamiento | Clim | 186193 | 29.021 | 37.967 | 35.993 | -3.228 |
| test | Entrenamiento | IRI | 186193 | 29.256 | 38.761 | 35.922 | 13.529 |
| test | Entrenamiento | IRI81 | 186193 | 30.041 | 39.406 | 36.626 | 15.343 |
| test | Zero-shot | TFT | 124259 | 26.006 | 34.544 | 33.373 | -3.72 |
| test | Zero-shot | Pers | 124259 | 47.345 | 59.525 | 56.437 | 9.49 |
| test | Zero-shot | PersDiurna | 124259 | 20.555 | 28.507 | 27.7 | 0.061 |
| test | Zero-shot | Clim | 124259 | 24.588 | 31.346 | 30.234 | -4.248 |
| test | Zero-shot | IRI | 124259 | 22.32 | 28.699 | 28.153 | 8.542 |
| test | Zero-shot | IRI81 | 124259 | 23.164 | 29.421 | 28.92 | 10.059 |
| test_futuro | Entrenamiento | TFT | 83447 | 18.622 | 26.325 | 24.902 | -3.985 |
| test_futuro | Entrenamiento | Pers | 83447 | 44.709 | 57.835 | 53.479 | -9.316 |
| test_futuro | Entrenamiento | PersDiurna | 83447 | 23.121 | 32.701 | 31.242 | -0.138 |
| test_futuro | Entrenamiento | Clim | 83447 | 36.115 | 44.706 | 43.374 | -32.442 |
| test_futuro | Entrenamiento | IRI | 83447 | 27.959 | 35.491 | 34.485 | 14.06 |
| test_futuro | Entrenamiento | IRI81 | 83447 | 29.119 | 36.609 | 35.553 | 15.814 |
| test_futuro | Zero-shot | TFT | 98266 | 28.384 | 38.602 | 35.558 | -4.775 |
| test_futuro | Zero-shot | Pers | 98266 | 43.687 | 58.413 | 55.361 | -25.994 |
| test_futuro | Zero-shot | PersDiurna | 98266 | 21.843 | 30.379 | 28.881 | 0.023 |
| test_futuro | Zero-shot | Clim | 98266 | 38.497 | 45.849 | 42.817 | -36.231 |
| test_futuro | Zero-shot | IRI | 98266 | 23.12 | 29.407 | 28.624 | 8.647 |
| test_futuro | Zero-shot | IRI81 | 98266 | 24.207 | 30.44 | 29.684 | 10.434 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205333 | 36.11 | 31.74 | 31.6 | [35.3, 36.9] | [30.9, 32.6] | [30.3, 31.4] | 18.828 | 26.689 | 24.83 | 29.471 | 39.098 | 36.301 | 81.058 | 80.958 | 1.058 | 59.316 |
| test | Entrenamiento | GRAH | todas | todos | 78094 | 38.11 | 30.7 | 31.65 | [36.8, 39.3] | [29.3, 32.1] | [30.0, 31.8] | 15.778 | 22.111 | 21.022 | 25.492 | 31.906 | 30.758 | 81.04 | 81.244 | 1.04 | 49.324 |
| test | Entrenamiento | JICA | todas | todos | 49289 | 37.73 | 34.69 | 34.35 | [36.5, 38.9] | [33.5, 35.9] | [32.0, 34.2] | 26.47 | 35.615 | 33.974 | 42.506 | 54.536 | 51.752 | 78.253 | 78.164 | -1.747 | 80.329 |
| test | Entrenamiento | MILL | todas | todos | 77950 | 32.38 | 27.97 | 28.47 | [30.9, 33.6] | [26.3, 29.5] | [27.1, 29.0] | 17.052 | 24.175 | 22.893 | 25.216 | 33.56 | 32.003 | 82.849 | 82.56 | 2.849 | 56.039 |
| test | Entrenamiento | todas | alta | todos | 66614 | 35.12 | 31.31 | 30.16 | [33.4, 36.8] | [29.5, 33.0] | [28.7, 30.9] | 20.043 | 28.25 | 25.548 | 30.894 | 41.126 | 36.582 | 80.956 | 81.029 | 0.956 | 62.876 |
| test | Entrenamiento | todas | baja | todos | 68135 | 37.69 | 34.41 | 33.79 | [36.6, 38.8] | [33.3, 35.5] | [32.2, 34.0] | 17.536 | 24.495 | 23.635 | 28.142 | 37.344 | 35.699 | 80.703 | 80.522 | 0.703 | 54.748 |
| test | Entrenamiento | todas | moderada | todos | 70584 | 35.64 | 29.88 | 30.98 | [34.1, 37.1] | [28.5, 31.4] | [28.7, 30.8] | 18.929 | 27.198 | 25.262 | 29.412 | 38.789 | 36.604 | 81.496 | 81.318 | 1.496 | 60.365 |
| test | Entrenamiento | todas | todas | calma | 200885 | 36.75 | 32.5 | 31.98 | [36.0, 37.5] | [31.6, 33.3] | [30.7, 31.8] | 18.529 | 26.196 | 24.574 | 29.294 | 38.811 | 36.13 | 81.548 | 81.195 | 1.548 | 59.287 |
| test | Entrenamiento | todas | todas | tormenta | 4448 | 13.7 | 13.74 | 13.11 | [8.1, 19.1] | [7.8, 19.4] | [9.3, 16.5] | 32.349 | 43.465 | 35.714 | 37.485 | 50.388 | 41.102 | 58.903 | 63.624 | -21.097 | 60.617 |
| test | Zero-shot | todas | todas | todos | 137926 | -16.16 | -19.46 | -18.46 | [-18.0, -14.3] | [-21.2, -17.7] | [-18.9, -16.3] | 26.249 | 34.848 | 33.723 | 22.598 | 29.172 | 28.468 | 61.303 | 61.534 | -18.697 | 54.134 |
| test | Zero-shot | EGLI | todas | todos | 63642 | 12.47 | 8.82 | 8.98 | [11.1, 13.9] | [7.4, 10.3] | [7.4, 9.7] | 20.895 | 28.544 | 27.551 | 23.872 | 31.305 | 30.271 | 74.116 | 74.289 | -5.884 | 56.15 |
| test | Zero-shot | PRUH | todas | todos | 74284 | -43.38 | -45 | -45.57 | [-46.1, -40.7] | [-47.3, -42.6] | [-45.8, -42.0] | 30.836 | 39.455 | 39.138 | 21.506 | 27.211 | 26.887 | 50.326 | 50.345 | -29.674 | 52.406 |
| test | Zero-shot | todas | alta | todos | 38349 | -21.37 | -29.6 | -25.95 | [-25.1, -17.8] | [-32.6, -26.5] | [-28.4, -23.4] | 25.547 | 34.599 | 32.812 | 21.049 | 26.697 | 26.051 | 66.135 | 66.69 | -13.865 | 58.413 |
| test | Zero-shot | todas | baja | todos | 44138 | -13.12 | -11.75 | -11.24 | [-15.5, -10.7] | [-14.1, -9.5] | [-12.8, -8.9] | 27.97 | 36.568 | 35.86 | 24.726 | 32.723 | 32.236 | 56.951 | 57.417 | -23.049 | 53.131 |
| test | Zero-shot | todas | moderada | todos | 55439 | -15.43 | -20.94 | -20.92 | [-18.7, -12.6] | [-24.0, -18.3] | [-21.8, -17.5] | 25.365 | 33.594 | 32.478 | 21.975 | 27.778 | 26.859 | 61.426 | 61.474 | -18.574 | 51.972 |
| test | Zero-shot | todas | todas | calma | 135105 | -15.97 | -19.31 | -18.48 | [-17.8, -14.2] | [-21.1, -17.6] | [-19.0, -16.3] | 26.012 | 34.507 | 33.54 | 22.43 | 28.922 | 28.308 | 61.577 | 61.616 | -18.423 | 54.095 |
| test | Zero-shot | todas | todas | tormenta | 2821 | -22.68 | -23.26 | -20.74 | [-31.1, -15.4] | [-31.7, -15.9] | [-28.3, -15.4] | 37.605 | 48.451 | 40.788 | 30.651 | 39.309 | 33.783 | 48.174 | 52.325 | -31.826 | 55.986 |
| test_futuro | Entrenamiento | todas | todas | todos | 104228 | 32.29 | 24.33 | 26.19 | [30.9, 33.7] | [23.0, 25.7] | [23.0, 24.8] | 19.122 | 27.137 | 25.589 | 28.242 | 35.862 | 34.669 | 78.978 | 78.333 | -1.022 | 57.549 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43734 | 35.33 | 26.02 | 28.82 | [33.9, 36.8] | [24.5, 27.5] | [23.7, 25.7] | 17.68 | 24.962 | 23.526 | 27.339 | 33.742 | 33.051 | 75.813 | 75.217 | -4.187 | 48.952 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11759 | 36.71 | 30.55 | 31.31 | [34.0, 39.2] | [27.4, 33.3] | [26.2, 31.5] | 25.536 | 35.206 | 34.377 | 40.346 | 50.691 | 50.05 | 75.627 | 75.251 | -4.373 | 71.841 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48735 | 27.8 | 19.6 | 21.28 | [25.7, 29.9] | [17.7, 21.6] | [19.5, 22.2] | 18.869 | 26.772 | 25.465 | 26.132 | 33.299 | 32.349 | 82.626 | 82.43 | 2.626 | 61.814 |
| test_futuro | Entrenamiento | todas | alta | todos | 104228 | 32.29 | 24.33 | 26.19 | [30.9, 33.7] | [22.9, 25.8] | [22.9, 24.8] | 19.122 | 27.137 | 25.589 | 28.242 | 35.862 | 34.669 | 78.978 | 78.333 | -1.022 | 57.549 |
| test_futuro | Entrenamiento | todas | todas | calma | 100079 | 33.79 | 26.33 | 27.22 | [32.5, 35.0] | [25.0, 27.6] | [24.0, 26.0] | 18.437 | 25.919 | 24.911 | 27.844 | 35.181 | 34.23 | 80.096 | 78.963 | 0.096 | 57.569 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4149 | 5.77 | 3.28 | 5.1 | [0.9, 10.8] | [-0.9, 7.2] | [2.0, 8.0] | 35.658 | 47.911 | 43.214 | 37.841 | 49.536 | 45.535 | 52.013 | 53.15 | -27.987 | 57.045 |
| test_futuro | Zero-shot | todas | todas | todos | 104335 | -21.93 | -30.09 | -25.17 | [-24.5, -19.7] | [-32.4, -28.0] | [-25.6, -22.8] | 28.316 | 38.484 | 35.917 | 23.224 | 29.583 | 28.694 | 62.083 | 63.291 | -17.917 | 58.763 |
| test_futuro | Zero-shot | EGLI | todas | todos | 43994 | 17.52 | 6.68 | 8.43 | [15.4, 19.6] | [4.6, 8.6] | [10.9, 14.0] | 20.487 | 28.821 | 27.554 | 24.837 | 30.882 | 30.09 | 79.068 | 79.254 | -0.932 | 61.76 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60341 | -54.32 | -54.62 | -56.54 | [-57.8, -51.0] | [-57.7, -51.6] | [-60.1, -55.7] | 34.024 | 44.218 | 43.053 | 22.047 | 28.598 | 27.504 | 49.699 | 49.668 | -30.301 | 56.578 |
| test_futuro | Zero-shot | todas | alta | todos | 104335 | -21.93 | -30.09 | -25.17 | [-24.3, -19.5] | [-32.3, -27.9] | [-25.7, -22.7] | 28.316 | 38.484 | 35.917 | 23.224 | 29.583 | 28.694 | 62.083 | 63.291 | -17.917 | 58.763 |
| test_futuro | Zero-shot | todas | todas | calma | 100383 | -21.37 | -30.11 | -25.29 | [-23.9, -19.0] | [-32.3, -27.8] | [-25.8, -22.6] | 27.649 | 37.445 | 35.449 | 22.782 | 28.78 | 28.293 | 62.874 | 63.765 | -17.126 | 58.766 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3952 | -31.36 | -29.92 | -26.89 | [-40.7, -24.4] | [-38.7, -24.1] | [-33.5, -21.3] | 45.258 | 59.039 | 47.322 | 34.453 | 45.441 | 37.295 | 41.979 | 46.971 | -38.021 | 58.689 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205333 | 18.828 | 26.689 | 81.058 | 80.958 | 1.058 | 59.316 |
| test | Entrenamiento | GRAH | todas | todos | 78094 | 15.778 | 22.111 | 81.04 | 81.244 | 1.04 | 49.324 |
| test | Entrenamiento | JICA | todas | todos | 49289 | 26.47 | 35.615 | 78.253 | 78.164 | -1.747 | 80.329 |
| test | Entrenamiento | MILL | todas | todos | 77950 | 17.052 | 24.175 | 82.849 | 82.56 | 2.849 | 56.039 |
| test | Entrenamiento | todas | alta | todos | 66614 | 20.043 | 28.25 | 80.956 | 81.029 | 0.956 | 62.876 |
| test | Entrenamiento | todas | baja | todos | 68135 | 17.536 | 24.495 | 80.703 | 80.522 | 0.703 | 54.748 |
| test | Entrenamiento | todas | moderada | todos | 70584 | 18.929 | 27.198 | 81.496 | 81.318 | 1.496 | 60.365 |
| test | Entrenamiento | todas | todas | calma | 200885 | 18.529 | 26.196 | 81.548 | 81.195 | 1.548 | 59.287 |
| test | Entrenamiento | todas | todas | tormenta | 4448 | 32.349 | 43.465 | 58.903 | 63.624 | -21.097 | 60.617 |
| test | Zero-shot | todas | todas | todos | 137926 | 26.249 | 34.848 | 61.303 | 61.534 | -18.697 | 54.134 |
| test | Zero-shot | EGLI | todas | todos | 63642 | 20.895 | 28.544 | 74.116 | 74.289 | -5.884 | 56.15 |
| test | Zero-shot | PRUH | todas | todos | 74284 | 30.836 | 39.455 | 50.326 | 50.345 | -29.674 | 52.406 |
| test | Zero-shot | todas | alta | todos | 38349 | 25.547 | 34.599 | 66.135 | 66.69 | -13.865 | 58.413 |
| test | Zero-shot | todas | baja | todos | 44138 | 27.97 | 36.568 | 56.951 | 57.417 | -23.049 | 53.131 |
| test | Zero-shot | todas | moderada | todos | 55439 | 25.365 | 33.594 | 61.426 | 61.474 | -18.574 | 51.972 |
| test | Zero-shot | todas | todas | calma | 135105 | 26.012 | 34.507 | 61.577 | 61.616 | -18.423 | 54.095 |
| test | Zero-shot | todas | todas | tormenta | 2821 | 37.605 | 48.451 | 48.174 | 52.325 | -31.826 | 55.986 |
| test_futuro | Entrenamiento | todas | todas | todos | 104228 | 19.122 | 27.137 | 78.978 | 78.333 | -1.022 | 57.549 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43734 | 17.68 | 24.962 | 75.813 | 75.217 | -4.187 | 48.952 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11759 | 25.536 | 35.206 | 75.627 | 75.251 | -4.373 | 71.841 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48735 | 18.869 | 26.772 | 82.626 | 82.43 | 2.626 | 61.814 |
| test_futuro | Entrenamiento | todas | alta | todos | 104228 | 19.122 | 27.137 | 78.978 | 78.333 | -1.022 | 57.549 |
| test_futuro | Entrenamiento | todas | todas | calma | 100079 | 18.437 | 25.919 | 80.096 | 78.963 | 0.096 | 57.569 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4149 | 35.658 | 47.911 | 52.013 | 53.15 | -27.987 | 57.045 |
| test_futuro | Zero-shot | todas | todas | todos | 104335 | 28.316 | 38.484 | 62.083 | 63.291 | -17.917 | 58.763 |
| test_futuro | Zero-shot | EGLI | todas | todos | 43994 | 20.487 | 28.821 | 79.068 | 79.254 | -0.932 | 61.76 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60341 | 34.024 | 44.218 | 49.699 | 49.668 | -30.301 | 56.578 |
| test_futuro | Zero-shot | todas | alta | todos | 104335 | 28.316 | 38.484 | 62.083 | 63.291 | -17.917 | 58.763 |
| test_futuro | Zero-shot | todas | todas | calma | 100383 | 27.649 | 37.445 | 62.874 | 63.765 | -17.126 | 58.766 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3952 | 45.258 | 59.039 | 41.979 | 46.971 | -38.021 | 58.689 |

Tiempo: 749 s.
