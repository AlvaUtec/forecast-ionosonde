# Líneas base de aprendizaje automático, hF2 (helio), contra TFT_v5_Helio_hF2

Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha=100.0; LightGBM num_leaves=127, learning_rate=0.05, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 189750 | 21.233 | 34.824 | 0 | 0 | 0 | 76.614 | 60.157 |
| test | Entrenamiento | Ridge | 189750 | 22.699 | 34.543 | 6.46 | 5.82 | 7.064 | 79.517 | 67.139 |
| test | Entrenamiento | LightGBM | 189750 | 21.169 | 34.222 | -0.3 | -0.828 | 0.202 | 75.78 | 60.777 |
| test | Entrenamiento | PersDiurna | 189750 | 28.798 | 45.543 | 26.27 | 25.525 | 27.092 |  |  |
| test | Zero-shot | TFT | 125018 | 25.588 | 38.15 | 0 | 0 | 0 | 64.314 | 56.115 |
| test | Zero-shot | Ridge | 125018 | 20.395 | 31.388 | -25.46 | -26.753 | -24.137 | 83.418 | 67.222 |
| test | Zero-shot | LightGBM | 125018 | 19.549 | 31.61 | -30.893 | -32.194 | -29.405 | 77.674 | 57.178 |
| test | Zero-shot | PersDiurna | 125018 | 26.454 | 41.912 | 3.273 | 1.979 | 4.503 |  |  |
| test_futuro | Entrenamiento | TFT | 83344 | 19.994 | 33.295 | 0 | 0 | 0 | 77.814 | 57.099 |
| test_futuro | Entrenamiento | Ridge | 83344 | 21.135 | 33.138 | 5.398 | 4.467 | 6.304 | 82.177 | 67.204 |
| test_futuro | Entrenamiento | LightGBM | 83344 | 19.709 | 33.118 | -1.445 | -2.144 | -0.748 | 77.297 | 55.892 |
| test_futuro | Entrenamiento | PersDiurna | 83344 | 27.26 | 44.243 | 26.655 | 25.655 | 27.611 |  |  |
| test_futuro | Zero-shot | TFT | 98918 | 30.615 | 45.514 | 0 | 0 | 0 | 59.685 | 55.058 |
| test_futuro | Zero-shot | Ridge | 98918 | 23.57 | 36.559 | -29.893 | -31.934 | -27.982 | 78.873 | 67.182 |
| test_futuro | Zero-shot | LightGBM | 98918 | 22.637 | 37.25 | -35.241 | -37.406 | -33.263 | 76.488 | 61.408 |
| test_futuro | Zero-shot | PersDiurna | 98918 | 30.881 | 49.333 | 0.861 | -0.958 | 2.602 |  |  |

## Por estación

