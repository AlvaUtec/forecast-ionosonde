# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle

Años <= 2022 (entrenamiento, como el nb14). Serie horaria. `relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. `anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.

## PACF de 504 rezagos horarios

`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es ±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la suma de |PACF| más allá de 7 días.

```
station target              variante  n_horas  lag1  lag24  lag168  lag504  sig_mas_168h  azar_mas_168h  sig_mas_336h  gt005_mas_72h  gt005_mas_168h  ultimo_gt005_h  suma_abs_mas_168h  r2_climatologia
   MILL   foF2         relleno_cruda   179822 0.932  0.001   0.014   0.006           102             17            43              6               1             169              1.620              NaN
   MILL   foF2  relleno_anom_meshora   179822 0.911  0.008   0.003   0.002           113             17            48              0               0              49              1.309              NaN
   MILL   foF2             obs_cruda   172956 0.916  0.068   0.025   0.006            91             17            40              5               0             145              1.604              NaN
   MILL   foF2      obs_anom_meshora   172956 0.890  0.033   0.009   0.003            99             17            40              0               0              47              1.261              NaN
   MILL   foF2     obs_anom_completa   172956 0.795  0.076   0.025   0.004            86             17            35              5               0             145              1.564            0.788
   MILL   foF2 relleno_anom_completa   179822 0.839  0.020   0.014   0.005            94             17            37              6               1             169              1.571            0.788
   JICA   foF2         relleno_cruda   166899 0.914 -0.016   0.003   0.007           102             17            39              7               3             217              1.865              NaN
   JICA   foF2  relleno_anom_meshora   166899 0.881  0.008  -0.003   0.004           107             17            39              0               0              49              1.541              NaN
   JICA   foF2             obs_cruda   143826 0.857  0.173   0.040   0.004            88             17            32              7               0             145              1.855              NaN
   JICA   foF2      obs_anom_meshora   143826 0.819  0.076   0.009   0.007           101             17            33              0               0              48              1.692              NaN
   JICA   foF2     obs_anom_completa   143826 0.732  0.097   0.016   0.007           113             17            43              4               0             145              1.869            0.795
   JICA   foF2 relleno_anom_completa   166899 0.828  0.014   0.003   0.007            99             17            39              7               3             217              1.760            0.795
   GRAH   foF2         relleno_cruda   176380 0.941 -0.056   0.009  -0.005            92             17            32              9               3             217              1.490              NaN
   GRAH   foF2  relleno_anom_meshora   176380 0.904 -0.028  -0.000  -0.007            97             17            39              2               0              97              1.323              NaN
   GRAH   foF2             obs_cruda   168237 0.932  0.041   0.025  -0.000            88             17            29              8               2             193              1.513              NaN
   GRAH   foF2      obs_anom_meshora   168237 0.882  0.025   0.010  -0.002            97             17            36              1               0              73              1.292              NaN
   GRAH   foF2     obs_anom_completa   168237 0.808  0.069   0.027   0.000            85             17            32              8               2             193              1.477            0.858
   GRAH   foF2 relleno_anom_completa   176380 0.855 -0.023   0.009  -0.004            81             17            35              8               3             217              1.439            0.858
   PRUH   foF2         relleno_cruda   147526 0.923  0.004   0.008  -0.003            79             17            26              7               1             193              1.465              NaN
   PRUH   foF2  relleno_anom_meshora   147526 0.885  0.017   0.001  -0.005            90             17            34              0               0              49              1.245              NaN
   PRUH   foF2             obs_cruda   142423 0.912  0.064   0.014   0.001            81             17            29              6               0             143              1.525              NaN
   PRUH   foF2      obs_anom_meshora   142423 0.854  0.039   0.003  -0.002            90             17            35              0               0              47              1.251              NaN
   PRUH   foF2     obs_anom_completa   142423 0.800  0.073   0.015  -0.002            79             17            28              5               0             121              1.502            0.757
   PRUH   foF2 relleno_anom_completa   147526 0.840  0.022   0.008  -0.004            74             17            26              7               1             193              1.470            0.757
   EGLI   foF2         relleno_cruda   104045 0.922 -0.009   0.007   0.003            73             17            33              9               2             193              1.681              NaN
   EGLI   foF2  relleno_anom_meshora   104045 0.890  0.014   0.002   0.001            83             17            37              0               0              49              1.411              NaN
   EGLI   foF2             obs_cruda    99884 0.912  0.061   0.015   0.007            72             17            33              7               1             169              1.672              NaN
   EGLI   foF2      obs_anom_meshora    99884 0.863  0.041   0.005   0.001            68             17            24              0               0              49              1.389              NaN
   EGLI   foF2     obs_anom_completa    99884 0.778  0.066   0.015   0.004            72             17            31              8               2             193              1.650            0.797
   EGLI   foF2 relleno_anom_completa   104045 0.815  0.014   0.008   0.003            77             17            38              8               2             193              1.653            0.797
