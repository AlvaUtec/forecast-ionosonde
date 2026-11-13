# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle

Años <= 2022 (entrenamiento, como el nb14). Serie horaria. `relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. `anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.

## PACF de 504 rezagos horarios

`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es ±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la suma de |PACF| más allá de 7 días.

```
station target              variante  n_horas  lag1  lag24  lag168  lag504  sig_mas_168h  azar_mas_168h  sig_mas_336h  gt005_mas_72h  gt005_mas_168h  ultimo_gt005_h  suma_abs_mas_168h  r2_climatologia
   MILL    hF2         relleno_cruda   179822 0.769  0.063   0.013   0.006           127             17            51              0               0              47              1.651              NaN
   MILL    hF2  relleno_anom_meshora   179822 0.721  0.040   0.001   0.003            77             17            32              0               0              23              1.062              NaN
   MILL    hF2             obs_cruda   174583 0.677  0.114   0.027   0.010           106             17            44              0               0              71              1.457              NaN
   MILL    hF2      obs_anom_meshora   174583 0.570  0.065   0.010   0.006            70             17            31              0               0              24              1.034              NaN
   MILL    hF2     obs_anom_completa   174583 0.571  0.085   0.022   0.009            90             17            43              0               0              47              1.318            0.277
   MILL    hF2 relleno_anom_completa   179822 0.719  0.054   0.011   0.006           102             17            45              0               0              24              1.404            0.277
   JICA    hF2         relleno_cruda   166899 0.854 -0.018   0.004   0.003            87             17            36              4               0             121              1.491              NaN
   JICA    hF2  relleno_anom_meshora   166899 0.852 -0.006   0.002   0.001            79             17            33              0               0              26              1.187              NaN
   JICA    hF2             obs_cruda   152502 0.748  0.094   0.023   0.008            78             17            29              2               0             119              1.461              NaN
   JICA    hF2      obs_anom_meshora   152502 0.712  0.070   0.017   0.008            71             17            30              0               0              47              1.183              NaN
   JICA    hF2     obs_anom_completa   152502 0.713  0.081   0.022   0.007            77             17            32              1               0              95              1.352            0.215
   JICA    hF2 relleno_anom_completa   166899 0.848 -0.006   0.004   0.002            80             17            32              3               0             121              1.360            0.215
   GRAH    hF2         relleno_cruda   176380 0.783  0.063   0.024   0.009           112             17            42              1               0              73              1.664              NaN
   GRAH    hF2  relleno_anom_meshora   176380 0.741  0.040   0.010   0.004           104             17            42              0               0              23              1.225              NaN
   GRAH    hF2             obs_cruda   170562 0.687  0.149   0.035   0.010            85             17            31              2               0              96              1.464              NaN
   GRAH    hF2      obs_anom_meshora   170562 0.568  0.086   0.017   0.006            73             17            29              0               0              48              1.096              NaN
   GRAH    hF2     obs_anom_completa   170562 0.550  0.114   0.033   0.010            76             17            35              1               0              96              1.353            0.333
   GRAH    hF2 relleno_anom_completa   176380 0.729  0.067   0.023   0.008            96             17            42              0               0              47              1.467            0.333
   PRUH    hF2         relleno_cruda   147526 0.710  0.065   0.025   0.006           107             17            44              0               0              71              1.652              NaN
   PRUH    hF2  relleno_anom_meshora   147526 0.651  0.030   0.011   0.003            76             17            32              0               0               6              1.172              NaN
   PRUH    hF2             obs_cruda   143757 0.599  0.114   0.032   0.006            84             17            38              0               0              71              1.474              NaN
   PRUH    hF2      obs_anom_meshora   143757 0.468  0.053   0.014   0.002            61             17            29              0               0              24              1.132              NaN
   PRUH    hF2     obs_anom_completa   143757 0.473  0.075   0.025   0.004            91             17            43              0               0              47              1.394            0.259
   PRUH    hF2 relleno_anom_completa   147526 0.651  0.049   0.021   0.005            96             17            42              0               0              47              1.459            0.259
   EGLI    hF2         relleno_cruda   104045 0.734  0.067   0.020   0.010           101             17            41              0               0              71              1.838              NaN
   EGLI    hF2  relleno_anom_meshora   104045 0.679  0.029   0.005   0.006            70             17            28              0               0               4              1.317              NaN
   EGLI    hF2             obs_cruda   102050 0.639  0.108   0.031   0.012            85             17            43              2               0              96              1.705              NaN
   EGLI    hF2      obs_anom_meshora   102050 0.533  0.045   0.013   0.007            69             17            34              0               0              23              1.276              NaN
   EGLI    hF2     obs_anom_completa   102050 0.530  0.068   0.026   0.011            95             17            48              0               0              47              1.629            0.258
   EGLI    hF2 relleno_anom_completa   104045 0.675  0.048   0.017   0.009           100             17            44              0               0              23              1.690            0.258
