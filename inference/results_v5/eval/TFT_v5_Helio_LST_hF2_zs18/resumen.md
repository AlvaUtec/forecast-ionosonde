# Evaluación TFT_v5_Helio_LST_hF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'ASCE', 'BOA_', 'CACH', 'CHIL', 'EGLI', 'FORT', 'GUAM', 'HERM', 'JEJU', 'KWAJ', 'LEAR', 'LOUI', 'LUAL', 'MADI', 'MOSC', 'NICO', 'PORT', 'PRUH'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.409 | 34.843 | 29.583 | -1.606 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 697656 | 26.253 | 41.172 | 35.831 | -0.659 |
| test | Zero-shot | Pers | 697656 | 40.465 | 58.352 | 49.775 | 0.189 |
| test | Zero-shot | PersDiurna | 697656 | 30.861 | 48.66 | 42.637 | 0.022 |
| test | Zero-shot | Clim | 697656 | 27.051 | 39.919 | 35.045 | -0.184 |
| test_futuro | Entrenamiento | TFT | 83344 | 19.938 | 33.774 | 27.322 | -2.739 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 393646 | 27.187 | 42.33 | 36.029 | -3.282 |
| test_futuro | Zero-shot | Pers | 393646 | 40.903 | 58.431 | 49.135 | -0.36 |
| test_futuro | Zero-shot | PersDiurna | 393646 | 30.005 | 46.625 | 40.364 | -0.056 |
| test_futuro | Zero-shot | Clim | 393646 | 29.614 | 43.125 | 36.681 | -12.186 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.918 | 35.88 | 72.905 | 72.645 | -7.095 | 60.278 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.27 | 32.669 | 73.269 | 73.402 | -6.731 | 58.117 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 27.208 | 43.158 | 69.254 | 68.781 | -10.746 | 66.431 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.162 | 33.727 | 74.89 | 74.491 | -5.11 | 58.48 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.824 | 35.405 | 74.326 | 74.241 | -5.674 | 60.987 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.428 | 37.225 | 71.675 | 71.244 | -8.325 | 62.131 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.513 | 34.991 | 72.745 | 72.35 | -7.255 | 57.809 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.745 | 35.61 | 73.063 | 72.775 | -6.937 | 60.188 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 29.746 | 46.481 | 65.753 | 66.669 | -14.247 | 64.343 |
| test | Zero-shot | todas | todas | todos | 772792 | 26.9 | 42.296 | 64.238 | 63.308 | -15.762 | 61.809 |
| test | Zero-shot | ASCE | todas | todos | 44084 | 32.568 | 47.42 | 55.426 | 54.981 | -24.574 | 63.147 |
| test | Zero-shot | BOA_ | todas | todos | 26133 | 37.505 | 57.089 | 56.561 | 55.933 | -23.439 | 77.944 |
| test | Zero-shot | CACH | todas | todos | 43751 | 32.825 | 47.212 | 45.256 | 44.544 | -34.744 | 52.075 |
| test | Zero-shot | CHIL | todas | todos | 75596 | 17.368 | 26.131 | 72.659 | 72.712 | -7.341 | 50 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 20.933 | 33.276 | 70.637 | 70.283 | -9.363 | 57.934 |
| test | Zero-shot | FORT | todas | todos | 43564 | 33.872 | 50.373 | 55.824 | 54.75 | -24.176 | 64.074 |
| test | Zero-shot | GUAM | todas | todos | 33933 | 37.244 | 57.463 | 53.452 | 52.643 | -26.548 | 74.189 |
| test | Zero-shot | HERM | todas | todos | 63016 | 23.776 | 37.838 | 70.158 | 70.027 | -9.842 | 60.739 |
| test | Zero-shot | JEJU | todas | todos | 40310 | 24.928 | 38.309 | 66.539 | 66.578 | -13.461 | 61.946 |
| test | Zero-shot | KWAJ | todas | todos | 28449 | 32.372 | 48.477 | 54.863 | 54.543 | -25.137 | 58.508 |
| test | Zero-shot | LEAR | todas | todos | 51508 | 25.927 | 37.726 | 63.635 | 63.398 | -16.365 | 60.834 |
| test | Zero-shot | LOUI | todas | todos | 24275 | 21.646 | 34.328 | 71.275 | 70.552 | -8.725 | 63.582 |
| test | Zero-shot | LUAL | todas | todos | 18575 | 41.633 | 63.591 | 64.215 | 63.293 | -15.785 | 96.183 |
| test | Zero-shot | MADI | todas | todos | 19516 | 26.146 | 49.574 | 64.583 | 63.52 | -15.417 | 57.195 |
| test | Zero-shot | MOSC | todas | todos | 51592 | 21.3 | 34.588 | 74.682 | 74.042 | -5.318 | 62.499 |
| test | Zero-shot | NICO | todas | todos | 35210 | 26.28 | 41.327 | 67.785 | 67.731 | -12.215 | 69.287 |
| test | Zero-shot | PORT | todas | todos | 34420 | 39.179 | 53.632 | 48.408 | 48.298 | -31.592 | 61.378 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 21.407 | 35.341 | 72.807 | 72.619 | -7.193 | 60.437 |
| test | Zero-shot | todas | alta | todos | 233856 | 28.079 | 43.244 | 62.726 | 61.705 | -17.274 | 59.908 |
| test | Zero-shot | todas | baja | todos | 257796 | 28.635 | 46.736 | 66.129 | 65.302 | -13.871 | 70.415 |
| test | Zero-shot | todas | moderada | todos | 281140 | 24.328 | 36.866 | 63.76 | 62.759 | -16.24 | 55.498 |
| test | Zero-shot | todas | todas | calma | 756139 | 26.805 | 42.216 | 64.311 | 63.368 | -15.689 | 61.743 |
| test | Zero-shot | todas | todas | tormenta | 16653 | 31.227 | 45.783 | 60.926 | 60.378 | -19.074 | 64.805 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.226 | 34.224 | 74.649 | 74.307 | -5.351 | 56.327 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.99 | 34.584 | 74.296 | 74.504 | -5.704 | 56.238 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.676 | 35.15 | 70.134 | 68.444 | -9.866 | 54.586 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.847 | 33.667 | 76.056 | 75.632 | -3.944 | 56.827 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.226 | 34.224 | 74.649 | 74.307 | -5.351 | 56.327 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.887 | 33.74 | 75.022 | 74.64 | -4.978 | 56.15 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 28.667 | 44.61 | 65.357 | 64.848 | -14.643 | 60.741 |
| test_futuro | Zero-shot | todas | todas | todos | 430550 | 27.622 | 43.029 | 63.702 | 63.136 | -16.298 | 58.407 |
| test_futuro | Zero-shot | ASCE | todas | todos | 39919 | 35.04 | 50.324 | 52.278 | 51.172 | -27.722 | 57.263 |
| test_futuro | Zero-shot | BOA_ | todas | todos | 3285 | 34.049 | 46.879 | 47.336 | 45.496 | -32.664 | 46.511 |
| test_futuro | Zero-shot | CACH | todas | todos | 54769 | 34.775 | 49.403 | 46.773 | 46.429 | -33.227 | 50.331 |
| test_futuro | Zero-shot | CHIL | todas | todos | 5585 | 25.849 | 40.825 | 71.423 | 72.52 | -8.577 | 65.697 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 20.906 | 34.001 | 73.007 | 72.399 | -6.993 | 56.404 |
| test_futuro | Zero-shot | FORT | todas | todos | 17815 | 28.074 | 42.296 | 59.001 | 57.246 | -20.999 | 51.343 |
| test_futuro | Zero-shot | HERM | todas | todos | 23396 | 21.408 | 35.161 | 71.508 | 71.002 | -8.492 | 56.485 |
| test_futuro | Zero-shot | JEJU | todas | todos | 53319 | 23.843 | 38.253 | 70.223 | 69.977 | -9.777 | 58.328 |
| test_futuro | Zero-shot | LEAR | todas | todos | 29388 | 25.743 | 37.899 | 67.895 | 67.31 | -12.105 | 64.517 |
| test_futuro | Zero-shot | LOUI | todas | todos | 2078 | 28.031 | 48.236 | 71.992 | 71.94 | -8.008 | 65.986 |
| test_futuro | Zero-shot | LUAL | todas | todos | 51986 | 30.621 | 49.106 | 60.239 | 59.316 | -19.761 | 61.053 |
| test_futuro | Zero-shot | NICO | todas | todos | 43904 | 26.318 | 39.912 | 66.44 | 66.245 | -13.56 | 60.611 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 25.846 | 43.184 | 71.182 | 70.954 | -8.818 | 63.658 |
| test_futuro | Zero-shot | todas | alta | todos | 430550 | 27.622 | 43.029 | 63.702 | 63.136 | -16.298 | 58.407 |
| test_futuro | Zero-shot | todas | todas | calma | 413315 | 27.307 | 42.509 | 63.852 | 63.283 | -16.148 | 58.062 |
| test_futuro | Zero-shot | todas | todas | tormenta | 17235 | 35.175 | 54.019 | 60.122 | 60.134 | -19.878 | 66.688 |

Tiempo: 585 s.
