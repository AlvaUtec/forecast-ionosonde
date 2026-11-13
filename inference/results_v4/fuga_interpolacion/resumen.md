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
target model       metodo         grupo horizonte  n_spline  n_control  MAE_spline  MAE_control     dif   ic_lo  ic_hi  dif_pct
  foF2  Base         Base Entrenamiento    15 min       337       1284       0.272        0.346  -0.074  -0.114 -0.032  -21.252
  foF2  Base Persistencia Entrenamiento    15 min       337       1284       0.293        0.385  -0.092  -0.144 -0.039  -23.968
  foF2  Base         Base Entrenamiento      1-24     10580      30986       0.639        0.636   0.003  -0.041  0.047    0.434
  foF2  Base Persistencia Entrenamiento      1-24     10580      30986       2.011        1.637   0.374   0.247  0.494   22.866
  foF2  Base         Base     Zero-shot    15 min       215       1656       0.262        0.300  -0.037  -0.067 -0.006  -12.389
  foF2  Base Persistencia     Zero-shot    15 min       215       1656       0.207        0.242  -0.035  -0.070 -0.000  -14.520
  foF2  Base         Base     Zero-shot      1-24      8142      39298       1.126        1.025   0.102  -0.006  0.211    9.930
  foF2  Base Persistencia     Zero-shot      1-24      8142      39298       2.215        1.492   0.723   0.536  0.897   48.462
  foF2  Base         Base          MILL    15 min       144        956       0.296        0.329  -0.033  -0.095  0.030  -10.132
  foF2  Base Persistencia          MILL    15 min       144        956       0.294        0.334  -0.040  -0.110  0.035  -11.896
  foF2  Base         Base          MILL      1-24      4942      23147       0.678        0.593   0.085   0.024  0.149   14.329
  foF2  Base Persistencia          MILL      1-24      4942      23147       1.975        1.514   0.460   0.276  0.648   30.406
  foF2  Base         Base          JICA    15 min        32        166       0.637        0.545   0.092  -0.091  0.275   16.866
  foF2  Base Persistencia          JICA    15 min        32        166       0.621        0.762  -0.141  -0.373  0.102  -18.478
  foF2  Base         Base          JICA      1-24       814       4129       1.017        1.029  -0.012  -0.222  0.213   -1.205
  foF2  Base Persistencia          JICA      1-24       814       4129       2.206        2.281  -0.076  -0.448  0.279   -3.312
  foF2  Base         Base          GRAH    15 min       161        162       0.179        0.243  -0.063  -0.117 -0.018  -26.119
  foF2  Base Persistencia          GRAH    15 min       161        162       0.227        0.304  -0.077  -0.150 -0.015  -25.434
  foF2  Base         Base          GRAH      1-24      4824       3710       0.535        0.465   0.069   0.026  0.121   14.913
  foF2  Base Persistencia          GRAH      1-24      4824       3710       2.015        1.684   0.332   0.081  0.583   19.707
  foF2  Base         Base          PRUH    15 min       104        776       0.268        0.293  -0.025  -0.072  0.029   -8.545
  foF2  Base Persistencia          PRUH    15 min       104        776       0.243        0.253  -0.010  -0.057  0.039   -3.905
  foF2  Base         Base          PRUH      1-24      3028      18568       1.721        1.394   0.327   0.071  0.584   23.451
  foF2  Base Persistencia          PRUH      1-24      3028      18568       1.923        1.404   0.519   0.223  0.809   36.969
  foF2  Base         Base          EGLI    15 min       111        880       0.257        0.305  -0.048  -0.086 -0.005  -15.760
  foF2  Base Persistencia          EGLI    15 min       111        880       0.173        0.233  -0.059  -0.105 -0.007  -25.530
  foF2  Base         Base          EGLI      1-24      5114      20730       0.774        0.694   0.081   0.028  0.139   11.622
  foF2  Base Persistencia          EGLI      1-24      5114      20730       2.388        1.571   0.817   0.593  1.033   52.009
  foF2 Helio        Helio Entrenamiento    15 min       337       1284       0.263        0.361  -0.098  -0.137 -0.054  -27.051
  foF2 Helio Persistencia Entrenamiento    15 min       337       1284       0.293        0.385  -0.092  -0.145 -0.038  -23.968
  foF2 Helio        Helio Entrenamiento      1-24     10580      30986       0.579        0.623  -0.044  -0.083 -0.008   -7.075
  foF2 Helio Persistencia Entrenamiento      1-24     10580      30986       2.011        1.637   0.374   0.249  0.495   22.866
  foF2 Helio        Helio     Zero-shot    15 min       215       1656       0.341        0.348  -0.007  -0.048  0.036   -2.020
  foF2 Helio Persistencia     Zero-shot    15 min       215       1656       0.207        0.242  -0.035  -0.071  0.002  -14.520
  foF2 Helio        Helio     Zero-shot      1-24      8142      39298       1.312        1.186   0.126  -0.017  0.274   10.623
  foF2 Helio Persistencia     Zero-shot      1-24      8142      39298       2.215        1.492   0.723   0.558  0.902   48.462
  foF2 Helio        Helio          MILL    15 min       144        956       0.293        0.345  -0.052  -0.115  0.014  -14.985
  foF2 Helio Persistencia          MILL    15 min       144        956       0.294        0.334  -0.040  -0.107  0.040  -11.896
  foF2 Helio        Helio          MILL      1-24      4942      23147       0.619        0.579   0.040  -0.011  0.094    6.874
  foF2 Helio Persistencia          MILL      1-24      4942      23147       1.975        1.514   0.460   0.279  0.647   30.406
  foF2 Helio        Helio          JICA    15 min        32        166       0.468        0.554  -0.086  -0.255  0.070  -15.591
  foF2 Helio Persistencia          JICA    15 min        32        166       0.621        0.762  -0.141  -0.374  0.097  -18.478
  foF2 Helio        Helio          JICA      1-24       814       4129       0.946        1.018  -0.072  -0.269  0.134   -7.099
  foF2 Helio Persistencia          JICA      1-24       814       4129       2.206        2.281  -0.076  -0.419  0.276   -3.312
  foF2 Helio        Helio          GRAH    15 min       161        162       0.195        0.254  -0.059  -0.128  0.003  -23.062
  foF2 Helio Persistencia          GRAH    15 min       161        162       0.227        0.304  -0.077  -0.154 -0.011  -25.434
  foF2 Helio        Helio          GRAH      1-24      4824       3710       0.476        0.457   0.019  -0.032  0.063    4.113
  foF2 Helio Persistencia          GRAH      1-24      4824       3710       2.015        1.684   0.332   0.072  0.587   19.707
  foF2 Helio        Helio          PRUH    15 min       104        776       0.369        0.371  -0.002  -0.077  0.069   -0.532
  foF2 Helio Persistencia          PRUH    15 min       104        776       0.243        0.253  -0.010  -0.059  0.038   -3.905
  foF2 Helio        Helio          PRUH      1-24      3028      18568       2.150        1.629   0.521   0.210  0.823   32.012
  foF2 Helio Persistencia          PRUH      1-24      3028      18568       1.923        1.404   0.519   0.229  0.809   36.969
  foF2 Helio        Helio          EGLI    15 min       111        880       0.315        0.328  -0.013  -0.063  0.050   -3.980
  foF2 Helio Persistencia          EGLI    15 min       111        880       0.173        0.233  -0.059  -0.103 -0.008  -25.530
  foF2 Helio        Helio          EGLI      1-24      5114      20730       0.816        0.790   0.026  -0.032  0.081    3.323
  foF2 Helio Persistencia          EGLI      1-24      5114      20730       2.388        1.571   0.817   0.591  1.044   52.009
  hmF2  Base         Base Entrenamiento    15 min       337       1284      10.802       17.380  -6.578  -8.445 -4.539  -37.848
  hmF2  Base Persistencia Entrenamiento    15 min       337       1284      13.522       20.049  -6.527  -9.328 -3.408  -32.555
  hmF2  Base         Base Entrenamiento      1-24     10580      30986      22.321       22.010   0.311  -1.037  1.774    1.413
  hmF2  Base Persistencia Entrenamiento      1-24     10580      30986      45.073       41.651   3.422  -0.246  7.120    8.215
  hmF2  Base         Base     Zero-shot    15 min       215       1656      14.421       15.239  -0.818  -2.850  1.200   -5.365
  hmF2  Base Persistencia     Zero-shot    15 min       215       1656      13.704       15.417  -1.714  -3.916  0.611  -11.115
  hmF2  Base         Base     Zero-shot      1-24      8142      39298      29.448       27.293   2.155   0.244  4.080    7.894
  hmF2  Base Persistencia     Zero-shot      1-24      8142      39298      46.765       37.824   8.941   5.444 12.365   23.637
  hmF2  Base         Base          MILL    15 min       144        956      14.311       17.332  -3.021  -6.686  1.336  -17.428
  hmF2  Base Persistencia          MILL    15 min       144        956      20.028       19.934   0.094  -5.162  6.144    0.471
  hmF2  Base         Base          MILL      1-24      4942      23147      23.167       21.864   1.303  -0.597  3.434    5.961
  hmF2  Base Persistencia          MILL      1-24      4942      23147      52.639       40.056  12.583   5.894 19.578   31.414
  hmF2  Base         Base          JICA    15 min        32        166      10.511       18.361  -7.850 -12.398 -3.326  -42.754
  hmF2  Base Persistencia          JICA    15 min        32        166      15.772       21.255  -5.482 -14.388  3.477  -25.794
  hmF2  Base         Base          JICA      1-24       814       4129      25.377       26.069  -0.692  -5.502  4.127   -2.655
  hmF2  Base Persistencia          JICA      1-24       814       4129      48.503       55.482  -6.979 -18.968  4.995  -12.579
  hmF2  Base         Base          GRAH    15 min       161        162       7.721       16.660  -8.939 -11.890 -6.194  -53.654
  hmF2  Base Persistencia          GRAH    15 min       161        162       7.256       19.491 -12.235 -16.172 -8.803  -62.774
  hmF2  Base         Base          GRAH      1-24      4824       3710      20.938       18.403   2.535   0.611  4.474   13.773
  hmF2  Base Persistencia          GRAH      1-24      4824       3710      36.744       36.215   0.528  -4.402  4.924    1.459
  hmF2  Base         Base          PRUH    15 min       104        776      16.681       16.680   0.001  -2.924  3.430    0.004
  hmF2  Base Persistencia          PRUH    15 min       104        776      15.027       16.459  -1.431  -5.128  2.439   -8.697
  hmF2  Base         Base          PRUH      1-24      3028      18568      36.562       32.086   4.476   0.731  7.996   13.951
  hmF2  Base Persistencia          PRUH      1-24      3028      18568      41.042       34.388   6.653   0.847 13.911   19.348
  hmF2  Base         Base          EGLI    15 min       111        880      12.305       13.968  -1.664  -3.697  0.440  -11.910
  hmF2  Base Persistencia          EGLI    15 min       111        880      12.464       14.499  -2.035  -4.406  0.820  -14.038
  hmF2  Base         Base          EGLI      1-24      5114      20730      25.235       23.000   2.235   0.287  4.296    9.717
  hmF2  Base Persistencia          EGLI      1-24      5114      20730      50.154       40.902   9.252   5.002 13.273   22.619
  hmF2 Helio        Helio Entrenamiento    15 min       337       1284      14.164       17.979  -3.816  -5.852 -1.582  -21.222
  hmF2 Helio Persistencia Entrenamiento    15 min       337       1284      13.522       20.049  -6.527  -9.086 -3.368  -32.555
  hmF2 Helio        Helio Entrenamiento      1-24     10580      30986      22.000       22.052  -0.052  -1.464  1.529   -0.237
  hmF2 Helio Persistencia Entrenamiento      1-24     10580      30986      45.073       41.651   3.422  -0.352  7.780    8.215
  hmF2 Helio        Helio     Zero-shot    15 min       215       1656      15.888       15.451   0.437  -1.696  2.625    2.831
  hmF2 Helio Persistencia     Zero-shot    15 min       215       1656      13.704       15.417  -1.714  -3.885  0.670  -11.115
  hmF2 Helio        Helio     Zero-shot      1-24      8142      39298      24.672       24.147   0.525  -1.056  2.178    2.174
  hmF2 Helio Persistencia     Zero-shot      1-24      8142      39298      46.765       37.824   8.941   5.716 12.612   23.637
  hmF2 Helio        Helio          MILL    15 min       144        956      17.564       17.360   0.204  -3.564  4.219    1.175
  hmF2 Helio Persistencia          MILL    15 min       144        956      20.028       19.934   0.094  -4.805  5.796    0.471
  hmF2 Helio        Helio          MILL      1-24      4942      23147      23.191       21.452   1.739  -0.661  4.340    8.106
  hmF2 Helio Persistencia          MILL      1-24      4942      23147      52.639       40.056  12.583   5.980 20.288   31.414
  hmF2 Helio        Helio          JICA    15 min        32        166      20.252       21.634  -1.382  -6.991  3.659   -6.389
  hmF2 Helio Persistencia          JICA    15 min        32        166      15.772       21.255  -5.482 -13.838  3.728  -25.794
  hmF2 Helio        Helio          JICA      1-24       814       4129      28.784       28.272   0.513  -4.595  6.644    1.813
  hmF2 Helio Persistencia          JICA      1-24       814       4129      48.503       55.482  -6.979 -18.586  6.309  -12.579
  hmF2 Helio        Helio          GRAH    15 min       161        162       9.913       17.891  -7.978 -10.660 -5.012  -44.594
  hmF2 Helio Persistencia          GRAH    15 min       161        162       7.256       19.491 -12.235 -15.914 -8.708  -62.774
  hmF2 Helio        Helio          GRAH      1-24      4824       3710      19.636       18.879   0.757  -1.074  2.565    4.009
  hmF2 Helio Persistencia          GRAH      1-24      4824       3710      36.744       36.215   0.528  -3.577  4.693    1.459
  hmF2 Helio        Helio          PRUH    15 min       104        776      16.671       15.999   0.672  -2.617  4.302    4.202
  hmF2 Helio Persistencia          PRUH    15 min       104        776      15.027       16.459  -1.431  -4.714  2.476   -8.697
  hmF2 Helio        Helio          PRUH      1-24      3028      18568      28.270       26.840   1.430  -1.383  4.547    5.329
  hmF2 Helio Persistencia          PRUH      1-24      3028      18568      41.042       34.388   6.653   0.707 13.408   19.348
  hmF2 Helio        Helio          EGLI    15 min       111        880      15.155       14.967   0.187  -2.437  3.351    1.251
  hmF2 Helio Persistencia          EGLI    15 min       111        880      12.464       14.499  -2.035  -4.316  0.760  -14.038
  hmF2 Helio        Helio          EGLI      1-24      5114      20730      22.542       21.735   0.806  -0.915  2.870    3.710
  hmF2 Helio Persistencia          EGLI      1-24      5114      20730      50.154       40.902   9.252   5.226 13.299   22.619
   hF2  Base         Base Entrenamiento    15 min       337       1284      13.517       19.009  -5.491  -8.383 -2.420  -28.889
   hF2  Base Persistencia Entrenamiento    15 min       337       1284      18.180       22.619  -4.438  -8.422 -0.708  -19.623
   hF2  Base         Base Entrenamiento      1-24     10580      30986      25.909       23.969   1.940  -0.298  4.770    8.095
   hF2  Base Persistencia Entrenamiento      1-24     10580      30986      52.493       44.486   8.008   3.149 13.110   18.001
   hF2  Base         Base     Zero-shot    15 min       215       1656      24.339       19.743   4.597  -0.726  9.988   23.283
   hF2  Base Persistencia     Zero-shot    15 min       215       1656      25.463       22.006   3.458  -2.009  9.595   15.713
   hF2  Base         Base     Zero-shot      1-24      8142      39298      32.690       27.017   5.673   2.140  9.780   20.998
   hF2  Base Persistencia     Zero-shot      1-24      8142      39298      65.589       44.862  20.727  13.528 27.775   46.201
   hF2  Base         Base          MILL    15 min       144        956      19.247       18.488   0.759  -3.738  5.841    4.103
   hF2  Base Persistencia          MILL    15 min       144        956      26.728       22.137   4.591  -1.160 10.885   20.740
   hF2  Base         Base          MILL      1-24      4942      23147      28.669       24.027   4.642   0.467  9.920   19.318
   hF2  Base Persistencia          MILL      1-24      4942      23147      62.287       44.007  18.280   9.382 28.191   41.539
   hF2  Base         Base          JICA    15 min        32        166       9.479       16.795  -7.317 -13.766 -0.530  -43.564
   hF2  Base Persistencia          JICA    15 min        32        166      12.200       19.964  -7.764 -14.609 -1.853  -38.892
   hF2  Base         Base          JICA      1-24       814       4129      25.106       24.787   0.319  -5.893  7.532    1.285
   hF2  Base Persistencia          JICA      1-24       814       4129      45.796       44.926   0.871 -12.212 18.811    1.938
   hF2  Base         Base          GRAH    15 min       161        162       9.196       24.350 -15.154 -21.363 -9.415  -62.235
   hF2  Base Persistencia          GRAH    15 min       161        162      11.724       28.183 -16.459 -25.227 -8.808  -58.401
   hF2  Base         Base          GRAH      1-24      4824       3710      23.218       22.697   0.521  -2.190  3.180    2.297
   hF2  Base Persistencia          GRAH      1-24      4824       3710      43.590       46.982  -3.391 -11.158  3.739   -7.219
   hF2  Base         Base          PRUH    15 min       104        776      33.001       26.835   6.166  -3.325 17.326   22.977
   hF2  Base Persistencia          PRUH    15 min       104        776      33.790       31.662   2.128  -7.179 12.835    6.720
   hF2  Base         Base          PRUH      1-24      3028      18568      45.354       33.357  11.997   3.917 21.973   35.965
   hF2  Base Persistencia          PRUH      1-24      3028      18568      75.658       51.460  24.198  12.424 37.735   47.023
   hF2  Base         Base          EGLI    15 min       111        880      16.224       13.488   2.735  -2.058  8.863   20.280
   hF2  Base Persistencia          EGLI    15 min       111        880      17.662       13.490   4.172  -1.392 10.600   30.923
   hF2  Base         Base          EGLI      1-24      5114      20730      25.192       21.338   3.854   1.345  6.533   18.059
   hF2  Base Persistencia          EGLI      1-24      5114      20730      59.627       38.952  20.675  13.039 28.508   53.077
   hF2 Helio        Helio Entrenamiento    15 min       337       1284      13.630       18.068  -4.438  -7.039 -1.837  -24.563
   hF2 Helio Persistencia Entrenamiento    15 min       337       1284      18.180       22.619  -4.438  -7.870 -0.702  -19.623
   hF2 Helio        Helio Entrenamiento      1-24     10580      30986      23.410       23.044   0.367  -1.334  1.965    1.593
   hF2 Helio Persistencia Entrenamiento      1-24     10580      30986      52.493       44.486   8.008   3.117 13.402   18.001
   hF2 Helio        Helio     Zero-shot    15 min       215       1656      24.767       20.915   3.853  -0.846  9.254   18.421
   hF2 Helio Persistencia     Zero-shot    15 min       215       1656      25.463       22.006   3.458  -2.314  9.505   15.713
   hF2 Helio        Helio     Zero-shot      1-24      8142      39298      33.243       29.335   3.908   1.116  6.728   13.321
   hF2 Helio Persistencia     Zero-shot      1-24      8142      39298      65.589       44.862  20.727  14.020 27.885   46.201
   hF2 Helio        Helio          MILL    15 min       144        956      17.881       17.630   0.251  -3.855  4.550    1.424
   hF2 Helio Persistencia          MILL    15 min       144        956      26.728       22.137   4.591  -1.463 11.469   20.740
   hF2 Helio        Helio          MILL      1-24      4942      23147      24.831       23.228   1.603  -1.211  4.834    6.903
   hF2 Helio Persistencia          MILL      1-24      4942      23147      62.287       44.007  18.280   9.983 28.120   41.539
   hF2 Helio        Helio          JICA    15 min        32        166      12.234       16.023  -3.789 -10.440  2.543  -23.646
   hF2 Helio Persistencia          JICA    15 min        32        166      12.200       19.964  -7.764 -14.354 -1.918  -38.892
   hF2 Helio        Helio          JICA      1-24       814       4129      23.518       22.607   0.911  -4.692  6.998    4.032
   hF2 Helio Persistencia          JICA      1-24       814       4129      45.796       44.926   0.871 -11.749 18.950    1.938
   hF2 Helio        Helio          GRAH    15 min       161        162      10.104       22.743 -12.639 -18.360 -7.104  -55.572
   hF2 Helio Persistencia          GRAH    15 min       161        162      11.724       28.183 -16.459 -24.910 -8.715  -58.401
   hF2 Helio        Helio          GRAH      1-24      4824       3710      21.937       22.381  -0.444  -3.324  2.206   -1.983
   hF2 Helio Persistencia          GRAH      1-24      4824       3710      43.590       46.982  -3.391 -10.710  3.938   -7.219
   hF2 Helio        Helio          PRUH    15 min       104        776      32.809       28.188   4.621  -2.895 14.267   16.393
   hF2 Helio Persistencia          PRUH    15 min       104        776      33.790       31.662   2.128  -6.989 11.871    6.720
   hF2 Helio        Helio          PRUH      1-24      3028      18568      46.247       38.263   7.984   2.960 13.175   20.865
   hF2 Helio Persistencia          PRUH      1-24      3028      18568      75.658       51.460  24.198  12.332 37.950   47.023
   hF2 Helio        Helio          EGLI    15 min       111        880      17.232       14.501   2.732  -2.194  8.309   18.839
   hF2 Helio Persistencia          EGLI    15 min       111        880      17.662       13.490   4.172  -1.539 10.449   30.923
   hF2 Helio        Helio          EGLI      1-24      5114      20730      25.543       21.338   4.205   1.962  6.626   19.708
   hF2 Helio Persistencia          EGLI      1-24      5114      20730      59.627       38.952  20.675  13.205 28.841   53.077
