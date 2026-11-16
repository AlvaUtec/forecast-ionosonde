# Líneas base de aprendizaje automático, foF2 (helio), contra TFT_v5_Helio_foF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=0.1; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.482 | 0.689 | 0 | 0 | 0 | 74.432 | 1.324 |
| test | Entrenamiento | Ridge | 190652 | 0.513 | 0.732 | 5.957 | 5.059 | 6.894 | 79.529 | 1.557 |
| test | Entrenamiento | LightGBM | 190652 | 0.469 | 0.684 | -2.728 | -3.702 | -1.812 | 73.621 | 1.341 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 29.77 | 28.704 | 30.78 |  |  |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 35.246 | 34.147 | 36.369 |  |  |
| test | Zero-shot | TFT | 125674 | 0.929 | 1.35 | 0 | 0 | 0 | 47.139 | 1.22 |
| test | Zero-shot | Ridge | 125674 | 0.439 | 0.594 | -111.471 | -116.45 | -107.27 | 84.312 | 1.56 |
| test | Zero-shot | LightGBM | 125674 | 0.413 | 0.566 | -124.849 | -130.149 | -120.351 | 76.251 | 1.232 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | -62.026 | -66.992 | -57.595 |  |  |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | -37.11 | -41.01 | -33.93 |  |  |
| test_futuro | Entrenamiento | TFT | 83809 | 0.55 | 0.774 | 0 | 0 | 0 | 73.911 | 1.498 |
| test_futuro | Entrenamiento | Ridge | 83809 | 0.594 | 0.836 | 7.373 | 5.651 | 8.914 | 74.052 | 1.56 |
| test_futuro | Entrenamiento | LightGBM | 83809 | 0.546 | 0.784 | -0.727 | -2.043 | 0.697 | 71.034 | 1.49 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 32.203 | 30.559 | 33.781 |  |  |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 41.892 | 40.279 | 43.563 |  |  |
| test_futuro | Zero-shot | TFT | 99075 | 1.141 | 1.716 | 0 | 0 | 0 | 50.989 | 1.535 |
| test_futuro | Zero-shot | Ridge | 99075 | 0.537 | 0.738 | -112.716 | -119.723 | -106.342 | 77.484 | 1.558 |
| test_futuro | Zero-shot | LightGBM | 99075 | 0.509 | 0.713 | -124.099 | -131.296 | -117.431 | 74.944 | 1.513 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | -49.889 | -56.758 | -44.339 |  |  |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | -37.649 | -43.698 | -32.598 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 57301 | 0.594 | 0.79 | 0 | 0 | 0 | 62.625 | 1.275 |
| test | EGLI | Ridge | 57301 | 0.458 | 0.619 | -29.579 | -31.829 | -27.318 | 82.609 | 1.562 |
| test | EGLI | LightGBM | 57301 | 0.451 | 0.609 | -31.662 | -33.946 | -29.381 | 77.018 | 1.357 |
| test | EGLI | PersDiurna | 57301 | 0.59 | 0.809 | -0.594 | -3.147 | 1.92 |  |  |
| test | EGLI | IRI | 57301 | 0.762 | 0.98 | 22.067 | 20.09 | 24.102 |  |  |
| test | GRAH | TFT | 72466 | 0.402 | 0.562 | 0 | 0 | 0 | 74.077 | 1.105 |
| test | GRAH | Ridge | 72466 | 0.437 | 0.621 | 8.119 | 6.508 | 9.77 | 85.054 | 1.556 |
| test | GRAH | LightGBM | 72466 | 0.393 | 0.568 | -2.296 | -3.859 | -0.703 | 74.352 | 1.153 |
| test | GRAH | PersDiurna | 72466 | 0.607 | 0.89 | 33.835 | 31.88 | 35.768 |  |  |
| test | GRAH | IRI | 72466 | 0.614 | 0.853 | 34.64 | 32.66 | 36.386 |  |  |
| test | JICA | TFT | 45529 | 0.706 | 0.969 | 0 | 0 | 0 | 71.089 | 1.829 |
| test | JICA | Ridge | 45529 | 0.73 | 0.996 | 3.243 | 1.69 | 4.813 | 64.348 | 1.556 |
| test | JICA | LightGBM | 45529 | 0.673 | 0.936 | -4.973 | -6.391 | -3.423 | 72.631 | 1.869 |
| test | JICA | PersDiurna | 45529 | 0.927 | 1.285 | 23.773 | 22.061 | 25.587 |  |  |
| test | JICA | IRI | 45529 | 0.987 | 1.284 | 28.438 | 26.606 | 30.192 |  |  |
| test | MILL | TFT | 72657 | 0.422 | 0.583 | 0 | 0 | 0 | 76.882 | 1.226 |
| test | MILL | Ridge | 72657 | 0.451 | 0.633 | 6.62 | 4.931 | 8.286 | 83.532 | 1.56 |
| test | MILL | LightGBM | 72657 | 0.418 | 0.598 | -0.867 | -2.523 | 0.623 | 73.513 | 1.197 |
| test | MILL | PersDiurna | 72657 | 0.615 | 0.893 | 31.432 | 29.327 | 33.45 |  |  |
| test | MILL | IRI | 72657 | 0.722 | 0.962 | 41.595 | 39.978 | 43.261 |  |  |
| test | PRUH | TFT | 68373 | 1.21 | 1.681 | 0 | 0 | 0 | 34.161 | 1.174 |
| test | PRUH | Ridge | 68373 | 0.424 | 0.572 | -185.737 | -193.227 | -178.126 | 85.739 | 1.559 |
| test | PRUH | LightGBM | 68373 | 0.382 | 0.528 | -217.172 | -224.872 | -208.41 | 75.609 | 1.128 |
| test | PRUH | PersDiurna | 68373 | 0.559 | 0.772 | -116.367 | -124.552 | -107.516 |  |  |
| test | PRUH | IRI | 68373 | 0.607 | 0.815 | -99.371 | -105.485 | -92.822 |  |  |
| test_futuro | EGLI | TFT | 39195 | 0.733 | 0.962 | 0 | 0 | 0 | 61.442 | 1.624 |
| test_futuro | EGLI | Ridge | 39195 | 0.547 | 0.751 | -34.067 | -37.324 | -30.618 | 76.778 | 1.555 |
| test_futuro | EGLI | LightGBM | 39195 | 0.544 | 0.748 | -34.868 | -37.859 | -31.945 | 75.454 | 1.634 |
| test_futuro | EGLI | PersDiurna | 39195 | 0.772 | 1.059 | 4.931 | 0.627 | 8.674 |  |  |
| test_futuro | EGLI | IRI | 39195 | 0.841 | 1.095 | 12.798 | 9.758 | 15.892 |  |  |
| test_futuro | GRAH | TFT | 33480 | 0.459 | 0.642 | 0 | 0 | 0 | 74.549 | 1.281 |
| test_futuro | GRAH | Ridge | 33480 | 0.508 | 0.715 | 9.678 | 7.413 | 11.84 | 79.949 | 1.559 |
| test_futuro | GRAH | LightGBM | 33480 | 0.462 | 0.66 | 0.605 | -1.742 | 2.893 | 72.195 | 1.306 |
| test_futuro | GRAH | PersDiurna | 33480 | 0.666 | 0.951 | 31.014 | 28.1 | 33.874 |  |  |
| test_futuro | GRAH | IRI | 33480 | 0.878 | 1.201 | 47.69 | 45.147 | 50.375 |  |  |
| test_futuro | JICA | TFT | 9661 | 0.807 | 1.095 | 0 | 0 | 0 | 67.302 | 1.897 |
| test_futuro | JICA | Ridge | 9661 | 0.871 | 1.179 | 7.275 | 3.541 | 10.559 | 57.168 | 1.561 |
| test_futuro | JICA | LightGBM | 9661 | 0.795 | 1.102 | -1.491 | -4.598 | 1.302 | 64.6 | 1.922 |
| test_futuro | JICA | PersDiurna | 9661 | 1.126 | 1.532 | 28.33 | 25.264 | 31.475 |  |  |
| test_futuro | JICA | IRI | 9661 | 1.107 | 1.425 | 27.064 | 23.363 | 30.414 |  |  |
| test_futuro | MILL | TFT | 40668 | 0.563 | 0.782 | 0 | 0 | 0 | 74.956 | 1.582 |
| test_futuro | MILL | Ridge | 40668 | 0.598 | 0.829 | 5.792 | 3.254 | 8.235 | 73.207 | 1.561 |
| test_futuro | MILL | LightGBM | 40668 | 0.556 | 0.787 | -1.379 | -3.586 | 0.869 | 71.607 | 1.539 |
| test_futuro | MILL | PersDiurna | 40668 | 0.856 | 1.173 | 34.176 | 31.755 | 36.538 |  |  |
| test_futuro | MILL | IRI | 40668 | 0.964 | 1.256 | 41.59 | 39.342 | 43.639 |  |  |
| test_futuro | PRUH | TFT | 59880 | 1.408 | 2.065 | 0 | 0 | 0 | 44.147 | 1.477 |
| test_futuro | PRUH | Ridge | 59880 | 0.53 | 0.729 | -165.887 | -176.889 | -154.786 | 77.946 | 1.56 |
| test_futuro | PRUH | LightGBM | 59880 | 0.487 | 0.689 | -189.358 | -200.999 | -177.434 | 74.611 | 1.434 |
| test_futuro | PRUH | PersDiurna | 59880 | 0.755 | 1.053 | -86.559 | -97.906 | -76.075 |  |  |
| test_futuro | PRUH | IRI | 59880 | 0.821 | 1.115 | -71.46 | -81.269 | -62.62 |  |  |

Tiempo: 994 s.
