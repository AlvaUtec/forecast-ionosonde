# Evaluación TFT_v5_Helio_LST_hF2_cvC (checkpoint last-epoch=5.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'NICO', 'JEJU', 'GRAH', 'MADI', 'JICA', 'KWAJ', 'PRUH', 'EGLI', 'LUAL', 'HERM', 'PORT', 'FORT', 'GUAM', 'ASCE', 'BOA_', 'CACH', 'CHIL', 'LEAR', 'LOUI', 'MOSC'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 600362 | 22.388 | 37.016 | 31.435 | -2.466 |
| test | Entrenamiento | Pers | 600362 | 41.348 | 59.521 | 50.801 | 0.475 |
| test | Entrenamiento | PersDiurna | 600362 | 30.948 | 48.908 | 42.868 | 0.004 |
| test | Entrenamiento | Clim | 600362 | 27.763 | 41.08 | 35.971 | -1.091 |
| test | Zero-shot | TFT | 287044 | 21.922 | 35.54 | 30.215 | -2.712 |
| test | Zero-shot | Pers | 287044 | 39.105 | 56.296 | 47.712 | 0.348 |
| test | Zero-shot | PersDiurna | 287044 | 29.316 | 46.078 | 40.267 | -0.036 |
| test | Zero-shot | Clim | 287044 | 25.763 | 37.359 | 33.044 | 0.868 |
| test_futuro | Entrenamiento | TFT | 355448 | 21.303 | 35.204 | 29.028 | -2.535 |
| test_futuro | Entrenamiento | Pers | 355448 | 40.514 | 58.168 | 49.073 | 0.327 |
| test_futuro | Entrenamiento | PersDiurna | 355448 | 29.614 | 46.645 | 39.78 | 0.039 |
| test_futuro | Entrenamiento | Clim | 355448 | 26.529 | 39.901 | 33.711 | -9.219 |
| test_futuro | Zero-shot | TFT | 121542 | 24.787 | 37.597 | 32.074 | -4.042 |
| test_futuro | Zero-shot | Pers | 121542 | 40.116 | 56.932 | 47.111 | -1.975 |
| test_futuro | Zero-shot | PersDiurna | 121542 | 29.266 | 44.945 | 39.056 | -0.219 |
| test_futuro | Zero-shot | Clim | 121542 | 34.238 | 48.055 | 40.284 | -17.667 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 665138 | 22.978 | 38.3 | 78.415 | 77.95 | -1.585 | 70.119 |
| test | Entrenamiento | EGLI | todas | todos | 63842 | 18.965 | 31.743 | 80.196 | 79.905 | 0.196 | 61.499 |
| test | Entrenamiento | FORT | todas | todos | 43564 | 26.189 | 42.699 | 77.341 | 76.944 | -2.659 | 74.42 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 19.751 | 32.323 | 79.399 | 79.222 | -0.601 | 63.835 |
| test | Entrenamiento | GUAM | todas | todos | 33933 | 29.435 | 50.224 | 76.769 | 76.255 | -3.231 | 86.758 |
| test | Entrenamiento | HERM | todas | todos | 63016 | 21.474 | 34.199 | 80.042 | 79.796 | 0.042 | 67.683 |
| test | Entrenamiento | JEJU | todas | todos | 40310 | 22.558 | 34.981 | 78.514 | 77.956 | -1.486 | 71.212 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.04 | 41.683 | 74.002 | 73.872 | -5.998 | 68.63 |
| test | Entrenamiento | KWAJ | todas | todos | 28449 | 27.973 | 46.634 | 77.391 | 77.043 | -2.609 | 88.993 |
| test | Entrenamiento | LUAL | todas | todos | 18575 | 37.263 | 58.177 | 79.063 | 78.427 | -0.937 | 111.416 |
| test | Entrenamiento | MADI | todas | todos | 19516 | 24.621 | 50.136 | 76.532 | 75.249 | -3.468 | 64.712 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 19.531 | 33.277 | 77.66 | 77.353 | -2.34 | 59.052 |
| test | Entrenamiento | NICO | todas | todos | 35210 | 24.984 | 39.674 | 79.963 | 79.594 | -0.037 | 81.42 |
| test | Entrenamiento | PORT | todas | todos | 34420 | 25.747 | 38.191 | 77.362 | 77.028 | -2.638 | 75.191 |
| test | Entrenamiento | PRUH | todas | todos | 75018 | 19.993 | 33.658 | 80.079 | 79.742 | 0.079 | 64.603 |
| test | Entrenamiento | todas | alta | todos | 211272 | 23.38 | 37.548 | 77.747 | 77.592 | -2.253 | 71.247 |
| test | Entrenamiento | todas | baja | todos | 214901 | 25.594 | 44.293 | 78.25 | 77.541 | -1.75 | 77.278 |
| test | Entrenamiento | todas | moderada | todos | 238965 | 20.271 | 32.744 | 79.155 | 78.692 | -0.845 | 62.684 |
| test | Entrenamiento | todas | todas | calma | 650482 | 22.87 | 38.189 | 78.61 | 78.093 | -1.39 | 70.099 |
| test | Entrenamiento | todas | todas | tormenta | 14656 | 27.786 | 42.918 | 69.773 | 69.879 | -10.227 | 71.014 |
| test | Zero-shot | todas | todas | todos | 316939 | 22.426 | 36.308 | 76.943 | 76.584 | -3.057 | 67.682 |
| test | Zero-shot | ASCE | todas | todos | 44084 | 26.035 | 40.885 | 75.204 | 74.988 | -4.796 | 75.619 |
| test | Zero-shot | BOA_ | todas | todos | 26133 | 31.787 | 53.079 | 73.895 | 73.087 | -6.105 | 93.841 |
| test | Zero-shot | CACH | todas | todos | 43751 | 25.608 | 39.252 | 72.318 | 72.047 | -7.682 | 68.175 |
| test | Zero-shot | CHIL | todas | todos | 75596 | 15.977 | 24.925 | 79.252 | 78.954 | -0.748 | 50.46 |
| test | Zero-shot | LEAR | todas | todos | 51508 | 24.307 | 36.728 | 74.887 | 74.575 | -5.113 | 70.225 |
| test | Zero-shot | LOUI | todas | todos | 24275 | 21.148 | 34.38 | 78.809 | 78.237 | -1.191 | 69.079 |
| test | Zero-shot | MOSC | todas | todos | 51592 | 20.075 | 33.514 | 81.685 | 80.845 | 1.685 | 69.271 |
| test | Zero-shot | todas | alta | todos | 90753 | 21.325 | 34.416 | 75.68 | 75.622 | -4.32 | 62.068 |
| test | Zero-shot | todas | baja | todos | 112325 | 24.575 | 39.744 | 78 | 77.401 | -2 | 77.921 |
| test | Zero-shot | todas | moderada | todos | 113861 | 21.183 | 34.162 | 76.906 | 76.554 | -3.094 | 62.057 |
| test | Zero-shot | todas | todas | calma | 310419 | 22.285 | 36.173 | 77.146 | 76.748 | -2.854 | 67.618 |
| test | Zero-shot | todas | todas | tormenta | 6520 | 29.122 | 42.233 | 67.255 | 68.277 | -12.745 | 70.748 |
| test_futuro | Entrenamiento | todas | todas | todos | 399658 | 21.469 | 35.521 | 78.602 | 78.179 | -1.398 | 66.659 |
| test_futuro | Entrenamiento | EGLI | todas | todos | 44134 | 18.678 | 31.398 | 79.789 | 79.084 | -0.211 | 59.633 |
| test_futuro | Entrenamiento | FORT | todas | todos | 17815 | 20.495 | 32.82 | 76.217 | 76.286 | -3.783 | 58.197 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.382 | 35.485 | 78.806 | 78.43 | -1.194 | 56.938 |
| test_futuro | Entrenamiento | HERM | todas | todos | 23396 | 18.86 | 31.127 | 79.834 | 79.046 | -0.166 | 57.354 |
| test_futuro | Entrenamiento | JEJU | todas | todos | 53319 | 21.059 | 33.415 | 80.89 | 80.24 | 0.89 | 70.457 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.031 | 34.91 | 70.952 | 69.851 | -9.048 | 52.802 |
| test_futuro | Entrenamiento | LUAL | todas | todos | 51986 | 25.437 | 41.03 | 79.952 | 79.664 | -0.048 | 81.218 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 18.946 | 32.368 | 76.863 | 76.749 | -3.137 | 56.59 |
| test_futuro | Entrenamiento | NICO | todas | todos | 43904 | 22.909 | 34.419 | 78.849 | 78.578 | -1.151 | 73.67 |
| test_futuro | Entrenamiento | PRUH | todas | todos | 60972 | 24.115 | 40.389 | 77.35 | 77.127 | -2.65 | 74.677 |
| test_futuro | Entrenamiento | todas | alta | todos | 399658 | 21.469 | 35.521 | 78.602 | 78.179 | -1.398 | 66.659 |
| test_futuro | Entrenamiento | todas | todas | calma | 383613 | 21.084 | 34.893 | 79.005 | 78.478 | -0.995 | 66.289 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 16045 | 30.674 | 48.145 | 68.987 | 68.934 | -11.013 | 75.493 |
| test_futuro | Zero-shot | todas | todas | todos | 135024 | 24.919 | 38.025 | 71.643 | 71.561 | -8.357 | 65.187 |
| test_futuro | Zero-shot | ASCE | todas | todos | 39919 | 26.618 | 39.405 | 70.751 | 70.661 | -9.249 | 69.692 |
| test_futuro | Zero-shot | BOA_ | todas | todos | 3285 | 24.323 | 39.536 | 76.834 | 76.94 | -3.166 | 63.664 |
| test_futuro | Zero-shot | CACH | todas | todos | 54769 | 24.625 | 37.739 | 71.444 | 71.26 | -8.556 | 64.542 |
| test_futuro | Zero-shot | CHIL | todas | todos | 5585 | 23.301 | 36.872 | 74.915 | 75.378 | -5.085 | 62.113 |
| test_futuro | Zero-shot | LEAR | todas | todos | 29388 | 23.436 | 35.979 | 71.665 | 71.381 | -8.335 | 61.035 |
| test_futuro | Zero-shot | LOUI | todas | todos | 2078 | 26.303 | 46.396 | 76.708 | 76.738 | -3.292 | 65.021 |
| test_futuro | Zero-shot | todas | alta | todos | 135024 | 24.919 | 38.025 | 71.643 | 71.561 | -8.357 | 65.187 |
| test_futuro | Zero-shot | todas | todas | calma | 129813 | 24.717 | 37.719 | 71.887 | 71.829 | -8.113 | 65.062 |
| test_futuro | Zero-shot | todas | todas | tormenta | 5211 | 29.967 | 44.986 | 65.554 | 65.71 | -14.446 | 68.294 |

Tiempo: 570 s.
