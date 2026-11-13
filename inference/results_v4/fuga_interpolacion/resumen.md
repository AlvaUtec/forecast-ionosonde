# Fuga por interpolación spline en las cifras v4

Periodo 2024-01-01 a 2025-12-31 (zero-shot restringido al mismo periodo). Origen = instante pronosticado − horizonte. Verdad: solo instantes observados en la rejilla exacta. IC 95 % por bootstrap de días.

## Chequeos (h0 = horizonte mínimo en el archivo; % de orígenes por clase)

```
target model station  h0  filas  sin_rejilla  pct_verdad_obs  pct_origen_obs_limpio  pct_origen_obs_tras_hueco  pct_origen_spline  pct_origen_ffill
  foF2  Base    MILL   1  62448            0           87.16                  47.00                      41.35               9.61              2.04
  foF2  Base    JICA   1  12648            0           85.08                  50.66                      36.24               7.78              5.31
  foF2  Base    GRAH   1  64320            0           45.74                  31.87                      13.21              45.34              9.59
  foF2  Base    PRUH   1  70176            0           92.29                  63.95                      28.25               5.54              2.26
  foF2  Base    EGLI   1  59184            0           81.89                  44.53                      39.62              11.84              4.01
  foF2 Helio    MILL   1  62448            0           87.16                  47.00                      41.35               9.61              2.04
  foF2 Helio    JICA   1  12648            0           85.08                  50.66                      36.24               7.78              5.31
  foF2 Helio    GRAH   1  64320            0           45.74                  31.87                      13.21              45.34              9.59
  foF2 Helio    PRUH   1  70176            0           92.29                  63.95                      28.25               5.54              2.26
  foF2 Helio    EGLI   1  59184            0           81.89                  44.53                      39.62              11.84              4.01
  hmF2  Base    MILL   1  62448            0           87.16                  47.00                      41.35               9.61              2.04
  hmF2  Base    JICA   1  12648            0           85.08                  50.66                      36.24               7.78              5.31
  hmF2  Base    GRAH   1  64320            0           45.74                  31.87                      13.21              45.34              9.59
  hmF2  Base    PRUH   1  70176            0           92.29                  63.95                      28.25               5.54              2.26
  hmF2  Base    EGLI   1  59184            0           81.89                  44.53                      39.62              11.84              4.01
  hmF2 Helio    MILL   1  62448            0           87.16                  47.00                      41.35               9.61              2.04
  hmF2 Helio    JICA   1  12648            0           85.08                  50.66                      36.24               7.78              5.31
  hmF2 Helio    GRAH   1  64320            0           45.74                  31.87                      13.21              45.34              9.59
  hmF2 Helio    PRUH   1  70176            0           92.29                  63.95                      28.25               5.54              2.26
  hmF2 Helio    EGLI   1  59184            0           81.89                  44.53                      39.62              11.84              4.01
   hF2  Base    MILL   1  62448            0           87.16                  47.00                      41.35               9.61              2.04
   hF2  Base    JICA   1  12648            0           85.08                  50.66                      36.24               7.78              5.31
   hF2  Base    GRAH   1  64320            0           45.74                  31.87                      13.21              45.34              9.59
   hF2  Base    PRUH   1  70176            0           92.29                  63.95                      28.25               5.54              2.26
   hF2  Base    EGLI   1  59184            0           81.89                  44.53                      39.62              11.84              4.01
   hF2 Helio    MILL   1  62448            0           87.16                  47.00                      41.35               9.61              2.04
   hF2 Helio    JICA   1  12648            0           85.08                  50.66                      36.24               7.78              5.31
   hF2 Helio    GRAH   1  64320            0           45.74                  31.87                      13.21              45.34              9.59
   hF2 Helio    PRUH   1  70176            0           92.29                  63.95                      28.25               5.54              2.26
   hF2 Helio    EGLI   1  59184            0           81.89                  44.53                      39.62              11.84              4.01
```

## Contraste: origen spline frente a origen observado tras un hueco

dif > 0 con IC que no cruza 0: el origen spline tiene MÁS error (no hay ventaja por fuga). dif < 0: el modelo o la persistencia aciertan más cuando el origen contiene información futura → fuga aprovechada.