```

## Inflación de la cifra reportada

`efecto_verdad_spline_pct`: cuánto cambia el MAE al quitar los instantes pronosticados que eran spline (verdad suavizada). `efecto_origen_spline_pct`: cuánto cambia al quitar además los orígenes spline (fuga). Negativo = la cifra reportada era optimista.

```
target model         grupo  n_reportado  MAE_reportado  MAE_verdad_observada  MAE_limpio  n_limpio  efecto_verdad_spline_pct  efecto_origen_spline_pct  total_pct  MAE_limpio_15min  MAE_reportado_15min
  foF2  Base Entrenamiento       131363          0.685                 0.620       0.618     84035                    10.513                     0.382     10.935             0.321                0.299
  foF2  Base     Zero-shot       125480          1.126                 1.141       1.142    105087                    -1.274                    -0.098     -1.370             0.310                0.305
  foF2  Base          MILL        61255          0.626                 0.598       0.590     49490                     4.695                     1.361      6.120             0.333                0.337
  foF2  Base          JICA        12010          1.120                 1.041       1.043      9947                     7.569                    -0.193      7.362             0.467                0.505
  foF2  Base          GRAH        58098          0.658                 0.507       0.501     24598                    29.766                     1.080     31.168             0.236                0.217
  foF2  Base          PRUH        68462          1.481                 1.481       1.469     61735                     0.004                     0.801      0.806             0.298                0.296
  foF2  Base          EGLI        57018          0.700                 0.686       0.676     43352                     2.053                     1.539      3.624             0.326                0.315
  foF2 Helio Entrenamiento       131363          0.666                 0.609       0.613     84035                     9.353                    -0.628      8.667             0.325                0.302
  foF2 Helio     Zero-shot       125480          1.300                 1.316       1.316    105087                    -1.217                    -0.021     -1.237             0.372                0.367
  foF2 Helio          MILL        61255          0.623                 0.591       0.588     49490                     5.475                     0.475      5.976             0.341                0.346
  foF2 Helio          JICA        12010          1.110                 1.030       1.037      9947                     7.773                    -0.660      7.062             0.482                0.505
  foF2 Helio          GRAH        58098          0.621                 0.490       0.493     24598                    26.561                    -0.567     25.844             0.228                0.213
  foF2 Helio          PRUH        68462          1.738                 1.738       1.718     61735                    -0.024                     1.175      1.150             0.391                0.389
  foF2 Helio          EGLI        57018          0.774                 0.751       0.743     43352                     3.006                     1.034      4.071             0.346                0.340
  hmF2  Base Entrenamiento       131363         23.158                20.811      20.621     84035                    11.277                     0.921     12.303            15.488               13.702
  hmF2  Base     Zero-shot       125480         29.100                28.078      27.972    105087                     3.640                     0.379      4.033            14.588               14.688
  hmF2  Base          MILL        61255         22.368                20.806      20.571     49490                     7.507                     1.146      8.739            15.700               15.967
  hmF2  Base          JICA        12010         29.860                27.819      28.019      9947                     7.338                    -0.713      6.572            18.781               18.056
  hmF2  Base          GRAH        58098         22.606                18.257      17.732     24598                    23.817                     2.965     27.488            13.708               10.417
  hmF2  Base          PRUH        68462         33.441                32.391      32.187     61735                     3.242                     0.636      3.898            15.522               16.049
  hmF2  Base          EGLI        57018         23.888                22.315      21.971     43352                     7.050                     1.568      8.728            13.343               13.048
  hmF2 Helio Entrenamiento       131363         22.868                20.574      20.395     84035                    11.150                     0.880     12.128            16.058               14.910
  hmF2 Helio     Zero-shot       125480         25.365                24.280      24.249    105087                     4.469                     0.125      4.600            14.755               14.984
  hmF2 Helio          MILL        61255         21.935                20.301      20.013     49490                     8.048                     1.442      9.605            15.947               16.622
  hmF2 Helio          JICA        12010         31.097                29.025      29.044      9947                     7.139                    -0.068      7.067            21.326               21.295
  hmF2 Helio          GRAH        58098         22.150                17.988      17.664     24598                    23.142                     1.830     25.396            14.133               11.788
  hmF2 Helio          PRUH        68462         27.933                26.994      26.932     61735                     3.476                     0.232      3.717            15.208               15.641
  hmF2 Helio          EGLI        57018         22.281                20.652      20.429     43352                     7.888                     1.091      9.065            14.150               14.192
   hF2  Base Entrenamiento       131363         26.068                23.072      22.715     84035                    12.983                     1.573     14.760            18.498               16.218
   hF2  Base     Zero-shot       125480         28.880                26.516      26.038    105087                     8.914                     1.837     10.915            17.688               18.524
   hF2  Base          MILL        61255         25.263                23.159      22.609     49490                     9.083                     2.433     11.738            18.515               19.003
   hF2  Base          JICA        12010         27.631                26.359      26.462      9947                     4.823                    -0.388      4.416            18.551               17.458
   hF2  Base          GRAH        58098         26.593                21.709      21.413     24598                    22.500                     1.382     24.193            18.443               13.027
   hF2  Base          PRUH        68462         31.853                29.501      28.723     61735                     7.972                     2.707     10.895            19.843               21.412
   hF2  Base          EGLI        57018         25.310                22.528      22.213     43352                    12.351                     1.415     13.940            14.818               15.042
   hF2 Helio Entrenamiento       131363         25.253                22.213      22.062     84035                    13.687                     0.684     14.465            18.101               15.900
   hF2 Helio     Zero-shot       125480         32.275                29.952      29.697    105087                     7.755                     0.858      8.680            18.824               19.800
   hF2 Helio          MILL        61255         24.478                22.543      22.314     49490                     8.584                     1.024      9.695            18.096               18.597
   hF2 Helio          JICA        12010         25.525                24.257      24.317      9947                     5.226                    -0.249      4.965            19.013               18.240
   hF2 Helio          GRAH        58098         26.014                20.854      20.642     24598                    24.743                     1.029     26.026            17.740               12.575
   hF2 Helio          PRUH        68462         37.747                35.437      34.906     61735                     6.519                     1.519      8.137            21.333               22.935
   hF2 Helio          EGLI        57018         25.705                22.624      22.279     43352                    13.622                     1.546     15.378            15.481               16.021
