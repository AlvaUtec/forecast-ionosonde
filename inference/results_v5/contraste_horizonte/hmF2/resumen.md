# Contraste de horizonte: aporte de "forzantes", hmF2

Mismas ventanas para los dos modelos (chunks apto_24h, mismos orígenes y contextos); cambia solo el horizonte. Shapley por grupos sobre MAE; "quitar" = barajar, mide cuánto depende el modelo, no cuánta información hay. IC 95 % por bootstrap de días pareado (2000). Los modelos no comparten muestra de entrenamiento (el de 24 h solo usó chunks apto_24h); la evaluación sí es idéntica.

**ambas, Entrenamiento** (1200 ventanas, 941 días): el aporte de forzantes pasa de -0.1 % [-0.6, 0.5] a 6 h a 0.2 % [0.1, 0.3] a 24 h; diferencia 0.3 puntos [-0.2, 0.8].

**ambas, Zero-shot** (800 ventanas, 682 días): el aporte de forzantes pasa de 0.5 % [-0.8, 1.9] a 6 h a 0.6 % [0.3, 0.9] a 24 h; diferencia 0.1 puntos [-1.2, 1.4].

**bloques, Entrenamiento** (900 ventanas, 688 días): el aporte de forzantes pasa de -0.4 % [-1.1, 0.2] a 6 h a 0.2 % [0.1, 0.3] a 24 h; diferencia 0.6 puntos [0.0, 1.2].

**bloques, Zero-shot** (600 ventanas, 497 días): el aporte de forzantes pasa de -0.7 % [-2.2, 0.8] a 6 h a 0.3 % [0.0, 0.6] a 24 h; diferencia 1.0 puntos [-0.5, 2.4].

**futuro, Entrenamiento** (300 ventanas, 253 días): el aporte de forzantes pasa de 1.0 % [-0.1, 2.1] a 6 h a 0.4 % [0.2, 0.6] a 24 h; diferencia -0.6 puntos [-1.6, 0.4].

**futuro, Zero-shot** (200 ventanas, 185 días): el aporte de forzantes pasa de 2.7 % [0.6, 5.6] a 6 h a 1.5 % [0.9, 2.3] a 24 h; diferencia -1.2 puntos [-3.8, 1.0].

## Diferencias (puntos porcentuales del total)

| fuente | grupo_est | contraste | delta_pct | lo | hi |
|---|---|---|---|---|---|
| ambas | Entrenamiento | 24 h (0-24 h) menos 6 h (0-6 h): la afirmación | 0.3 | -0.21 | 0.79 |
| ambas | Entrenamiento | 24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo | 0.26 | -0.23 | 0.71 |
| ambas | Entrenamiento | 24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo | 0.03 | -0.13 | 0.21 |
| ambas | Zero-shot | 24 h (0-24 h) menos 6 h (0-6 h): la afirmación | 0.1 | -1.23 | 1.38 |
| ambas | Zero-shot | 24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo | 0.11 | -1.14 | 1.31 |
| ambas | Zero-shot | 24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo | -0 | -0.34 | 0.33 |
| bloques | Entrenamiento | 24 h (0-24 h) menos 6 h (0-6 h): la afirmación | 0.6 | 0.02 | 1.22 |
| bloques | Entrenamiento | 24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo | 0.56 | -0.01 | 1.14 |
| bloques | Entrenamiento | 24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo | 0.04 | -0.18 | 0.25 |
| bloques | Zero-shot | 24 h (0-24 h) menos 6 h (0-6 h): la afirmación | 1 | -0.47 | 2.45 |
| bloques | Zero-shot | 24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo | 1.14 | -0.17 | 2.5 |
| bloques | Zero-shot | 24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo | -0.14 | -0.5 | 0.25 |
| futuro | Entrenamiento | 24 h (0-24 h) menos 6 h (0-6 h): la afirmación | -0.59 | -1.64 | 0.4 |
| futuro | Entrenamiento | 24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo | -0.63 | -1.59 | 0.28 |
| futuro | Entrenamiento | 24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo | 0.04 | -0.21 | 0.3 |
| futuro | Zero-shot | 24 h (0-24 h) menos 6 h (0-6 h): la afirmación | -1.2 | -3.83 | 0.96 |
| futuro | Zero-shot | 24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo | -1.68 | -4.36 | 0.52 |
| futuro | Zero-shot | 24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo | 0.48 | -0.25 | 1.31 |

## forzantes por plazo