```

Media sobre estaciones y targets:

```
             variante  sig_mas_168h  sig_mas_336h  gt005_mas_168h  suma_abs_mas_168h
    obs_anom_completa          85.8          40.2             0.0               1.41
     obs_anom_meshora          68.8          30.6             0.0               1.14
            obs_cruda          87.6          37.0             0.0               1.51
relleno_anom_completa          94.8          41.0             0.0               1.48
 relleno_anom_meshora          81.2          33.4             0.0               1.19
        relleno_cruda         106.8          42.8             0.0               1.66
```

## Lomb-Scargle (promedio de periodogramas anuales)

Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:

```
target              variante  12-20 h  diurna 20-28 h  1.2-3 d  3-7 d  7-14 d  14-21 d  21-64 d
   hF2     obs_anom_completa    0.286           0.280    0.181  0.101   0.060    0.025    0.058
   hF2             obs_cruda    0.189           0.555    0.107  0.058   0.035    0.015    0.036
   hF2 relleno_anom_completa    0.170           0.176    0.187  0.166   0.134    0.059    0.098
   hF2         relleno_cruda    0.132           0.382    0.135  0.123   0.100    0.045    0.076
```

Tres picos principales por estación y variante (periodo en días):

```
station target              variante          periodo_d
   EGLI    hF2     obs_anom_completa      1, 0.5, 41.95
   EGLI    hF2             obs_cruda    1, 42.94, 34.76
   EGLI    hF2 relleno_anom_completa    1, 36.14, 41.01
   EGLI    hF2         relleno_cruda    1, 35.44, 42.94
   GRAH    hF2     obs_anom_completa      0.5, 1, 45.05
   GRAH    hF2             obs_cruda      1, 0.5, 48.65
   GRAH    hF2 relleno_anom_completa  0.5, 23.55, 25.53
   GRAH    hF2         relleno_cruda      1, 0.5, 23.55
   JICA    hF2     obs_anom_completa      1, 0.5, 46.19
   JICA    hF2             obs_cruda      1, 0.5, 45.05
   JICA    hF2 relleno_anom_completa      1, 0.5, 20.86
   JICA    hF2         relleno_cruda      1, 0.5, 43.97
   MILL    hF2     obs_anom_completa      1, 0.5, 28.74
   MILL    hF2             obs_cruda      1, 28.74, 0.5
   MILL    hF2 relleno_anom_completa     1, 29.2, 25.53
   MILL    hF2         relleno_cruda     1, 29.2, 42.94
   PRUH    hF2     obs_anom_completa   0.99, 27.45, 0.5
   PRUH    hF2             obs_cruda      1, 0.5, 27.45
   PRUH    hF2 relleno_anom_completa 0.99, 27.04, 23.86
   PRUH    hF2         relleno_cruda    1, 26.65, 23.86
```
