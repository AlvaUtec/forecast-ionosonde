# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.321 | 25.755 | 3.815 | 3.176 | 4.427 | 81.605 | 59.244 |
| test | Entrenamiento | LightGBM | 189536 | 17.626 | 25.145 | 0.023 | -0.496 | 0.548 | 75.871 | 51.026 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 16.255 | 22.31 | -55.217 | -56.93 | -53.574 | 85.461 | 59.319 |
| test | Zero-shot | LightGBM | 125433 | 15.458 | 21.45 | -63.222 | -64.989 | -61.404 | 79.83 | 49.739 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.041 | 25.303 | 4.042 | 3.159 | 4.86 | 82.077 | 59.323 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.373 | 24.688 | 0.355 | -0.455 | 1.039 | 76.625 | 50.754 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 17.241 | 23.789 | -55.151 | -57.67 | -52.968 | 83.618 | 59.284 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.524 | 23.116 | -61.881 | -64.274 | -59.737 | 80.484 | 53.837 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 16.924 | 23.069 | -14.809 | -15.987 | -13.54 | 84.135 | 59.331 |
| test | EGLI | LightGBM | 57284 | 16.492 | 22.685 | -17.82 | -18.809 | -16.584 | 81.002 | 55.499 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.56 | 21.596 | 5.534 | 4.645 | 6.461 | 87.048 | 59.188 |
| test | GRAH | LightGBM | 72143 | 14.912 | 20.906 | 1.434 | 0.596 | 2.267 | 77.076 | 44.568 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.524 | 34.178 | 2.143 | 0.753 | 3.473 | 67.735 | 59.229 |
| test | JICA | LightGBM | 45290 | 24.64 | 33.566 | -1.372 | -2.672 | -0.105 | 73.027 | 69.362 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.558 | 23.308 | 3.817 | 3.08 | 4.647 | 84.872 | 59.31 |
| test | MILL | LightGBM | 72103 | 15.935 | 22.74 | 0.055 | -0.604 | 0.72 | 76.45 | 45.97 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 15.692 | 21.652 | -91.848 | -94.828 | -88.904 | 86.575 | 59.309 |
| test | PRUH | LightGBM | 68149 | 14.588 | 20.353 | -106.364 | -109.357 | -103.134 | 78.845 | 44.898 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.231 | 22.145 | -12.012 | -13.662 | -10.188 | 85.619 | 59.24 |
| test_futuro | EGLI | LightGBM | 39510 | 15.754 | 21.875 | -15.404 | -17.058 | -13.669 | 84.999 | 58.136 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.531 | 24.32 | 6.797 | 5.623 | 8.13 | 82.854 | 59.288 |
| test_futuro | GRAH | LightGBM | 33793 | 16.725 | 23.527 | 2.308 | 1.256 | 3.358 | 75.835 | 48.134 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 22.901 | 31.005 | 0.856 | -1.312 | 3.115 | 73.573 | 59.298 |
| test_futuro | JICA | LightGBM | 9528 | 22.364 | 30.606 | -1.526 | -3.636 | 0.595 | 74.675 | 64.198 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.325 | 24.609 | 2.711 | 1.34 | 4.117 | 83.423 | 59.357 |
| test_futuro | MILL | LightGBM | 40665 | 16.742 | 24.07 | -0.677 | -1.778 | 0.45 | 77.738 | 49.781 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 17.906 | 24.813 | -80.928 | -85.009 | -77.358 | 82.298 | 59.313 |
| test_futuro | PRUH | LightGBM | 59938 | 17.031 | 23.9 | -90.22 | -93.892 | -86.683 | 77.508 | 51.003 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 353 s.
