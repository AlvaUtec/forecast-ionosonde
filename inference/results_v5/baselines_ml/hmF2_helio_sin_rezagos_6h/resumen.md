# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=31, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.764 | 26.35 | 6.089 | 5.408 | 6.724 | 81.382 | 60.262 |
| test | Entrenamiento | LightGBM | 189536 | 17.756 | 25.262 | 0.759 | 0.24 | 1.311 | 78.139 | 54.196 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 17.172 | 23.26 | -46.926 | -48.511 | -45.32 | 84.537 | 60.322 |
| test | Zero-shot | LightGBM | 125433 | 16.928 | 22.833 | -49.045 | -50.635 | -47.355 | 81.097 | 52.298 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.455 | 25.791 | 6.197 | 5.199 | 7.081 | 81.796 | 60.321 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.57 | 24.916 | 1.47 | 0.745 | 2.131 | 78.217 | 53.528 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 18.394 | 24.991 | -45.422 | -48.093 | -43.373 | 82.195 | 60.303 |
| test_futuro | Zero-shot | LightGBM | 99448 | 17.858 | 24.402 | -49.787 | -52.016 | -47.727 | 81.907 | 57.476 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 17.318 | 23.444 | -12.194 | -13.335 | -10.887 | 84.128 | 60.325 |
| test | EGLI | LightGBM | 57284 | 19.311 | 25.128 | -0.617 | -1.59 | 0.687 | 82.363 | 58.851 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.825 | 21.946 | 7.118 | 6.185 | 8.078 | 87.119 | 60.2 |
| test | GRAH | LightGBM | 72143 | 15 | 21.058 | 2.007 | 1.117 | 2.895 | 78.723 | 46.55 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 26.398 | 35.243 | 5.38 | 3.949 | 6.662 | 66.873 | 60.273 |
| test | JICA | LightGBM | 45290 | 24.859 | 33.662 | -0.477 | -1.814 | 0.734 | 77.167 | 75.836 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.91 | 23.73 | 5.82 | 5.077 | 6.726 | 84.757 | 60.316 |
| test | MILL | LightGBM | 72103 | 16.053 | 22.848 | 0.794 | 0.144 | 1.448 | 78.165 | 48.253 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 17.049 | 23.104 | -76.582 | -79.479 | -73.814 | 84.88 | 60.319 |
| test | PRUH | LightGBM | 68149 | 14.925 | 20.708 | -101.716 | -104.673 | -98.659 | 80.032 | 46.79 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.906 | 22.733 | -7.537 | -9.279 | -5.723 | 85.156 | 60.282 |
| test_futuro | EGLI | LightGBM | 39510 | 18.315 | 24.087 | 0.736 | -0.953 | 2.411 | 86.221 | 62.236 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.797 | 24.685 | 8.191 | 6.825 | 9.646 | 82.911 | 60.307 |
| test_futuro | GRAH | LightGBM | 33793 | 16.837 | 23.696 | 2.957 | 1.788 | 4.107 | 77.484 | 50.393 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 23.493 | 31.625 | 3.354 | 1.021 | 5.742 | 72.974 | 60.312 |
| test_futuro | JICA | LightGBM | 9528 | 22.464 | 30.599 | -1.073 | -3.01 | 1.004 | 78.033 | 69.427 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.822 | 25.161 | 5.421 | 4.051 | 6.787 | 82.936 | 60.335 |
| test_futuro | MILL | LightGBM | 40665 | 17.032 | 24.417 | 1.034 | -0.023 | 2.144 | 78.869 | 52.408 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 19.374 | 26.374 | -67.214 | -71.225 | -63.238 | 80.243 | 60.317 |
| test_futuro | PRUH | LightGBM | 59938 | 17.556 | 24.607 | -84.53 | -88.099 | -80.923 | 79.063 | 54.338 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 433 s.