| set | ambito | metodo | n | MAE | RMSE | TFT_mejora_vs_metodo_pct | TFT_mejora_lo | TFT_mejora_hi | PICP80 | ancho |
|---|---|---|---|---|---|---|---|---|---|---|
| test | EGLI | TFT | 56966 | 21.007 | 32.623 | 0 | 0 | 0 | 69.852 | 51.509 |
| test | EGLI | Ridge | 56966 | 20.097 | 30.604 | -4.527 | -5.563 | -3.416 | 83.938 | 67.238 |
| test | EGLI | LightGBM | 56966 | 19.214 | 30.578 | -9.331 | -10.145 | -8.553 | 76.2 | 55.527 |
| test | EGLI | PersDiurna | 56966 | 25.852 | 40.69 | 18.741 | 17.587 | 19.914 |  |  |
| test | GRAH | TFT | 72292 | 20.16 | 32.695 | 0 | 0 | 0 | 78.168 | 63.051 |
| test | GRAH | Ridge | 72292 | 21.413 | 32.216 | 5.854 | 5.032 | 6.606 | 81.468 | 67.075 |
| test | GRAH | LightGBM | 72292 | 20.11 | 32.081 | -0.248 | -0.819 | 0.228 | 75.703 | 58.056 |
| test | GRAH | PersDiurna | 72292 | 27.97 | 43.618 | 27.923 | 26.947 | 28.907 |  |  |
| test | JICA | TFT | 45412 | 25.51 | 40.557 | 0 | 0 | 0 | 73.476 | 65.81 |
| test | JICA | Ridge | 45412 | 28.093 | 40.315 | 9.195 | 7.84 | 10.638 | 70.51 | 67.133 |
| test | JICA | LightGBM | 45412 | 25.91 | 39.862 | 1.541 | 0.266 | 2.86 | 73.608 | 74.002 |
| test | JICA | PersDiurna | 45412 | 33.011 | 51.155 | 22.721 | 20.823 | 24.64 |  |  |
| test | MILL | TFT | 72046 | 19.613 | 32.932 | 0 | 0 | 0 | 77.033 | 53.69 |
| test | MILL | Ridge | 72046 | 20.589 | 32.813 | 4.741 | 3.815 | 5.632 | 83.237 | 67.207 |
| test | MILL | LightGBM | 72046 | 19.244 | 32.406 | -1.917 | -2.542 | -1.324 | 77.226 | 55.17 |
| test | MILL | PersDiurna | 72046 | 26.973 | 43.637 | 27.287 | 26.22 | 28.286 |  |  |
| test | PRUH | TFT | 68052 | 29.423 | 42.224 | 0 | 0 | 0 | 59.678 | 59.97 |
| test | PRUH | Ridge | 68052 | 20.645 | 32.03 | -42.519 | -44.419 | -40.515 | 82.984 | 67.209 |
| test | PRUH | LightGBM | 68052 | 19.829 | 32.447 | -48.382 | -50.598 | -46.227 | 78.909 | 58.56 |
| test | PRUH | PersDiurna | 68052 | 26.958 | 42.908 | -9.143 | -10.899 | -7.271 |  |  |
| test_futuro | EGLI | TFT | 39124 | 21.591 | 34.161 | 0 | 0 | 0 | 70.785 | 49.657 |
| test_futuro | EGLI | Ridge | 39124 | 20.025 | 30.919 | -7.819 | -9.364 | -6.23 | 83.205 | 67.138 |
| test_futuro | EGLI | LightGBM | 39124 | 19.166 | 31.419 | -12.653 | -13.863 | -11.435 | 78.75 | 55.782 |
| test_futuro | EGLI | PersDiurna | 39124 | 26.065 | 41.391 | 17.165 | 15.347 | 18.721 |  |  |
| test_futuro | GRAH | TFT | 33740 | 19.936 | 32.966 | 0 | 0 | 0 | 79.603 | 65.93 |
| test_futuro | GRAH | Ridge | 33740 | 21.105 | 33.355 | 5.54 | 4.548 | 6.688 | 82.291 | 67.182 |
| test_futuro | GRAH | LightGBM | 33740 | 19.857 | 33.906 | -0.395 | -1.403 | 0.778 | 76.654 | 55.213 |
| test_futuro | GRAH | PersDiurna | 33740 | 26.876 | 44.639 | 25.822 | 24.358 | 27.508 |  |  |
| test_futuro | JICA | TFT | 9348 | 20.903 | 32.138 | 0 | 0 | 0 | 75.096 | 58.009 |
| test_futuro | JICA | Ridge | 9348 | 23.408 | 33.252 | 10.699 | 8.589 | 12.942 | 77.599 | 67.186 |
| test_futuro | JICA | LightGBM | 9348 | 21.466 | 32.355 | 2.619 | 0.862 | 4.661 | 76.712 | 62.98 |
| test_futuro | JICA | PersDiurna | 9348 | 28.063 | 42.834 | 25.511 | 23.513 | 27.783 |  |  |
| test_futuro | MILL | TFT | 40256 | 19.832 | 33.829 | 0 | 0 | 0 | 76.945 | 49.485 |
| test_futuro | MILL | Ridge | 40256 | 20.632 | 32.928 | 3.881 | 2.489 | 5.408 | 83.145 | 67.228 |
| test_futuro | MILL | LightGBM | 40256 | 19.177 | 32.622 | -3.412 | -4.271 | -2.496 | 77.971 | 54.814 |
| test_futuro | MILL | PersDiurna | 40256 | 27.396 | 44.233 | 27.612 | 26.067 | 29.302 |  |  |
| test_futuro | PRUH | TFT | 59794 | 36.52 | 51.608 | 0 | 0 | 0 | 52.422 | 58.592 |
| test_futuro | PRUH | Ridge | 59794 | 25.889 | 39.82 | -41.065 | -43.819 | -38.601 | 76.039 | 67.211 |
| test_futuro | PRUH | LightGBM | 59794 | 24.909 | 40.615 | -46.614 | -49.789 | -43.829 | 75.008 | 65.089 |
| test_futuro | PRUH | PersDiurna | 59794 | 34.033 | 53.9 | -7.308 | -9.737 | -4.958 |  |  |

Tiempo: 375 s.
