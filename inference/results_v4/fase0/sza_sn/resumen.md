# Cierre de Fase 0, puntos 3 y 4: SZA y SN

Máscara: corregida (TFT_Masks_v5).

## Validación del SZA (mínimo diario frente a |lat − declinación|)

```
station        dia  sza_min  esperado  error hora_mediodia_utc
   MILL 2024-03-20    42.59     42.60  -0.01             16:54
   MILL 2024-06-20    19.15     19.16  -0.01             16:47
   MILL 2024-12-21    66.03     66.04  -0.01             16:44
   JICA 2024-03-20    12.02     12.00   0.02             17:15
   JICA 2024-06-20    35.45     35.44   0.01             17:09
   JICA 2024-12-21    11.43     11.44  -0.01             17:06
   GRAH 2024-03-20    33.21     33.30  -0.09             10:22
   GRAH 2024-06-20    56.75     56.74   0.01             10:15
   GRAH 2024-12-21     9.87      9.86   0.01             10:12
   PRUH 2024-03-20    50.08     50.00   0.08             11:10
   PRUH 2024-06-20    26.55     26.56  -0.01             11:03
   PRUH 2024-12-21    73.43     73.44  -0.01             11:00
   EGLI 2024-03-20    30.47     30.50  -0.03             17:54
   EGLI 2024-06-20     7.05      7.06  -0.01             17:47
   EGLI 2024-12-21    53.93     53.94  -0.01             17:44
```

## Correlación horaria con cos(SZA) (pasos observados, todos los años)

```
target                station      n  r_cosSZA  r_cosSZA_pos  r_Latitude  r_QD_Lat
  foF2                   MILL 197775     0.485         0.379         NaN       NaN
  foF2                   JICA 148219     0.496         0.505         NaN       NaN
  foF2                   GRAH 191706     0.709         0.648         NaN       NaN
  foF2                   PRUH 167351     0.539         0.429         NaN       NaN
  foF2                   EGLI 123290     0.568         0.500         NaN       NaN
  foF2 agrupado entrenamiento 537700     0.544           NaN      -0.124    -0.073
  hmF2                   MILL 197261    -0.680        -0.590         NaN       NaN
  hmF2                   JICA 147440     0.077         0.070         NaN       NaN
  hmF2                   GRAH 191346    -0.346        -0.236         NaN       NaN
  hmF2                   PRUH 167046    -0.628        -0.529         NaN       NaN
  hmF2                   EGLI 122466    -0.624        -0.508         NaN       NaN
  hmF2 agrupado entrenamiento 536047    -0.260           NaN      -0.159    -0.088
   hF2                   MILL 197767    -0.483        -0.382         NaN       NaN
   hF2                   JICA 148218    -0.116        -0.090         NaN       NaN
   hF2                   GRAH 191706    -0.463        -0.377         NaN       NaN
   hF2                   PRUH 167351    -0.339        -0.215         NaN       NaN
   hF2                   EGLI 123290    -0.425        -0.325         NaN       NaN
   hF2 agrupado entrenamiento 537691    -0.338           NaN       0.079     0.101
```

## R² de regresión lineal ajustada en MILL+JICA+GRAH (<= 2022), evaluada en 2024–2025

A = estáticas + armónicos de hora UTC y día del año + F10.7P (lo que ve hoy el modelo); B = cos(SZA) y derivados con F10.7P + día del año, sin coordenadas; C = A + B.

```
target station              tipo      A      B     C
  foF2    EGLI fuera de estación  0.307  0.540 0.606
  foF2    GRAH     entrenamiento  0.108  0.667 0.615
  foF2    JICA     entrenamiento  0.391  0.559 0.646
  foF2    MILL     entrenamiento  0.310  0.336 0.462
  foF2    PRUH fuera de estación  0.093  0.478 0.464
   hF2    EGLI fuera de estación -0.012  0.201 0.155
   hF2    GRAH     entrenamiento  0.155  0.189 0.246
   hF2    JICA     entrenamiento  0.230  0.132 0.183
   hF2    MILL     entrenamiento  0.112  0.266 0.231
   hF2    PRUH fuera de estación  0.097  0.113 0.166
  hmF2    EGLI fuera de estación -0.047  0.173 0.010
  hmF2    GRAH     entrenamiento  0.367  0.361 0.460
  hmF2    JICA     entrenamiento  0.261 -0.063 0.288
  hmF2    MILL     entrenamiento  0.102  0.153 0.140
  hmF2    PRUH fuera de estación  0.315  0.208 0.428
```

## Envolvente del SZA de mediodía

```
station  pct_dias_sza_mediodia_dentro  latitud  latitud_dentro_de_rango  qd_dentro_de_rango
   MILL                         100.0     42.6                     True                True
   JICA                         100.0    -12.0                     True                True
   GRAH                         100.0    -33.3                     True                True
   PRUH                          39.2     50.0                    False                True
   EGLI                          62.5     30.5                     True                True
```

## SN frente a F10.7P (mediana diaria)

Correlación diaria SN–F10.7P previa (2000–2026): 0.911; VIF = 5.9.

```
target station  n_dias   r_SN  r_F107P  r_parcial_SN_dado_F107P_y_estacion  r_parcial_F107P_dado_SN_y_estacion  mae_oos_F107P  mae_oos_F107P_SN  mejora_pct_con_SN
  foF2    MILL    8373  0.725    0.785                              -0.042                               0.569         0.8222            0.8281              -0.71
  foF2    JICA    6531  0.648    0.734                               0.054                               0.459         0.6454            0.6648              -3.00
  foF2    GRAH    8147  0.586    0.691                               0.007                               0.486         0.8999            0.9013              -0.16
  foF2    PRUH    7049  0.603    0.617                               0.058                               0.447         0.9739            0.9642               1.00
  foF2    EGLI    5243  0.724    0.778                               0.045                               0.563         0.9255            0.9180               0.81
  hmF2    MILL    8370  0.711    0.734                               0.155                               0.306        14.8030           14.4792               2.19
  hmF2    JICA    6521  0.668    0.760                               0.027                               0.453        17.2543           17.2353               0.11
  hmF2    GRAH    8145  0.706    0.808                               0.040                               0.563        12.5804           12.5936              -0.10
  hmF2    PRUH    7045  0.753    0.798                               0.118                               0.421        17.1935           16.7561               2.54
  hmF2    EGLI    5241  0.740    0.747                               0.186                               0.415        16.1782           14.4811              10.49
   hF2    MILL    8372  0.119    0.086                               0.027                               0.022        10.2532           10.1560               0.95
   hF2    JICA    6531  0.110    0.161                               0.032                               0.032         8.5244            8.4300               1.11
   hF2    GRAH    8147  0.217    0.241                               0.049                               0.052         9.2383            9.4699              -2.51
   hF2    PRUH    7049  0.165    0.123                               0.035                               0.046        12.0658           12.2851              -1.82
   hF2    EGLI    5243 -0.015   -0.051                              -0.035                               0.023         9.8722            9.8588               0.14
```

Regla fijada de antemano: SN entra si baja el MAE diario fuera de muestra >= 1 % en >= 3 de 5 estaciones para algún target. Resultado: **SN ENTRA** (estaciones que pasan por target: {'foF2': 1, 'hF2': 1, 'hmF2': 3}).
