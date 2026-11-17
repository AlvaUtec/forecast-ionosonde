# Evaluación TFT_v5_Helio_hmF2_rotEGLI (checkpoint last-epoch=2.ckpt)

Contexto 288, horizonte 24, orígenes cada 24 pasos. Solo pasos observados. Conjuntos: ['test', 'test_futuro']. Estaciones: ['EGLI', 'JICA', 'GRAH', 'MILL', 'PRUH'].

## TFT y líneas base sobre las mismas filas

| set | grupo | metodo | n | MAE | RMSE | RMSE_LIFT | sesgo |
|---|---|---|---|---|---|---|---|
| test | Entrenamiento | TFT | 174717 | 17.771 | 25.168 | 22.287 | 1.955 |
| test | Entrenamiento | Pers | 174717 | 35.345 | 48.836 | 41.905 | -0.255 |
| test | Entrenamiento | PersDiurna | 174717 | 23.834 | 33.557 | 30.038 | -0.04 |
| test | Entrenamiento | Clim | 174717 | 29.452 | 38.371 | 34.727 | -5.333 |
| test | Entrenamiento | IRI | 174717 | 29.322 | 38.812 | 33.982 | 9.527 |
| test | Entrenamiento | IRI81 | 174717 | 30.064 | 39.455 | 34.669 | 11.405 |
| test | Zero-shot | TFT | 140252 | 28.002 | 37.358 | 33.84 | 3.387 |
| test | Zero-shot | Pers | 140252 | 32.596 | 43.889 | 39.053 | 0.527 |
| test | Zero-shot | PersDiurna | 140252 | 20.684 | 29.079 | 27.114 | -0.002 |
| test | Zero-shot | Clim | 140252 | 24.825 | 32.073 | 29.746 | -1.837 |
| test | Zero-shot | IRI | 140252 | 23.126 | 30.125 | 28.087 | 14.071 |
| test | Zero-shot | IRI81 | 140252 | 24 | 30.813 | 28.902 | 15.472 |
| test_futuro | Entrenamiento | TFT | 82831 | 16.774 | 23.532 | 21.47 | 2.853 |
| test_futuro | Entrenamiento | Pers | 82831 | 35.097 | 48.3 | 40.943 | 1.946 |
| test_futuro | Entrenamiento | PersDiurna | 82831 | 22.025 | 30.947 | 28.187 | -0.064 |
| test_futuro | Entrenamiento | Clim | 82831 | 34.816 | 42.868 | 40.391 | -31.232 |
| test_futuro | Entrenamiento | IRI | 82831 | 27.512 | 34.627 | 32.091 | 13.114 |
| test_futuro | Entrenamiento | IRI81 | 82831 | 28.657 | 35.814 | 33.061 | 14.894 |
| test_futuro | Zero-shot | TFT | 100603 | 30.075 | 41.018 | 34.662 | 2.948 |
| test_futuro | Zero-shot | Pers | 100603 | 34.414 | 46.955 | 41.409 | 0.031 |
| test_futuro | Zero-shot | PersDiurna | 100603 | 22.802 | 31.956 | 29.805 | -0.056 |
| test_futuro | Zero-shot | Clim | 100603 | 39.613 | 47.353 | 43.069 | -37.23 |
| test_futuro | Zero-shot | IRI | 100603 | 23.586 | 30.376 | 28.631 | 9.549 |
| test_futuro | Zero-shot | IRI81 | 100603 | 24.681 | 31.337 | 29.624 | 11.278 |

## Habilidad frente a IRI (portable entre estudios) y calibración

habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, 88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.