```
target model       metodo         grupo horizonte  n_spline  n_control  MAE_spline  MAE_control    dif  ic_lo  ic_hi  dif_pct
  foF2  Base         Base Entrenamiento    15 min       337       1284       0.272        0.346 -0.074 -0.114 -0.032  -21.252
  foF2  Base Persistencia Entrenamiento    15 min       337       1284       0.293        0.385 -0.092 -0.144 -0.039  -23.968
  foF2  Base         Base Entrenamiento      1-24     10580      30986       0.639        0.636  0.003 -0.041  0.047    0.434
  foF2  Base Persistencia Entrenamiento      1-24     10580      30986       2.011        1.637  0.374  0.247  0.494   22.866
  foF2  Base         Base     Zero-shot    15 min       215       1656       0.262        0.300 -0.037 -0.067 -0.006  -12.389
  foF2  Base Persistencia     Zero-shot    15 min       215       1656       0.207        0.242 -0.035 -0.070 -0.000  -14.520
  foF2  Base         Base     Zero-shot      1-24      8142      39298       1.126        1.025  0.102 -0.006  0.211    9.930
  foF2  Base Persistencia     Zero-shot      1-24      8142      39298       2.215        1.492  0.723  0.536  0.897   48.462
  foF2 Helio        Helio Entrenamiento    15 min       337       1284       0.263        0.361 -0.098 -0.138 -0.057  -27.051
  foF2 Helio Persistencia Entrenamiento    15 min       337       1284       0.293        0.385 -0.092 -0.144 -0.047  -23.968
  foF2 Helio        Helio Entrenamiento      1-24     10580      30986       0.579        0.623 -0.044 -0.082 -0.004   -7.075
  foF2 Helio Persistencia Entrenamiento      1-24     10580      30986       2.011        1.637  0.374  0.258  0.501   22.866
  foF2 Helio        Helio     Zero-shot    15 min       215       1656       0.341        0.348 -0.007 -0.053  0.039   -2.020
  foF2 Helio Persistencia     Zero-shot    15 min       215       1656       0.207        0.242 -0.035 -0.072  0.002  -14.520
  foF2 Helio        Helio     Zero-shot      1-24      8142      39298       1.312        1.186  0.126 -0.005  0.257   10.623
  foF2 Helio Persistencia     Zero-shot      1-24      8142      39298       2.215        1.492  0.723  0.551  0.898   48.462
  hmF2  Base         Base Entrenamiento    15 min       337       1284      10.802       17.380 -6.578 -8.406 -4.554  -37.848
  hmF2  Base Persistencia Entrenamiento    15 min       337       1284      13.522       20.049 -6.527 -9.125 -3.465  -32.555
  hmF2  Base         Base Entrenamiento      1-24     10580      30986      22.321       22.010  0.311 -0.989  1.769    1.413
  hmF2  Base Persistencia Entrenamiento      1-24     10580      30986      45.073       41.651  3.422 -0.170  7.260    8.215
  hmF2  Base         Base     Zero-shot    15 min       215       1656      14.421       15.239 -0.818 -2.617  1.140   -5.365
  hmF2  Base Persistencia     Zero-shot    15 min       215       1656      13.704       15.417 -1.714 -3.933  0.712  -11.115
  hmF2  Base         Base     Zero-shot      1-24      8142      39298      29.448       27.293  2.155  0.252  4.047    7.894
  hmF2  Base Persistencia     Zero-shot      1-24      8142      39298      46.765       37.824  8.941  5.806 12.747   23.637
  hmF2 Helio        Helio Entrenamiento    15 min       337       1284      14.164       17.979 -3.816 -5.833 -1.736  -21.222
  hmF2 Helio Persistencia Entrenamiento    15 min       337       1284      13.522       20.049 -6.527 -9.220 -3.590  -32.555
  hmF2 Helio        Helio Entrenamiento      1-24     10580      30986      22.000       22.052 -0.052 -1.404  1.456   -0.237
  hmF2 Helio Persistencia Entrenamiento      1-24     10580      30986      45.073       41.651  3.422 -0.231  7.333    8.215
  hmF2 Helio        Helio     Zero-shot    15 min       215       1656      15.888       15.451  0.437 -1.643  2.702    2.831
  hmF2 Helio Persistencia     Zero-shot    15 min       215       1656      13.704       15.417 -1.714 -3.758  0.717  -11.115
  hmF2 Helio        Helio     Zero-shot      1-24      8142      39298      24.672       24.147  0.525 -1.082  2.124    2.174
  hmF2 Helio Persistencia     Zero-shot      1-24      8142      39298      46.765       37.824  8.941  5.411 12.415   23.637
   hF2  Base         Base Entrenamiento    15 min       337       1284      13.517       19.009 -5.491 -8.143 -2.715  -28.889
   hF2  Base Persistencia Entrenamiento    15 min       337       1284      18.180       22.619 -4.438 -7.878 -0.511  -19.623
   hF2  Base         Base Entrenamiento      1-24     10580      30986      25.909       23.969  1.940 -0.352  4.510    8.095
   hF2  Base Persistencia Entrenamiento      1-24     10580      30986      52.493       44.486  8.008  2.883 13.076   18.001
   hF2  Base         Base     Zero-shot    15 min       215       1656      24.339       19.743  4.597 -0.732 10.487   23.283
   hF2  Base Persistencia     Zero-shot    15 min       215       1656      25.463       22.006  3.458 -1.765  9.194   15.713
   hF2  Base         Base     Zero-shot      1-24      8142      39298      32.690       27.017  5.673  2.356  9.684   20.998
   hF2  Base Persistencia     Zero-shot      1-24      8142      39298      65.589       44.862 20.727 13.599 27.693   46.201
   hF2 Helio        Helio Entrenamiento    15 min       337       1284      13.630       18.068 -4.438 -7.223 -1.793  -24.563
   hF2 Helio Persistencia Entrenamiento    15 min       337       1284      18.180       22.619 -4.438 -8.339 -0.754  -19.623
   hF2 Helio        Helio Entrenamiento      1-24     10580      30986      23.410       23.044  0.367 -1.324  2.078    1.593
   hF2 Helio Persistencia Entrenamiento      1-24     10580      30986      52.493       44.486  8.008  3.121 13.647   18.001
   hF2 Helio        Helio     Zero-shot    15 min       215       1656      24.767       20.915  3.853 -1.281  9.058   18.421
   hF2 Helio Persistencia     Zero-shot    15 min       215       1656      25.463       22.006  3.458 -1.900  8.902   15.713
   hF2 Helio        Helio     Zero-shot      1-24      8142      39298      33.243       29.335  3.908  1.391  6.732   13.321
   hF2 Helio Persistencia     Zero-shot      1-24      8142      39298      65.589       44.862 20.727 14.446 28.416   46.201
```

