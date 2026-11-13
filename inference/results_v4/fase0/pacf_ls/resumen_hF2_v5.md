# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle

Años <= 2022 (entrenamiento, como el nb14). Serie horaria. `relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. `anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.

## PACF de 504 rezagos horarios

`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es ±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la suma de |PACF| más allá de 7 días.

```
station target              variante  n_horas  lag1  lag24  lag168  lag504  sig_mas_168h  azar_mas_168h  sig_mas_336h  gt005_mas_72h  gt005_mas_168h  ultimo_gt005_h  suma_abs_mas_168h  r2_climatologia
   MILL    hF2         relleno_cruda   179822 0.711  0.127   0.024   0.013           110             17            40              0               0              72              1.576              NaN
   MILL    hF2  relleno_anom_meshora   179822 0.597  0.077   0.007   0.009            90             17            38              0               0              24              1.132              NaN
   MILL    hF2             obs_cruda   172948 0.638  0.151   0.030   0.018            87             17            32              1               0              96              1.439              NaN
   MILL    hF2      obs_anom_meshora   172948 0.484  0.090   0.011   0.014            71             17            28              0               0              24              1.086              NaN
   MILL    hF2     obs_anom_completa   172948 0.489  0.121   0.026   0.018            82             17            32              0               0              72              1.351            0.335
   MILL    hF2 relleno_anom_completa   179822 0.597  0.103   0.020   0.013            98             17            40              0               0              48              1.427            0.335
   JICA    hF2         relleno_cruda   166899 0.806  0.068   0.016   0.005            93             17            36              3               0              97              1.608              NaN
   JICA    hF2  relleno_anom_meshora   166899 0.780  0.056   0.009   0.003            83             17            35              0               0              47              1.358              NaN
   JICA    hF2             obs_cruda   143825 0.727  0.155   0.036   0.005            81             17            32              3               0             119              1.500              NaN
   JICA    hF2      obs_anom_meshora   143825 0.664  0.115   0.026   0.005            77             17            30              0               0              48              1.278              NaN
   JICA    hF2     obs_anom_completa   143825 0.669  0.140   0.033   0.004            78             17            28              1               0              95              1.448            0.283
   JICA    hF2 relleno_anom_completa   166899 0.775  0.068   0.015   0.004            86             17            35              3               0              97              1.516            0.283
   GRAH    hF2         relleno_cruda   176380 0.707  0.163   0.040   0.010            88             17            32              3               0             144              1.512              NaN
   GRAH    hF2  relleno_anom_meshora   176380 0.596  0.098   0.020   0.005            83             17            32              0               0              47              1.176              NaN
   GRAH    hF2             obs_cruda   168237 0.663  0.190   0.043   0.013            96             17            35              4               0             144              1.563              NaN
   GRAH    hF2      obs_anom_meshora   168237 0.513  0.114   0.021   0.008            74             17            28              0               0              71              1.208              NaN
   GRAH    hF2     obs_anom_completa   168237 0.491  0.156   0.042   0.012            88             17            34              3               0             144              1.466            0.370
   GRAH    hF2 relleno_anom_completa   176380 0.578  0.135   0.038   0.010            84             17            32              1               0              96              1.424            0.370
   PRUH    hF2         relleno_cruda   147526 0.661  0.127   0.032   0.006            84             17            36              0               0              72              1.505              NaN
   PRUH    hF2  relleno_anom_meshora   147526 0.540  0.063   0.013   0.003            70             17            31              0               0              24              1.109              NaN
   PRUH    hF2             obs_cruda   142423 0.575  0.156   0.035   0.007            88             17            39              1               0              96              1.482              NaN
   PRUH    hF2      obs_anom_meshora   142423 0.388  0.080   0.013   0.003            64             17            30              0               0              24              1.112              NaN
   PRUH    hF2     obs_anom_completa   142423 0.396  0.113   0.029   0.006            78             17            39              0               0              71              1.392            0.323
   PRUH    hF2 relleno_anom_completa   147526 0.542  0.092   0.027   0.005            79             17            34              0               0              48              1.437            0.323
   EGLI    hF2         relleno_cruda   104045 0.702  0.091   0.029   0.015            86             17            33              2               0              96              1.753              NaN
   EGLI    hF2  relleno_anom_meshora   104045 0.608  0.037   0.009   0.010            68             17            24              0               0              23              1.294              NaN
   EGLI    hF2             obs_cruda    99884 0.581  0.159   0.047   0.014            60             17            22              4               0             144              1.556              NaN
   EGLI    hF2      obs_anom_meshora    99884 0.389  0.071   0.022   0.008            53             17            20              0               0              24              1.243              NaN
   EGLI    hF2     obs_anom_completa    99884 0.393  0.112   0.042   0.013            57             17            20              2               0             144              1.523            0.335
   EGLI    hF2 relleno_anom_completa   104045 0.604  0.068   0.026   0.015            85             17            35              1               0              95              1.680            0.335
