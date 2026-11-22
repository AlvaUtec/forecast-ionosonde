# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=31, learning_rate=0.1, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 36.405 | 46.926 | 51.596 | 50.985 | 52.351 | 79.21 | 112.737 |
| test | Entrenamiento | LightGBM | 189536 | 30.458 | 40.77 | 42.145 | 41.194 | 43.299 | 77.152 | 86.478 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 58.724 | 69.838 | 57.036 | 56.227 | 57.86 | 53.341 | 112.734 |
| test | Zero-shot | LightGBM | 125433 | 52.906 | 64.299 | 52.311 | 51.717 | 52.864 | 45.695 | 92.176 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 41.154 | 52.215 | 57.935 | 57.099 | 58.779 | 75.764 | 112.74 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 39.192 | 48.224 | 55.83 | 54.876 | 56.821 | 62.428 | 78.62 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 82.999 | 98.282 | 67.772 | 67.228 | 68.272 | 37.21 | 112.763 |
| test_futuro | Zero-shot | LightGBM | 99448 | 55.997 | 64.755 | 52.232 | 51.581 | 52.842 | 37.744 | 86.633 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 38.336 | 46.405 | 49.316 | 48.502 | 50.273 | 74.59 | 112.732 |
| test | EGLI | LightGBM | 57284 | 65.742 | 76.385 | 70.445 | 69.95 | 71.035 | 40.556 | 113.438 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 32.147 | 40.052 | 54.278 | 53.163 | 55.333 | 83.084 | 112.696 |
| test | GRAH | LightGBM | 72143 | 28.27 | 35.756 | 48.006 | 46.385 | 49.6 | 74.21 | 78.309 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 50.89 | 63.547 | 50.919 | 49.629 | 52.116 | 63.334 | 112.788 |
| test | JICA | LightGBM | 45290 | 43.241 | 56.797 | 42.236 | 40.595 | 43.822 | 77.059 | 118.658 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 31.568 | 40.581 | 49.55 | 48.755 | 50.424 | 85.307 | 112.747 |
| test | MILL | LightGBM | 72103 | 24.62 | 32.619 | 35.312 | 33.936 | 36.627 | 80.155 | 74.439 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 75.861 | 84.658 | 60.315 | 59.455 | 61.141 | 35.48 | 112.736 |
| test | PRUH | LightGBM | 68149 | 42.117 | 52.011 | 28.519 | 27.594 | 29.393 | 50.014 | 74.304 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 34.784 | 44.597 | 47.733 | 46.668 | 48.793 | 81.62 | 112.794 |
| test_futuro | EGLI | LightGBM | 39510 | 55.701 | 63.044 | 67.36 | 66.566 | 68.115 | 46.844 | 103.762 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 38.188 | 46.68 | 57.215 | 55.686 | 58.525 | 80.623 | 112.755 |
| test_futuro | GRAH | LightGBM | 33793 | 38.086 | 46.848 | 57.099 | 55.609 | 58.621 | 66.239 | 77.731 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 53.83 | 65.498 | 57.821 | 56.15 | 59.462 | 59.079 | 112.742 |
| test_futuro | JICA | LightGBM | 9528 | 44.527 | 57.399 | 49.008 | 46.553 | 51.321 | 66.184 | 98.022 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 40.649 | 53.055 | 58.534 | 57.483 | 59.521 | 75.635 | 112.727 |
| test_futuro | MILL | LightGBM | 40665 | 38.862 | 46.982 | 56.627 | 55.464 | 57.736 | 58.382 | 74.812 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 114.782 | 121.307 | 71.775 | 71.184 | 72.432 | 7.937 | 112.742 |
| test_futuro | PRUH | LightGBM | 59938 | 56.192 | 65.858 | 42.346 | 41.348 | 43.513 | 31.746 | 75.342 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 337 s.
