# Evaluación TFT_v5_Helio_LST_hmF2_E5eq (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'FORT', 'GUAM', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 257747 | 18.955 | 26.797 | 23.754 | -2.619 |
| test | Entrenamiento | Pers | 257747 | 36.712 | 50.684 | 43.36 | -0.478 |
| test | Entrenamiento | PersDiurna | 257747 | 25.199 | 35.346 | 31.775 | -0.019 |
| test | Entrenamiento | Clim | 257747 | 30.509 | 40.262 | 35.871 | -5.567 |
| test | Entrenamiento | IRI | 257747 | 30.656 | 40.703 | 35.829 | 10.985 |
| test | Entrenamiento | IRI81 | 257747 | 31.247 | 41.083 | 36.358 | 12.887 |
| test | Zero-shot | TFT | 125433 | 16.228 | 22.211 | 20.741 | -2.291 |
| test | Zero-shot | Pers | 125433 | 32.701 | 43.578 | 39.056 | 0.196 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | 26.804 | 0.03 |
| test | Zero-shot | Clim | 125433 | 24.653 | 31.462 | 29.543 | -4.272 |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | 27.271 | 8.537 |
| test | Zero-shot | IRI81 | 125433 | 23.208 | 29.498 | 28.054 | 10.036 |
| test_futuro | Entrenamiento | TFT | 100061 | 18.076 | 25.119 | 22.923 | -4.356 |
| test_futuro | Entrenamiento | Pers | 100061 | 37.007 | 50.982 | 44.131 | -3.937 |
| test_futuro | Entrenamiento | PersDiurna | 100061 | 23.615 | 32.964 | 30.423 | -0.085 |
| test_futuro | Entrenamiento | Clim | 100061 | 37.361 | 46.331 | 42.623 | -33.546 |
| test_futuro | Entrenamiento | IRI | 100061 | 29.046 | 37.091 | 34.27 | 12.028 |
| test_futuro | Entrenamiento | IRI81 | 100061 | 30.075 | 38.058 | 35.153 | 14.036 |
| test_futuro | Zero-shot | TFT | 99448 | 17.817 | 24.321 | 22.181 | -6.22 |
| test_futuro | Zero-shot | Pers | 99448 | 34.355 | 47.194 | 40.196 | 3.006 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | 27.762 | 0.016 |
| test_futuro | Zero-shot | Clim | 99448 | 38.571 | 45.949 | 41.74 | -36.286 |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | 27.488 | 8.685 |
| test_futuro | Zero-shot | IRI81 | 99448 | 24.242 | 30.489 | 28.491 | 10.449 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 286506 | 37.85 | 33.86 | 33.51 | [37.2, 38.6] | [33.2, 34.6] | [33.0, 34.0] | 19.211 | 27.14 | 24.119 | 30.912 | 41.034 | 36.276 | 74.126 | 73.934 | -5.874 | 52.111 |
| test | Entrenamiento | FORT | todas | todos | 43642 | 27.28 | 26.79 | 25.47 | [25.9, 28.5] | [25.6, 27.9] | [25.2, 27.0] | 24.57 | 33.83 | 30.741 | 33.788 | 46.21 | 41.244 | 72.419 | 72.183 | -7.581 | 64.778 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 42.12 | 34.68 | 36.44 | [41.0, 43.2] | [33.5, 35.8] | [35.2, 36.8] | 14.749 | 20.839 | 18.809 | 25.482 | 31.903 | 29.591 | 75.327 | 75.435 | -4.673 | 41.015 |
| test | Entrenamiento | GUAM | todas | todos | 33737 | 42.54 | 39.81 | 37.86 | [40.6, 44.4] | [37.8, 41.7] | [37.1, 39.8] | 20.406 | 26.848 | 25.368 | 35.511 | 44.604 | 40.824 | 73.557 | 73.196 | -6.443 | 56.332 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.11 | 37.23 | 36.7 | [39.9, 42.2] | [36.0, 38.4] | [35.7, 37.4] | 25.138 | 34.357 | 30.767 | 42.687 | 54.732 | 48.607 | 70.133 | 70.001 | -9.867 | 64.259 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 35 | 31.08 | 30.05 | [33.8, 36.2] | [29.7, 32.5] | [28.8, 30.5] | 16.397 | 23.137 | 21.239 | 25.226 | 33.571 | 30.364 | 76.677 | 76.304 | -3.323 | 46.612 |
| test | Entrenamiento | todas | alta | todos | 98889 | 37.35 | 33.83 | 33.32 | [36.0, 38.6] | [32.3, 35.1] | [32.3, 34.1] | 20.689 | 29.099 | 25.139 | 33.023 | 43.977 | 37.703 | 72.973 | 73.193 | -7.027 | 55.065 |
| test | Entrenamiento | todas | baja | todos | 84086 | 38.2 | 35.18 | 33.11 | [37.2, 39.2] | [34.1, 36.1] | [32.4, 33.8] | 17.598 | 24.417 | 22.926 | 28.477 | 37.671 | 34.273 | 75.08 | 74.325 | -4.92 | 48.886 |
| test | Entrenamiento | todas | moderada | todos | 103531 | 38.11 | 32.99 | 34.04 | [36.9, 39.2] | [31.9, 34.1] | [33.2, 34.7] | 19.108 | 27.302 | 24.084 | 30.874 | 40.74 | 36.513 | 74.453 | 74.368 | -5.547 | 51.91 |
| test | Entrenamiento | todas | todas | calma | 279894 | 38.24 | 34.26 | 33.76 | [37.6, 38.9] | [33.5, 35.0] | [33.3, 34.2] | 19.002 | 26.834 | 23.914 | 30.766 | 40.82 | 36.103 | 74.401 | 74.127 | -5.599 | 51.914 |
| test | Entrenamiento | todas | todas | tormenta | 6612 | 24.47 | 23.09 | 24.13 | [20.8, 27.9] | [19.5, 26.5] | [21.4, 26.2] | 28.037 | 37.881 | 31.935 | 37.12 | 49.255 | 42.094 | 62.492 | 64.717 | -17.508 | 60.458 |
| test | Zero-shot | todas | todas | todos | 139255 | 27.44 | 23 | 23.79 | [26.4, 28.5] | [22.1, 24.0] | [23.0, 24.3] | 16.433 | 22.525 | 20.969 | 22.649 | 29.252 | 27.517 | 73.867 | 73.878 | -6.133 | 44.699 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 26.38 | 23.55 | 23.19 | [25.3, 27.4] | [22.5, 24.7] | [22.2, 23.7] | 17.617 | 24.019 | 22.311 | 23.929 | 31.418 | 29.046 | 72.293 | 72.478 | -7.707 | 45.591 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 28.45 | 22.37 | 24.38 | [27.2, 29.8] | [21.2, 23.7] | [23.4, 25.2] | 15.421 | 21.165 | 19.794 | 21.554 | 27.265 | 26.177 | 75.211 | 75.105 | -4.789 | 43.937 |
| test | Zero-shot | todas | alta | todos | 38861 | 22.13 | 16.55 | 18.77 | [20.1, 24.2] | [14.7, 18.4] | [17.3, 20.0] | 16.501 | 22.408 | 20.533 | 21.191 | 26.853 | 25.277 | 75.173 | 75.294 | -4.827 | 45.576 |
| test | Zero-shot | todas | baja | todos | 44574 | 30.05 | 26.8 | 27.1 | [28.7, 31.5] | [25.4, 28.3] | [25.7, 27.6] | 17.314 | 23.982 | 22.688 | 24.752 | 32.763 | 31.12 | 72.859 | 72.864 | -7.141 | 46.489 |
| test | Zero-shot | todas | moderada | todos | 55820 | 28.66 | 23.24 | 23.81 | [27.0, 30.4] | [21.7, 24.9] | [22.7, 25.0] | 15.683 | 21.376 | 19.748 | 21.984 | 27.848 | 25.919 | 73.762 | 73.757 | -6.238 | 42.66 |
| test | Zero-shot | todas | todas | calma | 136306 | 27.88 | 23.48 | 24.09 | [26.9, 28.9] | [22.6, 24.4] | [23.3, 24.6] | 16.197 | 22.155 | 20.738 | 22.46 | 28.954 | 27.317 | 74.17 | 74.146 | -5.83 | 44.467 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 12.88 | 12.38 | 11.36 | [8.9, 16.3] | [8.1, 16.6] | [7.5, 14.0] | 27.349 | 35.665 | 31.262 | 31.392 | 40.703 | 35.27 | 59.851 | 61.451 | -20.149 | 55.427 |
| test_futuro | Entrenamiento | todas | todas | todos | 122718 | 37.54 | 31.95 | 32.77 | [36.6, 38.6] | [31.0, 32.9] | [31.7, 33.0] | 18.395 | 25.649 | 23.367 | 29.452 | 37.694 | 34.757 | 73.822 | 73.207 | -6.178 | 49.91 |
| test_futuro | Entrenamiento | FORT | todas | todos | 17844 | 39.66 | 39.02 | 38.67 | [38.2, 41.3] | [37.7, 40.5] | [39.0, 41.4] | 22.042 | 28.664 | 27.55 | 36.531 | 47.007 | 44.917 | 72.854 | 72.545 | -7.146 | 60.103 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 40.9 | 32.27 | 36.28 | [39.7, 42.2] | [31.1, 33.5] | [33.9, 35.5] | 16.151 | 22.846 | 20.291 | 27.33 | 33.732 | 31.844 | 72.092 | 71.504 | -7.908 | 41.36 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 41.53 | 36.51 | 33.4 | [39.2, 43.8] | [34.2, 38.8] | [30.1, 33.9] | 23.597 | 32.174 | 31.11 | 40.357 | 50.677 | 46.71 | 69.07 | 67.851 | -10.93 | 58.486 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 31.8 | 24.69 | 25.85 | [29.9, 33.7] | [22.8, 26.4] | [24.7, 27.0] | 17.81 | 25.06 | 23.137 | 26.115 | 33.275 | 31.204 | 76.887 | 76.649 | -3.113 | 51.773 |
| test_futuro | Entrenamiento | todas | alta | todos | 122718 | 37.54 | 31.95 | 32.77 | [36.5, 38.6] | [30.9, 33.0] | [31.7, 33.0] | 18.395 | 25.649 | 23.367 | 29.452 | 37.694 | 34.757 | 73.822 | 73.207 | -6.178 | 49.91 |
| test_futuro | Entrenamiento | todas | todas | calma | 118198 | 38.52 | 33.21 | 33.48 | [37.6, 39.6] | [32.3, 34.2] | [32.5, 33.8] | 17.926 | 24.849 | 22.851 | 29.158 | 37.206 | 34.35 | 74.443 | 73.665 | -5.557 | 49.572 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4520 | 17.43 | 15.08 | 18.49 | [14.0, 21.3] | [12.0, 18.2] | [15.9, 20.2] | 30.661 | 41.398 | 35.817 | 37.134 | 48.751 | 43.942 | 57.588 | 58.541 | -22.412 | 58.763 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 22.44 | 16.99 | 18.71 | [20.9, 23.9] | [15.7, 18.4] | [17.5, 19.4] | 18.035 | 24.589 | 22.416 | 23.254 | 29.623 | 27.577 | 73.542 | 73.835 | -6.458 | 48.966 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 29.47 | 23.25 | 24.09 | [27.6, 31.3] | [21.5, 25.0] | [23.2, 25.6] | 17.559 | 23.758 | 21.891 | 24.896 | 30.954 | 28.837 | 76.006 | 76.421 | -3.994 | 50.638 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 16.65 | 12 | 13.72 | [14.9, 18.5] | [10.5, 13.6] | [11.9, 14.2] | 18.383 | 25.178 | 22.866 | 22.056 | 28.612 | 26.5 | 71.744 | 71.625 | -8.256 | 47.746 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 22.44 | 16.99 | 18.71 | [20.8, 24.1] | [15.4, 18.5] | [17.5, 19.5] | 18.035 | 24.589 | 22.416 | 23.254 | 29.623 | 27.577 | 73.542 | 73.835 | -6.458 | 48.966 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 23.25 | 17.96 | 19 | [21.6, 24.9] | [16.6, 19.5] | [17.8, 19.8] | 17.502 | 23.635 | 21.928 | 22.804 | 28.808 | 27.073 | 74.132 | 74.255 | -5.868 | 48.368 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 9.19 | 7.91 | 10.62 | [4.0, 13.7] | [2.1, 12.8] | [6.9, 13.2] | 31.243 | 41.762 | 33.812 | 34.403 | 45.348 | 37.83 | 58.921 | 62.772 | -21.079 | 63.776 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 286506 | 19.211 | 27.14 | 74.126 | 73.934 | -5.874 | 52.111 |
| test | Entrenamiento | FORT | todas | todos | 43642 | 24.57 | 33.83 | 72.419 | 72.183 | -7.581 | 64.778 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.749 | 20.839 | 75.327 | 75.435 | -4.673 | 41.015 |
| test | Entrenamiento | GUAM | todas | todos | 33737 | 20.406 | 26.848 | 73.557 | 73.196 | -6.443 | 56.332 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.138 | 34.357 | 70.133 | 70.001 | -9.867 | 64.259 |
| test | Entrenamiento | MILL | todas | todos | 79128 | 16.397 | 23.137 | 76.677 | 76.304 | -3.323 | 46.612 |
| test | Entrenamiento | todas | alta | todos | 98889 | 20.689 | 29.099 | 72.973 | 73.193 | -7.027 | 55.065 |
| test | Entrenamiento | todas | baja | todos | 84086 | 17.598 | 24.417 | 75.08 | 74.325 | -4.92 | 48.886 |
| test | Entrenamiento | todas | moderada | todos | 103531 | 19.108 | 27.302 | 74.453 | 74.368 | -5.547 | 51.91 |
| test | Entrenamiento | todas | todas | calma | 279894 | 19.002 | 26.834 | 74.401 | 74.127 | -5.599 | 51.914 |
| test | Entrenamiento | todas | todas | tormenta | 6612 | 28.037 | 37.881 | 62.492 | 64.717 | -17.508 | 60.458 |
| test | Zero-shot | todas | todas | todos | 139255 | 16.433 | 22.525 | 73.867 | 73.878 | -6.133 | 44.699 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 17.617 | 24.019 | 72.293 | 72.478 | -7.707 | 45.591 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 15.421 | 21.165 | 75.211 | 75.105 | -4.789 | 43.937 |
| test | Zero-shot | todas | alta | todos | 38861 | 16.501 | 22.408 | 75.173 | 75.294 | -4.827 | 45.576 |
| test | Zero-shot | todas | baja | todos | 44574 | 17.314 | 23.982 | 72.859 | 72.864 | -7.141 | 46.489 |
| test | Zero-shot | todas | moderada | todos | 55820 | 15.683 | 21.376 | 73.762 | 73.757 | -6.238 | 42.66 |
| test | Zero-shot | todas | todas | calma | 136306 | 16.197 | 22.155 | 74.17 | 74.146 | -5.83 | 44.467 |
| test | Zero-shot | todas | todas | tormenta | 2949 | 27.349 | 35.665 | 59.851 | 61.451 | -20.149 | 55.427 |
| test_futuro | Entrenamiento | todas | todas | todos | 122718 | 18.395 | 25.649 | 73.822 | 73.207 | -6.178 | 49.91 |
| test_futuro | Entrenamiento | FORT | todas | todos | 17844 | 22.042 | 28.664 | 72.854 | 72.545 | -7.146 | 60.103 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.151 | 22.846 | 72.092 | 71.504 | -7.908 | 41.36 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 23.597 | 32.174 | 69.07 | 67.851 | -10.93 | 58.486 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48985 | 17.81 | 25.06 | 76.887 | 76.649 | -3.113 | 51.773 |
| test_futuro | Entrenamiento | todas | alta | todos | 122718 | 18.395 | 25.649 | 73.822 | 73.207 | -6.178 | 49.91 |
| test_futuro | Entrenamiento | todas | todas | calma | 118198 | 17.926 | 24.849 | 74.443 | 73.665 | -5.557 | 49.572 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4520 | 30.661 | 41.398 | 57.588 | 58.541 | -22.412 | 58.763 |
| test_futuro | Zero-shot | todas | todas | todos | 105597 | 18.035 | 24.589 | 73.542 | 73.835 | -6.458 | 48.966 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 17.559 | 23.758 | 76.006 | 76.421 | -3.994 | 50.638 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 18.383 | 25.178 | 71.744 | 71.625 | -8.256 | 47.746 |
| test_futuro | Zero-shot | todas | alta | todos | 105597 | 18.035 | 24.589 | 73.542 | 73.835 | -6.458 | 48.966 |
| test_futuro | Zero-shot | todas | todas | calma | 101500 | 17.502 | 23.635 | 74.132 | 74.255 | -5.868 | 48.368 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 31.243 | 41.762 | 58.921 | 62.772 | -21.079 | 63.776 |

Tiempo: 1025 s.