| fuente | grupo_est | modelo | plazo | aporte | aporte_lo | aporte_hi | pct_del_total | pct_lo | pct_hi | MAE_completo | ganancia_total | n_ventanas | n_dias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ambas | Entrenamiento | 6 h | 0-6 h | -0.016 | -0.131 | 0.102 | -0.073 | -0.597 | 0.466 | 18.773 | 21.864 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-6 h | 0.048 | -0.012 | 0.108 | 0.188 | -0.047 | 0.42 | 19.442 | 25.657 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 6-12 h | 0.09 | 0.056 | 0.127 | 0.358 | 0.223 | 0.504 | 20.325 | 25.176 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 12-24 h | 0.037 | 0.016 | 0.058 | 0.166 | 0.073 | 0.263 | 19.834 | 22.182 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-24 h | 0.053 | 0.031 | 0.076 | 0.223 | 0.129 | 0.319 | 19.855 | 23.829 | 1200 | 941 |
| ambas | Zero-shot | 6 h | 0-6 h | 0.05 | -0.081 | 0.193 | 0.488 | -0.817 | 1.867 | 21.334 | 10.314 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-6 h | 0.067 | 0.016 | 0.12 | 0.595 | 0.144 | 1.062 | 21.198 | 11.184 | 800 | 682 |
| ambas | Zero-shot | 24 h | 6-12 h | 0.045 | 0.003 | 0.086 | 0.673 | 0.045 | 1.282 | 30.679 | 6.696 | 800 | 682 |
| ambas | Zero-shot | 24 h | 12-24 h | 0.04 | 0.018 | 0.061 | 0.554 | 0.265 | 0.852 | 26.915 | 7.214 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-24 h | 0.048 | 0.026 | 0.07 | 0.593 | 0.332 | 0.859 | 26.413 | 8.078 | 800 | 682 |
| bloques | Entrenamiento | 6 h | 0-6 h | -0.092 | -0.226 | 0.036 | -0.428 | -1.059 | 0.175 | 19.014 | 21.381 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-6 h | 0.033 | -0.039 | 0.106 | 0.135 | -0.16 | 0.435 | 19.577 | 24.362 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 6-12 h | 0.067 | 0.027 | 0.106 | 0.287 | 0.118 | 0.456 | 20.526 | 23.168 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 12-24 h | 0.031 | 0.007 | 0.056 | 0.137 | 0.03 | 0.243 | 19.233 | 22.948 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-24 h | 0.04 | 0.015 | 0.066 | 0.173 | 0.064 | 0.282 | 19.642 | 23.367 | 900 | 688 |
| bloques | Zero-shot | 6 h | 0-6 h | -0.064 | -0.201 | 0.082 | -0.687 | -2.238 | 0.849 | 23.54 | 9.273 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-6 h | 0.053 | -0.007 | 0.109 | 0.451 | -0.057 | 0.91 | 22.368 | 11.7 | 600 | 497 |
| bloques | Zero-shot | 24 h | 6-12 h | 0.015 | -0.033 | 0.061 | 0.283 | -0.654 | 1.155 | 33.015 | 5.244 | 600 | 497 |
| bloques | Zero-shot | 24 h | 12-24 h | 0.018 | -0.002 | 0.039 | 0.218 | -0.03 | 0.478 | 24.164 | 8.278 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-24 h | 0.026 | 0.002 | 0.048 | 0.308 | 0.026 | 0.568 | 25.915 | 8.368 | 600 | 497 |
| futuro | Entrenamiento | 6 h | 0-6 h | 0.225 | -0.015 | 0.495 | 0.962 | -0.062 | 2.118 | 18.004 | 23.406 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-6 h | 0.098 | -0.01 | 0.205 | 0.328 | -0.033 | 0.69 | 19.012 | 29.795 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 6-12 h | 0.165 | 0.076 | 0.259 | 0.523 | 0.239 | 0.823 | 19.688 | 31.542 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 12-24 h | 0.055 | 0.008 | 0.102 | 0.281 | 0.041 | 0.516 | 21.844 | 19.625 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-24 h | 0.094 | 0.045 | 0.142 | 0.372 | 0.179 | 0.563 | 20.55 | 25.335 | 300 | 253 |
| futuro | Zero-shot | 6 h | 0-6 h | 0.361 | 0.078 | 0.746 | 2.744 | 0.627 | 5.594 | 15.328 | 13.146 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-6 h | 0.104 | -0.007 | 0.208 | 1.064 | -0.074 | 2.102 | 18.012 | 9.778 | 200 | 185 |
| futuro | Zero-shot | 24 h | 6-12 h | 0.135 | 0.055 | 0.214 | 1.225 | 0.495 | 2.053 | 23.752 | 10.998 | 200 | 185 |
| futuro | Zero-shot | 24 h | 12-24 h | 0.105 | 0.047 | 0.159 | 2.581 | 1.197 | 5.145 | 35.057 | 4.067 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-24 h | 0.112 | 0.061 | 0.161 | 1.546 | 0.865 | 2.283 | 27.857 | 7.24 | 200 | 185 |

