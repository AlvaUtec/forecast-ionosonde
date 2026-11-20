# Evaluación TFT_v5_Base_hF2_s44 (checkpoint last-epoch=1.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.702 | 35.326 | 29.83 | -4.734 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 28.506 | 41.284 | 36.797 | -1.171 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 20.377 | 34.207 | 27.634 | -4.568 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 31.574 | 47.244 | 38.732 | -2.595 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 22.172 | 36.292 | 79.241 | 78.734 | -0.759 | 66.035 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.555 | 32.984 | 80.284 | 79.926 | 0.284 | 66.034 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 27.684 | 43.832 | 76.65 | 76.144 | -3.35 | 74.65 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 20.244 | 34.026 | 79.865 | 79.184 | -0.135 | 60.489 |
| test | Entrenamiento | todas | alta | todos | 68169 | 22.366 | 36.036 | 79.359 | 79.068 | -0.641 | 66.804 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.488 | 37.426 | 77.155 | 76.594 | -2.845 | 65.876 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.682 | 35.409 | 81.15 | 80.527 | 1.15 | 65.456 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.942 | 35.951 | 79.58 | 78.97 | -0.42 | 66.069 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 32.582 | 49.321 | 63.896 | 65.49 | -16.104 | 64.478 |
| test | Zero-shot | todas | todas | todos | 138860 | 29.137 | 42.388 | 62.456 | 62.283 | -17.544 | 63.462 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 22.09 | 34.294 | 69.998 | 69.802 | -10.002 | 55.242 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 35.133 | 48.218 | 56.039 | 55.726 | -23.961 | 70.458 |
| test | Zero-shot | todas | alta | todos | 38811 | 31.075 | 45.545 | 60.143 | 60.246 | -19.857 | 59.581 |
| test | Zero-shot | todas | baja | todos | 44275 | 31.869 | 47.321 | 65.141 | 64.661 | -14.859 | 76.201 |
| test | Zero-shot | todas | moderada | todos | 55774 | 25.619 | 35.388 | 61.936 | 61.647 | -18.064 | 56.051 |
| test | Zero-shot | todas | todas | calma | 135955 | 28.968 | 42.169 | 62.648 | 62.445 | -17.352 | 63.413 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 37.011 | 51.625 | 53.494 | 55.292 | -26.506 | 65.758 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.623 | 34.615 | 78.255 | 77.942 | -1.745 | 60.454 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 20.696 | 35.262 | 79.24 | 79.35 | -0.76 | 67.052 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 23.713 | 36.163 | 76.648 | 75.623 | -3.352 | 62.833 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.812 | 33.631 | 77.754 | 77.061 | -2.246 | 53.932 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.623 | 34.615 | 78.255 | 77.942 | -1.745 | 60.454 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 20.219 | 34.057 | 78.875 | 78.349 | -1.125 | 60.4 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 30.674 | 46.389 | 62.795 | 62.241 | -17.205 | 61.792 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 31.462 | 47.228 | 61.177 | 61.54 | -18.823 | 60.732 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.183 | 34.062 | 71.403 | 70.91 | -8.597 | 50.31 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 38.902 | 54.82 | 53.776 | 53.61 | -26.224 | 68.276 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 31.462 | 47.228 | 61.177 | 61.54 | -18.823 | 60.732 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 30.864 | 46.252 | 61.663 | 61.859 | -18.337 | 60.531 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 46.49 | 67.244 | 48.969 | 49.504 | -31.031 | 65.786 |

Tiempo: 199 s.
