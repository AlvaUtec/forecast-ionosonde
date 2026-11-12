# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle

Años <= 2022 (entrenamiento, como el nb14). Serie horaria. `relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. `anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.

## PACF de 504 rezagos horarios

`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es ±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la suma de |PACF| más allá de 7 días.

```
station target              variante  n_horas  lag1  lag24  lag168  lag504  sig_mas_168h  azar_mas_168h  sig_mas_336h  gt005_mas_72h  gt005_mas_168h  ultimo_gt005_h  suma_abs_mas_168h  r2_climatologia
   MILL   foF2         relleno_cruda   179822 0.929 -0.014   0.010   0.006            98             17            39              6               1             169              1.592              NaN
   MILL   foF2  relleno_anom_meshora   179822 0.907  0.004   0.002   0.003           106             17            44              0               0              26              1.249              NaN
   MILL   foF2             obs_cruda   174583 0.920  0.054   0.018   0.009            94             17            37              7               0             145              1.566              NaN
   MILL   foF2      obs_anom_meshora   174583 0.886  0.041   0.007   0.005            97             17            40              0               0              47              1.244              NaN
   MILL   foF2     obs_anom_completa   174583 0.797  0.069   0.021   0.006            88             17            33              7               0             145              1.551            0.775
   MILL   foF2 relleno_anom_completa   179822 0.846  0.009   0.010   0.005            93             17            37              6               1             169              1.507            0.775
   JICA   foF2         relleno_cruda   166899 0.922 -0.099  -0.006   0.002           115             17            40              7               3             217              1.882              NaN
   JICA   foF2  relleno_anom_meshora   166899 0.912 -0.022  -0.004  -0.001           108             17            39              0               0              49              1.375              NaN
   JICA   foF2             obs_cruda   152502 0.890  0.067   0.014   0.002            91             17            32              6               0             145              1.769              NaN
   JICA   foF2      obs_anom_meshora   152502 0.824  0.055   0.006   0.002            86             17            28              0               0              47              1.443              NaN
   JICA   foF2     obs_anom_completa   152502 0.749  0.062   0.010   0.002           104             17            38              5               0             145              1.774            0.784
   JICA   foF2 relleno_anom_completa   166899 0.885 -0.041  -0.004   0.002            97             17            35              7               3             217              1.660            0.784
   GRAH   foF2         relleno_cruda   176380 0.942 -0.099   0.004  -0.002            96             17            36              7               2             193              1.546              NaN
   GRAH   foF2  relleno_anom_meshora   176380 0.913 -0.049  -0.004  -0.005           106             17            42              2               0              97              1.311              NaN
   GRAH   foF2             obs_cruda   170562 0.936  0.004   0.016  -0.001            86             17            31              8               2             193              1.506              NaN
   GRAH   foF2      obs_anom_meshora   170562 0.881  0.021   0.009  -0.000            95             17            38              0               0              49              1.283              NaN
   GRAH   foF2     obs_anom_completa   170562 0.810  0.051   0.022   0.001            84             17            30              8               2             193              1.502            0.852
   GRAH   foF2 relleno_anom_completa   176380 0.873 -0.053   0.004  -0.003            78             17            29              8               3             217              1.441            0.852
   PRUH   foF2         relleno_cruda   147526 0.927 -0.040   0.008  -0.001            76             17            27              7               2             193              1.481              NaN
   PRUH   foF2  relleno_anom_meshora   147526 0.908 -0.006   0.001  -0.003            83             17            30              0               0              49              1.226              NaN
   PRUH   foF2             obs_cruda   143757 0.913  0.041   0.011  -0.000            78             17            28              7               0             145              1.479              NaN
   PRUH   foF2      obs_anom_meshora   143757 0.850  0.037   0.002   0.000            78             17            31              0               0              47              1.206              NaN
   PRUH   foF2     obs_anom_completa   143757 0.802  0.059   0.013  -0.001            79             17            31              6               0             143              1.478            0.747
   PRUH   foF2 relleno_anom_completa   147526 0.876 -0.010   0.007  -0.002            70             17            29              7               2             193              1.473            0.747
   EGLI   foF2         relleno_cruda   104045 0.919 -0.025   0.005   0.005            75             17            33              8               2             217              1.729              NaN
   EGLI   foF2  relleno_anom_meshora   104045 0.887  0.008   0.002   0.002            78             17            30              0               0              49              1.421              NaN
   EGLI   foF2             obs_cruda   102050 0.915  0.029   0.012   0.006            72             17            34              8               1             169              1.680              NaN
   EGLI   foF2      obs_anom_meshora   102050 0.866  0.031   0.008   0.003            75             17            32              0               0              47              1.389              NaN
   EGLI   foF2     obs_anom_completa   102050 0.783  0.047   0.015   0.005            70             17            33              7               1             169              1.685            0.787
   EGLI   foF2 relleno_anom_completa   104045 0.821  0.001   0.006   0.004            70             17            34              8               2             217              1.685            0.787
