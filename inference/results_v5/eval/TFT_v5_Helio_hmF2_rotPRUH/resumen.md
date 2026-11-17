# Evaluación TFT_v5_Helio_hmF2_rotPRUH (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['PRUH', 'JICA', 'GRAH', 'MILL', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 185582 | 17.165 | 24.195 | 21.602 | 1.407 |
| test | Entrenamiento | Pers | 185582 | 34.108 | 47.543 | 40.777 | -0.487 |
| test | Entrenamiento | PersDiurna | 185582 | 22.972 | 32.523 | 29.208 | -0.026 |
| test | Entrenamiento | Clim | 185582 | 29.452 | 38.292 | 34.613 | -4.421 |
| test | Entrenamiento | IRI | 185582 | 28.103 | 37.219 | 32.84 | 13.095 |
| test | Entrenamiento | IRI81 | 185582 | 29.067 | 38.074 | 33.744 | 15.012 |
| test | Zero-shot | TFT | 129387 | 35.128 | 44.464 | 41.642 | 3.86 |
| test | Zero-shot | Pers | 129387 | 34.14 | 45.459 | 40.593 | 0.926 |
| test | Zero-shot | PersDiurna | 129387 | 21.656 | 30.332 | 28.193 | -0.018 |
| test | Zero-shot | Clim | 129387 | 24.436 | 31.624 | 29.599 | -2.851 |
| test | Zero-shot | IRI | 129387 | 24.353 | 32.109 | 29.452 | 9.335 |
| test | Zero-shot | IRI81 | 129387 | 24.922 | 32.434 | 29.943 | 10.64 |
| test_futuro | Entrenamiento | TFT | 103259 | 17.013 | 23.838 | 21.524 | 2.339 |
| test_futuro | Entrenamiento | Pers | 103259 | 34.352 | 47.181 | 40.652 | -0.471 |
| test_futuro | Entrenamiento | PersDiurna | 103259 | 23.21 | 32.415 | 29.308 | -0.077 |
| test_futuro | Entrenamiento | Clim | 103259 | 38.537 | 46.767 | 43.494 | -35.52 |
| test_futuro | Entrenamiento | IRI | 103259 | 25.367 | 32.783 | 30.912 | 10.894 |
| test_futuro | Entrenamiento | IRI81 | 103259 | 26.381 | 33.711 | 31.817 | 12.818 |
| test_futuro | Zero-shot | TFT | 80175 | 35.475 | 45.76 | 44.167 | 5.168 |
| test_futuro | Zero-shot | Pers | 80175 | 35.199 | 48.059 | 41.811 | 2.656 |
| test_futuro | Zero-shot | PersDiurna | 80175 | 21.474 | 30.292 | 28.534 | -0.037 |
| test_futuro | Zero-shot | Clim | 80175 | 36.044 | 43.535 | 39.405 | -33.235 |
| test_futuro | Zero-shot | IRI | 80175 | 25.347 | 31.818 | 29.825 | 11.5 |
| test_futuro | Zero-shot | IRI81 | 80175 | 26.599 | 33.071 | 30.901 | 13.031 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205078 | 38.65 | 34.62 | 34.06 | [37.9, 39.4] | [33.8, 35.4] | [33.4, 34.4] | 17.37 | 24.533 | 21.891 | 28.312 | 37.522 | 33.199 | 77.679 | 77.487 | -2.321 | 50.686 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 41.48 | 34.81 | 36.3 | [40.4, 42.6] | [33.6, 36.1] | [35.1, 36.7] | 14.912 | 20.797 | 18.849 | 25.482 | 31.903 | 29.591 | 78.245 | 78.386 | -1.755 | 44.684 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 41.82 | 38.77 | 37.55 | [40.7, 42.9] | [37.6, 39.9] | [36.5, 38.2] | 24.836 | 33.513 | 30.357 | 42.687 | 54.732 | 48.607 | 73.539 | 73.149 | -6.461 | 68.102 |
| test | Entrenamiento | PRUH | todas | todos | 75079 | 30.87 | 24.19 | 26.22 | [29.6, 32.1] | [23.0, 25.4] | [25.3, 27.0] | 14.901 | 20.669 | 19.312 | 21.554 | 27.265 | 26.177 | 79.887 | 79.606 | -0.113 | 45.212 |
| test | Entrenamiento | todas | alta | todos | 62196 | 39.53 | 36.49 | 35.07 | [38.1, 41.0] | [34.9, 37.9] | [33.8, 35.7] | 18.319 | 26.053 | 22.173 | 30.293 | 41.024 | 34.152 | 77.309 | 77.554 | -2.691 | 53.872 |
| test | Entrenamiento | todas | baja | todos | 69622 | 36.98 | 32.02 | 31.97 | [35.8, 38.2] | [30.8, 33.3] | [31.2, 32.7] | 16.544 | 23.104 | 21.615 | 26.254 | 33.985 | 31.771 | 78.26 | 77.667 | -1.74 | 48.032 |
| test | Entrenamiento | todas | moderada | todos | 73260 | 39.31 | 34.81 | 35 | [37.9, 40.6] | [33.4, 36.1] | [33.9, 35.8] | 17.348 | 24.523 | 21.889 | 28.586 | 37.615 | 33.677 | 77.441 | 77.246 | -2.559 | 50.504 |
| test | Entrenamiento | todas | todas | calma | 200344 | 39.13 | 35.14 | 34.37 | [38.4, 39.9] | [34.3, 35.9] | [33.7, 34.8] | 17.136 | 24.162 | 21.659 | 28.151 | 37.252 | 33.004 | 78.06 | 77.766 | -1.94 | 50.522 |
| test | Entrenamiento | todas | todas | tormenta | 4734 | 22.43 | 22.26 | 22.05 | [17.6, 26.9] | [16.8, 27.2] | [18.6, 24.8] | 27.247 | 36.984 | 31.088 | 35.126 | 47.575 | 39.88 | 61.534 | 64.352 | -18.466 | 57.62 |
| test | Zero-shot | todas | todas | todos | 143304 | -43.94 | -37.54 | -41.22 | [-45.5, -42.2] | [-39.1, -35.9] | [-42.4, -40.1] | 35.474 | 44.873 | 42.034 | 24.645 | 32.625 | 29.765 | 43.361 | 42.923 | -36.639 | 50.967 |
| test | Zero-shot | EGLI | todas | todos | 64176 | -50.38 | -42.94 | -45.93 | [-52.4, -48.4] | [-45.2, -40.8] | [-48.6, -45.6] | 35.985 | 44.909 | 42.388 | 23.929 | 31.418 | 29.046 | 42.41 | 42.184 | -37.59 | 50.947 |
| test | Zero-shot | MILL | todas | todos | 79128 | -38.98 | -33.57 | -37.46 | [-41.1, -36.9] | [-35.5, -31.5] | [-38.1, -35.3] | 35.059 | 44.843 | 41.739 | 25.226 | 33.571 | 30.364 | 44.132 | 43.54 | -35.868 | 50.983 |
| test | Zero-shot | todas | alta | todos | 44773 | -49.66 | -50.95 | -50.58 | [-53.2, -46.1] | [-54.5, -47.5] | [-54.0, -48.8] | 35.443 | 45.489 | 42.049 | 23.682 | 30.136 | 27.924 | 48.17 | 47.838 | -31.83 | 56.353 |
| test | Zero-shot | todas | baja | todos | 44351 | -34.18 | -22.13 | -29.04 | [-36.5, -32.0] | [-24.1, -20.3] | [-30.0, -27.2] | 37.489 | 46.859 | 44.37 | 27.939 | 38.368 | 34.386 | 38.545 | 38.207 | -41.455 | 48.785 |
| test | Zero-shot | todas | moderada | todos | 54180 | -48.82 | -45.43 | -47.25 | [-51.5, -46.2] | [-48.1, -43.0] | [-49.2, -45.5] | 33.849 | 42.642 | 39.867 | 22.745 | 29.321 | 27.074 | 43.33 | 43.085 | -36.67 | 48.303 |
| test | Zero-shot | todas | todas | calma | 140496 | -44.42 | -37.94 | -41.43 | [-46.1, -42.8] | [-39.6, -36.3] | [-42.7, -40.5] | 35.289 | 44.57 | 41.804 | 24.434 | 32.31 | 29.558 | 43.414 | 43.027 | -36.586 | 50.848 |
| test | Zero-shot | todas | todas | tormenta | 2808 | -27.01 | -27.07 | -24.96 | [-34.1, -20.0] | [-34.5, -19.5] | [-29.9, -19.6] | 44.715 | 58.019 | 49.407 | 35.207 | 45.661 | 39.539 | 40.705 | 41.25 | -39.295 | 56.952 |
| test_futuro | Entrenamiento | todas | todas | todos | 116938 | 33.64 | 27.56 | 29.93 | [32.4, 34.7] | [26.3, 28.7] | [28.0, 29.5] | 17.193 | 24.214 | 21.853 | 25.909 | 33.428 | 31.188 | 77.165 | 76.306 | -2.835 | 49.767 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 41.47 | 33.42 | 37.18 | [40.3, 42.7] | [32.2, 34.6] | [34.7, 36.4] | 15.997 | 22.459 | 20.005 | 27.33 | 33.732 | 31.844 | 75.856 | 75.108 | -4.144 | 44.998 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 40.02 | 34.44 | 31.74 | [37.4, 42.4] | [31.7, 37.0] | [28.7, 32.6] | 24.205 | 33.225 | 31.882 | 40.357 | 50.677 | 46.71 | 71.387 | 70.505 | -8.613 | 61.53 |
| test_futuro | Entrenamiento | PRUH | todas | todos | 61049 | 24.37 | 18.49 | 20.14 | [22.8, 25.9] | [17.0, 19.9] | [18.6, 20.6] | 16.681 | 23.322 | 21.162 | 22.056 | 28.612 | 26.5 | 79.238 | 79.04 | -0.762 | 50.896 |
| test_futuro | Entrenamiento | todas | alta | todos | 116938 | 33.64 | 27.56 | 29.93 | [32.6, 34.8] | [26.5, 28.8] | [28.1, 29.5] | 17.193 | 24.214 | 21.853 | 25.909 | 33.428 | 31.188 | 77.165 | 76.306 | -2.835 | 49.767 |
| test_futuro | Entrenamiento | todas | todas | calma | 112009 | 34.55 | 28.82 | 30.57 | [33.5, 35.7] | [27.6, 30.0] | [28.7, 30.2] | 16.651 | 23.226 | 21.309 | 25.44 | 32.629 | 30.69 | 77.776 | 76.701 | -2.224 | 49.217 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4929 | 19.27 | 15.58 | 20.09 | [15.7, 22.5] | [12.2, 18.8] | [17.7, 22.1] | 29.516 | 40.642 | 34.522 | 36.559 | 48.144 | 43.198 | 63.279 | 63.938 | -16.721 | 62.282 |
| test_futuro | Zero-shot | todas | todas | todos | 93533 | -44.52 | -48.02 | -50.21 | [-47.0, -42.0] | [-50.2, -45.8] | [-55.4, -52.0] | 36.902 | 47.647 | 45.212 | 25.534 | 32.191 | 30.099 | 47.252 | 46.116 | -32.748 | 55.532 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | -52.22 | -56.25 | -59.77 | [-55.1, -49.2] | [-59.5, -53.0] | [-66.2, -61.4] | 37.897 | 48.364 | 46.074 | 24.896 | 30.954 | 28.837 | 44.943 | 44.007 | -35.057 | 55.603 |
| test_futuro | Zero-shot | MILL | todas | todos | 48985 | -37.84 | -41.2 | -42.47 | [-40.9, -35.1] | [-43.8, -38.6] | [-47.3, -43.5] | 35.997 | 46.986 | 44.457 | 26.115 | 33.275 | 31.204 | 49.352 | 47.964 | -30.648 | 55.467 |
| test_futuro | Zero-shot | todas | alta | todos | 93533 | -44.52 | -48.02 | -50.21 | [-47.0, -41.9] | [-50.3, -45.7] | [-55.3, -52.0] | 36.902 | 47.647 | 45.212 | 25.534 | 32.191 | 30.099 | 47.252 | 46.116 | -32.748 | 55.532 |
| test_futuro | Zero-shot | todas | todas | calma | 90205 | -45.3 | -49.33 | -51.47 | [-48.1, -42.8] | [-51.8, -47.0] | [-56.7, -53.0] | 36.571 | 47.097 | 44.815 | 25.169 | 31.54 | 29.587 | 47.279 | 46.145 | -32.721 | 55.224 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3328 | -29.38 | -30.57 | -34.34 | [-36.2, -23.3] | [-37.4, -25.3] | [-42.7, -29.1] | 45.867 | 60.688 | 52.796 | 35.452 | 46.479 | 39.301 | 46.514 | 45.318 | -33.486 | 63.866 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 205078 | 17.37 | 24.533 | 77.679 | 77.487 | -2.321 | 50.686 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.912 | 20.797 | 78.245 | 78.386 | -1.755 | 44.684 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 24.836 | 33.513 | 73.539 | 73.149 | -6.461 | 68.102 |
| test | Entrenamiento | PRUH | todas | todos | 75079 | 14.901 | 20.669 | 79.887 | 79.606 | -0.113 | 45.212 |
| test | Entrenamiento | todas | alta | todos | 62196 | 18.319 | 26.053 | 77.309 | 77.554 | -2.691 | 53.872 |
| test | Entrenamiento | todas | baja | todos | 69622 | 16.544 | 23.104 | 78.26 | 77.667 | -1.74 | 48.032 |
| test | Entrenamiento | todas | moderada | todos | 73260 | 17.348 | 24.523 | 77.441 | 77.246 | -2.559 | 50.504 |
| test | Entrenamiento | todas | todas | calma | 200344 | 17.136 | 24.162 | 78.06 | 77.766 | -1.94 | 50.522 |
| test | Entrenamiento | todas | todas | tormenta | 4734 | 27.247 | 36.984 | 61.534 | 64.352 | -18.466 | 57.62 |
| test | Zero-shot | todas | todas | todos | 143304 | 35.474 | 44.873 | 43.361 | 42.923 | -36.639 | 50.967 |
| test | Zero-shot | EGLI | todas | todos | 64176 | 35.985 | 44.909 | 42.41 | 42.184 | -37.59 | 50.947 |
| test | Zero-shot | MILL | todas | todos | 79128 | 35.059 | 44.843 | 44.132 | 43.54 | -35.868 | 50.983 |
| test | Zero-shot | todas | alta | todos | 44773 | 35.443 | 45.489 | 48.17 | 47.838 | -31.83 | 56.353 |
| test | Zero-shot | todas | baja | todos | 44351 | 37.489 | 46.859 | 38.545 | 38.207 | -41.455 | 48.785 |
| test | Zero-shot | todas | moderada | todos | 54180 | 33.849 | 42.642 | 43.33 | 43.085 | -36.67 | 48.303 |
| test | Zero-shot | todas | todas | calma | 140496 | 35.289 | 44.57 | 43.414 | 43.027 | -36.586 | 50.848 |
| test | Zero-shot | todas | todas | tormenta | 2808 | 44.715 | 58.019 | 40.705 | 41.25 | -39.295 | 56.952 |
| test_futuro | Entrenamiento | todas | todas | todos | 116938 | 17.193 | 24.214 | 77.165 | 76.306 | -2.835 | 49.767 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 15.997 | 22.459 | 75.856 | 75.108 | -4.144 | 44.998 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.205 | 33.225 | 71.387 | 70.505 | -8.613 | 61.53 |
| test_futuro | Entrenamiento | PRUH | todas | todos | 61049 | 16.681 | 23.322 | 79.238 | 79.04 | -0.762 | 50.896 |
| test_futuro | Entrenamiento | todas | alta | todos | 116938 | 17.193 | 24.214 | 77.165 | 76.306 | -2.835 | 49.767 |
| test_futuro | Entrenamiento | todas | todas | calma | 112009 | 16.651 | 23.226 | 77.776 | 76.701 | -2.224 | 49.217 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4929 | 29.516 | 40.642 | 63.279 | 63.938 | -16.721 | 62.282 |
| test_futuro | Zero-shot | todas | todas | todos | 93533 | 36.902 | 47.647 | 47.252 | 46.116 | -32.748 | 55.532 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44548 | 37.897 | 48.364 | 44.943 | 44.007 | -35.057 | 55.603 |
| test_futuro | Zero-shot | MILL | todas | todos | 48985 | 35.997 | 46.986 | 49.352 | 47.964 | -30.648 | 55.467 |
| test_futuro | Zero-shot | todas | alta | todos | 93533 | 36.902 | 47.647 | 47.252 | 46.116 | -32.748 | 55.532 |
| test_futuro | Zero-shot | todas | todas | calma | 90205 | 36.571 | 47.097 | 47.279 | 46.145 | -32.721 | 55.224 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3328 | 45.867 | 60.688 | 46.514 | 45.318 | -33.486 | 63.866 |

Tiempo: 795 s.
