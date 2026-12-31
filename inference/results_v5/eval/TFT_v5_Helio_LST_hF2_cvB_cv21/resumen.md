# Evaluación TFT_v5_Helio_LST_hF2_cvB (checkpoint last-epoch=8.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'NICO', 'JEJU', 'GRAH', 'MADI', 'JICA', 'KWAJ', 'CHIL', 'MOSC', 'LOUI', 'LEAR', 'CACH', 'ASCE', 'BOA_', 'EGLI', 'FORT', 'GUAM', 'HERM', 'LUAL', 'PORT', 'PRUH'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 587098 | 21.462 | 35.604 | 30.194 | -2.638 |
| test | Entrenamiento | Pers | 587098 | 40.308 | 58.025 | 49.36 | 0.624 |
| test | Entrenamiento | PersDiurna | 587098 | 29.874 | 46.996 | 41.322 | -0.089 |
| test | Entrenamiento | Clim | 587098 | 26.662 | 39.193 | 34.728 | 0.021 |
| test | Zero-shot | TFT | 300308 | 24.454 | 40.044 | 33.776 | -3.304 |
| test | Zero-shot | Pers | 300308 | 41.236 | 59.41 | 50.729 | 0.063 |
| test | Zero-shot | PersDiurna | 300308 | 31.487 | 49.934 | 43.441 | 0.148 |
| test | Zero-shot | Clim | 300308 | 28.004 | 41.286 | 35.671 | -1.394 |
| test_futuro | Entrenamiento | TFT | 293281 | 21.303 | 34.157 | 28.749 | -3.193 |
| test_futuro | Entrenamiento | Pers | 293281 | 39.602 | 56.193 | 47.554 | -1.557 |
| test_futuro | Entrenamiento | PersDiurna | 293281 | 28.853 | 44.665 | 38.789 | -0.049 |
| test_futuro | Entrenamiento | Clim | 293281 | 28.628 | 41.995 | 35.105 | -11.508 |
| test_futuro | Zero-shot | TFT | 183709 | 23.044 | 38.245 | 31.47 | -4.255 |
| test_futuro | Zero-shot | Pers | 183709 | 41.707 | 60.414 | 50.48 | 1.811 |
| test_futuro | Zero-shot | PersDiurna | 183709 | 30.599 | 48.595 | 41.092 | 0.01 |
| test_futuro | Zero-shot | Clim | 183709 | 28.278 | 42.342 | 35.804 | -11.154 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 649709 | 22.042 | 36.79 | 78.252 | 77.628 | -1.748 | 66.728 |
| test | Entrenamiento | ASCE | todas | todos | 44084 | 23.563 | 38.266 | 76.386 | 76.032 | -3.614 | 68.264 |
| test | Entrenamiento | BOA_ | todas | todos | 26133 | 30.181 | 53.255 | 76.118 | 74.852 | -3.882 | 84.975 |
| test | Entrenamiento | CACH | todas | todos | 43751 | 24.261 | 39.119 | 76.67 | 76.301 | -3.33 | 71.534 |
| test | Entrenamiento | CHIL | todas | todos | 75596 | 15.548 | 24.332 | 80.5 | 80.281 | 0.5 | 50.46 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 19.671 | 32.412 | 80.127 | 79.876 | 0.127 | 63.907 |
| test | Entrenamiento | JEJU | todas | todos | 40310 | 22.441 | 34.632 | 77.663 | 76.866 | -2.337 | 67.386 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.588 | 42.933 | 72.57 | 72.074 | -7.43 | 67.28 |
| test | Entrenamiento | KWAJ | todas | todos | 28449 | 28.484 | 46.866 | 78.678 | 78.175 | -1.322 | 93.214 |
| test | Entrenamiento | LEAR | todas | todos | 51508 | 23.72 | 35.756 | 77.099 | 76.7 | -2.901 | 71.059 |
| test | Entrenamiento | LOUI | todas | todos | 24275 | 20.694 | 34.007 | 79.728 | 78.711 | -0.272 | 68.22 |
| test | Entrenamiento | MADI | todas | todos | 19516 | 25.15 | 49.003 | 74.508 | 72.701 | -5.492 | 63.912 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 19.477 | 33.139 | 79.377 | 78.876 | -0.623 | 59.541 |
| test | Entrenamiento | MOSC | todas | todos | 51592 | 19.276 | 33.195 | 80.764 | 79.907 | 0.764 | 62.327 |
| test | Entrenamiento | NICO | todas | todos | 35210 | 24.942 | 40.067 | 80.173 | 79.615 | 0.173 | 80.404 |
| test | Entrenamiento | todas | alta | todos | 193526 | 21.115 | 34.398 | 79.165 | 78.846 | -0.835 | 65.129 |
| test | Entrenamiento | todas | baja | todos | 223240 | 24.368 | 41.65 | 77.188 | 76.273 | -2.812 | 73.201 |
| test | Entrenamiento | todas | moderada | todos | 232943 | 20.583 | 33.61 | 78.514 | 77.923 | -1.486 | 61.852 |
| test | Entrenamiento | todas | todas | calma | 635798 | 21.91 | 36.663 | 78.451 | 77.777 | -1.549 | 66.706 |
| test | Entrenamiento | todas | todas | tormenta | 13911 | 28.07 | 42.177 | 69.168 | 69.808 | -10.832 | 67.723 |
| test | Zero-shot | todas | todas | todos | 332368 | 24.958 | 40.986 | 74.995 | 74.183 | -5.005 | 70.096 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 19.927 | 32.665 | 74.717 | 74.538 | -5.283 | 58.049 |
| test | Zero-shot | FORT | todas | todos | 43564 | 29.576 | 45.878 | 64.748 | 64.228 | -15.252 | 67.132 |
| test | Zero-shot | GUAM | todas | todos | 33933 | 32.449 | 55.219 | 78.861 | 77.958 | -1.139 | 100.241 |
| test | Zero-shot | HERM | todas | todos | 63016 | 22.42 | 35.696 | 80.354 | 80.21 | 0.354 | 69.723 |
| test | Zero-shot | LUAL | todas | todos | 18575 | 38.544 | 60.072 | 71.559 | 70.906 | -8.441 | 99.45 |
| test | Zero-shot | PORT | todas | todos | 34420 | 28.556 | 41.43 | 71.246 | 70.727 | -8.754 | 72.703 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 20.286 | 34.376 | 77.5 | 77.082 | -2.5 | 60.285 |
| test | Zero-shot | todas | alta | todos | 108499 | 26.624 | 41.749 | 74.22 | 73.41 | -5.78 | 73.522 |
| test | Zero-shot | todas | baja | todos | 103986 | 27.919 | 47.887 | 74.499 | 73.836 | -5.501 | 76.361 |
| test | Zero-shot | todas | moderada | todos | 119883 | 20.882 | 33.026 | 76.125 | 75.255 | -3.875 | 61.562 |
| test | Zero-shot | todas | todas | calma | 325103 | 24.864 | 40.908 | 75.095 | 74.287 | -4.905 | 70.059 |
| test | Zero-shot | todas | todas | tormenta | 7265 | 29.187 | 44.333 | 70.502 | 69.137 | -9.498 | 71.775 |
| test_futuro | Entrenamiento | todas | todas | todos | 336379 | 21.427 | 34.537 | 78.902 | 78.483 | -1.098 | 64.316 |
| test_futuro | Entrenamiento | ASCE | todas | todos | 39919 | 22.863 | 35.914 | 74.238 | 73.664 | -5.762 | 61.442 |
| test_futuro | Entrenamiento | BOA_ | todas | todos | 3285 | 20.252 | 34.791 | 81.37 | 81.587 | 1.37 | 62.01 |
| test_futuro | Entrenamiento | CACH | todas | todos | 54769 | 23.157 | 36.258 | 76.222 | 76.094 | -3.778 | 65.897 |
| test_futuro | Entrenamiento | CHIL | todas | todos | 5585 | 23.347 | 37.374 | 75.094 | 74.748 | -4.906 | 57.632 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 19.086 | 34.169 | 80.345 | 80.331 | 0.345 | 57.198 |
| test_futuro | Entrenamiento | JEJU | todas | todos | 53319 | 21.456 | 34.056 | 81.479 | 80.799 | 1.479 | 68.712 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.418 | 35.134 | 74.022 | 72.19 | -5.978 | 58.709 |
| test_futuro | Entrenamiento | LEAR | todas | todos | 29388 | 21.225 | 32.569 | 80.206 | 79.661 | 0.206 | 64.102 |
| test_futuro | Entrenamiento | LOUI | todas | todos | 2078 | 23.315 | 39.862 | 80.703 | 80.661 | 0.703 | 67.01 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.006 | 32.806 | 79.952 | 79.749 | -0.048 | 59.525 |
| test_futuro | Entrenamiento | NICO | todas | todos | 43904 | 22.569 | 34.32 | 81.4 | 81.082 | 1.4 | 74.557 |
| test_futuro | Entrenamiento | todas | alta | todos | 336379 | 21.427 | 34.537 | 78.902 | 78.483 | -1.098 | 64.316 |
| test_futuro | Entrenamiento | todas | todas | calma | 323029 | 21.112 | 34.066 | 79.256 | 78.752 | -0.744 | 64.118 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 13350 | 29.047 | 44.437 | 70.337 | 70.167 | -9.663 | 69.087 |
| test_futuro | Zero-shot | todas | todas | todos | 198303 | 23.347 | 38.64 | 75.724 | 75.221 | -4.276 | 65.648 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 19.495 | 32.602 | 78.531 | 78.367 | -1.469 | 60.716 |
| test_futuro | Zero-shot | FORT | todas | todos | 17815 | 22.441 | 34.328 | 68.223 | 67.214 | -11.777 | 54.12 |
| test_futuro | Zero-shot | HERM | todas | todos | 23396 | 19.186 | 31.409 | 80.518 | 79.796 | 0.518 | 57.343 |
| test_futuro | Zero-shot | LUAL | todas | todos | 51986 | 27.007 | 43.015 | 72.927 | 72.399 | -7.073 | 71.269 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 24.877 | 42.264 | 76.427 | 76.13 | -3.573 | 70.979 |
| test_futuro | Zero-shot | todas | alta | todos | 198303 | 23.347 | 38.64 | 75.724 | 75.221 | -4.276 | 65.648 |
| test_futuro | Zero-shot | todas | todas | calma | 190397 | 22.947 | 37.922 | 76.033 | 75.552 | -3.967 | 65.292 |
| test_futuro | Zero-shot | todas | todas | tormenta | 7906 | 32.993 | 53.077 | 68.277 | 68.499 | -11.723 | 74.206 |

Tiempo: 566 s.