```

Media sobre estaciones y targets:

```
             variante  sig_mas_168h  sig_mas_336h  gt005_mas_168h  suma_abs_mas_168h
    obs_anom_completa          85.0          33.0             0.6               1.60
     obs_anom_meshora          86.2          33.8             0.0               1.31
            obs_cruda          84.2          32.4             0.6               1.60
relleno_anom_completa          81.6          32.8             2.2               1.55
 relleno_anom_meshora          96.2          37.0             0.0               1.32
        relleno_cruda          92.0          35.0             2.0               1.65
```

## Lomb-Scargle (promedio de periodogramas anuales)

Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:

```
target              variante  12-20 h  diurna 20-28 h  1.2-3 d  3-7 d  7-14 d  14-21 d  21-64 d
  foF2     obs_anom_completa    0.244           0.324    0.148  0.103   0.066    0.030    0.076
  foF2             obs_cruda    0.078           0.814    0.038  0.024   0.015    0.007    0.021
  foF2 relleno_anom_completa    0.168           0.265    0.151  0.141   0.114    0.050    0.103
  foF2         relleno_cruda    0.067           0.724    0.053  0.050   0.043    0.020    0.040
```

Tres picos principales por estación y variante (periodo en días):

```
station target              variante        periodo_d
   EGLI   foF2     obs_anom_completa 0.5, 0.99, 26.26
   EGLI   foF2             obs_cruda    1, 0.5, 27.04
   EGLI   foF2 relleno_anom_completa 0.5, 0.99, 25.18
   EGLI   foF2         relleno_cruda    1, 0.5, 26.65
   GRAH   foF2     obs_anom_completa 0.99, 0.5, 23.86
   GRAH   foF2             obs_cruda    1, 0.5, 26.26
   GRAH   foF2 relleno_anom_completa 0.99, 0.5, 23.55
   GRAH   foF2         relleno_cruda    1, 0.5, 26.65
   JICA   foF2     obs_anom_completa  0.99, 1.07, 0.5
   JICA   foF2             obs_cruda     1, 0.5, 1.02
   JICA   foF2 relleno_anom_completa  1, 56.13, 27.87
   JICA   foF2         relleno_cruda    1, 27.87, 0.5
   MILL   foF2     obs_anom_completa    0.5, 1, 34.76
   MILL   foF2             obs_cruda    1, 0.5, 27.87
   MILL   foF2 relleno_anom_completa    0.5, 1, 43.97
   MILL   foF2         relleno_cruda    1, 0.5, 26.26
   PRUH   foF2     obs_anom_completa 0.5, 0.99, 25.53
   PRUH   foF2             obs_cruda    1, 0.5, 27.45
   PRUH   foF2 relleno_anom_completa 0.5, 0.99, 37.63
   PRUH   foF2         relleno_cruda    1, 0.5, 36.87
```
