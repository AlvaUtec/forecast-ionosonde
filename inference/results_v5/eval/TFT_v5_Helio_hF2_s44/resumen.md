# Evaluación TFT_v5_Helio_hF2_s44 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.218 | 34.888 | 29.42 | -4.161 |
| test | Entrenamiento | Pers | 189750 | 41.202 | 59.03 | 50.047 | 1.333 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 39.871 | -0.121 |
| test | Entrenamiento | Clim | 189750 | 27.357 | 39.894 | 35.082 | -1.466 |
| test | Zero-shot | TFT | 125018 | 27.236 | 39.97 | 35.614 | -1.694 |
| test | Zero-shot | Pers | 125018 | 36.063 | 51.852 | 44.961 | 0.989 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 37.626 | 0.063 |
| test | Zero-shot | Clim | 125018 | 22.539 | 34.123 | 30.215 | -2.849 |
| test_futuro | Entrenamiento | TFT | 83344 | 19.875 | 33.529 | 27.254 | -3.672 |
| test_futuro | Entrenamiento | Pers | 83344 | 38.097 | 55.053 | 46.673 | 0.215 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 36.949 | 0.111 |
| test_futuro | Entrenamiento | Clim | 83344 | 23.198 | 37.065 | 30.745 | -7.524 |
| test_futuro | Zero-shot | TFT | 98918 | 31.613 | 46.852 | 38.91 | -5.39 |
| test_futuro | Zero-shot | Pers | 98918 | 40.408 | 58.183 | 48.597 | 2.764 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 41.127 | 0.113 |
| test_futuro | Zero-shot | Clim | 98918 | 27.034 | 41.162 | 34.256 | -12.55 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

(vacío)

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209285 | 21.698 | 35.867 | 74.39 | 74.15 | -5.61 | 57.191 |
| test | Entrenamiento | GRAH | todas | todos | 79224 | 20.241 | 33.109 | 74.816 | 74.751 | -5.184 | 54.945 |
| test | Entrenamiento | JICA | todas | todos | 50934 | 26.688 | 42.49 | 70.232 | 70.243 | -9.768 | 62.261 |
| test | Entrenamiento | MILL | todas | todos | 79127 | 19.944 | 33.808 | 76.64 | 76.202 | -3.36 | 56.177 |
| test | Entrenamiento | todas | alta | todos | 68169 | 21.732 | 35.221 | 74.015 | 74.149 | -5.985 | 57.188 |
| test | Entrenamiento | todas | baja | todos | 69430 | 22.253 | 37.42 | 73.817 | 73.329 | -6.183 | 58.741 |
| test | Entrenamiento | todas | moderada | todos | 71686 | 21.128 | 34.927 | 75.302 | 74.974 | -4.698 | 55.693 |
| test | Entrenamiento | todas | todas | calma | 204762 | 21.518 | 35.601 | 74.605 | 74.276 | -5.395 | 57.103 |
| test | Entrenamiento | todas | todas | tormenta | 4523 | 29.841 | 46.349 | 64.647 | 66.148 | -15.353 | 61.165 |
| test | Zero-shot | todas | todas | todos | 138860 | 27.865 | 41.118 | 61.008 | 60.9 | -18.992 | 58.499 |
| test | Zero-shot | EGLI | todas | todos | 63842 | 21.889 | 34.329 | 71.035 | 70.672 | -8.965 | 58.262 |
| test | Zero-shot | PRUH | todas | todos | 75018 | 32.951 | 46.115 | 52.475 | 52.377 | -27.525 | 58.7 |
| test | Zero-shot | todas | alta | todos | 38811 | 29.82 | 44.005 | 58.025 | 58.108 | -21.975 | 55.045 |
| test | Zero-shot | todas | baja | todos | 44275 | 30.543 | 46.21 | 63.2 | 63.018 | -16.8 | 69.362 |
| test | Zero-shot | todas | moderada | todos | 55774 | 24.38 | 34.157 | 61.344 | 61.042 | -18.656 | 52.278 |
| test | Zero-shot | todas | todas | calma | 135955 | 27.683 | 40.893 | 61.13 | 61.027 | -18.87 | 58.337 |
| test | Zero-shot | todas | todas | tormenta | 2905 | 36.403 | 50.544 | 55.318 | 55.719 | -24.682 | 66.08 |
| test_futuro | Entrenamiento | todas | todas | todos | 104132 | 20.188 | 34.074 | 74.447 | 73.936 | -5.553 | 53.947 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43810 | 20.078 | 34.299 | 75.259 | 75.061 | -4.741 | 56.801 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11729 | 22.847 | 35.563 | 67.184 | 65.756 | -12.816 | 49.632 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48593 | 19.646 | 33.499 | 75.468 | 74.885 | -4.532 | 52.416 |
| test_futuro | Entrenamiento | todas | alta | todos | 104132 | 20.188 | 34.074 | 74.447 | 73.936 | -5.553 | 53.947 |
| test_futuro | Entrenamiento | todas | todas | calma | 100111 | 19.841 | 33.595 | 74.89 | 74.213 | -5.11 | 53.795 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4021 | 28.835 | 44.368 | 63.417 | 63.311 | -16.583 | 57.741 |
| test_futuro | Zero-shot | todas | todas | todos | 105106 | 31.467 | 46.809 | 56.191 | 56.804 | -23.809 | 53.741 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44134 | 21.447 | 34.368 | 69.611 | 69.158 | -10.389 | 51.931 |
| test_futuro | Zero-shot | PRUH | todas | todos | 60972 | 38.72 | 54.057 | 46.477 | 46.35 | -33.523 | 55.052 |
| test_futuro | Zero-shot | todas | alta | todos | 105106 | 31.467 | 46.809 | 56.191 | 56.804 | -23.809 | 53.741 |
| test_futuro | Zero-shot | todas | todas | calma | 101081 | 30.845 | 45.759 | 56.464 | 57.013 | -23.536 | 53.312 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4025 | 47.082 | 68.075 | 49.342 | 49.475 | -30.658 | 64.53 |

Tiempo: 198 s.
