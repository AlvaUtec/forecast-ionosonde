# Evaluación TFT_v5_Helio_LST_hF2_cvA (checkpoint last-epoch=4.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['PRUH', 'EGLI', 'LUAL', 'HERM', 'PORT', 'FORT', 'GUAM', 'CHIL', 'MOSC', 'LOUI', 'LEAR', 'CACH', 'ASCE', 'BOA_', 'GRAH', 'JEJU', 'JICA', 'KWAJ', 'MADI', 'MILL', 'NICO'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 587352 | 21.935 | 36.165 | 30.529 | -2.999 |
| test | Entrenamiento | Pers | 587352 | 40.194 | 57.909 | 49.292 | 0.202 |
| test | Entrenamiento | PersDiurna | 587352 | 30.426 | 48.088 | 41.929 | 0.058 |
| test | Entrenamiento | Clim | 587352 | 26.909 | 39.416 | 34.42 | -0.289 |
| test | Zero-shot | TFT | 300054 | 23.944 | 39.2 | 33.297 | -5.378 |
| test | Zero-shot | Pers | 300054 | 41.46 | 59.632 | 50.874 | 0.887 |
| test | Zero-shot | PersDiurna | 300054 | 30.409 | 47.859 | 42.29 | -0.139 |
| test | Zero-shot | Clim | 300054 | 27.522 | 40.871 | 36.273 | -0.789 |
| test_futuro | Entrenamiento | TFT | 305251 | 22.173 | 35.969 | 29.892 | -2.938 |
| test_futuro | Entrenamiento | Pers | 305251 | 41.073 | 59.053 | 49.082 | 0.304 |
| test_futuro | Entrenamiento | PersDiurna | 305251 | 30.068 | 47.175 | 40.247 | -0.081 |
| test_futuro | Entrenamiento | Clim | 305251 | 30.651 | 44.704 | 37.663 | -13.747 |
| test_futuro | Zero-shot | TFT | 171739 | 22.378 | 36.167 | 29.983 | -4.704 |
| test_futuro | Zero-shot | Pers | 171739 | 39.238 | 55.664 | 47.832 | -1.261 |
| test_futuro | Zero-shot | PersDiurna | 171739 | 28.56 | 44.466 | 38.621 | 0.071 |
| test_futuro | Zero-shot | Clim | 171739 | 24.657 | 37.113 | 31.863 | -7.149 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 649307 | 22.395 | 36.965 | 79.024 | 78.503 | -0.976 | 68.935 |
| test | Entrenamiento | ASCE | todas | todos | 44084 | 23.517 | 38.492 | 78.693 | 78.333 | -1.307 | 71.341 |
| test | Entrenamiento | BOA_ | todas | todos | 26133 | 29.638 | 51.537 | 76.884 | 75.696 | -3.116 | 90.016 |
| test | Entrenamiento | CACH | todas | todos | 43751 | 24.032 | 38.485 | 79.102 | 78.884 | -0.898 | 74.244 |
| test | Entrenamiento | CHIL | todas | todos | 75596 | 15.638 | 24.436 | 80.373 | 80.104 | 0.373 | 48.989 |
| test | Entrenamiento | EGLI | todas | todos | 63842 | 19.029 | 31.521 | 78.809 | 78.434 | -1.191 | 58.742 |
| test | Entrenamiento | FORT | todas | todos | 43564 | 26.232 | 42.56 | 78.581 | 78.144 | -1.419 | 79.33 |
| test | Entrenamiento | GUAM | todas | todos | 33933 | 29.066 | 48.932 | 75.903 | 74.77 | -4.097 | 83.843 |
| test | Entrenamiento | HERM | todas | todos | 63016 | 21.54 | 33.954 | 80.756 | 80.521 | 0.756 | 68.426 |
| test | Entrenamiento | LEAR | todas | todos | 51508 | 23.645 | 35.661 | 77.976 | 77.531 | -2.024 | 71.755 |
| test | Entrenamiento | LOUI | todas | todos | 24275 | 21.232 | 34.221 | 77.549 | 77.027 | -2.451 | 67.726 |
| test | Entrenamiento | LUAL | todas | todos | 18575 | 36.806 | 57.426 | 78.401 | 77.721 | -1.599 | 110.31 |
| test | Entrenamiento | MOSC | todas | todos | 51592 | 19.434 | 33.162 | 79.85 | 78.867 | -0.15 | 60.998 |
| test | Entrenamiento | PORT | todas | todos | 34420 | 25.799 | 38.055 | 78.791 | 78.501 | -1.209 | 78.28 |
| test | Entrenamiento | PRUH | todas | todos | 75018 | 19.826 | 33.569 | 79.849 | 79.502 | -0.151 | 62.88 |
| test | Entrenamiento | todas | alta | todos | 199252 | 22.855 | 36.85 | 78.356 | 78.116 | -1.644 | 69.402 |
| test | Entrenamiento | todas | baja | todos | 216311 | 24.591 | 41.484 | 78.571 | 77.857 | -1.429 | 74.959 |
| test | Entrenamiento | todas | moderada | todos | 233744 | 19.97 | 32.335 | 80.014 | 79.518 | 0.014 | 62.961 |
| test | Entrenamiento | todas | todas | calma | 635522 | 22.269 | 36.856 | 79.245 | 78.681 | -0.755 | 68.918 |
| test | Entrenamiento | todas | todas | tormenta | 13785 | 28.172 | 41.663 | 68.843 | 69.413 | -11.157 | 69.684 |
| test | Zero-shot | todas | todas | todos | 332770 | 24.674 | 41.202 | 73.531 | 73.16 | -6.469 | 66.407 |
| test | Zero-shot | GRAH | todas | todos | 79224 | 20.28 | 32.776 | 79.111 | 78.362 | -0.889 | 63.521 |
| test | Zero-shot | JEJU | todas | todos | 40310 | 25.305 | 38.409 | 64.014 | 63.786 | -15.986 | 61.046 |
| test | Zero-shot | JICA | todas | todos | 50934 | 32.662 | 50.684 | 70.884 | 71.259 | -9.116 | 78.189 |
| test | Zero-shot | KWAJ | todas | todos | 28449 | 29.37 | 47.346 | 74.214 | 73.735 | -5.786 | 82.451 |
| test | Zero-shot | MADI | todas | todos | 19516 | 26.122 | 59.638 | 76.209 | 74.325 | -3.791 | 62.109 |
| test | Zero-shot | MILL | todas | todos | 79127 | 20.623 | 34.526 | 77.167 | 76.472 | -2.833 | 58.637 |
| test | Zero-shot | NICO | todas | todos | 35210 | 26.79 | 41.954 | 65.49 | 65.56 | -14.51 | 68.875 |
| test | Zero-shot | todas | alta | todos | 102773 | 24.676 | 39.551 | 72.101 | 72.28 | -7.899 | 63.978 |
| test | Zero-shot | todas | baja | todos | 110915 | 26.437 | 46.947 | 76.072 | 75.012 | -3.928 | 74.9 |
| test | Zero-shot | todas | moderada | todos | 119082 | 23.029 | 36.619 | 72.398 | 72.127 | -7.602 | 60.594 |
| test | Zero-shot | todas | todas | calma | 325379 | 24.535 | 41.051 | 73.728 | 73.291 | -6.272 | 66.43 |
| test | Zero-shot | todas | todas | tormenta | 7391 | 30.781 | 47.353 | 64.822 | 65.447 | -15.178 | 65.411 |
| test_futuro | Entrenamiento | todas | todas | todos | 333327 | 22.348 | 36.291 | 77.141 | 76.819 | -2.859 | 65.634 |
| test_futuro | Entrenamiento | ASCE | todas | todos | 39919 | 22.709 | 35.617 | 74.543 | 74.358 | -5.457 | 59.669 |
| test_futuro | Entrenamiento | BOA_ | todas | todos | 3285 | 20.675 | 34.962 | 80.609 | 80.567 | 0.609 | 65.656 |
| test_futuro | Entrenamiento | CACH | todas | todos | 54769 | 23.018 | 36.37 | 76.622 | 76.54 | -3.378 | 65.444 |
| test_futuro | Entrenamiento | CHIL | todas | todos | 5585 | 23.011 | 36.501 | 73.071 | 73.749 | -6.929 | 56.407 |
| test_futuro | Entrenamiento | EGLI | todas | todos | 44134 | 18.571 | 31.321 | 79.299 | 78.593 | -0.701 | 58.333 |
| test_futuro | Entrenamiento | FORT | todas | todos | 17815 | 20.384 | 32.196 | 79.512 | 79.394 | -0.488 | 65.288 |
| test_futuro | Entrenamiento | HERM | todas | todos | 23396 | 18.633 | 30.519 | 75.299 | 74.912 | -4.701 | 48.858 |
| test_futuro | Entrenamiento | LEAR | todas | todos | 29388 | 21.285 | 32.451 | 75.265 | 74.759 | -4.735 | 58.778 |
| test_futuro | Entrenamiento | LOUI | todas | todos | 2078 | 22.028 | 36.236 | 77.045 | 77.073 | -2.955 | 62.396 |
| test_futuro | Entrenamiento | LUAL | todas | todos | 51986 | 25.071 | 40.281 | 79.148 | 78.782 | -0.852 | 78.917 |
| test_futuro | Entrenamiento | PRUH | todas | todos | 60972 | 24.474 | 41.076 | 77.144 | 76.886 | -2.856 | 74.469 |
| test_futuro | Entrenamiento | todas | alta | todos | 333327 | 22.348 | 36.291 | 77.141 | 76.819 | -2.859 | 65.634 |
| test_futuro | Entrenamiento | todas | todas | calma | 320210 | 22.007 | 35.763 | 77.483 | 77.087 | -2.517 | 65.388 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 13117 | 30.664 | 47.378 | 68.804 | 69.86 | -11.196 | 71.641 |
| test_futuro | Zero-shot | todas | todas | todos | 201355 | 22.525 | 36.543 | 72.62 | 72.534 | -7.38 | 62.182 |
| test_futuro | Zero-shot | GRAH | todas | todos | 43810 | 19.532 | 34.061 | 77.61 | 77.38 | -2.39 | 54.433 |
| test_futuro | Zero-shot | JEJU | todas | todos | 53319 | 24.115 | 38.51 | 68.182 | 67.633 | -11.818 | 64.836 |
| test_futuro | Zero-shot | JICA | todas | todos | 11729 | 26.173 | 39.77 | 77.526 | 75.028 | -2.474 | 75.931 |
| test_futuro | Zero-shot | MILL | todas | todos | 48593 | 19.697 | 33.336 | 76.762 | 76.118 | -3.238 | 57.109 |
| test_futuro | Zero-shot | NICO | todas | todos | 43904 | 25.737 | 38.902 | 67.137 | 66.977 | -12.863 | 68.63 |
| test_futuro | Zero-shot | todas | alta | todos | 201355 | 22.525 | 36.543 | 72.62 | 72.534 | -7.38 | 62.182 |
| test_futuro | Zero-shot | todas | todas | calma | 193216 | 22.204 | 36.065 | 72.886 | 72.722 | -7.114 | 61.815 |
| test_futuro | Zero-shot | todas | todas | tormenta | 8139 | 30.152 | 46.473 | 66.323 | 64.763 | -13.677 | 70.879 |

Tiempo: 571 s.