```

Media sobre estaciones y targets:

```
             variante  sig_mas_168h  sig_mas_336h  gt005_mas_168h  suma_abs_mas_168h
    obs_anom_completa          87.0          33.8             0.8               1.61
     obs_anom_meshora          91.0          33.6             0.0               1.38
            obs_cruda          84.0          32.6             0.6               1.63
relleno_anom_completa          85.0          35.0             2.0               1.58
 relleno_anom_meshora          98.0          39.4             0.0               1.37
        relleno_cruda          89.6          34.6             2.0               1.62
```

## Lomb-Scargle (promedio de periodogramas anuales)

Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:

```
target              variante  12-20 h  diurna 20-28 h  1.2-3 d  3-7 d  7-14 d  14-21 d  21-64 d
  foF2     obs_anom_completa    0.237           0.336    0.142  0.102   0.067    0.030    0.078
  foF2             obs_cruda    0.076           0.818    0.037  0.023   0.015    0.007    0.021
  foF2 relleno_anom_completa    0.196           0.328    0.147  0.112   0.084    0.037    0.087
  foF2         relleno_cruda    0.068           0.796    0.041  0.030   0.023    0.010    0.028
```

Tres picos principales por estación y variante (periodo en días):

```
station target              variante        periodo_d
   EGLI   foF2     obs_anom_completa 0.5, 0.99, 26.26
   EGLI   foF2             obs_cruda    1, 0.5, 27.04
   EGLI   foF2 relleno_anom_completa 0.5, 0.99, 26.65
   EGLI   foF2         relleno_cruda    1, 0.5, 27.04
   GRAH   foF2     obs_anom_completa 0.99, 0.5, 23.86
   GRAH   foF2             obs_cruda    1, 0.5, 26.26
   GRAH   foF2 relleno_anom_completa 0.99, 0.5, 23.55
   GRAH   foF2         relleno_cruda    1, 0.5, 25.89
   JICA   foF2     obs_anom_completa  0.99, 1.07, 0.5
   JICA   foF2             obs_cruda     1, 0.5, 1.07
   JICA   foF2 relleno_anom_completa     1, 0.5, 1.07
   JICA   foF2         relleno_cruda    1, 0.5, 27.45
   MILL   foF2     obs_anom_completa    0.5, 1, 34.76
   MILL   foF2             obs_cruda    1, 0.5, 27.45
   MILL   foF2 relleno_anom_completa    0.5, 1, 25.89
   MILL   foF2         relleno_cruda    1, 0.5, 26.65
   PRUH   foF2     obs_anom_completa 0.5, 0.99, 25.53
   PRUH   foF2             obs_cruda    1, 0.5, 27.45
   PRUH   foF2 relleno_anom_completa 0.5, 0.99, 25.53
   PRUH   foF2         relleno_cruda    1, 0.5, 36.14
```
