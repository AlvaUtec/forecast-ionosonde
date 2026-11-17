# Evaluación TFT_v5_Base_hF2 (checkpoint last-epoch=3.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'ASCE', 'BOA_', 'CACH', 'CHIL', 'EGLI', 'FORT', 'GUAM', 'HERM', 'JEJU', 'KWAJ', 'LEAR', 'LOUI', 'LUAL', 'MADI', 'MOSC', 'NICO', 'PORT', 'PRUH'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.388 | 34.832 | 29.54 | -2.288 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 697656 | 33.718 | 47.595 | 42.584 | -0.966 |
| test | Zero-shot | Pers | 697656 | 40.465 | 58.352 | 49.775 | 0.189 |
| test | Zero-shot | PersDiurna | 697656 | 30.861 | 48.66 | 42.637 | 0.022 |
| test | Zero-shot | Clim | 697656 | 27.051 | 39.919 | 35.045 | -0.184 |
| test_futuro | Entrenamiento | TFT | 83344 | 20.092 | 33.934 | 27.323 | -2.359 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 393646 | 35.698 | 50.724 | 44.611 | -4.924 |
| test_futuro | Zero-shot | Pers | 393646 | 40.903 | 58.431 | 49.135 | -0.36 |
| test_futuro | Zero-shot | PersDiurna | 393646 | 30.005 | 46.625 | 40.364 | -0.056 |
| test_futuro | Zero-shot | Clim | 393646 | 29.614 | 43.125 | 36.681 | -12.186 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.875 | 35.822 | 73.938 | 73.697 | -6.062 | 59.416 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.244 | 32.924 | 75.174 | 75.213 | -4.826 | 57.905 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 27.009 | 42.82 | 67.505 | 67.483 | -12.495 | 62.013 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.204 | 33.592 | 76.841 | 76.321 | -3.159 | 59.257 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.883 | 35.424 | 73.619 | 73.787 | -6.381 | 58.338 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.327 | 37.109 | 73.991 | 73.509 | -6.009 | 63.057 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.431 | 34.918 | 74.19 | 73.789 | -5.81 | 56.914 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.663 | 35.507 | 74.28 | 73.93 | -5.72 | 59.479 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 31.471 | 47.971 | 58.435 | 59.98 | -21.565 | 56.57 |
| test | Zero-shot | todas | todas | todos | 772792 | 34.363 | 48.628 | 52.368 | 52.291 | -27.632 | 60.19 |
| test | Zero-shot | ASCE | todas | todos | 44084 | 40.882 | 54.911 | 40.246 | 40.055 | -39.754 | 57.434 |
| test | Zero-shot | BOA_ | todas | todos | 26133 | 41.638 | 58.574 | 51.142 | 50.395 | -28.858 | 80.391 |
| test | Zero-shot | CACH | todas | todos | 43751 | 35.533 | 50.097 | 43.972 | 43.174 | -36.028 | 52.088 |
| test | Zero-shot | CHIL | todas | todos | 75596 | 29.469 | 41.117 | 56.197 | 55.315 | -23.803 | 57.265 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 22.348 | 34.1 | 69.697 | 69.383 | -10.303 | 59.896 |
| test | Zero-shot | FORT | todas | todos | 43564 | 40.991 | 56.84 | 45.12 | 44.595 | -34.88 | 64.926 |
| test | Zero-shot | GUAM | todas | todos | 33933 | 43.375 | 60.57 | 44.305 | 45.019 | -35.695 | 62.645 |
| test | Zero-shot | HERM | todas | todos | 63016 | 24.249 | 37.362 | 66.8 | 66.609 | -13.2 | 57.929 |
| test | Zero-shot | JEJU | todas | todos | 40310 | 40.663 | 54.544 | 42.076 | 43.381 | -37.924 | 50.912 |
| test | Zero-shot | KWAJ | todas | todos | 28449 | 43.268 | 56.978 | 37.794 | 37.172 | -42.206 | 52.439 |
| test | Zero-shot | LEAR | todas | todos | 51508 | 37.695 | 47.883 | 45.354 | 45.398 | -34.646 | 59.964 |
| test | Zero-shot | LOUI | todas | todos | 24275 | 22.678 | 35.466 | 70.068 | 70.125 | -9.932 | 61.637 |
| test | Zero-shot | LUAL | todas | todos | 18575 | 47.143 | 62.881 | 52.032 | 52.936 | -27.968 | 92.686 |
| test | Zero-shot | MADI | todas | todos | 19516 | 27.428 | 50.267 | 67.806 | 67.564 | -12.194 | 64.498 |
| test | Zero-shot | MOSC | todas | todos | 51592 | 34.997 | 47.268 | 52.392 | 51.777 | -27.608 | 61.414 |
| test | Zero-shot | NICO | todas | todos | 35210 | 36.889 | 49.677 | 47.08 | 47.584 | -32.92 | 59.256 |
| test | Zero-shot | PORT | todas | todos | 34420 | 38.491 | 51.633 | 47.35 | 47.453 | -32.65 | 64.372 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 32.895 | 46.501 | 52.921 | 52.855 | -27.079 | 56.856 |
| test | Zero-shot | todas | alta | todos | 233856 | 35.273 | 49.894 | 50.477 | 50.479 | -29.523 | 56.846 |
| test | Zero-shot | todas | baja | todos | 257796 | 36.379 | 51.699 | 55.149 | 55.105 | -24.851 | 71.463 |
| test | Zero-shot | todas | moderada | todos | 281140 | 31.757 | 44.48 | 51.391 | 51.104 | -28.609 | 52.634 |
| test | Zero-shot | todas | todas | calma | 756139 | 34.267 | 48.51 | 52.528 | 52.444 | -27.472 | 60.278 |
| test | Zero-shot | todas | todas | tormenta | 16653 | 38.715 | 53.717 | 45.091 | 45.409 | -34.909 | 56.184 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.329 | 34.37 | 75.567 | 75.205 | -4.433 | 57.557 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 20.355 | 35.204 | 75.811 | 76.064 | -4.189 | 60.939 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.667 | 35.601 | 67.482 | 65.645 | -12.518 | 50.618 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.742 | 33.289 | 77.297 | 76.796 | -2.703 | 56.183 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.329 | 34.37 | 75.567 | 75.205 | -4.433 | 57.557 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.931 | 33.783 | 76.225 | 75.603 | -3.775 | 57.583 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 30.232 | 46.666 | 59.164 | 59.144 | -20.836 | 56.896 |
| test_futuro | Zero-shot | todas | todas | todos | 430550 | 36.199 | 51.454 | 49.462 | 49.262 | -30.538 | 55.437 |
| test_futuro | Zero-shot | ASCE | todas | todos | 39919 | 38.822 | 52.778 | 46.221 | 44.922 | -33.779 | 56.09 |
| test_futuro | Zero-shot | BOA_ | todas | todos | 3285 | 40.743 | 57.638 | 47.793 | 44.813 | -32.207 | 49.719 |
| test_futuro | Zero-shot | CACH | todas | todos | 54769 | 39.459 | 55.737 | 40.353 | 40.022 | -39.647 | 49.201 |
| test_futuro | Zero-shot | CHIL | todas | todos | 5585 | 34.541 | 48.975 | 55.058 | 53.33 | -24.942 | 61.87 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.938 | 33.531 | 69.676 | 69.603 | -10.324 | 55.582 |
| test_futuro | Zero-shot | FORT | todas | todos | 17815 | 42.709 | 62.433 | 46.186 | 43.583 | -33.814 | 55.366 |
| test_futuro | Zero-shot | HERM | todas | todos | 23396 | 22.872 | 37.077 | 67.217 | 67.173 | -12.783 | 60.104 |
| test_futuro | Zero-shot | JEJU | todas | todos | 53319 | 37.971 | 49.49 | 43.247 | 43.682 | -36.753 | 52.102 |
| test_futuro | Zero-shot | LEAR | todas | todos | 29388 | 40.132 | 53.994 | 51.895 | 52.352 | -28.105 | 71.195 |
| test_futuro | Zero-shot | LOUI | todas | todos | 2078 | 26.38 | 45.646 | 70.308 | 70.232 | -9.692 | 66.638 |
| test_futuro | Zero-shot | LUAL | todas | todos | 51986 | 39.114 | 56.357 | 45.932 | 45.752 | -34.068 | 55.436 |
| test_futuro | Zero-shot | NICO | todas | todos | 43904 | 36.296 | 50.075 | 45.884 | 45.626 | -34.116 | 49.207 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 39.332 | 55.414 | 47.994 | 47.954 | -32.006 | 57.882 |
| test_futuro | Zero-shot | todas | alta | todos | 430550 | 36.199 | 51.454 | 49.462 | 49.262 | -30.538 | 55.437 |
| test_futuro | Zero-shot | todas | todas | calma | 413315 | 35.848 | 50.892 | 49.66 | 49.404 | -30.34 | 55.335 |
| test_futuro | Zero-shot | todas | todas | tormenta | 17235 | 44.618 | 63.458 | 44.717 | 44.612 | -35.283 | 57.874 |

Tiempo: 507 s.