```

## MAE en todas las horas por clase de origen

```
target model         grupo     h          clase     n     MAE  MAE_pers
  foF2  Base Entrenamiento todos          ffill  1062   2.218     3.341
  foF2  Base Entrenamiento todos     obs_limpio 51987   0.574     1.698
  foF2  Base Entrenamiento todos obs_tras_hueco 30986   0.636     1.637
  foF2  Base Entrenamiento todos    spline_d<=h 10580   0.639     2.011
  foF2  Base     Zero-shot todos          ffill   718   1.738     3.188
  foF2  Base     Zero-shot todos     obs_limpio 65071   1.206     1.508
  foF2  Base     Zero-shot todos obs_tras_hueco 39298   1.025     1.492
  foF2  Base     Zero-shot todos    spline_d<=h  8142   1.126     2.215
  foF2  Base          MILL todos          ffill   183   1.743     3.612
  foF2  Base          MILL todos     obs_limpio 26160   0.579     1.570
  foF2  Base          MILL todos obs_tras_hueco 23147   0.593     1.514
  foF2  Base          MILL todos    spline_d<=h  4942   0.678     1.975
  foF2  Base          JICA todos          ffill    31   2.642     3.180
  foF2  Base          JICA todos     obs_limpio  5787   1.045     1.891
  foF2  Base          JICA todos obs_tras_hueco  4129   1.029     2.281
  foF2  Base          JICA todos    spline_d<=h   814   1.017     2.206
  foF2  Base          GRAH todos          ffill   848   2.305     3.288
  foF2  Base          GRAH todos     obs_limpio 20040   0.432     1.809
  foF2  Base          GRAH todos obs_tras_hueco  3710   0.465     1.684
  foF2  Base          GRAH todos    spline_d<=h  4824   0.535     2.015
  foF2  Base          PRUH todos          ffill   270   2.215     2.411
  foF2  Base          PRUH todos     obs_limpio 42897   1.497     1.564
  foF2  Base          PRUH todos obs_tras_hueco 18568   1.394     1.404
  foF2  Base          PRUH todos    spline_d<=h  3028   1.721     1.923
  foF2  Base          EGLI todos          ffill   448   1.450     3.656
  foF2  Base          EGLI todos     obs_limpio 22174   0.643     1.401
  foF2  Base          EGLI todos obs_tras_hueco 20730   0.694     1.571
  foF2  Base          EGLI todos    spline_d<=h  5114   0.774     2.388
  foF2 Helio Entrenamiento todos          ffill  1062   2.139     3.341
  foF2 Helio Entrenamiento todos     obs_limpio 51987   0.576     1.698
  foF2 Helio Entrenamiento todos obs_tras_hueco 30986   0.623     1.637
  foF2 Helio Entrenamiento todos    spline_d<=h 10580   0.579     2.011
  foF2 Helio     Zero-shot todos          ffill   718   2.092     3.188
  foF2 Helio     Zero-shot todos     obs_limpio 65071   1.386     1.508
  foF2 Helio     Zero-shot todos obs_tras_hueco 39298   1.186     1.492
  foF2 Helio     Zero-shot todos    spline_d<=h  8142   1.312     2.215
  foF2 Helio          MILL todos          ffill   183   1.913     3.612
  foF2 Helio          MILL todos     obs_limpio 26160   0.587     1.570
  foF2 Helio          MILL todos obs_tras_hueco 23147   0.579     1.514
  foF2 Helio          MILL todos    spline_d<=h  4942   0.619     1.975
  foF2 Helio          JICA todos          ffill    31   1.863     3.180
  foF2 Helio          JICA todos     obs_limpio  5787   1.045     1.891
  foF2 Helio          JICA todos obs_tras_hueco  4129   1.018     2.281
  foF2 Helio          JICA todos    spline_d<=h   814   0.946     2.206
  foF2 Helio          GRAH todos          ffill   848   2.198     3.288
  foF2 Helio          GRAH todos     obs_limpio 20040   0.428     1.809
  foF2 Helio          GRAH todos obs_tras_hueco  3710   0.457     1.684
  foF2 Helio          GRAH todos    spline_d<=h  4824   0.476     2.015
  foF2 Helio          PRUH todos          ffill   270   2.639     2.411
  foF2 Helio          PRUH todos     obs_limpio 42897   1.751     1.564
  foF2 Helio          PRUH todos obs_tras_hueco 18568   1.629     1.404
  foF2 Helio          PRUH todos    spline_d<=h  3028   2.150     1.923
  foF2 Helio          EGLI todos          ffill   448   1.762     3.656
  foF2 Helio          EGLI todos     obs_limpio 22174   0.679     1.401
  foF2 Helio          EGLI todos obs_tras_hueco 20730   0.790     1.571
  foF2 Helio          EGLI todos    spline_d<=h  5114   0.816     2.388
  hmF2  Base Entrenamiento todos          ffill  1062  47.285    64.828
  hmF2  Base Entrenamiento todos     obs_limpio 51987  19.249    36.986
  hmF2  Base Entrenamiento todos obs_tras_hueco 30986  22.010    41.651
  hmF2  Base Entrenamiento todos    spline_d<=h 10580  22.321    45.073
  hmF2  Base     Zero-shot todos          ffill   718  92.402   131.667
  hmF2  Base     Zero-shot todos     obs_limpio 65071  27.671    34.320
  hmF2  Base     Zero-shot todos obs_tras_hueco 39298  27.293    37.824
  hmF2  Base     Zero-shot todos    spline_d<=h  8142  29.448    46.765
  hmF2  Base          MILL todos          ffill   183  85.889   114.341
  hmF2  Base          MILL todos     obs_limpio 26160  18.970    35.524
  hmF2  Base          MILL todos obs_tras_hueco 23147  21.864    40.056
  hmF2  Base          MILL todos    spline_d<=h  4942  23.167    52.639
  hmF2  Base          JICA todos          ffill    31 161.588   180.049
  hmF2  Base          JICA todos     obs_limpio  5787  28.694    61.675
  hmF2  Base          JICA todos obs_tras_hueco  4129  26.069    55.482
  hmF2  Base          JICA todos    spline_d<=h   814  25.377    48.503
  hmF2  Base          GRAH todos          ffill   848  34.775    49.931
  hmF2  Base          GRAH todos     obs_limpio 20040  16.886    31.766
  hmF2  Base          GRAH todos obs_tras_hueco  3710  18.403    36.215
  hmF2  Base          GRAH todos    spline_d<=h  4824  20.938    36.744
  hmF2  Base          PRUH todos          ffill   270  97.648   109.361
  hmF2  Base          PRUH todos     obs_limpio 42897  31.818    35.374
  hmF2  Base          PRUH todos obs_tras_hueco 18568  32.086    34.388
  hmF2  Base          PRUH todos    spline_d<=h  3028  36.562    41.042
  hmF2  Base          EGLI todos          ffill   448  89.240   145.110
  hmF2  Base          EGLI todos     obs_limpio 22174  19.649    32.281
  hmF2  Base          EGLI todos obs_tras_hueco 20730  23.000    40.902
  hmF2  Base          EGLI todos    spline_d<=h  5114  25.235    50.154
  hmF2 Helio Entrenamiento todos          ffill  1062  44.410    64.828
  hmF2 Helio Entrenamiento todos     obs_limpio 51987  18.916    36.986
  hmF2 Helio Entrenamiento todos obs_tras_hueco 30986  22.052    41.651
  hmF2 Helio Entrenamiento todos    spline_d<=h 10580  22.000    45.073
  hmF2 Helio     Zero-shot todos          ffill   718  87.751   131.667
  hmF2 Helio     Zero-shot todos     obs_limpio 65071  23.610    34.320
  hmF2 Helio     Zero-shot todos obs_tras_hueco 39298  24.147    37.824
  hmF2 Helio     Zero-shot todos    spline_d<=h  8142  24.672    46.765
  hmF2 Helio          MILL todos          ffill   183  81.304   114.341
  hmF2 Helio          MILL todos     obs_limpio 26160  18.311    35.524
  hmF2 Helio          MILL todos obs_tras_hueco 23147  21.452    40.056
  hmF2 Helio          MILL todos    spline_d<=h  4942  23.191    52.639
  hmF2 Helio          JICA todos          ffill    31 119.224   180.049
  hmF2 Helio          JICA todos     obs_limpio  5787  29.113    61.675
  hmF2 Helio          JICA todos obs_tras_hueco  4129  28.272    55.482
  hmF2 Helio          JICA todos    spline_d<=h   814  28.784    48.503
  hmF2 Helio          GRAH todos          ffill   848  33.713    49.931
  hmF2 Helio          GRAH todos     obs_limpio 20040  16.760    31.766
  hmF2 Helio          GRAH todos obs_tras_hueco  3710  18.879    36.215
  hmF2 Helio          GRAH todos    spline_d<=h  4824  19.636    36.744
  hmF2 Helio          PRUH todos          ffill   270  86.789   109.361
  hmF2 Helio          PRUH todos     obs_limpio 42897  26.595    35.374
  hmF2 Helio          PRUH todos obs_tras_hueco 18568  26.840    34.388
  hmF2 Helio          PRUH todos    spline_d<=h  3028  28.270    41.042
  hmF2 Helio          EGLI todos          ffill   448  88.331   145.110
  hmF2 Helio          EGLI todos     obs_limpio 22174  17.836    32.281
  hmF2 Helio          EGLI todos obs_tras_hueco 20730  21.735    40.902
  hmF2 Helio          EGLI todos    spline_d<=h  5114  22.542    50.154
   hF2  Base Entrenamiento todos          ffill  1062  53.011    83.688
   hF2  Base Entrenamiento todos     obs_limpio 51987  21.349    40.862
   hF2  Base Entrenamiento todos obs_tras_hueco 30986  23.969    44.486
   hF2  Base Entrenamiento todos    spline_d<=h 10580  25.909    52.493
   hF2  Base     Zero-shot todos          ffill   718  75.985   159.666
   hF2  Base     Zero-shot todos     obs_limpio 65071  24.895    39.855
   hF2  Base     Zero-shot todos obs_tras_hueco 39298  27.017    44.862
   hF2  Base     Zero-shot todos    spline_d<=h  8142  32.690    65.589
   hF2  Base          MILL todos          ffill   183  92.694   182.687
   hF2  Base          MILL todos     obs_limpio 26160  20.864    40.967
   hF2  Base          MILL todos obs_tras_hueco 23147  24.027    44.007
   hF2  Base          MILL todos    spline_d<=h  4942  28.669    62.287
   hF2  Base          JICA todos          ffill    31  42.243    45.022
   hF2  Base          JICA todos     obs_limpio  5787  27.573    52.469
   hF2  Base          JICA todos obs_tras_hueco  4129  24.787    44.926
   hF2  Base          JICA todos    spline_d<=h   814  25.106    45.796
   hF2  Base          GRAH todos          ffill   848  44.840    63.737
   hF2  Base          GRAH todos     obs_limpio 20040  20.184    37.372
   hF2  Base          GRAH todos obs_tras_hueco  3710  22.697    46.982
   hF2  Base          GRAH todos    spline_d<=h  4824  23.218    43.590
   hF2  Base          PRUH todos          ffill   270  71.223   113.492
   hF2  Base          PRUH todos     obs_limpio 42897  26.450    40.346
   hF2  Base          PRUH todos obs_tras_hueco 18568  33.357    51.460
   hF2  Base          PRUH todos    spline_d<=h  3028  45.354    75.658
   hF2  Base          EGLI todos          ffill   448  78.855   187.493
   hF2  Base          EGLI todos     obs_limpio 22174  21.887    38.905
   hF2  Base          EGLI todos obs_tras_hueco 20730  21.338    38.952
   hF2  Base          EGLI todos    spline_d<=h  5114  25.192    59.627
   hF2 Helio Entrenamiento todos          ffill  1062  60.266    83.688
   hF2 Helio Entrenamiento todos     obs_limpio 51987  20.696    40.862
   hF2 Helio Entrenamiento todos obs_tras_hueco 30986  23.044    44.486
   hF2 Helio Entrenamiento todos    spline_d<=h 10580  23.410    52.493
   hF2 Helio     Zero-shot todos          ffill   718  78.869   159.666
   hF2 Helio     Zero-shot todos     obs_limpio 65071  29.374    39.855
   hF2 Helio     Zero-shot todos obs_tras_hueco 39298  29.335    44.862
   hF2 Helio     Zero-shot todos    spline_d<=h  8142  33.243    65.589
   hF2 Helio          MILL todos          ffill   183 152.991   182.687
   hF2 Helio          MILL todos     obs_limpio 26160  20.592    40.967
   hF2 Helio          MILL todos obs_tras_hueco 23147  23.228    44.007
   hF2 Helio          MILL todos    spline_d<=h  4942  24.831    62.287
   hF2 Helio          JICA todos          ffill    31  44.095    45.022
   hF2 Helio          JICA todos     obs_limpio  5787  25.432    52.469
   hF2 Helio          JICA todos obs_tras_hueco  4129  22.607    44.926
   hF2 Helio          JICA todos    spline_d<=h   814  23.518    45.796
   hF2 Helio          GRAH todos          ffill   848  40.848    63.737
   hF2 Helio          GRAH todos     obs_limpio 20040  19.465    37.372
   hF2 Helio          GRAH todos obs_tras_hueco  3710  22.381    46.982
   hF2 Helio          GRAH todos    spline_d<=h  4824  21.937    43.590
   hF2 Helio          PRUH todos          ffill   270  75.571   113.492
   hF2 Helio          PRUH todos     obs_limpio 42897  33.198    40.346
   hF2 Helio          PRUH todos obs_tras_hueco 18568  38.263    51.460
   hF2 Helio          PRUH todos    spline_d<=h  3028  46.247    75.658
   hF2 Helio          EGLI todos          ffill   448  80.856   187.493
   hF2 Helio          EGLI todos     obs_limpio 22174  21.976    38.905
   hF2 Helio          EGLI todos obs_tras_hueco 20730  21.338    38.952
   hF2 Helio          EGLI todos    spline_d<=h  5114  25.543    59.627
```

Tiempo: 33 s.
