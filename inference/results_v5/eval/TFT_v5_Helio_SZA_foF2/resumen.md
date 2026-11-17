# Evaluación TFT_v5_Helio_SZA_foF2 (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 190652 | 0.476 | 0.69 | 0.573 | -0.021 |
| test | Entrenamiento | Pers | 190652 | 1.391 | 2.02 | 1.604 | -0.062 |
| test | Entrenamiento | PersDiurna | 190652 | 0.686 | 0.999 | 0.821 | -0.002 |
| test | Entrenamiento | Clim | 190652 | 1.232 | 1.572 | 1.361 | -0.133 |
| test | Entrenamiento | IRI | 190652 | 0.744 | 1.011 | 0.848 | 0.19 |
| test | Entrenamiento | IRI81 | 190652 | 0.762 | 1.026 | 0.871 | 0.277 |
| test | Zero-shot | TFT | 125674 | 0.502 | 0.672 | 0.592 | -0.064 |
| test | Zero-shot | Pers | 125674 | 1.242 | 1.846 | 1.427 | -0.089 |
| test | Zero-shot | PersDiurna | 125674 | 0.574 | 0.789 | 0.681 | -0 |
| test | Zero-shot | Clim | 125674 | 1.08 | 1.4 | 1.183 | -0.155 |
| test | Zero-shot | IRI | 125674 | 0.678 | 0.894 | 0.765 | 0.147 |
| test | Zero-shot | IRI81 | 125674 | 0.686 | 0.899 | 0.774 | 0.236 |
| test_futuro | Entrenamiento | TFT | 83809 | 0.544 | 0.77 | 0.656 | -0.054 |
| test_futuro | Entrenamiento | Pers | 83809 | 1.757 | 2.603 | 2.114 | -0.272 |
| test_futuro | Entrenamiento | PersDiurna | 83809 | 0.811 | 1.14 | 0.947 | -0.005 |
| test_futuro | Entrenamiento | Clim | 83809 | 1.972 | 2.385 | 2.09 | -1.861 |
| test_futuro | Entrenamiento | IRI | 83809 | 0.946 | 1.255 | 1.062 | 0.272 |
| test_futuro | Entrenamiento | IRI81 | 83809 | 0.949 | 1.257 | 1.072 | 0.4 |
| test_futuro | Zero-shot | TFT | 99075 | 0.617 | 0.822 | 0.722 | -0.041 |
| test_futuro | Zero-shot | Pers | 99075 | 1.497 | 2.295 | 1.769 | -0.188 |
| test_futuro | Zero-shot | PersDiurna | 99075 | 0.761 | 1.055 | 0.893 | -0.002 |
| test_futuro | Zero-shot | Clim | 99075 | 2.114 | 2.548 | 2.215 | -2.041 |
| test_futuro | Zero-shot | IRI | 99075 | 0.829 | 1.108 | 0.934 | 0.245 |
| test_futuro | Zero-shot | IRI81 | 99075 | 0.86 | 1.142 | 0.965 | 0.375 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 36.01 | 31.76 | 32.44 | [34.8, 37.1] | [30.4, 33.1] | [31.7, 33.3] | 0.474 | 0.687 | 0.576 | 0.741 | 1.006 | 0.853 | 70.973 | 70.76 | -9.027 | 1.191 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 37.51 | 36.12 | 35.12 | [35.7, 39.4] | [33.9, 38.4] | [33.8, 36.4] | 0.385 | 0.545 | 0.479 | 0.616 | 0.853 | 0.738 | 71.691 | 71.601 | -8.309 | 0.981 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 28.7 | 23.87 | 24.9 | [26.6, 30.6] | [21.5, 26.0] | [23.6, 26.2] | 0.7 | 0.972 | 0.838 | 0.982 | 1.277 | 1.116 | 68.041 | 67.568 | -11.959 | 1.695 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 41.19 | 38.39 | 37.01 | [39.5, 42.9] | [36.7, 40.2] | [36.4, 38.7] | 0.419 | 0.585 | 0.504 | 0.712 | 0.949 | 0.8 | 72.14 | 72.04 | -7.86 | 1.077 |
| test | Entrenamiento | todas | alta | todos | 68109 | 41.76 | 36.59 | 38.15 | [40.0, 43.4] | [34.8, 38.4] | [36.7, 39.2] | 0.567 | 0.807 | 0.67 | 0.974 | 1.272 | 1.083 | 69.574 | 69.822 | -10.426 | 1.399 |
| test | Entrenamiento | todas | baja | todos | 69871 | 26.85 | 21.58 | 23.64 | [25.2, 28.5] | [19.3, 23.8] | [22.8, 24.9] | 0.358 | 0.517 | 0.447 | 0.489 | 0.659 | 0.585 | 73.122 | 72.631 | -6.878 | 0.931 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 34.77 | 29.27 | 30.89 | [32.8, 36.9] | [26.9, 31.7] | [29.8, 32.7] | 0.499 | 0.708 | 0.608 | 0.766 | 1.001 | 0.88 | 70.209 | 69.866 | -9.791 | 1.248 |
| test | Entrenamiento | todas | todas | calma | 205300 | 36.18 | 32.02 | 32.64 | [35.1, 37.3] | [30.7, 33.4] | [32.0, 33.5] | 0.468 | 0.675 | 0.57 | 0.733 | 0.993 | 0.847 | 71.234 | 70.949 | -8.766 | 1.185 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 31.17 | 26.73 | 28.95 | [23.6, 38.2] | [18.3, 34.0] | [23.5, 32.6] | 0.785 | 1.107 | 0.858 | 1.14 | 1.511 | 1.208 | 59.029 | 60.547 | -20.971 | 1.495 |
| test | Zero-shot | todas | todas | todos | 139287 | 25.79 | 24.79 | 22.57 | [24.1, 27.5] | [23.0, 26.9] | [21.3, 23.6] | 0.502 | 0.671 | 0.595 | 0.676 | 0.892 | 0.769 | 62.526 | 62.595 | -17.474 | 1.084 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 29.17 | 26.99 | 26.34 | [27.2, 31.1] | [24.9, 29.1] | [24.9, 27.6] | 0.539 | 0.714 | 0.639 | 0.761 | 0.978 | 0.867 | 60.217 | 60.567 | -19.783 | 1.122 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 22.14 | 22.15 | 18.35 | [19.9, 24.3] | [19.5, 24.9] | [16.6, 19.7] | 0.47 | 0.632 | 0.557 | 0.604 | 0.812 | 0.682 | 64.498 | 64.378 | -15.502 | 1.051 |
| test | Zero-shot | todas | alta | todos | 38772 | 27.11 | 26.36 | 24.59 | [23.6, 30.3] | [22.6, 29.6] | [22.4, 27.1] | 0.602 | 0.789 | 0.709 | 0.826 | 1.072 | 0.94 | 60.348 | 60.635 | -19.652 | 1.254 |
| test | Zero-shot | todas | baja | todos | 44726 | 18.74 | 17.34 | 15.84 | [16.6, 20.6] | [15.0, 19.3] | [13.5, 16.7] | 0.412 | 0.547 | 0.495 | 0.507 | 0.662 | 0.589 | 64.26 | 64.159 | -15.74 | 0.927 |
| test | Zero-shot | todas | moderada | todos | 55789 | 28.76 | 26.6 | 25.27 | [26.0, 31.3] | [23.4, 29.5] | [23.4, 27.0] | 0.504 | 0.672 | 0.602 | 0.707 | 0.916 | 0.805 | 62.649 | 62.616 | -17.351 | 1.092 |
| test | Zero-shot | todas | todas | calma | 136524 | 25.77 | 24.57 | 22.4 | [24.2, 27.5] | [22.8, 26.5] | [21.3, 23.4] | 0.498 | 0.665 | 0.592 | 0.67 | 0.882 | 0.764 | 62.711 | 62.699 | -17.289 | 1.079 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 26.39 | 29.94 | 21.67 | [16.2, 35.4] | [17.9, 40.3] | [14.5, 27.0] | 0.706 | 0.907 | 0.784 | 0.959 | 1.295 | 1 | 53.384 | 53.758 | -26.616 | 1.346 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 42.01 | 37.85 | 37.91 | [40.4, 43.5] | [35.9, 39.6] | [36.9, 39.0] | 0.551 | 0.784 | 0.669 | 0.95 | 1.262 | 1.077 | 69.65 | 69.569 | -10.35 | 1.355 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 48.48 | 47.44 | 44.76 | [46.1, 50.9] | [44.6, 50.1] | [43.0, 45.9] | 0.451 | 0.628 | 0.541 | 0.875 | 1.195 | 0.979 | 71.476 | 71.413 | -8.524 | 1.152 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 24.35 | 19.52 | 21.51 | [21.3, 27.7] | [16.5, 22.8] | [18.9, 23.4] | 0.878 | 1.21 | 1.12 | 1.16 | 1.503 | 1.427 | 59.672 | 58.907 | -20.328 | 1.728 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 42.08 | 38.22 | 37.33 | [40.0, 44.1] | [35.8, 40.8] | [36.5, 39.5] | 0.558 | 0.775 | 0.68 | 0.964 | 1.255 | 1.085 | 70.506 | 70.537 | -9.494 | 1.443 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 42.01 | 37.85 | 37.91 | [40.5, 43.5] | [36.0, 39.7] | [36.9, 39.0] | 0.551 | 0.784 | 0.669 | 0.95 | 1.262 | 1.077 | 69.65 | 69.569 | -10.35 | 1.355 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 42.22 | 38.18 | 38.16 | [40.6, 43.8] | [36.3, 40.1] | [37.2, 39.3] | 0.537 | 0.761 | 0.655 | 0.929 | 1.23 | 1.06 | 70.209 | 69.955 | -9.791 | 1.345 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 38.68 | 34.46 | 36.3 | [33.7, 43.5] | [29.4, 39.2] | [32.2, 39.2] | 0.897 | 1.235 | 0.983 | 1.463 | 1.885 | 1.543 | 55.895 | 58.929 | -24.105 | 1.609 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 25.33 | 25.41 | 22.42 | [23.0, 27.3] | [22.9, 27.6] | [21.8, 24.8] | 0.619 | 0.825 | 0.726 | 0.829 | 1.105 | 0.935 | 64.873 | 65.228 | -15.127 | 1.407 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 20.25 | 19.25 | 19.04 | [17.2, 23.0] | [16.2, 22.2] | [18.7, 22.3] | 0.669 | 0.882 | 0.769 | 0.839 | 1.092 | 0.95 | 61.7 | 63.075 | -18.3 | 1.471 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 29.09 | 30.01 | 25.38 | [26.1, 32.2] | [26.5, 33.5] | [23.9, 28.1] | 0.583 | 0.78 | 0.689 | 0.822 | 1.115 | 0.923 | 67.172 | 67.057 | -12.828 | 1.36 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 25.33 | 25.41 | 22.42 | [23.4, 27.5] | [23.3, 27.7] | [22.0, 24.8] | 0.619 | 0.825 | 0.726 | 0.829 | 1.105 | 0.935 | 64.873 | 65.228 | -15.127 | 1.407 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 24.73 | 24.87 | 22.32 | [22.6, 26.8] | [22.6, 27.0] | [21.6, 24.6] | 0.606 | 0.802 | 0.712 | 0.806 | 1.068 | 0.917 | 65.214 | 65.566 | -14.786 | 1.393 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 33.91 | 30.28 | 33 | [26.9, 39.4] | [22.5, 36.8] | [28.5, 37.6] | 0.929 | 1.253 | 0.983 | 1.406 | 1.797 | 1.467 | 56.456 | 58.708 | -23.544 | 1.751 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 209791 | 0.474 | 0.687 | 70.973 | 70.76 | -9.027 | 1.191 |
| test | Entrenamiento | GRAH | todas | todos | 79123 | 0.385 | 0.545 | 71.691 | 71.601 | -8.309 | 0.981 |
| test | Entrenamiento | JICA | todas | todos | 51056 | 0.7 | 0.972 | 68.041 | 67.568 | -11.959 | 1.695 |
| test | Entrenamiento | MILL | todas | todos | 79612 | 0.419 | 0.585 | 72.14 | 72.04 | -7.86 | 1.077 |
| test | Entrenamiento | todas | alta | todos | 68109 | 0.567 | 0.807 | 69.574 | 69.822 | -10.426 | 1.399 |
| test | Entrenamiento | todas | baja | todos | 69871 | 0.358 | 0.517 | 73.122 | 72.631 | -6.878 | 0.931 |
| test | Entrenamiento | todas | moderada | todos | 71811 | 0.499 | 0.708 | 70.209 | 69.866 | -9.791 | 1.248 |
| test | Entrenamiento | todas | todas | calma | 205300 | 0.468 | 0.675 | 71.234 | 70.949 | -8.766 | 1.185 |
| test | Entrenamiento | todas | todas | tormenta | 4491 | 0.785 | 1.107 | 59.029 | 60.547 | -20.971 | 1.495 |
| test | Zero-shot | todas | todas | todos | 139287 | 0.502 | 0.671 | 62.526 | 62.595 | -17.474 | 1.084 |
| test | Zero-shot | EGLI | todas | todos | 64184 | 0.539 | 0.714 | 60.217 | 60.567 | -19.783 | 1.122 |
| test | Zero-shot | PRUH | todas | todos | 75103 | 0.47 | 0.632 | 64.498 | 64.378 | -15.502 | 1.051 |
| test | Zero-shot | todas | alta | todos | 38772 | 0.602 | 0.789 | 60.348 | 60.635 | -19.652 | 1.254 |
| test | Zero-shot | todas | baja | todos | 44726 | 0.412 | 0.547 | 64.26 | 64.159 | -15.74 | 0.927 |
| test | Zero-shot | todas | moderada | todos | 55789 | 0.504 | 0.672 | 62.649 | 62.616 | -17.351 | 1.092 |
| test | Zero-shot | todas | todas | calma | 136524 | 0.498 | 0.665 | 62.711 | 62.699 | -17.289 | 1.079 |
| test | Zero-shot | todas | todas | tormenta | 2763 | 0.706 | 0.907 | 53.384 | 53.758 | -26.616 | 1.346 |
| test_futuro | Entrenamiento | todas | todas | todos | 104549 | 0.551 | 0.784 | 69.65 | 69.569 | -10.35 | 1.355 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43405 | 0.451 | 0.628 | 71.476 | 71.413 | -8.524 | 1.152 |
| test_futuro | Entrenamiento | JICA | todas | todos | 12148 | 0.878 | 1.21 | 59.672 | 58.907 | -20.328 | 1.728 |
| test_futuro | Entrenamiento | MILL | todas | todos | 48996 | 0.558 | 0.775 | 70.506 | 70.537 | -9.494 | 1.443 |
| test_futuro | Entrenamiento | todas | alta | todos | 104549 | 0.551 | 0.784 | 69.65 | 69.569 | -10.35 | 1.355 |
| test_futuro | Entrenamiento | todas | todas | calma | 100461 | 0.537 | 0.761 | 70.209 | 69.955 | -9.791 | 1.345 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4088 | 0.897 | 1.235 | 55.895 | 58.929 | -24.105 | 1.609 |
| test_futuro | Zero-shot | todas | todas | todos | 105247 | 0.619 | 0.825 | 64.873 | 65.228 | -15.127 | 1.407 |
| test_futuro | Zero-shot | EGLI | todas | todos | 44225 | 0.669 | 0.882 | 61.7 | 63.075 | -18.3 | 1.471 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61022 | 0.583 | 0.78 | 67.172 | 67.057 | -12.828 | 1.36 |
| test_futuro | Zero-shot | todas | alta | todos | 105247 | 0.619 | 0.825 | 64.873 | 65.228 | -15.127 | 1.407 |
| test_futuro | Zero-shot | todas | todas | calma | 101150 | 0.606 | 0.802 | 65.214 | 65.566 | -14.786 | 1.393 |
| test_futuro | Zero-shot | todas | todas | tormenta | 4097 | 0.929 | 1.253 | 56.456 | 58.708 | -23.544 | 1.751 |

Tiempo: 806 s.
