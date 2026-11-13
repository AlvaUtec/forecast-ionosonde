# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle

Años <= 2022 (entrenamiento, como el nb14). Serie horaria. `relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. `anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.

## PACF de 504 rezagos horarios

`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es ±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la suma de |PACF| más allá de 7 días.

```
station target              variante  n_horas  lag1  lag24  lag168  lag504  sig_mas_168h  azar_mas_168h  sig_mas_336h  gt005_mas_72h  gt005_mas_168h  ultimo_gt005_h  suma_abs_mas_168h  r2_climatologia
   MILL   hmF2         relleno_cruda   179822 0.868  0.032   0.016   0.006           119             17            48              2               0              97              1.741              NaN
   MILL   hmF2  relleno_anom_meshora   179822 0.813  0.025   0.005   0.001            71             17            32              0               0               5              0.996              NaN
   MILL   hmF2             obs_cruda   174583 0.805  0.134   0.031   0.009            92             17            41              3               0             119              1.533              NaN
   MILL   hmF2      obs_anom_meshora   174583 0.604  0.066   0.012   0.005            71             17            35              0               0              24              1.059              NaN
   MILL   hmF2     obs_anom_completa   174583 0.544  0.082   0.025   0.009            85             17            40              0               0              48              1.364            0.650
   MILL   hmF2 relleno_anom_completa   179822 0.793  0.042   0.015   0.005            87             17            41              0               0              49              1.364            0.650
   JICA   hmF2         relleno_cruda   166899 0.884 -0.021   0.002   0.003           113             17            37              3               0             121              1.804              NaN
   JICA   hmF2  relleno_anom_meshora   166899 0.878 -0.002   0.002   0.001           100             17            37              0               0              49              1.372              NaN
   JICA   hmF2             obs_cruda   152502 0.789  0.100   0.021   0.009           100             17            40              2               0             119              1.739              NaN
   JICA   hmF2      obs_anom_meshora   152502 0.715  0.066   0.013   0.007            81             17            27              0               0              47              1.338              NaN
   JICA   hmF2     obs_anom_completa   152502 0.667  0.069   0.019   0.007            90             17            32              1               0              95              1.651            0.486
   JICA   hmF2 relleno_anom_completa   166899 0.861 -0.005   0.003   0.003           105             17            39              3               0             121              1.594            0.486
   GRAH   hmF2         relleno_cruda   176380 0.836  0.043   0.023   0.002           118             17            42              4               0             121              1.803              NaN
   GRAH   hmF2  relleno_anom_meshora   176380 0.795  0.025   0.008  -0.003            96             17            37              0               0              25              1.261              NaN
   GRAH   hmF2             obs_cruda   170562 0.760  0.172   0.040   0.004            94             17            41              5               0             143              1.628              NaN
   GRAH   hmF2      obs_anom_meshora   170562 0.612  0.091   0.019   0.001            83             17            34              0               0              48              1.195              NaN
   GRAH   hmF2     obs_anom_completa   170562 0.566  0.130   0.038   0.005            83             17            37              1               0              95              1.504            0.617
   GRAH   hmF2 relleno_anom_completa   176380 0.772  0.056   0.021   0.001            93             17            37              3               0             121              1.544            0.617
   PRUH   hmF2         relleno_cruda   147526 0.869  0.044   0.022  -0.000           101             17            36              0               0              71              1.655              NaN
   PRUH   hmF2  relleno_anom_meshora   147526 0.798  0.030   0.011  -0.002            68             17            26              0               0               7              1.110              NaN
   PRUH   hmF2             obs_cruda   143757 0.816  0.152   0.036   0.002            82             17            32              2               0              96              1.526              NaN
   PRUH   hmF2      obs_anom_meshora   143757 0.558  0.072   0.018   0.001            60             17            26              0               0              47              1.096              NaN
   PRUH   hmF2     obs_anom_completa   143757 0.512  0.095   0.032   0.001            75             17            28              0               0              48              1.362            0.717
   PRUH   hmF2 relleno_anom_completa   147526 0.780  0.053   0.021  -0.001            74             17            31              0               0              49              1.373            0.717
   EGLI   hmF2         relleno_cruda   104045 0.842  0.078   0.021   0.001            84             17            36              5               0             145              1.779              NaN
   EGLI   hmF2  relleno_anom_meshora   104045 0.750  0.038   0.007  -0.003            69             17            29              0               0              23              1.246              NaN
   EGLI   hmF2             obs_cruda   102050 0.797  0.167   0.030   0.008            82             17            38              5               0             143              1.732              NaN
   EGLI   hmF2      obs_anom_meshora   102050 0.581  0.075   0.009   0.002            59             17            28              0               0              24              1.261              NaN
   EGLI   hmF2     obs_anom_completa   102050 0.527  0.102   0.027   0.008            74             17            36              2               0             119              1.630            0.666
   EGLI   hmF2 relleno_anom_completa   104045 0.716  0.064   0.018   0.001            73             17            33              3               0              97              1.615            0.666