| set | grupo | station | actividad | regimen | n | habilidad_MAE_% | habilidad_RMSE_% | habilidad_RMSE_LIFT_% | IC_MAE | IC_RMSE | IC_RMSE_LIFT | TFT_MAE | TFT_RMSE | TFT_RMSE_LIFT | IRI_MAE | IRI_RMSE | IRI_RMSE_LIFT | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 194175 | 38.92 | 34.61 | 34.28 | [38.2, 39.6] | [33.8, 35.4] | [33.5, 34.5] | 18.004 | 25.542 | 22.608 | 29.476 | 39.061 | 34.399 | 75.994 | 75.822 | -4.006 | 50.6 |
| test | Entrenamiento | EGLI | todas | todos | 64176 | 31.75 | 27.43 | 27.58 | [30.7, 32.7] | [26.4, 28.5] | [26.5, 28.0] | 16.332 | 22.799 | 21.035 | 23.929 | 31.418 | 29.046 | 79.365 | 79.083 | -0.635 | 49.552 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 42.42 | 35.13 | 36.75 | [41.3, 43.6] | [33.9, 36.3] | [35.5, 37.1] | 14.673 | 20.696 | 18.717 | 25.482 | 31.903 | 29.591 | 77.968 | 77.937 | -2.032 | 43.683 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 40.75 | 37.55 | 36.56 | [39.5, 42.0] | [36.2, 38.9] | [35.6, 37.3] | 25.292 | 34.18 | 30.838 | 42.687 | 54.732 | 48.607 | 68.67 | 68.494 | -11.33 | 62.68 |
| test | Entrenamiento | todas | alta | todos | 60493 | 41.47 | 37.36 | 36.22 | [40.3, 42.7] | [36.0, 38.8] | [35.0, 36.7] | 18.181 | 26.053 | 21.996 | 31.062 | 41.595 | 34.49 | 75.571 | 75.853 | -4.429 | 50.082 |
| test | Entrenamiento | todas | baja | todos | 62734 | 36.72 | 32.59 | 31.87 | [35.5, 37.8] | [31.3, 33.8] | [31.0, 32.4] | 17.574 | 24.602 | 22.924 | 27.771 | 36.494 | 33.648 | 77.185 | 76.514 | -2.815 | 51.122 |
| test | Entrenamiento | todas | moderada | todos | 70948 | 38.47 | 33.6 | 34.48 | [37.2, 39.5] | [32.2, 34.9] | [33.3, 35.0] | 18.232 | 25.915 | 22.929 | 29.632 | 39.027 | 34.993 | 75.302 | 75.159 | -4.698 | 50.58 |
| test | Entrenamiento | todas | todas | calma | 189694 | 39.27 | 35.02 | 34.52 | [38.6, 40.0] | [34.2, 35.8] | [33.8, 34.8] | 17.778 | 25.177 | 22.382 | 29.276 | 38.743 | 34.179 | 76.274 | 76.01 | -3.726 | 50.389 |
| test | Entrenamiento | todas | todas | tormenta | 4481 | 27.41 | 25.29 | 26.47 | [22.8, 31.8] | [20.1, 30.5] | [23.1, 28.9] | 27.561 | 37.912 | 30.999 | 37.965 | 50.747 | 42.156 | 64.115 | 66.593 | -15.885 | 59.534 |
| test | Zero-shot | todas | todas | todos | 154207 | -20.76 | -23.07 | -20.16 | [-22.9, -18.7] | [-25.4, -21.0] | [-21.4, -18.9] | 28.305 | 37.737 | 34.034 | 23.438 | 30.663 | 28.323 | 56.2 | 55.865 | -23.8 | 50.241 |
| test | Zero-shot | MILL | todas | todos | 79128 | 20.66 | 17.87 | 15.71 | [19.5, 21.8] | [16.6, 19.0] | [14.2, 15.9] | 20.013 | 27.572 | 25.595 | 25.226 | 33.571 | 30.364 | 70.138 | 69.648 | -9.862 | 49.098 |
| test | Zero-shot | PRUH | todas | todos | 75079 | -71.86 | -69.03 | -63.9 | [-74.8, -68.9] | [-71.9, -66.2] | [-65.8, -61.8] | 37.043 | 46.085 | 42.906 | 21.554 | 27.265 | 26.177 | 41.511 | 41.374 | -38.489 | 51.446 |
| test | Zero-shot | todas | alta | todos | 46476 | -18.16 | -24.71 | -19.88 | [-21.5, -14.9] | [-28.1, -21.3] | [-22.2, -18.1] | 27.088 | 36.893 | 32.873 | 22.924 | 29.583 | 27.422 | 59.237 | 58.74 | -20.763 | 51.145 |
| test | Zero-shot | todas | baja | todos | 51239 | -15.06 | -11.7 | -12.26 | [-18.6, -11.9] | [-15.2, -8.4] | [-14.6, -10.5] | 29.749 | 38.902 | 35.681 | 25.854 | 34.827 | 31.785 | 54.769 | 54.48 | -25.231 | 52.665 |
| test | Zero-shot | todas | moderada | todos | 56492 | -29.19 | -36.7 | -30.43 | [-32.5, -25.7] | [-40.1, -33.2] | [-32.0, -27.7] | 27.996 | 37.349 | 33.315 | 21.671 | 27.321 | 25.542 | 55.001 | 54.898 | -24.999 | 47.299 |
| test | Zero-shot | todas | todas | calma | 151146 | -20.67 | -23.07 | -20.23 | [-22.7, -18.7] | [-25.2, -20.8] | [-21.5, -18.9] | 28.098 | 37.45 | 33.843 | 23.284 | 30.43 | 28.148 | 56.353 | 55.949 | -23.647 | 50.028 |
| test | Zero-shot | todas | todas | tormenta | 3061 | -24 | -23.08 | -21.16 | [-34.4, -14.5] | [-33.7, -13.3] | [-28.5, -15.5] | 38.493 | 49.889 | 43.187 | 31.044 | 40.535 | 35.644 | 48.677 | 50.487 | -31.323 | 60.772 |
| test_futuro | Entrenamiento | todas | todas | todos | 100437 | 37.89 | 30.49 | 32.14 | [36.8, 38.9] | [29.4, 31.5] | [30.6, 32.0] | 17.266 | 24.362 | 22.014 | 27.801 | 35.049 | 32.438 | 74.577 | 73.538 | -5.423 | 47.095 |
| test_futuro | Entrenamiento | EGLI | todas | todos | 44548 | 34.89 | 27.15 | 28.4 | [33.4, 36.4] | [25.7, 28.7] | [27.6, 29.7] | 16.21 | 22.549 | 20.648 | 24.896 | 30.954 | 28.837 | 78.892 | 78.734 | -1.108 | 48.873 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 40.47 | 32.46 | 36.17 | [39.3, 41.7] | [31.3, 33.7] | [33.7, 35.3] | 16.269 | 22.783 | 20.325 | 27.33 | 33.732 | 31.844 | 72.458 | 71.224 | -7.542 | 42.587 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 38.39 | 32.1 | 28.81 | [36.0, 40.8] | [29.4, 34.9] | [25.5, 30.0] | 24.863 | 34.409 | 33.252 | 40.357 | 50.677 | 46.71 | 66.285 | 65.579 | -13.715 | 57.038 |
| test_futuro | Entrenamiento | todas | alta | todos | 100437 | 37.89 | 30.49 | 32.14 | [36.8, 39.0] | [29.4, 31.6] | [30.5, 32.1] | 17.266 | 24.362 | 22.014 | 27.801 | 35.049 | 32.438 | 74.577 | 73.538 | -5.423 | 47.095 |
| test_futuro | Entrenamiento | todas | todas | calma | 95961 | 38.88 | 31.77 | 32.91 | [37.8, 40.0] | [30.6, 33.0] | [31.4, 32.9] | 16.723 | 23.397 | 21.431 | 27.36 | 34.292 | 31.942 | 75.168 | 74.025 | -4.832 | 46.496 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4476 | 22.44 | 18.03 | 21.09 | [18.5, 26.4] | [14.2, 21.4] | [18.0, 23.2] | 28.901 | 39.771 | 33.541 | 37.264 | 48.517 | 42.507 | 61.908 | 62.247 | -18.092 | 59.94 |
| test_futuro | Zero-shot | todas | todas | todos | 110034 | -24.15 | -31.52 | -20.81 | [-26.6, -21.9] | [-33.7, -29.5] | [-23.6, -20.9] | 29.625 | 40.475 | 34.822 | 23.863 | 30.775 | 28.823 | 57.215 | 57.974 | -22.785 | 53.313 |
| test_futuro | Zero-shot | MILL | todas | todos | 48985 | 20.98 | 13.98 | 15.17 | [19.1, 22.9] | [12.3, 15.6] | [14.1, 16.6] | 20.635 | 28.622 | 26.471 | 26.115 | 33.275 | 31.204 | 69.029 | 68.556 | -10.971 | 49.853 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | -67.02 | -67.45 | -62.15 | [-70.4, -63.6] | [-70.5, -64.4] | [-66.6, -62.2] | 36.839 | 47.911 | 42.971 | 22.056 | 28.612 | 26.5 | 47.735 | 47.649 | -32.265 | 56.089 |
| test_futuro | Zero-shot | todas | alta | todos | 110034 | -24.15 | -31.52 | -20.81 | [-26.5, -21.8] | [-33.5, -29.3] | [-23.6, -20.8] | 29.625 | 40.475 | 34.822 | 23.863 | 30.775 | 28.823 | 57.215 | 57.974 | -22.785 | 53.313 |
| test_futuro | Zero-shot | todas | todas | calma | 106253 | -23.74 | -31.65 | -20.94 | [-26.1, -21.5] | [-33.7, -29.6] | [-23.8, -20.9] | 29.05 | 39.6 | 34.25 | 23.476 | 30.08 | 28.318 | 57.664 | 58.384 | -22.336 | 52.837 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3781 | -31.78 | -29.95 | -26.69 | [-40.2, -25.2] | [-38.4, -24.2] | [-32.5, -21.8] | 45.795 | 60.067 | 51.274 | 34.75 | 46.222 | 40.472 | 44.591 | 46.724 | -35.409 | 66.683 |