## Inflación de la cifra reportada

`efecto_verdad_spline_pct`: cuánto cambia el MAE al quitar los instantes pronosticados que eran spline (verdad suavizada). `efecto_origen_spline_pct`: cuánto cambia al quitar además los orígenes spline (fuga). Negativo = la cifra reportada era optimista.

```
target model         grupo  n_reportado  MAE_reportado  MAE_verdad_observada  MAE_limpio  n_limpio  efecto_verdad_spline_pct  efecto_origen_spline_pct  total_pct  MAE_limpio_15min  MAE_reportado_15min
  foF2  Base Entrenamiento       131363          0.685                 0.620       0.618     84035                    10.513                     0.382     10.935             0.321                0.299
  foF2  Base     Zero-shot       125480          1.126                 1.141       1.142    105087                    -1.274                    -0.098     -1.370             0.310                0.305
  foF2 Helio Entrenamiento       131363          0.666                 0.609       0.613     84035                     9.353                    -0.628      8.667             0.325                0.302
  foF2 Helio     Zero-shot       125480          1.300                 1.316       1.316    105087                    -1.217                    -0.021     -1.237             0.372                0.367
  hmF2  Base Entrenamiento       131363         23.158                20.811      20.621     84035                    11.277                     0.921     12.303            15.488               13.702
  hmF2  Base     Zero-shot       125480         29.100                28.078      27.972    105087                     3.640                     0.379      4.033            14.588               14.688
  hmF2 Helio Entrenamiento       131363         22.868                20.574      20.395     84035                    11.150                     0.880     12.128            16.058               14.910
  hmF2 Helio     Zero-shot       125480         25.365                24.280      24.249    105087                     4.469                     0.125      4.600            14.755               14.984
   hF2  Base Entrenamiento       131363         26.068                23.072      22.715     84035                    12.983                     1.573     14.760            18.498               16.218
   hF2  Base     Zero-shot       125480         28.880                26.516      26.038    105087                     8.914                     1.837     10.915            17.688               18.524
   hF2 Helio Entrenamiento       131363         25.253                22.213      22.062     84035                    13.687                     0.684     14.465            18.101               15.900
   hF2 Helio     Zero-shot       125480         32.275                29.952      29.697    105087                     7.755                     0.858      8.680            18.824               19.800
```

