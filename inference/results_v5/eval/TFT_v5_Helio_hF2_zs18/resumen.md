# Evaluación TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'ASCE', 'BOA_', 'CACH', 'CHIL', 'EGLI', 'FORT', 'GUAM', 'HERM', 'JEJU', 'KWAJ', 'LEAR', 'LOUI', 'LUAL', 'MADI', 'MOSC', 'NICO', 'PORT', 'PRUH'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.233 | 34.824 | 29.401 | -5.768 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 697656 | 31.567 | 45.509 | 40.432 | -3.856 |
| test | Zero-shot | Pers | 697656 | 40.465 | 58.352 | 49.775 | 0.189 |
| test | Zero-shot | PersDiurna | 697656 | 30.861 | 48.66 | 42.637 | 0.022 |
| test | Zero-shot | Clim | 697656 | 27.051 | 39.919 | 35.045 | -0.184 |
| test_futuro | Entrenamiento | TFT | 83344 | 19.994 | 33.295 | 27.225 | -5.078 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 393646 | 33.819 | 48.395 | 42.836 | -7.961 |
| test_futuro | Zero-shot | Pers | 393646 | 40.903 | 58.431 | 49.135 | -0.36 |
| test_futuro | Zero-shot | PersDiurna | 393646 | 30.005 | 46.625 | 40.364 | -0.056 |
| test_futuro | Zero-shot | Clim | 393646 | 29.614 | 43.125 | 36.681 | -12.186 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.707 | 35.81 | 76.504 | 76.203 | -3.496 | 61.335 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.238 | 32.96 | 78.185 | 78.235 | -1.815 | 63.106 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.235 | 42.031 | 73.411 | 72.858 | -6.589 | 67.572 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.264 | 34.16 | 76.812 | 76.219 | -3.188 | 55.546 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.829 | 35.35 | 76.797 | 76.812 | -3.203 | 61.006 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.118 | 37.162 | 74.888 | 74.332 | -5.112 | 62.387 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.194 | 34.899 | 77.789 | 77.433 | -2.211 | 60.628 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.494 | 35.464 | 76.711 | 76.378 | -3.289 | 61.315 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 31.354 | 48.967 | 67.124 | 68.615 | -12.876 | 62.203 |
| test | Zero-shot | todas | todas | todos | 772792 | 32.198 | 46.603 | 57.863 | 57.884 | -22.137 | 63.548 |
| test | Zero-shot | ASCE | todas | todos | 44084 | 38.185 | 52.207 | 47.165 | 47.102 | -32.835 | 63.473 |
| test | Zero-shot | BOA_ | todas | todos | 26133 | 36.863 | 57.046 | 54.601 | 53.633 | -25.399 | 72.386 |
| test | Zero-shot | CACH | todas | todos | 43751 | 33.663 | 48.24 | 48.957 | 48.105 | -31.043 | 55.376 |
| test | Zero-shot | CHIL | todas | todos | 75596 | 26.623 | 37.215 | 60.372 | 59.456 | -19.628 | 59.696 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 21.575 | 33.877 | 69.603 | 69.358 | -10.397 | 52.715 |
| test | Zero-shot | FORT | todas | todos | 43564 | 39.881 | 56.177 | 48.131 | 47.701 | -31.869 | 66.326 |
| test | Zero-shot | GUAM | todas | todos | 33933 | 41.295 | 59.184 | 46.895 | 48.87 | -33.105 | 59.668 |
| test | Zero-shot | HERM | todas | todos | 63016 | 23.826 | 36.179 | 72.309 | 72.147 | -7.691 | 65.818 |
| test | Zero-shot | JEJU | todas | todos | 40310 | 37.663 | 51.117 | 50.784 | 51.753 | -29.216 | 60.56 |
| test | Zero-shot | KWAJ | todas | todos | 28449 | 38.531 | 52.387 | 46.437 | 46.422 | -33.563 | 55.258 |
| test | Zero-shot | LEAR | todas | todos | 51508 | 34.08 | 44.707 | 58.812 | 58.766 | -21.188 | 70.331 |
| test | Zero-shot | LOUI | todas | todos | 24275 | 22.298 | 34.657 | 74.307 | 74.793 | -5.693 | 69.766 |
| test | Zero-shot | LUAL | todas | todos | 18575 | 45.512 | 62.484 | 54.659 | 55.258 | -25.341 | 87.704 |
| test | Zero-shot | MADI | todas | todos | 19516 | 25.82 | 51.292 | 71.71 | 70.872 | -8.29 | 66.449 |
| test | Zero-shot | MOSC | todas | todos | 51592 | 33.495 | 45.767 | 57.119 | 56.127 | -22.881 | 68.16 |
| test | Zero-shot | NICO | todas | todos | 35210 | 36.62 | 49.392 | 51.284 | 51.649 | -28.716 | 67.52 |
| test | Zero-shot | PORT | todas | todos | 34420 | 34.687 | 48.333 | 58.481 | 58.274 | -21.519 | 67.45 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 30.136 | 43.333 | 59.114 | 58.605 | -20.886 | 61.134 |
| test | Zero-shot | todas | alta | todos | 233856 | 33.304 | 47.684 | 55.499 | 55.936 | -24.501 | 60.268 |
| test | Zero-shot | todas | baja | todos | 257796 | 33.965 | 50.067 | 59.684 | 59.396 | -20.316 | 71.822 |
| test | Zero-shot | todas | moderada | todos | 281140 | 29.656 | 42.191 | 58.161 | 58.138 | -21.839 | 58.69 |
| test | Zero-shot | todas | todas | calma | 756139 | 32.089 | 46.488 | 57.95 | 57.977 | -22.05 | 63.486 |
| test | Zero-shot | todas | todas | tormenta | 16653 | 37.136 | 51.562 | 53.924 | 54.476 | -26.076 | 66.377 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.282 | 33.813 | 77.537 | 77.279 | -2.463 | 57.943 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.953 | 33.252 | 79.724 | 79.843 | -0.276 | 66.572 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 21.66 | 33.528 | 74.064 | 72.844 | -5.936 | 58.775 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 20.246 | 34.378 | 76.404 | 75.731 | -3.596 | 49.963 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.282 | 33.813 | 77.537 | 77.279 | -2.463 | 57.943 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.912 | 33.277 | 77.948 | 77.549 | -2.052 | 57.766 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 29.494 | 45.149 | 67.297 | 66.652 | -12.703 | 62.357 |
| test_futuro | Zero-shot | todas | todas | todos | 430550 | 34.363 | 49.202 | 53.326 | 53 | -26.674 | 57.188 |
| test_futuro | Zero-shot | ASCE | todas | todos | 39919 | 37.623 | 52.23 | 50.545 | 49.458 | -29.455 | 58.818 |
| test_futuro | Zero-shot | BOA_ | todas | todos | 3285 | 31.988 | 47.069 | 48.798 | 46.593 | -31.202 | 46.813 |
| test_futuro | Zero-shot | CACH | todas | todos | 54769 | 35.959 | 51.437 | 46.711 | 46.284 | -33.289 | 54.554 |
| test_futuro | Zero-shot | CHIL | todas | todos | 5585 | 33.846 | 47.576 | 58.89 | 56.007 | -21.11 | 62.375 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.942 | 34.687 | 70.266 | 69.757 | -9.734 | 49.877 |
| test_futuro | Zero-shot | FORT | todas | todos | 17815 | 40.191 | 57.379 | 46.579 | 43.982 | -33.421 | 55.711 |
| test_futuro | Zero-shot | HERM | todas | todos | 23396 | 21.992 | 35.576 | 75.786 | 75.427 | -4.214 | 66.552 |
| test_futuro | Zero-shot | JEJU | todas | todos | 53319 | 36.815 | 48.715 | 46.364 | 46.903 | -33.636 | 54.165 |
| test_futuro | Zero-shot | LEAR | todas | todos | 29388 | 35.22 | 47.122 | 56.809 | 57.186 | -23.191 | 71.929 |
| test_futuro | Zero-shot | LOUI | todas | todos | 2078 | 23.661 | 37.92 | 81.521 | 81.413 | 1.521 | 79.519 |
| test_futuro | Zero-shot | LUAL | todas | todos | 51986 | 37.234 | 55.227 | 49.123 | 49.064 | -30.877 | 53.905 |
| test_futuro | Zero-shot | NICO | todas | todos | 43904 | 36.499 | 49.738 | 48.709 | 48.578 | -31.291 | 56.291 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 36.823 | 52.062 | 52.272 | 52.039 | -27.728 | 58.92 |
| test_futuro | Zero-shot | todas | alta | todos | 430550 | 34.363 | 49.202 | 53.326 | 53 | -26.674 | 57.188 |
| test_futuro | Zero-shot | todas | todas | calma | 413315 | 34.001 | 48.648 | 53.462 | 53.094 | -26.538 | 56.867 |
| test_futuro | Zero-shot | todas | todas | tormenta | 17235 | 43.039 | 61.002 | 50.061 | 48.677 | -29.939 | 64.863 |

Tiempo: 521 s.
