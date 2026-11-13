# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle

Años <= 2022 (entrenamiento, como el nb14). Serie horaria. `relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. `anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.

## PACF de 504 rezagos horarios

`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es ±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la suma de |PACF| más allá de 7 días.

```
station target              variante  n_horas  lag1  lag24  lag168  lag504  sig_mas_168h  azar_mas_168h  sig_mas_336h  gt005_mas_72h  gt005_mas_168h  ultimo_gt005_h  suma_abs_mas_168h  r2_climatologia
   MILL   hmF2         relleno_cruda   179822 0.847  0.137   0.032   0.006           101             17            42              4               0             120              1.630              NaN
   MILL   hmF2  relleno_anom_meshora   179822 0.675  0.072   0.011   0.002            74             17            31              0               0              24              1.096              NaN
   MILL   hmF2             obs_cruda   172696 0.812  0.173   0.035   0.014            89             17            31              4               0             120              1.533              NaN
   MILL   hmF2      obs_anom_meshora   172696 0.580  0.088   0.013   0.010            74             17            31              0               0              47              1.132              NaN
   MILL   hmF2     obs_anom_completa   172696 0.489  0.126   0.033   0.014            74             17            31              1               0              96              1.388            0.732
   MILL   hmF2 relleno_anom_completa   179822 0.608  0.105   0.028   0.006            82             17            36              0               0              72              1.415            0.732
   JICA   hmF2         relleno_cruda   166899 0.856  0.089   0.024   0.011           110             17            38              7               2             193              1.891              NaN
   JICA   hmF2  relleno_anom_meshora   166899 0.811  0.062   0.014   0.008           112             17            46              0               0              47              1.539              NaN
   JICA   hmF2             obs_cruda   143069 0.811  0.170   0.037   0.012            96             17            35              3               0             119              1.852              NaN
   JICA   hmF2      obs_anom_meshora   143069 0.723  0.114   0.022   0.010            84             17            29              0               0              71              1.513              NaN
   JICA   hmF2     obs_anom_completa   143069 0.645  0.147   0.034   0.009           100             17            33              2               0              96              1.790            0.620
   JICA   hmF2 relleno_anom_completa   166899 0.756  0.082   0.023   0.010           102             17            36              5               1             169              1.797            0.620
   GRAH   hmF2         relleno_cruda   176380 0.791  0.182   0.041   0.002            83             17            31              5               0             143              1.508              NaN
   GRAH   hmF2  relleno_anom_meshora   176380 0.654  0.099   0.019  -0.001            71             17            23              0               0              48              1.119              NaN
   GRAH   hmF2             obs_cruda   167905 0.760  0.217   0.043   0.007            85             17            31              6               0             144              1.558              NaN
   GRAH   hmF2      obs_anom_meshora   167905 0.576  0.121   0.020   0.004            88             17            34              0               0              48              1.197              NaN
   GRAH   hmF2     obs_anom_completa   167905 0.516  0.181   0.043   0.006            80             17            29              4               0             144              1.460            0.675
   GRAH   hmF2 relleno_anom_completa   176380 0.604  0.148   0.039   0.003            73             17            28              2               0              96              1.430            0.675
   PRUH   hmF2         relleno_cruda   147526 0.849  0.156   0.036  -0.001            86             17            36              2               0              96              1.502              NaN
   PRUH   hmF2  relleno_anom_meshora   147526 0.641  0.084   0.016  -0.002            66             17            28              0               0              47              1.069              NaN
   PRUH   hmF2             obs_cruda   142118 0.820  0.191   0.036   0.001            74             17            28              2               0              96              1.473              NaN
   PRUH   hmF2      obs_anom_meshora   142118 0.523  0.101   0.014   0.001            63             17            28              0               0              48              1.116              NaN
   PRUH   hmF2     obs_anom_completa   142118 0.464  0.140   0.033   0.001            67             17            27              1               0              96              1.336            0.771
   PRUH   hmF2 relleno_anom_completa   147526 0.595  0.119   0.031  -0.002            77             17            36              0               0              72              1.378            0.771
   EGLI   hmF2         relleno_cruda   104045 0.833  0.178   0.035   0.007            72             17            32              4               0             120              1.619              NaN
   EGLI   hmF2  relleno_anom_meshora   104045 0.640  0.090   0.013   0.003            60             17            24              0               0              48              1.176              NaN
   EGLI   hmF2             obs_cruda    99630 0.790  0.232   0.050   0.009            70             17            31              5               0             144              1.607              NaN
   EGLI   hmF2      obs_anom_meshora    99630 0.516  0.110   0.021   0.001            49             17            25              0               0              48              1.175              NaN
   EGLI   hmF2     obs_anom_completa    99630 0.447  0.168   0.045   0.007            64             17            29              4               0             144              1.495            0.731
   EGLI   hmF2 relleno_anom_completa   104045 0.578  0.135   0.034   0.007            68             17            31              3               0             120              1.575            0.731
