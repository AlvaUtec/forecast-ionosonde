# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.318 | 25.746 | 3.801 | 3.145 | 4.422 | 81.631 | 59.214 |
| test | Entrenamiento | LightGBM | 189536 | 17.474 | 24.945 | -0.843 | -1.367 | -0.323 | 75.964 | 50.936 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 15.801 | 21.756 | -59.675 | -61.413 | -57.918 | 86.225 | 59.286 |
| test | Zero-shot | LightGBM | 125433 | 15.516 | 21.512 | -62.612 | -64.266 | -60.853 | 76.961 | 45.655 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.023 | 25.284 | 3.948 | 3.088 | 4.75 | 82.073 | 59.29 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.304 | 24.585 | -0.042 | -0.798 | 0.599 | 77.575 | 51.602 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 16.716 | 23.181 | -60.02 | -62.454 | -57.786 | 84.565 | 59.251 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.518 | 23.143 | -61.935 | -64.395 | -59.76 | 79.109 | 50.887 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 16.944 | 23.129 | -14.672 | -15.75 | -13.435 | 83.926 | 59.299 |
| test | EGLI | LightGBM | 57284 | 16.493 | 22.737 | -17.809 | -18.719 | -16.69 | 75.518 | 46.783 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.507 | 21.54 | 5.215 | 4.359 | 6.103 | 87.188 | 59.16 |
| test | GRAH | LightGBM | 72143 | 14.787 | 20.764 | 0.597 | -0.261 | 1.414 | 77.873 | 45.129 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.484 | 34.145 | 1.988 | 0.568 | 3.358 | 67.805 | 59.199 |
| test | JICA | LightGBM | 45290 | 24.304 | 33.174 | -2.773 | -4.105 | -1.48 | 72.742 | 68.336 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.629 | 23.365 | 4.225 | 3.502 | 5.052 | 84.755 | 59.278 |
| test | MILL | LightGBM | 72103 | 15.874 | 22.653 | -0.33 | -0.973 | 0.297 | 76.079 | 45.816 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 14.84 | 20.53 | -102.868 | -105.865 | -99.718 | 88.157 | 59.275 |
| test | PRUH | LightGBM | 68149 | 14.694 | 20.426 | -104.883 | -107.736 | -101.771 | 78.174 | 44.707 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.043 | 22.05 | -13.324 | -14.91 | -11.464 | 85.801 | 59.207 |
| test_futuro | EGLI | LightGBM | 39510 | 15.769 | 21.973 | -15.293 | -16.893 | -13.714 | 80.425 | 49.561 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.453 | 24.229 | 6.384 | 5.145 | 7.75 | 82.961 | 59.255 |
| test_futuro | GRAH | LightGBM | 33793 | 16.64 | 23.379 | 1.809 | 0.729 | 2.878 | 77.182 | 49.388 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 22.894 | 31.014 | 0.823 | -1.322 | 3.155 | 73.436 | 59.267 |
| test_futuro | JICA | LightGBM | 9528 | 22.027 | 30.207 | -3.081 | -5.081 | -0.984 | 74.139 | 62.742 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.355 | 24.639 | 2.877 | 1.531 | 4.287 | 83.359 | 59.325 |
| test_futuro | MILL | LightGBM | 40665 | 16.749 | 24.091 | -0.635 | -1.64 | 0.48 | 78.707 | 50.832 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 17.159 | 23.897 | -88.799 | -92.656 | -85.138 | 83.75 | 59.28 |
| test_futuro | PRUH | LightGBM | 59938 | 17.012 | 23.883 | -90.435 | -94.111 | -86.904 | 78.241 | 51.761 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 381 s.
