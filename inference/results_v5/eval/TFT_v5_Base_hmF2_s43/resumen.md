# Evaluación TFT_v5_Base_hmF2_s43 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.927 | 25.2 | 22.532 | 1.721 |
| test | Entrenamiento | Pers | 189536 | 35.061 | 48.653 | 41.736 | 0.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 30.06 | -0.058 |
| test | Entrenamiento | Clim | 189536 | 29.204 | 38.253 | 34.561 | -3.448 |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 34.146 | 13.545 |
| test | Entrenamiento | IRI81 | 189536 | 30.115 | 39.518 | 34.86 | 15.32 |
| test | Zero-shot | TFT | 125433 | 25.019 | 33.585 | 30.443 | 1.409 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 83986 | 17.695 | 24.889 | 22.748 | 0.326 |
| test_futuro | Entrenamiento | Pers | 83986 | 35.157 | 48.005 | 41.961 | -1.603 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 29.948 | -0.149 |
| test_futuro | Entrenamiento | Clim | 83986 | 36.117 | 44.702 | 41.626 | -32.432 |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 32.837 | 14.088 |
| test_futuro | Entrenamiento | IRI81 | 83986 | 29.122 | 36.613 | 33.8 | 15.826 |
| test_futuro | Zero-shot | TFT | 99448 | 26.867 | 37.632 | 31.348 | 0.606 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 38.65 | 34.91 | 33.94 | [38.0, 39.3] | [34.2, 35.6] | [33.2, 34.1] | 18.142 | 25.544 | 22.823 | 29.57 | 39.246 | 34.547 | 77.722 | 77.439 | -2.278 | 54.086 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 39.96 | 33.26 | 34.59 | [38.9, 41.1] | [32.1, 34.5] | [33.4, 35.0] | 15.299 | 21.29 | 19.356 | 25.482 | 31.903 | 29.591 | 77.125 | 77.173 | -2.875 | 44.764 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.28 | 38.24 | 36.98 | [40.2, 42.4] | [37.1, 39.4] | [36.0, 37.6] | 25.067 | 33.802 | 30.632 | 42.687 | 54.732 | 48.607 | 74.422 | 73.946 | -5.578 | 70.628 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 34.46 | 30.99 | 29.79 | [33.3, 35.6] | [29.5, 32.6] | [28.5, 30.2] | 16.534 | 23.167 | 21.319 | 25.226 | 33.571 | 30.364 | 80.439 | 80.199 | 0.439 | 52.772 |
| test | Entrenamiento | todas | alta | todos | 68108 | 38.92 | 35.49 | 34.09 | [37.7, 40.2] | [34.2, 37.0] | [33.0, 34.8] | 19.021 | 26.772 | 23.098 | 31.141 | 41.502 | 35.043 | 76.725 | 76.711 | -3.275 | 55.342 |
| test | Entrenamiento | todas | baja | todos | 69399 | 38.79 | 36.42 | 33.93 | [37.8, 39.7] | [35.4, 37.4] | [33.0, 34.3] | 17.32 | 23.875 | 22.4 | 28.295 | 37.55 | 33.905 | 79.021 | 78.488 | -0.979 | 53.381 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 38.24 | 32.95 | 33.78 | [37.0, 39.4] | [31.7, 34.2] | [32.6, 34.3] | 18.103 | 25.911 | 22.953 | 29.313 | 38.642 | 34.665 | 77.41 | 77.163 | -2.59 | 53.573 |
| test | Entrenamiento | todas | todas | calma | 204534 | 39.1 | 35.46 | 34.24 | [38.4, 39.7] | [34.7, 36.1] | [33.5, 34.5] | 17.899 | 25.145 | 22.584 | 29.391 | 38.958 | 34.346 | 78.076 | 77.668 | -1.924 | 53.953 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 22.85 | 21.82 | 22.26 | [18.2, 27.1] | [16.3, 27.0] | [18.3, 24.9] | 28.989 | 39.429 | 32.735 | 37.573 | 50.436 | 42.107 | 61.964 | 63.874 | -18.036 | 59.984 |
| test | Zero-shot | todas | todas | todos | 139255 | -11.57 | -15.89 | -11.63 | [-13.0, -10.0] | [-17.5, -14.3] | [-12.5, -10.5] | 25.269 | 33.9 | 30.717 | 22.649 | 29.252 | 27.517 | 62.346 | 62.525 | -17.654 | 54.958 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 18.82 | 16.02 | 15.78 | [17.6, 20.0] | [14.7, 17.3] | [14.1, 15.8] | 19.426 | 26.386 | 24.464 | 23.929 | 31.418 | 29.046 | 74.065 | 74.263 | -5.935 | 54.291 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -40.41 | -43.76 | -38.26 | [-43.1, -37.8] | [-46.2, -41.3] | [-39.3, -35.9] | 30.264 | 39.197 | 36.193 | 21.554 | 27.265 | 26.177 | 52.329 | 52.245 | -27.671 | 55.528 |
| test | Zero-shot | todas | alta | todos | 38861 | -15.96 | -26.12 | -16.94 | [-18.7, -13.2] | [-29.0, -23.4] | [-19.4, -15.8] | 24.573 | 33.866 | 29.557 | 21.191 | 26.853 | 25.277 | 66.712 | 66.945 | -13.288 | 56.709 |
| test | Zero-shot | todas | baja | todos | 44574 | -5.35 | -5.6 | -3.34 | [-7.6, -3.4] | [-7.8, -3.7] | [-4.7, -1.8] | 26.077 | 34.599 | 32.16 | 24.752 | 32.763 | 31.12 | 61.02 | 61.427 | -18.98 | 55.43 |
| test | Zero-shot | todas | moderada | todos | 55820 | -14.22 | -19.77 | -16.78 | [-16.9, -11.5] | [-22.6, -17.0] | [-17.9, -14.4] | 25.109 | 33.355 | 30.268 | 21.984 | 27.848 | 25.919 | 60.365 | 60.298 | -19.635 | 53.362 |
| test | Zero-shot | todas | todas | calma | 136306 | -11.44 | -15.86 | -11.64 | [-13.2, -9.9] | [-17.6, -14.3] | [-12.7, -10.5] | 25.029 | 33.546 | 30.498 | 22.46 | 28.954 | 27.317 | 62.531 | 62.644 | -17.469 | 54.735 |
| test | Zero-shot | todas | todas | tormenta | 2949 | -15.89 | -16.6 | -16.23 | [-24.5, -7.9] | [-25.7, -7.4] | [-22.1, -11.0] | 36.379 | 47.458 | 40.996 | 31.392 | 40.703 | 35.27 | 53.815 | 54.184 | -26.185 | 65.254 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 35.76 | 28.55 | 30.11 | [34.6, 36.9] | [27.4, 29.6] | [28.5, 30.0] | 18.147 | 25.628 | 23.248 | 28.248 | 35.87 | 33.266 | 77.131 | 76.279 | -2.869 | 53.62 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 38.23 | 30.06 | 34.2 | [37.0, 39.5] | [28.8, 31.4] | [31.8, 33.6] | 16.881 | 23.592 | 20.953 | 27.33 | 33.732 | 31.844 | 74.491 | 73.862 | -5.509 | 46.539 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 38.65 | 32.99 | 29.42 | [36.1, 41.0] | [30.5, 35.6] | [26.4, 30.3] | 24.761 | 33.957 | 32.968 | 40.357 | 50.677 | 46.71 | 75.092 | 73.509 | -4.908 | 69.464 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 32.34 | 24.84 | 25.99 | [30.5, 34.0] | [23.2, 26.5] | [24.9, 27.0] | 17.668 | 25.01 | 23.094 | 26.115 | 33.275 | 31.204 | 79.996 | 79.563 | -0.004 | 56.103 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 35.76 | 28.55 | 30.11 | [34.6, 36.9] | [27.5, 29.7] | [28.5, 30.0] | 18.147 | 25.628 | 23.248 | 28.248 | 35.87 | 33.266 | 77.131 | 76.279 | -2.869 | 53.62 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 36.9 | 30.04 | 30.91 | [35.7, 38.0] | [28.9, 31.2] | [29.4, 31.0] | 17.575 | 24.622 | 22.634 | 27.853 | 35.194 | 32.762 | 77.953 | 76.888 | -2.047 | 53.32 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 15.33 | 12.38 | 15.86 | [11.5, 19.3] | [9.1, 15.6] | [12.9, 17.9] | 32.004 | 43.365 | 37.553 | 37.797 | 49.49 | 44.634 | 57.212 | 58.246 | -22.788 | 60.883 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | -15.07 | -26.33 | -14.53 | [-17.1, -12.9] | [-28.4, -24.0] | [-15.7, -13.1] | 26.76 | 37.421 | 31.585 | 23.254 | 29.623 | 27.577 | 64.567 | 65.467 | -15.433 | 58.555 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 26.05 | 18.35 | 19.33 | [24.4, 27.6] | [16.9, 19.8] | [18.3, 20.3] | 18.41 | 25.273 | 23.262 | 24.896 | 30.954 | 28.837 | 77.676 | 77.858 | -2.324 | 54.294 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -48.95 | -54.58 | -46.03 | [-52.3, -45.8] | [-57.8, -51.7] | [-47.8, -43.5] | 32.852 | 44.228 | 38.699 | 22.056 | 28.612 | 26.5 | 55.002 | 54.876 | -24.998 | 61.664 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | -15.07 | -26.33 | -14.53 | [-17.2, -13.0] | [-28.4, -24.2] | [-15.7, -13.1] | 26.76 | 37.421 | 31.585 | 23.254 | 29.623 | 27.577 | 64.567 | 65.467 | -15.433 | 58.555 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | -14.97 | -26.92 | -14.82 | [-17.1, -12.8] | [-29.2, -24.7] | [-16.1, -13.4] | 26.218 | 36.564 | 31.084 | 22.804 | 28.808 | 27.073 | 65.067 | 65.856 | -14.933 | 58.24 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | -16.76 | -20.22 | -17.03 | [-24.4, -10.5] | [-27.8, -14.4] | [-21.9, -12.3] | 40.17 | 54.518 | 44.273 | 34.403 | 45.348 | 37.83 | 52.185 | 54.756 | -27.815 | 66.368 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209127 | 18.142 | 25.544 | 77.722 | 77.439 | -2.278 | 54.086 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 15.299 | 21.29 | 77.125 | 77.173 | -2.875 | 44.764 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.067 | 33.802 | 74.422 | 73.946 | -5.578 | 70.628 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.534 | 23.167 | 80.439 | 80.199 | 0.439 | 52.772 |
| test | Entrenamiento | todas | alta | todos | 68108 | 19.021 | 26.772 | 76.725 | 76.711 | -3.275 | 55.342 |
| test | Entrenamiento | todas | baja | todos | 69399 | 17.32 | 23.875 | 79.021 | 78.488 | -0.979 | 53.381 |
| test | Entrenamiento | todas | moderada | todos | 71620 | 18.103 | 25.911 | 77.41 | 77.163 | -2.59 | 53.573 |
| test | Entrenamiento | todas | todas | calma | 204534 | 17.899 | 25.145 | 78.076 | 77.668 | -1.924 | 53.953 |
| test | Entrenamiento | todas | todas | tormenta | 4593 | 28.989 | 39.429 | 61.964 | 63.874 | -18.036 | 59.984 |
| test | Zero-shot | todas | todas | todos | 139255 | 25.269 | 33.9 | 62.346 | 62.525 | -17.654 | 54.958 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 19.426 | 26.386 | 74.065 | 74.263 | -5.935 | 54.291 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 30.264 | 39.197 | 52.329 | 52.245 | -27.671 | 55.528 |
| test | Zero-shot | todas | alta | todos | 38861 | 24.573 | 33.866 | 66.712 | 66.945 | -13.288 | 56.709 |
| test | Zero-shot | todas | baja | todos | 44574 | 26.077 | 34.599 | 61.02 | 61.427 | -18.98 | 55.43 |
| test | Zero-shot | todas | moderada | todos | 55820 | 25.109 | 33.355 | 60.365 | 60.298 | -19.635 | 53.362 |
| test | Zero-shot | todas | todas | calma | 136306 | 25.029 | 33.546 | 62.531 | 62.644 | -17.469 | 54.735 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 36.379 | 47.458 | 53.815 | 54.184 | -26.185 | 65.254 |
| test_futuro | Entrenamiento | todas | todas | todos | 104874 | 18.147 | 25.628 | 77.131 | 76.279 | -2.869 | 53.62 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.881 | 23.592 | 74.491 | 73.862 | -5.509 | 46.539 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.761 | 33.957 | 75.092 | 73.509 | -4.908 | 69.464 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.668 | 25.01 | 79.996 | 79.563 | -0.004 | 56.103 |
| test_futuro | Entrenamiento | todas | alta | todos | 104874 | 18.147 | 25.628 | 77.131 | 76.279 | -2.869 | 53.62 |
| test_futuro | Entrenamiento | todas | todas | calma | 100714 | 17.575 | 24.622 | 77.953 | 76.888 | -2.047 | 53.32 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4160 | 32.004 | 43.365 | 57.212 | 58.246 | -22.788 | 60.883 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 26.76 | 37.421 | 64.567 | 65.467 | -15.433 | 58.555 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 18.41 | 25.273 | 77.676 | 77.858 | -2.324 | 54.294 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 32.852 | 44.228 | 55.002 | 54.876 | -24.998 | 61.664 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 26.76 | 37.421 | 64.567 | 65.467 | -15.433 | 58.555 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 26.218 | 36.564 | 65.067 | 65.856 | -14.933 | 58.24 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 40.17 | 54.518 | 52.185 | 54.756 | -27.815 | 66.368 |

Tiempo: 773 s.