```

Media sobre estaciones y targets:

```
             variante  sig_mas_168h  sig_mas_336h  gt005_mas_168h  suma_abs_mas_168h
    obs_anom_completa          77.0          29.8             0.0               1.49
     obs_anom_meshora          71.6          29.4             0.0               1.23
            obs_cruda          82.8          31.2             0.0               1.60
relleno_anom_completa          80.4          33.4             0.2               1.52
 relleno_anom_meshora          76.6          30.4             0.0               1.20
        relleno_cruda          90.4          35.8             0.4               1.63
```

## Lomb-Scargle (promedio de periodogramas anuales)

Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:

```
target              variante  12-20 h  diurna 20-28 h  1.2-3 d  3-7 d  7-14 d  14-21 d  21-64 d
  hmF2     obs_anom_completa    0.295           0.289    0.176  0.094   0.057    0.025    0.053
  hmF2             obs_cruda    0.098           0.791    0.043  0.022   0.013    0.007    0.022
  hmF2 relleno_anom_completa    0.236           0.291    0.179  0.105   0.076    0.033    0.069
  hmF2         relleno_cruda    0.095           0.745    0.055  0.032   0.024    0.011    0.033
```

Tres picos principales por estación y variante (periodo en días):

```
station target              variante        periodo_d
   EGLI   hmF2     obs_anom_completa    0.5, 1, 26.65
   EGLI   hmF2             obs_cruda    1, 0.5, 25.89
   EGLI   hmF2 relleno_anom_completa    1, 0.5, 57.91
   EGLI   hmF2         relleno_cruda    1, 0.5, 26.26
   GRAH   hmF2     obs_anom_completa    0.5, 1, 26.26
   GRAH   hmF2             obs_cruda    1, 0.5, 26.65
   GRAH   hmF2 relleno_anom_completa    1, 0.5, 59.81
   GRAH   hmF2         relleno_cruda    1, 0.5, 26.65
   JICA   hmF2     obs_anom_completa  1.01, 0.5, 0.52
   JICA   hmF2             obs_cruda     1, 0.5, 0.52
   JICA   hmF2 relleno_anom_completa    1, 0.5, 26.26
   JICA   hmF2         relleno_cruda    1, 0.5, 54.46
   MILL   hmF2     obs_anom_completa 1.01, 0.5, 26.65
   MILL   hmF2             obs_cruda     1, 1.02, 0.5
   MILL   hmF2 relleno_anom_completa    1, 56.13, 0.5
   MILL   hmF2         relleno_cruda    1, 57.91, 0.5
   PRUH   hmF2     obs_anom_completa    0.5, 1, 26.65
   PRUH   hmF2             obs_cruda    1, 0.5, 26.65
   PRUH   hmF2 relleno_anom_completa    0.5, 1, 26.65
   PRUH   hmF2         relleno_cruda    1, 26.65, 0.5
```