```

Media sobre estaciones y targets:

```
             variante  sig_mas_168h  sig_mas_336h  gt005_mas_168h  suma_abs_mas_168h
    obs_anom_completa          81.4          34.6             0.0               1.50
     obs_anom_meshora          70.8          30.0             0.0               1.19
            obs_cruda          90.0          38.4             0.0               1.63
relleno_anom_completa          86.4          36.2             0.0               1.50
 relleno_anom_meshora          80.8          32.2             0.0               1.20
        relleno_cruda         107.0          39.8             0.0               1.76
```

## Lomb-Scargle (promedio de periodogramas anuales)

Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:

```
target              variante  12-20 h  diurna 20-28 h  1.2-3 d  3-7 d  7-14 d  14-21 d  21-64 d
  hmF2     obs_anom_completa    0.318           0.260    0.201  0.093   0.052    0.021    0.043
  hmF2             obs_cruda    0.123           0.736    0.064  0.029   0.016    0.007    0.021
  hmF2 relleno_anom_completa    0.154           0.155    0.200  0.173   0.140    0.062    0.107
  hmF2         relleno_cruda    0.091           0.529    0.106  0.095   0.077    0.034    0.064
```

Tres picos principales por estación y variante (periodo en días):

```
station target              variante           periodo_d
   EGLI   hmF2     obs_anom_completa       0.5, 1, 26.65
   EGLI   hmF2             obs_cruda       1, 0.5, 25.89
   EGLI   hmF2 relleno_anom_completa       0.5, 1, 26.26
   EGLI   hmF2         relleno_cruda     1, 25.89, 28.74
   GRAH   hmF2     obs_anom_completa       0.5, 1, 26.26
   GRAH   hmF2             obs_cruda       1, 0.5, 26.65
   GRAH   hmF2 relleno_anom_completa       0.5, 1, 27.45
   GRAH   hmF2         relleno_cruda       1, 0.5, 27.04
   JICA   hmF2     obs_anom_completa     1.01, 0.5, 0.52
   JICA   hmF2             obs_cruda        1, 0.5, 0.52
   JICA   hmF2 relleno_anom_completa     1, 61.83, 37.63
   JICA   hmF2         relleno_cruda     1, 61.83, 37.63
   MILL   hmF2     obs_anom_completa       1, 0.5, 27.04
   MILL   hmF2             obs_cruda        1, 1.02, 0.5
   MILL   hmF2 relleno_anom_completa 33.49, 36.87, 52.88
   MILL   hmF2         relleno_cruda     1, 54.46, 32.88
   PRUH   hmF2     obs_anom_completa       0.5, 1, 26.65
   PRUH   hmF2             obs_cruda       1, 0.5, 26.65
   PRUH   hmF2 relleno_anom_completa 21.86, 27.45, 33.49
   PRUH   hmF2         relleno_cruda     1, 26.65, 54.46
```
