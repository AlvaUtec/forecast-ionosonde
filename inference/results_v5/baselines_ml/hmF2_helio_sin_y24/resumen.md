# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.313 | 25.737 | 3.776 | 3.155 | 4.392 | 81.583 | 59.181 |
| test | Entrenamiento | LightGBM | 189536 | 17.461 | 24.926 | -0.92 | -1.442 | -0.428 | 75.948 | 50.855 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 16.494 | 22.519 | -52.965 | -54.614 | -51.328 | 85.1 | 59.255 |
| test | Zero-shot | LightGBM | 125433 | 15.898 | 21.819 | -58.701 | -60.389 | -57.001 | 79.236 | 49.731 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.048 | 25.299 | 4.079 | 3.206 | 4.885 | 81.98 | 59.258 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.259 | 24.538 | -0.301 | -1.046 | 0.345 | 76.621 | 50.391 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 17.545 | 24.054 | -52.462 | -55.005 | -50.307 | 83.19 | 59.221 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.816 | 23.376 | -59.066 | -61.402 | -56.919 | 80.167 | 53.736 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 17.103 | 23.192 | -13.611 | -14.773 | -12.333 | 83.856 | 59.267 |
| test | EGLI | LightGBM | 57284 | 17.337 | 23.376 | -12.078 | -13.059 | -10.832 | 80.508 | 55.834 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.512 | 21.551 | 5.243 | 4.371 | 6.17 | 87.085 | 59.124 |
| test | GRAH | LightGBM | 72143 | 14.771 | 20.741 | 0.487 | -0.347 | 1.268 | 77.331 | 44.413 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.499 | 34.14 | 2.047 | 0.681 | 3.393 | 67.763 | 59.167 |
| test | JICA | LightGBM | 45290 | 24.284 | 33.148 | -2.854 | -4.122 | -1.609 | 73.5 | 69.188 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.602 | 23.333 | 4.071 | 3.348 | 4.904 | 84.759 | 59.247 |
| test | MILL | LightGBM | 72103 | 15.867 | 22.641 | -0.371 | -0.997 | 0.241 | 76.101 | 45.786 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 15.983 | 21.938 | -88.363 | -91.248 | -85.53 | 86.147 | 59.245 |
| test | PRUH | LightGBM | 68149 | 14.689 | 20.419 | -104.956 | -107.872 | -101.857 | 78.167 | 44.601 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.415 | 22.265 | -10.756 | -12.359 | -8.925 | 85.444 | 59.178 |
| test_futuro | EGLI | LightGBM | 39510 | 16.49 | 22.533 | -10.252 | -11.765 | -8.656 | 84.12 | 57.923 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.452 | 24.232 | 6.38 | 5.163 | 7.706 | 82.925 | 59.224 |
| test_futuro | GRAH | LightGBM | 33793 | 16.574 | 23.305 | 1.42 | 0.376 | 2.486 | 76.031 | 47.815 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 22.883 | 30.975 | 0.779 | -1.363 | 3.027 | 73.405 | 59.235 |
| test_futuro | JICA | LightGBM | 9528 | 21.982 | 30.148 | -3.29 | -5.242 | -1.3 | 74.99 | 62.985 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.409 | 24.681 | 3.179 | 1.858 | 4.604 | 83.204 | 59.293 |
| test_futuro | MILL | LightGBM | 40665 | 16.722 | 24.068 | -0.798 | -1.835 | 0.28 | 77.494 | 49.581 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 18.289 | 25.164 | -77.137 | -81.146 | -73.529 | 81.704 | 59.25 |
| test_futuro | PRUH | LightGBM | 59938 | 17.031 | 23.915 | -90.222 | -93.821 | -86.882 | 77.56 | 50.977 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 626 s.
