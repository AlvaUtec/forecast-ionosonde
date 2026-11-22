# Líneas base de aprendizaje automático, hmF2 (helio), contra TFT_v5_Helio_hmF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189536 | 17.622 | 25.117 | 0 | 0 | 0 | 73.243 | 48.084 |
| test | Entrenamiento | Ridge | 189536 | 18.32 | 25.765 | 3.811 | 3.176 | 4.425 | 81.608 | 59.195 |
| test | Entrenamiento | LightGBM | 189536 | 17.584 | 25.093 | -0.215 | -0.768 | 0.317 | 75.979 | 51.108 |
| test | Entrenamiento | PersDiurna | 189536 | 23.65 | 33.517 | 25.49 | 24.783 | 26.247 |  |  |
| test | Entrenamiento | IRI | 189536 | 29.338 | 38.884 | 39.935 | 39.192 | 40.688 |  |  |
| test | Zero-shot | TFT | 125433 | 25.23 | 33.809 | 0 | 0 | 0 | 55.524 | 46.131 |
| test | Zero-shot | Ridge | 125433 | 16.623 | 22.649 | -51.777 | -53.358 | -50.169 | 84.932 | 59.273 |
| test | Zero-shot | LightGBM | 125433 | 15.851 | 21.794 | -59.17 | -60.789 | -57.401 | 79.527 | 50.113 |
| test | Zero-shot | PersDiurna | 125433 | 20.59 | 28.576 | -22.539 | -24.024 | -20.943 |  |  |
| test | Zero-shot | IRI | 125433 | 22.37 | 28.782 | -12.788 | -14.231 | -11.245 |  |  |
| test_futuro | Entrenamiento | TFT | 83986 | 17.311 | 24.586 | 0 | 0 | 0 | 71.565 | 45.536 |
| test_futuro | Entrenamiento | Ridge | 83986 | 18.076 | 25.349 | 4.232 | 3.343 | 5.016 | 81.923 | 59.277 |
| test_futuro | Entrenamiento | LightGBM | 83986 | 17.385 | 24.698 | 0.424 | -0.321 | 1.114 | 76.722 | 50.755 |
| test_futuro | Entrenamiento | PersDiurna | 83986 | 23.129 | 32.702 | 25.153 | 24.119 | 26.013 |  |  |
| test_futuro | Entrenamiento | IRI | 83986 | 27.968 | 35.504 | 38.103 | 36.926 | 39.393 |  |  |
| test_futuro | Zero-shot | TFT | 99448 | 26.749 | 37.377 | 0 | 0 | 0 | 57.741 | 49.501 |
| test_futuro | Zero-shot | Ridge | 99448 | 17.672 | 24.177 | -51.359 | -53.827 | -49.201 | 82.953 | 59.238 |
| test_futuro | Zero-shot | LightGBM | 99448 | 16.842 | 23.402 | -58.821 | -61.146 | -56.748 | 80.483 | 53.964 |
| test_futuro | Zero-shot | PersDiurna | 99448 | 21.879 | 30.456 | -22.257 | -24.283 | -20.081 |  |  |
| test_futuro | Zero-shot | IRI | 99448 | 23.155 | 29.454 | -15.522 | -17.859 | -13.325 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57284 | 19.43 | 26.787 | 0 | 0 | 0 | 66.711 | 45.74 |
| test | EGLI | Ridge | 57284 | 17.076 | 23.195 | -13.79 | -14.923 | -12.514 | 83.837 | 59.285 |
| test | EGLI | LightGBM | 57284 | 17.161 | 23.279 | -13.224 | -14.211 | -11.971 | 81.11 | 56.423 |
| test | EGLI | PersDiurna | 57284 | 21.679 | 29.965 | 10.373 | 9.061 | 11.654 |  |  |
| test | EGLI | IRI | 57284 | 23.684 | 30.99 | 17.96 | 16.832 | 19.128 |  |  |
| test | GRAH | TFT | 72143 | 14.699 | 20.565 | 0 | 0 | 0 | 74.223 | 41.16 |
| test | GRAH | Ridge | 72143 | 15.534 | 21.588 | 5.376 | 4.494 | 6.312 | 87.076 | 59.132 |
| test | GRAH | LightGBM | 72143 | 14.869 | 20.875 | 1.148 | 0.35 | 2.003 | 77.172 | 44.527 |
| test | GRAH | PersDiurna | 72143 | 20.001 | 28.065 | 26.512 | 25.503 | 27.365 |  |  |
| test | GRAH | IRI | 72143 | 25.544 | 31.857 | 42.457 | 41.265 | 43.497 |  |  |
| test | JICA | TFT | 45290 | 24.977 | 33.795 | 0 | 0 | 0 | 68.329 | 62.508 |
| test | JICA | Ridge | 45290 | 25.475 | 34.175 | 1.954 | 0.572 | 3.279 | 67.871 | 59.184 |
| test | JICA | LightGBM | 45290 | 24.489 | 33.387 | -1.997 | -3.289 | -0.761 | 73.877 | 69.803 |
| test | JICA | PersDiurna | 45290 | 32.665 | 44.203 | 23.535 | 22.09 | 25.045 |  |  |
| test | JICA | IRI | 45290 | 42.471 | 54.59 | 41.189 | 39.967 | 42.365 |  |  |
| test | MILL | TFT | 72103 | 15.926 | 22.756 | 0 | 0 | 0 | 75.348 | 45.951 |
| test | MILL | Ridge | 72103 | 16.613 | 23.346 | 4.137 | 3.431 | 4.967 | 84.765 | 59.265 |
| test | MILL | LightGBM | 72103 | 15.963 | 22.781 | 0.232 | -0.363 | 0.851 | 76.105 | 45.95 |
| test | MILL | PersDiurna | 72103 | 21.638 | 30.62 | 26.399 | 25.479 | 27.347 |  |  |
| test | MILL | IRI | 72103 | 24.884 | 32.972 | 36 | 34.828 | 37.294 |  |  |
| test | PRUH | TFT | 68149 | 30.105 | 38.74 | 0 | 0 | 0 | 46.12 | 46.459 |
| test | PRUH | Ridge | 68149 | 16.243 | 22.18 | -85.345 | -88.096 | -82.546 | 85.853 | 59.263 |
| test | PRUH | LightGBM | 68149 | 14.75 | 20.464 | -104.105 | -106.838 | -100.999 | 78.196 | 44.809 |
| test | PRUH | PersDiurna | 68149 | 19.674 | 27.354 | -53.024 | -55.771 | -50.395 |  |  |
| test | PRUH | IRI | 68149 | 21.265 | 26.785 | -41.574 | -44.433 | -38.634 |  |  |
| test_futuro | EGLI | TFT | 39510 | 18.181 | 25.378 | 0 | 0 | 0 | 73.235 | 49.062 |
| test_futuro | EGLI | Ridge | 39510 | 16.487 | 22.358 | -10.275 | -11.902 | -8.498 | 85.27 | 59.194 |
| test_futuro | EGLI | LightGBM | 39510 | 16.562 | 22.623 | -9.77 | -11.296 | -8.199 | 84.472 | 58.484 |
| test_futuro | EGLI | PersDiurna | 39510 | 20.293 | 28.254 | 10.41 | 8.672 | 12.098 |  |  |
| test_futuro | EGLI | IRI | 39510 | 24.831 | 30.729 | 26.782 | 24.972 | 28.689 |  |  |
| test_futuro | GRAH | TFT | 33793 | 16.339 | 23.044 | 0 | 0 | 0 | 69.443 | 40.757 |
| test_futuro | GRAH | Ridge | 33793 | 17.473 | 24.274 | 6.488 | 5.223 | 7.855 | 82.816 | 59.242 |
| test_futuro | GRAH | LightGBM | 33793 | 16.664 | 23.449 | 1.952 | 0.759 | 3.084 | 75.962 | 47.807 |
| test_futuro | GRAH | PersDiurna | 33793 | 21.98 | 31.05 | 25.663 | 24.507 | 26.978 |  |  |
| test_futuro | GRAH | IRI | 33793 | 26.946 | 33.332 | 39.364 | 38.182 | 40.713 |  |  |
| test_futuro | JICA | TFT | 9528 | 22.705 | 31.142 | 0 | 0 | 0 | 65.869 | 52.789 |
| test_futuro | JICA | Ridge | 9528 | 22.812 | 30.966 | 0.467 | -1.678 | 2.791 | 73.688 | 59.253 |
| test_futuro | JICA | LightGBM | 9528 | 22.22 | 30.392 | -2.185 | -4.368 | -0.011 | 74.349 | 63.95 |
| test_futuro | JICA | PersDiurna | 9528 | 29.369 | 39.957 | 22.689 | 20.149 | 25.38 |  |  |
| test_futuro | JICA | IRI | 9528 | 40.637 | 50.672 | 44.127 | 42.103 | 46.288 |  |  |
| test_futuro | MILL | TFT | 40665 | 16.856 | 24.082 | 0 | 0 | 0 | 74.664 | 47.809 |
| test_futuro | MILL | Ridge | 40665 | 17.469 | 24.755 | 3.508 | 2.216 | 4.914 | 83.111 | 59.311 |
| test_futuro | MILL | LightGBM | 40665 | 16.851 | 24.217 | -0.025 | -1.054 | 1.072 | 77.91 | 50.112 |
| test_futuro | MILL | PersDiurna | 40665 | 22.622 | 32.148 | 25.49 | 24.278 | 26.91 |  |  |
| test_futuro | MILL | IRI | 40665 | 25.849 | 32.841 | 34.791 | 32.939 | 36.66 |  |  |
| test_futuro | PRUH | TFT | 59938 | 32.397 | 43.513 | 0 | 0 | 0 | 47.527 | 49.79 |
| test_futuro | PRUH | Ridge | 59938 | 18.454 | 25.305 | -75.554 | -79.711 | -71.9 | 81.426 | 59.267 |
| test_futuro | PRUH | LightGBM | 59938 | 17.026 | 23.902 | -90.274 | -93.888 | -86.854 | 77.854 | 50.984 |
| test_futuro | PRUH | PersDiurna | 59938 | 22.925 | 31.825 | -41.32 | -44.358 | -38.436 |  |  |
| test_futuro | PRUH | IRI | 59938 | 22.05 | 28.582 | -46.924 | -50.597 | -43.634 |  |  |

Tiempo: 480 s.
