# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 20.713 | 28.704 | 14.927 | 14.341 | 15.535 | 81.633 | 66.919 |
| test | Entrenamiento | LightGBM | 189536 | 17.852 | 25.459 | 1.292 | 0.793 | 1.814 | 75.693 | 52.64 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 23.331 | 29.997 | -8.142 | -9.252 | -7.119 | 76.975 | 67.028 |
| test | Zero-shot | LightGBM | 125433 | 23.875 | 31.005 | -5.674 | -6.871 | -4.602 | 72.028 | 58.777 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 20.78 | 28.32 | 16.692 | 15.832 | 17.502 | 81.41 | 67.046 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.868 | 25.239 | 3.114 | 2.473 | 3.778 | 74.922 | 51.404 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 24.651 | 31.969 | -8.511 | -10.028 | -7.167 | 74.741 | 66.956 |
| test_futuro | Zero-shot | LightGBM | 99448 | 23.617 | 31.144 | -13.259 | -14.541 | -12.037 | 74.875 | 62.142 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 21.273 | 27.459 | 8.663 | 7.489 | 9.954 | 80.63 | 67.058 |
| test | EGLI | LightGBM | 57284 | 28.035 | 34.921 | 30.692 | 29.828 | 31.659 | 73.441 | 71.412 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 17.215 | 23.564 | 14.616 | 13.772 | 15.519 | 87.921 | 66.844 |
| test | GRAH | LightGBM | 72143 | 15.158 | 21.201 | 3.032 | 2.279 | 3.775 | 76.172 | 44.956 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 28.908 | 38.333 | 13.598 | 12.268 | 15.044 | 67.002 | 66.893 |
| test | JICA | LightGBM | 45290 | 24.847 | 33.932 | -0.526 | -1.913 | 0.825 | 74.113 | 72.813 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 19.067 | 26.215 | 16.472 | 15.671 | 17.299 | 84.53 | 67.011 |
| test | MILL | LightGBM | 72103 | 16.155 | 23.041 | 1.415 | 0.867 | 2.027 | 76.206 | 47.656 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 25.06 | 31.975 | -20.133 | -21.682 | -18.415 | 73.903 | 67.003 |
| test | PRUH | LightGBM | 68149 | 20.379 | 27.281 | -47.725 | -49.173 | -46.054 | 70.84 | 48.155 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 21.019 | 26.858 | 13.503 | 11.73 | 15.264 | 81.402 | 66.873 |
| test_futuro | EGLI | LightGBM | 39510 | 25.18 | 31.567 | 27.797 | 26.491 | 29.193 | 78.618 | 72.019 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 19.329 | 26.294 | 15.469 | 14.329 | 16.734 | 83.757 | 66.982 |
| test_futuro | GRAH | LightGBM | 33793 | 17.026 | 23.709 | 4.034 | 3.035 | 4.969 | 73.465 | 47.581 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 27.132 | 35.686 | 16.316 | 13.863 | 18.647 | 69.941 | 67.008 |
| test_futuro | JICA | LightGBM | 9528 | 23.022 | 31.437 | 1.378 | -0.678 | 3.35 | 74.192 | 65.235 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 20.497 | 27.992 | 17.767 | 16.533 | 19.216 | 82.147 | 67.109 |
| test_futuro | MILL | LightGBM | 40665 | 17.36 | 24.838 | 2.904 | 2.015 | 3.89 | 76.304 | 51.34 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 27.045 | 34.932 | -19.789 | -22.454 | -17.245 | 70.349 | 67.011 |
| test_futuro | PRUH | LightGBM | 59938 | 22.587 | 30.862 | -43.429 | -45.222 | -41.593 | 72.408 | 55.631 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 272 s.
