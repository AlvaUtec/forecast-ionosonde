# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.396 | 25.817 | 4.21 | 3.559 | 4.815 | 81.612 | 59.514 |
| test | Entrenamiento | LightGBM | 189536 | 17.606 | 25.11 | -0.088 | -0.67 | 0.462 | 75.928 | 50.983 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 15.92 | 21.958 | -58.479 | -60.274 | -56.774 | 86.186 | 59.588 |
| test | Zero-shot | LightGBM | 125433 | 15.77 | 21.801 | -59.985 | -61.717 | -58.195 | 79.409 | 50.023 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.106 | 25.461 | 4.391 | 3.532 | 5.112 | 82.101 | 59.592 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.449 | 24.857 | 0.789 | 0.088 | 1.514 | 77.113 | 51.221 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 16.897 | 23.487 | -58.305 | -60.898 | -56.059 | 84.371 | 59.551 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.728 | 23.436 | -59.906 | -62.388 | -57.767 | 80.738 | 54.354 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 17.041 | 23.224 | -14.021 | -15.13 | -12.732 | 83.978 | 59.601 |
| test | EGLI | LightGBM | 57284 | 16.955 | 23.129 | -14.599 | -15.601 | -13.444 | 80.38 | 55.65 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.613 | 21.654 | 5.855 | 5.001 | 6.813 | 87.034 | 59.46 |
| test | GRAH | LightGBM | 72143 | 14.902 | 20.928 | 1.365 | 0.602 | 2.17 | 77.258 | 44.548 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.518 | 34.124 | 2.12 | 0.662 | 3.457 | 67.913 | 59.495 |
| test | JICA | LightGBM | 45290 | 24.413 | 33.282 | -2.313 | -3.636 | -0.995 | 73.197 | 68.751 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.707 | 23.484 | 4.676 | 3.953 | 5.543 | 84.793 | 59.579 |
| test | MILL | LightGBM | 72103 | 16.036 | 22.879 | 0.688 | -0.001 | 1.424 | 76.313 | 46.261 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 14.978 | 20.834 | -100.997 | -103.967 | -97.987 | 88.042 | 59.578 |
| test | PRUH | LightGBM | 68149 | 14.775 | 20.618 | -103.766 | -106.758 | -100.538 | 78.592 | 45.293 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.031 | 22.116 | -13.41 | -15.08 | -11.605 | 85.849 | 59.505 |
| test_futuro | EGLI | LightGBM | 39510 | 16.045 | 22.318 | -13.313 | -14.986 | -11.605 | 84.5 | 57.882 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.479 | 24.432 | 6.522 | 5.248 | 7.852 | 82.988 | 59.556 |
| test_futuro | GRAH | LightGBM | 33793 | 16.774 | 23.739 | 2.596 | 1.501 | 3.608 | 76.329 | 48.211 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 23.014 | 31.179 | 1.343 | -0.867 | 3.594 | 73.31 | 59.567 |
| test_futuro | JICA | LightGBM | 9528 | 22.07 | 30.298 | -2.877 | -4.916 | -0.892 | 74.864 | 63.812 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.478 | 24.8 | 3.561 | 2.178 | 4.946 | 83.423 | 59.628 |
| test_futuro | MILL | LightGBM | 40665 | 16.927 | 24.345 | 0.421 | -0.678 | 1.531 | 78.291 | 50.773 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 17.468 | 24.349 | -85.464 | -89.549 | -81.62 | 83.396 | 59.581 |
| test_futuro | PRUH | LightGBM | 59938 | 17.178 | 24.145 | -88.592 | -92.144 | -85.015 | 78.258 | 52.029 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 530 s.