## MAE en todas las horas por clase de origen

```
target model         grupo     h          clase     n    MAE  MAE_pers
  foF2  Base Entrenamiento todos          ffill  1062  2.218     3.341
  foF2  Base Entrenamiento todos     obs_limpio 51987  0.574     1.698
  foF2  Base Entrenamiento todos obs_tras_hueco 30986  0.636     1.637
  foF2  Base Entrenamiento todos    spline_d<=h 10580  0.639     2.011
  foF2  Base     Zero-shot todos          ffill   718  1.738     3.188
  foF2  Base     Zero-shot todos     obs_limpio 65071  1.206     1.508
  foF2  Base     Zero-shot todos obs_tras_hueco 39298  1.025     1.492
  foF2  Base     Zero-shot todos    spline_d<=h  8142  1.126     2.215
  foF2 Helio Entrenamiento todos          ffill  1062  2.139     3.341
  foF2 Helio Entrenamiento todos     obs_limpio 51987  0.576     1.698
  foF2 Helio Entrenamiento todos obs_tras_hueco 30986  0.623     1.637
  foF2 Helio Entrenamiento todos    spline_d<=h 10580  0.579     2.011
  foF2 Helio     Zero-shot todos          ffill   718  2.092     3.188
  foF2 Helio     Zero-shot todos     obs_limpio 65071  1.386     1.508
  foF2 Helio     Zero-shot todos obs_tras_hueco 39298  1.186     1.492
  foF2 Helio     Zero-shot todos    spline_d<=h  8142  1.312     2.215
  hmF2  Base Entrenamiento todos          ffill  1062 47.285    64.828
  hmF2  Base Entrenamiento todos     obs_limpio 51987 19.249    36.986
  hmF2  Base Entrenamiento todos obs_tras_hueco 30986 22.010    41.651
  hmF2  Base Entrenamiento todos    spline_d<=h 10580 22.321    45.073
  hmF2  Base     Zero-shot todos          ffill   718 92.402   131.667
  hmF2  Base     Zero-shot todos     obs_limpio 65071 27.671    34.320
  hmF2  Base     Zero-shot todos obs_tras_hueco 39298 27.293    37.824
  hmF2  Base     Zero-shot todos    spline_d<=h  8142 29.448    46.765
  hmF2 Helio Entrenamiento todos          ffill  1062 44.410    64.828
  hmF2 Helio Entrenamiento todos     obs_limpio 51987 18.916    36.986
  hmF2 Helio Entrenamiento todos obs_tras_hueco 30986 22.052    41.651
  hmF2 Helio Entrenamiento todos    spline_d<=h 10580 22.000    45.073
  hmF2 Helio     Zero-shot todos          ffill   718 87.751   131.667
  hmF2 Helio     Zero-shot todos     obs_limpio 65071 23.610    34.320
  hmF2 Helio     Zero-shot todos obs_tras_hueco 39298 24.147    37.824
  hmF2 Helio     Zero-shot todos    spline_d<=h  8142 24.672    46.765
   hF2  Base Entrenamiento todos          ffill  1062 53.011    83.688
   hF2  Base Entrenamiento todos     obs_limpio 51987 21.349    40.862
   hF2  Base Entrenamiento todos obs_tras_hueco 30986 23.969    44.486
   hF2  Base Entrenamiento todos    spline_d<=h 10580 25.909    52.493
   hF2  Base     Zero-shot todos          ffill   718 75.985   159.666
   hF2  Base     Zero-shot todos     obs_limpio 65071 24.895    39.855
   hF2  Base     Zero-shot todos obs_tras_hueco 39298 27.017    44.862
   hF2  Base     Zero-shot todos    spline_d<=h  8142 32.690    65.589
   hF2 Helio Entrenamiento todos          ffill  1062 60.266    83.688
   hF2 Helio Entrenamiento todos     obs_limpio 51987 20.696    40.862
   hF2 Helio Entrenamiento todos obs_tras_hueco 30986 23.044    44.486
   hF2 Helio Entrenamiento todos    spline_d<=h 10580 23.410    52.493
   hF2 Helio     Zero-shot todos          ffill   718 78.869   159.666
   hF2 Helio     Zero-shot todos     obs_limpio 65071 29.374    39.855
   hF2 Helio     Zero-shot todos obs_tras_hueco 39298 29.335    44.862
   hF2 Helio     Zero-shot todos    spline_d<=h  8142 33.243    65.589
```

Tiempo: 44 s.