## Calibración del TFT

| set | grupo | station | actividad | regimen | n | MAE | RMSE | PICP80 | PICP80_por_ventana | desvio_nominal_pp | ancho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test | Entrenamiento | todas | todas | todos | 194175 | 18.004 | 25.542 | 75.994 | 75.822 | -4.006 | 50.6 |
| test | Entrenamiento | EGLI | todas | todos | 64176 | 16.332 | 22.799 | 79.365 | 79.083 | -0.635 | 49.552 |
| test | Entrenamiento | GRAH | todas | todos | 79127 | 14.673 | 20.696 | 77.968 | 77.937 | -2.032 | 43.683 |
| test | Entrenamiento | JICA | todas | todos | 50872 | 25.292 | 34.18 | 68.67 | 68.494 | -11.33 | 62.68 |
| test | Entrenamiento | todas | alta | todos | 60493 | 18.181 | 26.053 | 75.571 | 75.853 | -4.429 | 50.082 |
| test | Entrenamiento | todas | baja | todos | 62734 | 17.574 | 24.602 | 77.185 | 76.514 | -2.815 | 51.122 |
| test | Entrenamiento | todas | moderada | todos | 70948 | 18.232 | 25.915 | 75.302 | 75.159 | -4.698 | 50.58 |
| test | Entrenamiento | todas | todas | calma | 189694 | 17.778 | 25.177 | 76.274 | 76.01 | -3.726 | 50.389 |
| test | Entrenamiento | todas | todas | tormenta | 4481 | 27.561 | 37.912 | 64.115 | 66.593 | -15.885 | 59.534 |
| test | Zero-shot | todas | todas | todos | 154207 | 28.305 | 37.737 | 56.2 | 55.865 | -23.8 | 50.241 |
| test | Zero-shot | MILL | todas | todos | 79128 | 20.013 | 27.572 | 70.138 | 69.648 | -9.862 | 49.098 |
| test | Zero-shot | PRUH | todas | todos | 75079 | 37.043 | 46.085 | 41.511 | 41.374 | -38.489 | 51.446 |
| test | Zero-shot | todas | alta | todos | 46476 | 27.088 | 36.893 | 59.237 | 58.74 | -20.763 | 51.145 |
| test | Zero-shot | todas | baja | todos | 51239 | 29.749 | 38.902 | 54.769 | 54.48 | -25.231 | 52.665 |
| test | Zero-shot | todas | moderada | todos | 56492 | 27.996 | 37.349 | 55.001 | 54.898 | -24.999 | 47.299 |
| test | Zero-shot | todas | todas | calma | 151146 | 28.098 | 37.45 | 56.353 | 55.949 | -23.647 | 50.028 |
| test | Zero-shot | todas | todas | tormenta | 3061 | 38.493 | 49.889 | 48.677 | 50.487 | -31.323 | 60.772 |
| test_futuro | Entrenamiento | todas | todas | todos | 100437 | 17.266 | 24.362 | 74.577 | 73.538 | -5.423 | 47.095 |
| test_futuro | Entrenamiento | EGLI | todas | todos | 44548 | 16.21 | 22.549 | 78.892 | 78.734 | -1.108 | 48.873 |
| test_futuro | Entrenamiento | GRAH | todas | todos | 43933 | 16.269 | 22.783 | 72.458 | 71.224 | -7.542 | 42.587 |
| test_futuro | Entrenamiento | JICA | todas | todos | 11956 | 24.863 | 34.409 | 66.285 | 65.579 | -13.715 | 57.038 |
| test_futuro | Entrenamiento | todas | alta | todos | 100437 | 17.266 | 24.362 | 74.577 | 73.538 | -5.423 | 47.095 |
| test_futuro | Entrenamiento | todas | todas | calma | 95961 | 16.723 | 23.397 | 75.168 | 74.025 | -4.832 | 46.496 |
| test_futuro | Entrenamiento | todas | todas | tormenta | 4476 | 28.901 | 39.771 | 61.908 | 62.247 | -18.092 | 59.94 |
| test_futuro | Zero-shot | todas | todas | todos | 110034 | 29.625 | 40.475 | 57.215 | 57.974 | -22.785 | 53.313 |
| test_futuro | Zero-shot | MILL | todas | todos | 48985 | 20.635 | 28.622 | 69.029 | 68.556 | -10.971 | 49.853 |
| test_futuro | Zero-shot | PRUH | todas | todos | 61049 | 36.839 | 47.911 | 47.735 | 47.649 | -32.265 | 56.089 |
| test_futuro | Zero-shot | todas | alta | todos | 110034 | 29.625 | 40.475 | 57.215 | 57.974 | -22.785 | 53.313 |
| test_futuro | Zero-shot | todas | todas | calma | 106253 | 29.05 | 39.6 | 57.664 | 58.384 | -22.336 | 52.837 |
| test_futuro | Zero-shot | todas | todas | tormenta | 3781 | 45.795 | 60.067 | 44.591 | 46.724 | -35.409 | 66.683 |

Tiempo: 819 s.