## Todos los grupos (apéndice)

| fuente | grupo_est | modelo | plazo | grupo_entrada | aporte | aporte_lo | aporte_hi | pct_del_total | pct_lo | pct_hi | MAE_completo | ganancia_total | n_ventanas | n_dias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ambas | Entrenamiento | 6 h | 0-6 h | historia | 4.418 | 4.096 | 4.741 | 20.206 | 19.061 | 21.33 | 18.773 | 21.864 | 1200 | 941 |
| ambas | Entrenamiento | 6 h | 0-6 h | otros_iono | 0.913 | 0.752 | 1.087 | 4.177 | 3.495 | 4.889 | 18.773 | 21.864 | 1200 | 941 |
| ambas | Entrenamiento | 6 h | 0-6 h | banderas | -0 | -0.054 | 0.055 | -0.001 | -0.248 | 0.253 | 18.773 | 21.864 | 1200 | 941 |
| ambas | Entrenamiento | 6 h | 0-6 h | forzantes | -0.016 | -0.131 | 0.102 | -0.073 | -0.597 | 0.466 | 18.773 | 21.864 | 1200 | 941 |
| ambas | Entrenamiento | 6 h | 0-6 h | geografia | 16.549 | 15.81 | 17.268 | 75.691 | 74.366 | 77.005 | 18.773 | 21.864 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-6 h | historia | 6.193 | 5.615 | 6.758 | 24.139 | 22.678 | 25.548 | 19.442 | 25.657 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-6 h | otros_iono | 0.848 | 0.723 | 0.979 | 3.306 | 2.889 | 3.712 | 19.442 | 25.657 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-6 h | banderas | -0.035 | -0.084 | 0.016 | -0.135 | -0.328 | 0.061 | 19.442 | 25.657 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-6 h | forzantes | 0.048 | -0.012 | 0.108 | 0.188 | -0.047 | 0.42 | 19.442 | 25.657 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-6 h | geografia | 18.601 | 17.832 | 19.382 | 72.501 | 71 | 74.059 | 19.442 | 25.657 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 6-12 h | historia | 3.785 | 3.479 | 4.121 | 15.035 | 14.059 | 16.03 | 20.325 | 25.176 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 6-12 h | otros_iono | 0.422 | 0.314 | 0.536 | 1.674 | 1.278 | 2.082 | 20.325 | 25.176 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 6-12 h | banderas | 0.085 | 0.037 | 0.132 | 0.337 | 0.148 | 0.518 | 20.325 | 25.176 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 6-12 h | forzantes | 0.09 | 0.056 | 0.127 | 0.358 | 0.223 | 0.504 | 20.325 | 25.176 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 6-12 h | geografia | 20.795 | 19.939 | 21.673 | 82.595 | 81.437 | 83.781 | 20.325 | 25.176 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 12-24 h | historia | 3.637 | 3.391 | 3.883 | 16.394 | 15.509 | 17.259 | 19.834 | 22.182 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 12-24 h | otros_iono | 0.21 | 0.142 | 0.279 | 0.945 | 0.651 | 1.243 | 19.834 | 22.182 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 12-24 h | banderas | 0.01 | -0.019 | 0.039 | 0.044 | -0.086 | 0.178 | 19.834 | 22.182 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 12-24 h | forzantes | 0.037 | 0.016 | 0.058 | 0.166 | 0.073 | 0.263 | 19.834 | 22.182 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 12-24 h | geografia | 18.29 | 17.731 | 18.858 | 82.452 | 81.512 | 83.412 | 19.834 | 22.182 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-24 h | historia | 4.336 | 4.086 | 4.582 | 18.196 | 17.447 | 18.92 | 19.855 | 23.829 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-24 h | otros_iono | 0.428 | 0.36 | 0.502 | 1.795 | 1.531 | 2.072 | 19.855 | 23.829 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-24 h | banderas | 0.017 | -0.007 | 0.041 | 0.071 | -0.031 | 0.171 | 19.855 | 23.829 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-24 h | forzantes | 0.053 | 0.031 | 0.076 | 0.223 | 0.129 | 0.319 | 19.855 | 23.829 | 1200 | 941 |
| ambas | Entrenamiento | 24 h | 0-24 h | geografia | 18.995 | 18.546 | 19.418 | 79.715 | 78.876 | 80.581 | 19.855 | 23.829 | 1200 | 941 |
| ambas | Zero-shot | 6 h | 0-6 h | historia | 3.916 | 3.579 | 4.263 | 37.968 | 35.429 | 40.803 | 21.334 | 10.314 | 800 | 682 |
| ambas | Zero-shot | 6 h | 0-6 h | otros_iono | 0.27 | 0.171 | 0.371 | 2.616 | 1.648 | 3.594 | 21.334 | 10.314 | 800 | 682 |
| ambas | Zero-shot | 6 h | 0-6 h | banderas | -0.025 | -0.058 | 0.008 | -0.247 | -0.572 | 0.073 | 21.334 | 10.314 | 800 | 682 |
| ambas | Zero-shot | 6 h | 0-6 h | forzantes | 0.05 | -0.081 | 0.193 | 0.488 | -0.817 | 1.867 | 21.334 | 10.314 | 800 | 682 |
| ambas | Zero-shot | 6 h | 0-6 h | geografia | 6.103 | 5.444 | 6.788 | 59.175 | 56.127 | 62.047 | 21.334 | 10.314 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-6 h | historia | 5.299 | 4.907 | 5.693 | 47.384 | 44.384 | 50.466 | 21.198 | 11.184 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-6 h | otros_iono | -0.339 | -0.38 | -0.296 | -3.029 | -3.436 | -2.644 | 21.198 | 11.184 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-6 h | banderas | 0.05 | 0.009 | 0.09 | 0.449 | 0.082 | 0.807 | 21.198 | 11.184 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-6 h | forzantes | 0.067 | 0.016 | 0.12 | 0.595 | 0.144 | 1.062 | 21.198 | 11.184 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-6 h | geografia | 6.106 | 5.462 | 6.752 | 54.601 | 51.665 | 57.439 | 21.198 | 11.184 | 800 | 682 |
| ambas | Zero-shot | 24 h | 6-12 h | historia | 4.627 | 4.285 | 4.984 | 69.104 | 61.112 | 78.976 | 30.679 | 6.696 | 800 | 682 |
| ambas | Zero-shot | 24 h | 6-12 h | otros_iono | -0.159 | -0.195 | -0.121 | -2.381 | -2.989 | -1.79 | 30.679 | 6.696 | 800 | 682 |
| ambas | Zero-shot | 24 h | 6-12 h | banderas | 0.163 | 0.11 | 0.217 | 2.438 | 1.701 | 3.19 | 30.679 | 6.696 | 800 | 682 |
| ambas | Zero-shot | 24 h | 6-12 h | forzantes | 0.045 | 0.003 | 0.086 | 0.673 | 0.045 | 1.282 | 30.679 | 6.696 | 800 | 682 |
| ambas | Zero-shot | 24 h | 6-12 h | geografia | 2.02 | 1.185 | 2.869 | 30.167 | 20.322 | 38.018 | 30.679 | 6.696 | 800 | 682 |
| ambas | Zero-shot | 24 h | 12-24 h | historia | 3.396 | 3.141 | 3.628 | 47.073 | 42.428 | 52.372 | 26.915 | 7.214 | 800 | 682 |
| ambas | Zero-shot | 24 h | 12-24 h | otros_iono | -0.222 | -0.248 | -0.196 | -3.075 | -3.528 | -2.694 | 26.915 | 7.214 | 800 | 682 |
| ambas | Zero-shot | 24 h | 12-24 h | banderas | 0.056 | 0.028 | 0.083 | 0.771 | 0.398 | 1.149 | 26.915 | 7.214 | 800 | 682 |
| ambas | Zero-shot | 24 h | 12-24 h | forzantes | 0.04 | 0.018 | 0.061 | 0.554 | 0.265 | 0.852 | 26.915 | 7.214 | 800 | 682 |
| ambas | Zero-shot | 24 h | 12-24 h | geografia | 3.944 | 3.229 | 4.635 | 54.677 | 49.445 | 59.061 | 26.915 | 7.214 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-24 h | historia | 4.175 | 4.006 | 4.342 | 51.677 | 47.943 | 55.769 | 26.413 | 8.078 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-24 h | otros_iono | -0.236 | -0.255 | -0.216 | -2.918 | -3.22 | -2.647 | 26.413 | 8.078 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-24 h | banderas | 0.081 | 0.058 | 0.104 | 1 | 0.734 | 1.271 | 26.413 | 8.078 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-24 h | forzantes | 0.048 | 0.026 | 0.07 | 0.593 | 0.332 | 0.859 | 26.413 | 8.078 | 800 | 682 |
| ambas | Zero-shot | 24 h | 0-24 h | geografia | 4.011 | 3.43 | 4.589 | 49.648 | 45.742 | 53.176 | 26.413 | 8.078 | 800 | 682 |
| bloques | Entrenamiento | 6 h | 0-6 h | historia | 3.992 | 3.619 | 4.37 | 18.67 | 17.344 | 19.99 | 19.014 | 21.381 | 900 | 688 |
| bloques | Entrenamiento | 6 h | 0-6 h | otros_iono | 0.803 | 0.61 | 1.008 | 3.756 | 2.912 | 4.631 | 19.014 | 21.381 | 900 | 688 |
| bloques | Entrenamiento | 6 h | 0-6 h | banderas | 0.071 | 0.015 | 0.128 | 0.331 | 0.072 | 0.599 | 19.014 | 21.381 | 900 | 688 |
| bloques | Entrenamiento | 6 h | 0-6 h | forzantes | -0.092 | -0.226 | 0.036 | -0.428 | -1.059 | 0.175 | 19.014 | 21.381 | 900 | 688 |
| bloques | Entrenamiento | 6 h | 0-6 h | geografia | 16.607 | 15.716 | 17.554 | 77.671 | 76.075 | 79.264 | 19.014 | 21.381 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-6 h | historia | 6.283 | 5.583 | 7.022 | 25.79 | 23.981 | 27.557 | 19.577 | 24.362 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-6 h | otros_iono | 0.794 | 0.656 | 0.937 | 3.26 | 2.782 | 3.71 | 19.577 | 24.362 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-6 h | banderas | -0.059 | -0.109 | -0.009 | -0.243 | -0.448 | -0.038 | 19.577 | 24.362 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-6 h | forzantes | 0.033 | -0.039 | 0.106 | 0.135 | -0.16 | 0.435 | 19.577 | 24.362 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-6 h | geografia | 17.311 | 16.441 | 18.236 | 71.059 | 69.175 | 73.007 | 19.577 | 24.362 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 6-12 h | historia | 3.55 | 3.204 | 3.912 | 15.324 | 14.068 | 16.557 | 20.526 | 23.168 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 6-12 h | otros_iono | 0.36 | 0.251 | 0.476 | 1.553 | 1.113 | 2.012 | 20.526 | 23.168 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 6-12 h | banderas | 0.035 | -0.009 | 0.077 | 0.151 | -0.039 | 0.332 | 20.526 | 23.168 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 6-12 h | forzantes | 0.067 | 0.027 | 0.106 | 0.287 | 0.118 | 0.456 | 20.526 | 23.168 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 6-12 h | geografia | 19.156 | 18.18 | 20.082 | 82.684 | 81.244 | 84.193 | 20.526 | 23.168 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 12-24 h | historia | 3.733 | 3.441 | 4.053 | 16.269 | 15.305 | 17.247 | 19.233 | 22.948 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 12-24 h | otros_iono | 0.243 | 0.167 | 0.319 | 1.059 | 0.745 | 1.367 | 19.233 | 22.948 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 12-24 h | banderas | 0.006 | -0.024 | 0.035 | 0.027 | -0.102 | 0.154 | 19.233 | 22.948 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 12-24 h | forzantes | 0.031 | 0.007 | 0.056 | 0.137 | 0.03 | 0.243 | 19.233 | 22.948 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 12-24 h | geografia | 18.934 | 18.266 | 19.561 | 82.508 | 81.452 | 83.555 | 19.233 | 22.948 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-24 h | historia | 4.345 | 4.046 | 4.646 | 18.596 | 17.666 | 19.462 | 19.642 | 23.367 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-24 h | otros_iono | 0.414 | 0.335 | 0.493 | 1.772 | 1.463 | 2.069 | 19.642 | 23.367 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-24 h | banderas | -0.004 | -0.028 | 0.021 | -0.015 | -0.119 | 0.089 | 19.642 | 23.367 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-24 h | forzantes | 0.04 | 0.015 | 0.066 | 0.173 | 0.064 | 0.282 | 19.642 | 23.367 | 900 | 688 |
| bloques | Entrenamiento | 24 h | 0-24 h | geografia | 18.57 | 18.08 | 19.056 | 79.474 | 78.457 | 80.522 | 19.642 | 23.367 | 900 | 688 |
| bloques | Zero-shot | 6 h | 0-6 h | historia | 3.392 | 3.023 | 3.773 | 36.573 | 33.25 | 40.377 | 23.54 | 9.273 | 600 | 497 |
| bloques | Zero-shot | 6 h | 0-6 h | otros_iono | 0.389 | 0.283 | 0.498 | 4.19 | 3.054 | 5.351 | 23.54 | 9.273 | 600 | 497 |
| bloques | Zero-shot | 6 h | 0-6 h | banderas | -0.027 | -0.064 | 0.009 | -0.288 | -0.702 | 0.1 | 23.54 | 9.273 | 600 | 497 |
| bloques | Zero-shot | 6 h | 0-6 h | forzantes | -0.064 | -0.201 | 0.082 | -0.687 | -2.238 | 0.849 | 23.54 | 9.273 | 600 | 497 |
| bloques | Zero-shot | 6 h | 0-6 h | geografia | 5.584 | 4.792 | 6.416 | 60.212 | 56.342 | 63.849 | 23.54 | 9.273 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-6 h | historia | 5.832 | 5.303 | 6.351 | 49.845 | 46.642 | 53.167 | 22.368 | 11.7 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-6 h | otros_iono | -0.336 | -0.384 | -0.291 | -2.873 | -3.275 | -2.47 | 22.368 | 11.7 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-6 h | banderas | 0.011 | -0.028 | 0.051 | 0.093 | -0.237 | 0.444 | 22.368 | 11.7 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-6 h | forzantes | 0.053 | -0.007 | 0.109 | 0.451 | -0.057 | 0.91 | 22.368 | 11.7 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-6 h | geografia | 6.141 | 5.48 | 6.852 | 52.484 | 49.33 | 55.533 | 22.368 | 11.7 | 600 | 497 |
| bloques | Zero-shot | 24 h | 6-12 h | historia | 4.89 | 4.48 | 5.317 | 93.239 | 79.466 | 112.686 | 33.015 | 5.244 | 600 | 497 |
| bloques | Zero-shot | 24 h | 6-12 h | otros_iono | -0.129 | -0.165 | -0.092 | -2.453 | -3.373 | -1.68 | 33.015 | 5.244 | 600 | 497 |
| bloques | Zero-shot | 24 h | 6-12 h | banderas | 0.098 | 0.057 | 0.147 | 1.872 | 1.114 | 2.703 | 33.015 | 5.244 | 600 | 497 |
| bloques | Zero-shot | 24 h | 6-12 h | forzantes | 0.015 | -0.033 | 0.061 | 0.283 | -0.654 | 1.155 | 33.015 | 5.244 | 600 | 497 |
| bloques | Zero-shot | 24 h | 6-12 h | geografia | 0.37 | -0.496 | 1.245 | 7.058 | -11.552 | 20.085 | 33.015 | 5.244 | 600 | 497 |
| bloques | Zero-shot | 24 h | 12-24 h | historia | 3.421 | 3.176 | 3.69 | 41.325 | 37.516 | 45.549 | 24.164 | 8.278 | 600 | 497 |
| bloques | Zero-shot | 24 h | 12-24 h | otros_iono | -0.243 | -0.269 | -0.218 | -2.931 | -3.237 | -2.632 | 24.164 | 8.278 | 600 | 497 |
| bloques | Zero-shot | 24 h | 12-24 h | banderas | 0.034 | 0.009 | 0.059 | 0.411 | 0.104 | 0.721 | 24.164 | 8.278 | 600 | 497 |
| bloques | Zero-shot | 24 h | 12-24 h | forzantes | 0.018 | -0.002 | 0.039 | 0.218 | -0.03 | 0.478 | 24.164 | 8.278 | 600 | 497 |
| bloques | Zero-shot | 24 h | 12-24 h | geografia | 5.048 | 4.351 | 5.787 | 60.978 | 56.72 | 64.754 | 24.164 | 8.278 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-24 h | historia | 4.377 | 4.177 | 4.583 | 52.313 | 48.562 | 56.453 | 25.915 | 8.368 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-24 h | otros_iono | -0.237 | -0.257 | -0.217 | -2.837 | -3.132 | -2.552 | 25.915 | 8.368 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-24 h | banderas | 0.044 | 0.025 | 0.065 | 0.528 | 0.306 | 0.772 | 25.915 | 8.368 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-24 h | forzantes | 0.026 | 0.002 | 0.048 | 0.308 | 0.026 | 0.568 | 25.915 | 8.368 | 600 | 497 |
| bloques | Zero-shot | 24 h | 0-24 h | geografia | 4.158 | 3.582 | 4.771 | 49.687 | 45.806 | 53.22 | 25.915 | 8.368 | 600 | 497 |
| futuro | Entrenamiento | 6 h | 0-6 h | historia | 5.78 | 5.178 | 6.375 | 24.693 | 22.723 | 26.754 | 18.004 | 23.406 | 300 | 253 |
| futuro | Entrenamiento | 6 h | 0-6 h | otros_iono | 1.266 | 0.971 | 1.568 | 5.408 | 4.255 | 6.524 | 18.004 | 23.406 | 300 | 253 |
| futuro | Entrenamiento | 6 h | 0-6 h | banderas | -0.228 | -0.342 | -0.1 | -0.972 | -1.457 | -0.423 | 18.004 | 23.406 | 300 | 253 |
| futuro | Entrenamiento | 6 h | 0-6 h | forzantes | 0.225 | -0.015 | 0.495 | 0.962 | -0.062 | 2.118 | 18.004 | 23.406 | 300 | 253 |
| futuro | Entrenamiento | 6 h | 0-6 h | geografia | 16.363 | 15.152 | 17.485 | 69.909 | 67.507 | 72.321 | 18.004 | 23.406 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-6 h | historia | 5.907 | 5.251 | 6.58 | 19.825 | 18.324 | 21.317 | 19.012 | 29.795 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-6 h | otros_iono | 1.021 | 0.704 | 1.384 | 3.426 | 2.452 | 4.414 | 19.012 | 29.795 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-6 h | banderas | 0.044 | -0.09 | 0.178 | 0.149 | -0.3 | 0.597 | 19.012 | 29.795 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-6 h | forzantes | 0.098 | -0.01 | 0.205 | 0.328 | -0.033 | 0.69 | 19.012 | 29.795 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-6 h | geografia | 22.725 | 21.092 | 24.404 | 76.272 | 74.449 | 78.08 | 19.012 | 29.795 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 6-12 h | historia | 4.531 | 3.769 | 5.328 | 14.365 | 12.569 | 16.059 | 19.688 | 31.542 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 6-12 h | otros_iono | 0.617 | 0.37 | 0.874 | 1.956 | 1.223 | 2.693 | 19.688 | 31.542 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 6-12 h | banderas | 0.242 | 0.096 | 0.402 | 0.769 | 0.306 | 1.254 | 19.688 | 31.542 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 6-12 h | forzantes | 0.165 | 0.076 | 0.259 | 0.523 | 0.239 | 0.823 | 19.688 | 31.542 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 6-12 h | geografia | 25.987 | 24.229 | 27.805 | 82.388 | 80.372 | 84.508 | 19.688 | 31.542 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 12-24 h | historia | 3.313 | 2.851 | 3.779 | 16.883 | 14.975 | 18.733 | 21.844 | 19.625 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 12-24 h | otros_iono | 0.097 | -0.034 | 0.238 | 0.496 | -0.173 | 1.195 | 21.844 | 19.625 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 12-24 h | banderas | 0.022 | -0.056 | 0.097 | 0.11 | -0.285 | 0.495 | 21.844 | 19.625 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 12-24 h | forzantes | 0.055 | 0.008 | 0.102 | 0.281 | 0.041 | 0.516 | 21.844 | 19.625 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 12-24 h | geografia | 16.138 | 15.056 | 17.301 | 82.231 | 80.351 | 84.156 | 21.844 | 19.625 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-24 h | historia | 4.305 | 3.905 | 4.74 | 16.994 | 15.834 | 18.129 | 20.55 | 25.335 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-24 h | otros_iono | 0.473 | 0.319 | 0.638 | 1.865 | 1.281 | 2.481 | 20.55 | 25.335 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-24 h | banderas | 0.084 | 0.017 | 0.152 | 0.331 | 0.067 | 0.593 | 20.55 | 25.335 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-24 h | forzantes | 0.094 | 0.045 | 0.142 | 0.372 | 0.179 | 0.563 | 20.55 | 25.335 | 300 | 253 |
| futuro | Entrenamiento | 24 h | 0-24 h | geografia | 20.379 | 19.506 | 21.349 | 80.438 | 79.086 | 81.731 | 20.55 | 25.335 | 300 | 253 |
| futuro | Zero-shot | 6 h | 0-6 h | historia | 5.344 | 4.604 | 6.112 | 40.648 | 36.902 | 44.943 | 15.328 | 13.146 | 200 | 185 |
| futuro | Zero-shot | 6 h | 0-6 h | otros_iono | -0.053 | -0.285 | 0.193 | -0.406 | -2.159 | 1.487 | 15.328 | 13.146 | 200 | 185 |
| futuro | Zero-shot | 6 h | 0-6 h | banderas | -0.022 | -0.096 | 0.05 | -0.168 | -0.723 | 0.38 | 15.328 | 13.146 | 200 | 185 |
| futuro | Zero-shot | 6 h | 0-6 h | forzantes | 0.361 | 0.078 | 0.746 | 2.744 | 0.627 | 5.594 | 15.328 | 13.146 | 200 | 185 |
| futuro | Zero-shot | 6 h | 0-6 h | geografia | 7.517 | 6.316 | 8.675 | 57.183 | 52.624 | 61.394 | 15.328 | 13.146 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-6 h | historia | 3.85 | 3.281 | 4.441 | 39.37 | 33.83 | 46.552 | 18.012 | 9.778 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-6 h | otros_iono | -0.346 | -0.453 | -0.245 | -3.537 | -4.551 | -2.583 | 18.012 | 9.778 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-6 h | banderas | 0.157 | 0.053 | 0.272 | 1.609 | 0.572 | 2.637 | 18.012 | 9.778 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-6 h | forzantes | 0.104 | -0.007 | 0.208 | 1.064 | -0.074 | 2.102 | 18.012 | 9.778 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-6 h | geografia | 6.013 | 4.619 | 7.289 | 61.494 | 54.668 | 66.715 | 18.012 | 9.778 | 200 | 185 |
| futuro | Zero-shot | 24 h | 6-12 h | historia | 3.847 | 3.241 | 4.524 | 34.98 | 28.041 | 44.654 | 23.752 | 10.998 | 200 | 185 |
| futuro | Zero-shot | 24 h | 6-12 h | otros_iono | -0.251 | -0.341 | -0.161 | -2.281 | -3.214 | -1.464 | 23.752 | 10.998 | 200 | 185 |
| futuro | Zero-shot | 24 h | 6-12 h | banderas | 0.356 | 0.196 | 0.516 | 3.237 | 1.833 | 4.636 | 23.752 | 10.998 | 200 | 185 |
| futuro | Zero-shot | 24 h | 6-12 h | forzantes | 0.135 | 0.055 | 0.214 | 1.225 | 0.495 | 2.053 | 23.752 | 10.998 | 200 | 185 |
| futuro | Zero-shot | 24 h | 6-12 h | geografia | 6.911 | 4.782 | 8.835 | 62.839 | 53.059 | 69.745 | 23.752 | 10.998 | 200 | 185 |
| futuro | Zero-shot | 24 h | 12-24 h | historia | 3.322 | 2.665 | 3.958 | 81.695 | 55.218 | 154.312 | 35.057 | 4.067 | 200 | 185 |
| futuro | Zero-shot | 24 h | 12-24 h | otros_iono | -0.16 | -0.229 | -0.092 | -3.945 | -8.36 | -1.961 | 35.057 | 4.067 | 200 | 185 |
| futuro | Zero-shot | 24 h | 12-24 h | banderas | 0.12 | 0.044 | 0.196 | 2.945 | 1.22 | 5.37 | 35.057 | 4.067 | 200 | 185 |
| futuro | Zero-shot | 24 h | 12-24 h | forzantes | 0.105 | 0.047 | 0.159 | 2.581 | 1.197 | 5.145 | 35.057 | 4.067 | 200 | 185 |
| futuro | Zero-shot | 24 h | 12-24 h | geografia | 0.68 | -1.193 | 2.478 | 16.724 | -54.496 | 42.59 | 35.057 | 4.067 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-24 h | historia | 3.587 | 3.222 | 3.967 | 49.547 | 40.595 | 64.018 | 27.857 | 7.24 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-24 h | otros_iono | -0.231 | -0.28 | -0.18 | -3.188 | -4.188 | -2.421 | 27.857 | 7.24 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-24 h | banderas | 0.187 | 0.123 | 0.251 | 2.58 | 1.799 | 3.397 | 27.857 | 7.24 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-24 h | forzantes | 0.112 | 0.061 | 0.161 | 1.546 | 0.865 | 2.283 | 27.857 | 7.24 | 200 | 185 |
| futuro | Zero-shot | 24 h | 0-24 h | geografia | 3.585 | 2.039 | 5.021 | 49.516 | 35.667 | 58.341 | 27.857 | 7.24 | 200 | 185 |
