# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.41 | 25.872 | 4.284 | 3.625 | 4.889 | 81.585 | 59.492 |
| test | Entrenamiento | LightGBM | 189536 | 17.953 | 25.578 | 1.843 | 1.218 | 2.432 | 76.448 | 52.172 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 15.87 | 21.866 | -58.982 | -60.742 | -57.168 | 86.198 | 59.567 |
| test | Zero-shot | LightGBM | 125433 | 15.565 | 21.645 | -62.091 | -63.96 | -60.292 | 78.762 | 47.526 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.119 | 25.509 | 4.457 | 3.552 | 5.247 | 82.12 | 59.571 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.702 | 25.154 | 2.205 | 1.418 | 2.992 | 79.678 | 55.062 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 16.785 | 23.376 | -59.366 | -61.916 | -57.12 | 84.39 | 59.53 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.605 | 23.278 | -61.094 | -63.559 | -58.829 | 81.012 | 53.146 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 16.935 | 23.181 | -14.736 | -15.916 | -13.446 | 84.029 | 59.58 |
| test | EGLI | LightGBM | 57284 | 16.551 | 22.876 | -17.397 | -18.454 | -16.176 | 77.709 | 49.042 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.615 | 21.704 | 5.868 | 5.02 | 6.779 | 87.037 | 59.438 |
| test | GRAH | LightGBM | 72143 | 15.169 | 21.243 | 3.1 | 2.273 | 3.976 | 78.579 | 46.452 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.526 | 34.246 | 2.149 | 0.634 | 3.481 | 68.03 | 59.473 |
| test | JICA | LightGBM | 45290 | 25.115 | 34.16 | 0.548 | -0.839 | 1.868 | 72.473 | 69.2 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.738 | 23.487 | 4.851 | 4.115 | 5.753 | 84.644 | 59.559 |
| test | MILL | LightGBM | 72103 | 16.239 | 23.137 | 1.927 | 1.277 | 2.632 | 76.812 | 47.198 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 14.975 | 20.695 | -101.043 | -103.72 | -98.041 | 88.022 | 59.556 |
| test | PRUH | LightGBM | 68149 | 14.737 | 20.553 | -104.283 | -107.312 | -101.038 | 79.646 | 46.251 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.034 | 22.205 | -13.391 | -15.13 | -11.546 | 85.621 | 59.483 |
| test_futuro | EGLI | LightGBM | 39510 | 15.844 | 22.148 | -14.749 | -16.504 | -12.919 | 83.354 | 53.584 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.471 | 24.477 | 6.479 | 5.119 | 7.785 | 83.059 | 59.535 |
| test_futuro | GRAH | LightGBM | 33793 | 17.02 | 24.063 | 4 | 2.798 | 5.062 | 78.644 | 51.325 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 22.939 | 31.219 | 1.018 | -1.214 | 3.349 | 73.73 | 59.545 |
| test_futuro | JICA | LightGBM | 9528 | 22.806 | 31.156 | 0.442 | -2.007 | 2.685 | 76.732 | 68.941 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.528 | 24.853 | 3.836 | 2.451 | 5.22 | 83.305 | 59.608 |
| test_futuro | MILL | LightGBM | 40665 | 17.073 | 24.457 | 1.27 | 0.033 | 2.5 | 81.227 | 54.916 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 17.28 | 24.116 | -87.486 | -91.413 | -83.776 | 83.578 | 59.561 |
| test_futuro | PRUH | LightGBM | 59938 | 17.106 | 23.994 | -89.389 | -93.259 | -85.825 | 79.469 | 52.858 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 465 s.
