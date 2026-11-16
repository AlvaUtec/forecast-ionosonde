# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.307 | 25.733 | 3.745 | 3.116 | 4.364 | 81.588 | 59.192 |
| test | Entrenamiento | LightGBM | 189536 | 17.465 | 24.924 | -0.899 | -1.417 | -0.394 | 75.76 | 50.716 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 16.491 | 22.516 | -52.995 | -54.655 | -51.345 | 85.112 | 59.268 |
| test | Zero-shot | LightGBM | 125433 | 15.825 | 21.75 | -59.436 | -61.117 | -57.707 | 79.197 | 49.6 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.045 | 25.296 | 4.064 | 3.192 | 4.868 | 82.012 | 59.27 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.266 | 24.545 | -0.26 | -1.05 | 0.409 | 76.52 | 50.3 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 17.541 | 24.052 | -52.492 | -55.039 | -50.327 | 83.192 | 59.234 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.746 | 23.306 | -59.728 | -62.098 | -57.595 | 80.108 | 53.614 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 17.096 | 23.186 | -13.653 | -14.814 | -12.381 | 83.866 | 59.279 |
| test | EGLI | LightGBM | 57284 | 17.217 | 23.262 | -12.856 | -13.828 | -11.616 | 80.511 | 55.753 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.507 | 21.546 | 5.211 | 4.34 | 6.127 | 87.116 | 59.132 |
| test | GRAH | LightGBM | 72143 | 14.768 | 20.748 | 0.473 | -0.391 | 1.255 | 77.062 | 44.255 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.491 | 34.131 | 2.013 | 0.637 | 3.352 | 67.71 | 59.179 |
| test | JICA | LightGBM | 45290 | 24.324 | 33.158 | -2.685 | -4.018 | -1.458 | 73.372 | 69.097 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.597 | 23.334 | 4.045 | 3.32 | 4.889 | 84.773 | 59.259 |
| test | MILL | LightGBM | 72103 | 15.854 | 22.62 | -0.456 | -1.098 | 0.15 | 75.958 | 45.634 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 15.982 | 21.936 | -88.37 | -91.241 | -85.498 | 86.158 | 59.258 |
| test | PRUH | LightGBM | 68149 | 14.654 | 20.392 | -105.436 | -108.363 | -102.264 | 78.092 | 44.429 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.409 | 22.26 | -10.796 | -12.414 | -8.967 | 85.434 | 59.191 |
| test_futuro | EGLI | LightGBM | 39510 | 16.333 | 22.389 | -11.309 | -12.856 | -9.672 | 83.875 | 57.678 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.449 | 24.225 | 6.359 | 5.143 | 7.686 | 82.946 | 59.236 |
| test_futuro | GRAH | LightGBM | 33793 | 16.57 | 23.317 | 1.394 | 0.308 | 2.428 | 76.033 | 47.776 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 22.879 | 30.972 | 0.758 | -1.38 | 3.019 | 73.489 | 59.245 |
| test_futuro | JICA | LightGBM | 9528 | 22.108 | 30.257 | -2.703 | -4.747 | -0.591 | 74.255 | 62.871 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.408 | 24.68 | 3.171 | 1.862 | 4.582 | 83.234 | 59.304 |
| test_futuro | MILL | LightGBM | 40665 | 16.711 | 24.04 | -0.866 | -1.898 | 0.25 | 77.455 | 49.453 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 18.287 | 25.163 | -77.154 | -81.172 | -73.546 | 81.714 | 59.262 |
| test_futuro | PRUH | LightGBM | 59938 | 17.019 | 23.891 | -90.36 | -93.926 | -86.835 | 77.625 | 50.934 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 461 s.