```

Media sobre estaciones y targets:

```
             variante  sig_mas_168h  sig_mas_336h  gt005_mas_168h  suma_abs_mas_168h
    obs_anom_completa          76.6          30.6             0.0               1.44
     obs_anom_meshora          67.8          27.2             0.0               1.19
            obs_cruda          82.4          32.0             0.0               1.51
relleno_anom_completa          86.4          35.2             0.0               1.50
 relleno_anom_meshora          78.8          32.0             0.0               1.21
        relleno_cruda          92.2          35.4             0.0               1.59
```

## Lomb-Scargle (promedio de periodogramas anuales)

Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:

```
target              variante  12-20 h  diurna 20-28 h  1.2-3 d  3-7 d  7-14 d  14-21 d  21-64 d
   hF2     obs_anom_completa    0.270           0.311    0.161  0.094   0.063    0.027    0.063
   hF2             obs_cruda    0.161           0.624    0.081  0.046   0.032    0.014    0.036
   hF2 relleno_anom_completa    0.229           0.271    0.172  0.113   0.084    0.038    0.082
   hF2         relleno_cruda    0.152           0.550    0.100  0.066   0.050    0.023    0.054
```

Tres picos principales por estación y variante (periodo en días):

```
station target              variante          periodo_d
   EGLI    hF2     obs_anom_completa      1, 0.5, 41.95
   EGLI    hF2             obs_cruda    1, 43.97, 35.44
   EGLI    hF2 relleno_anom_completa      1, 0.5, 41.95
   EGLI    hF2         relleno_cruda    1, 43.97, 34.76
   GRAH    hF2     obs_anom_completa      0.5, 1, 45.05
   GRAH    hF2             obs_cruda      1, 0.5, 48.65
   GRAH    hF2 relleno_anom_completa      0.5, 1, 25.53
   GRAH    hF2         relleno_cruda      1, 0.5, 25.18
   JICA    hF2     obs_anom_completa      1, 0.5, 46.19
   JICA    hF2             obs_cruda      1, 0.5, 45.05
   JICA    hF2 relleno_anom_completa      1, 0.5, 46.19
   JICA    hF2         relleno_cruda      1, 0.5, 56.13
   MILL    hF2     obs_anom_completa      1, 0.5, 28.74
   MILL    hF2             obs_cruda      1, 28.74, 0.5
   MILL    hF2 relleno_anom_completa      1, 0.5, 28.74
   MILL    hF2         relleno_cruda    1, 28.74, 59.81
   PRUH    hF2     obs_anom_completa   0.99, 27.45, 0.5
   PRUH    hF2             obs_cruda      1, 0.5, 27.45
   PRUH    hF2 relleno_anom_completa 0.99, 27.87, 43.97
   PRUH    hF2         relleno_cruda    1, 26.26, 40.11
```
