# Análisis para el profesor (results_v4)


## A) Impacto de is_missing


Δ = MAE(barajando is_missing) − MAE(referencia). Positivo: is_missing ayuda. "obs" = solo pasos del horizonte con dato real; "rellenados" = pasos con forward-fill.


```
target modelo estacion  pct_vent_hueco_ctx  pct_vent_hueco_hor  pct_pasos_rellenados_hor  mae_obs  mae_rellenados  d_abl_obs  d_abl_obs_lo  d_abl_obs_hi  d_abl_obs_pct  d_abl_rellenados  mae_obs_ctx_sin_huecos  mae_obs_ctx_con_huecos
  hmF2   Base     MILL               31.33                4.67                      3.19    22.51           63.92      -0.14         -0.67          0.20          -0.61             15.12                   21.23                   25.70
  hmF2   Base     JICA               16.33                6.33                      5.60    29.99           18.25       0.18         -0.09          0.47           0.58             16.62                   30.10                   31.78
  hmF2   Base     GRAH               79.33               31.67                      9.94    22.57           25.32       0.32         -0.18          0.83           1.43              1.36                   18.66                   24.06
  hmF2   Base     PRUH               66.67                5.33                      3.90    30.87           40.95       0.16         -0.07          0.45           0.51              1.71                   32.17                   30.51
  hmF2   Base     EGLI               61.33                6.33                      2.25    23.84           25.65       0.10         -0.16          0.37           0.42             13.62                   21.57                   26.59
  hmF2  Helio     MILL               31.33                4.67                      3.19    22.18           64.42       0.04         -0.38          0.59           0.17              2.42                   20.61                   26.05
  hmF2  Helio     JICA               16.33                6.33                      5.60    31.22           22.58      -0.01         -0.13          0.12          -0.03             67.76                   31.43                   31.90
  hmF2  Helio     GRAH               79.33               31.67                      9.94    22.45           27.37      -0.08         -0.71          0.52          -0.35              0.43                   18.10                   24.12
  hmF2  Helio     PRUH               66.67                5.33                      3.90    26.52           35.23      -0.01         -0.34          0.30          -0.05              6.50                   25.31                   27.58
  hmF2  Helio     EGLI               61.33                6.33                      2.25    22.82           42.34      -0.46         -1.26          0.07          -2.00              9.14                   20.05                   25.73
   hF2   Base     MILL               31.33                4.67                      3.19    26.02           41.57      -0.18         -0.87          0.48          -0.68             32.19                   22.21                   35.80
   hF2   Base     JICA               16.33                6.33                      5.60    28.48           10.73       0.04         -0.01          0.11           0.16             18.19                   28.57                   28.90
   hF2   Base     GRAH               79.33               31.67                      9.94    26.67           34.52      -0.02         -0.52          0.48          -0.08              3.68                   23.92                   27.76
   hF2   Base     PRUH               66.67                5.33                      3.90    33.35           36.28       0.04         -0.32          0.36           0.13              8.57                   27.26                   37.56
   hF2   Base     EGLI               61.33                6.33                      2.25    24.15           57.15      -0.37         -0.94          0.06          -1.55              4.92                   19.38                   28.51
   hF2  Helio     MILL               31.33                4.67                      3.19    25.64           50.62      -0.44         -1.58          0.23          -1.72             73.53                   21.18                   37.16
   hF2  Helio     JICA               16.33                6.33                      5.60    25.74           11.59      -0.03         -0.14          0.07          -0.14             11.20                   25.46                   29.08
   hF2  Helio     GRAH               79.33               31.67                      9.94    26.16           36.61       0.20         -0.47          0.82           0.78              2.75                   23.45                   27.24
   hF2  Helio     PRUH               66.67                5.33                      3.90    38.16           79.43      -0.06         -0.37          0.24          -0.16             -0.31                   32.39                   42.12
   hF2  Helio     EGLI               61.33                6.33                      2.25    24.19           66.48      -0.26         -0.76          0.19          -1.06             13.38                   20.03                   27.88
```


## B) PACF con 20 rezagos (años <= 2022)


"ultimo_consecutivo" = rezagos seguidos desde 1 fuera de la banda (orden sugerido de un AR). En 15 min, 4 rezagos = 1 h.


```
target   version resolucion    serie estacion  rezagos_significativos  ultimo_consecutivo  pacf_1  pacf_2  pacf_4                               lista_significativos
  hmF2      todo      15min    cruda     MILL                      19                   8   0.899   0.196   0.074   1 2 3 4 5 6 7 8 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo      15min anomalia     MILL                      20                  20   0.842   0.192   0.109 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h    cruda     MILL                      20                  20   0.877  -0.037  -0.065 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h anomalia     MILL                      20                  20   0.832   0.098   0.070 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min    cruda     MILL                      20                  20   0.867   0.191   0.074 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min anomalia     MILL                      20                  20   0.735   0.151   0.093 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h    cruda     MILL                      20                  20   0.843  -0.031  -0.088 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h anomalia     MILL                      20                  20   0.703   0.079   0.081 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo      15min    cruda     MILL                      17                  14   0.815   0.153   0.071          1 2 3 4 5 6 7 8 9 10 11 12 13 14 18 19 20
   hF2      todo      15min anomalia     MILL                      20                  20   0.772   0.140   0.078 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo         1h    cruda     MILL                      19                   3   0.772   0.035   0.001   1 2 3 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo         1h anomalia     MILL                      20                  20   0.726   0.071   0.056 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado      15min    cruda     MILL                      18                  12   0.764   0.134   0.062       1 2 3 4 5 6 7 8 9 10 11 12 15 16 17 18 19 20
   hF2 observado      15min anomalia     MILL                      20                  20   0.686   0.103   0.055 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado         1h    cruda     MILL                      19                  12   0.700   0.015  -0.018    1 2 3 4 5 6 7 8 9 10 11 12 14 15 16 17 18 19 20
   hF2 observado         1h anomalia     MILL                      20                  20   0.592   0.018   0.031 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo      15min    cruda     JICA                      18                   6   0.951   0.077  -0.009      1 2 3 4 5 6 8 9 10 11 12 13 14 15 16 17 18 20
  hmF2      todo      15min anomalia     JICA                      19                   8   0.938   0.110   0.039   1 2 3 4 5 6 7 8 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h    cruda     JICA                      20                  20   0.896  -0.214   0.011 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h anomalia     JICA                      20                  20   0.893  -0.139   0.035 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min    cruda     JICA                      14                   7   0.932   0.092  -0.008                  1 2 3 4 5 6 7 9 11 12 13 14 17 19
  hmF2 observado      15min anomalia     JICA                      20                  20   0.896   0.117   0.045 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h    cruda     JICA                      19                   3   0.858  -0.219  -0.005   1 2 3 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h anomalia     JICA                      20                  20   0.825  -0.124   0.045 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo      15min    cruda     JICA                      18                  10   0.935   0.042  -0.011       1 2 3 4 5 6 7 8 9 10 13 14 15 16 17 18 19 20
   hF2      todo      15min anomalia     JICA                      16                   9   0.920   0.071   0.037             1 2 3 4 5 6 7 8 9 13 15 16 17 18 19 20
   hF2      todo         1h    cruda     JICA                      16                   8   0.860  -0.223   0.032            1 2 3 4 5 6 7 8 11 12 13 14 15 18 19 20
   hF2      todo         1h anomalia     JICA                      20                  20   0.858  -0.130   0.015 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado      15min    cruda     JICA                      18                  14   0.904   0.047  -0.014       1 2 3 4 5 6 7 8 9 10 11 12 13 14 17 18 19 20
   hF2 observado      15min anomalia     JICA                      19                   5   0.866   0.067   0.037   1 2 3 4 5 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado         1h    cruda     JICA                      18                   7   0.798  -0.259  -0.007      1 2 3 4 5 6 7 9 10 11 12 13 14 16 17 18 19 20
   hF2 observado         1h anomalia     JICA                      13                   5   0.770  -0.143  -0.020                   1 2 3 4 5 9 10 14 16 17 18 19 20
  hmF2      todo      15min    cruda     GRAH                      16                  14   0.908   0.178   0.057             1 2 3 4 5 6 7 8 9 10 11 12 13 14 16 20
  hmF2      todo      15min anomalia     GRAH                      20                  20   0.875   0.192   0.098 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h    cruda     GRAH                      19                   4   0.873  -0.026   0.005   1 2 3 4 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h anomalia     GRAH                      20                  20   0.858   0.089   0.076 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min    cruda     GRAH                      17                  14   0.885   0.174   0.055          1 2 3 4 5 6 7 8 9 10 11 12 13 14 16 18 19
  hmF2 observado      15min anomalia     GRAH                      20                  20   0.825   0.176   0.094 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h    cruda     GRAH                      18                   3   0.845  -0.030  -0.000     1 2 3 5 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h anomalia     GRAH                      20                  20   0.805   0.094   0.095 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo      15min    cruda     GRAH                      19                  17   0.820   0.191   0.082    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 20
   hF2      todo      15min anomalia     GRAH                      20                  20   0.774   0.182   0.096 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo         1h    cruda     GRAH                      18                   9   0.795   0.063   0.012       1 2 3 4 5 6 7 8 9 12 13 14 15 16 17 18 19 20
   hF2      todo         1h anomalia     GRAH                      20                  20   0.759   0.120   0.079 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado      15min    cruda     GRAH                      17                  12   0.766   0.171   0.070          1 2 3 4 5 6 7 8 9 10 11 12 14 16 18 19 20
   hF2 observado      15min anomalia     GRAH                      20                  20   0.679   0.140   0.072 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado         1h    cruda     GRAH                      18                   3   0.725   0.037  -0.004      1 2 3 5 6 7 8 9 10 11 13 14 15 16 17 18 19 20
   hF2 observado         1h anomalia     GRAH                      20                  20   0.628   0.069   0.067 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo      15min    cruda     PRUH                      20                  20   0.889   0.235   0.091 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo      15min anomalia     PRUH                      20                  20   0.817   0.223   0.132 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h    cruda     PRUH                      18                   1   0.884  -0.003  -0.090      1 3 4 5 6 7 8 9 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h anomalia     PRUH                      20                  20   0.837   0.178   0.084 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min    cruda     PRUH                      20                  20   0.858   0.225   0.088 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min anomalia     PRUH                      20                  20   0.707   0.177   0.112 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h    cruda     PRUH                      20                  20   0.851  -0.011  -0.110 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h anomalia     PRUH                      20                  20   0.715   0.149   0.094 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo      15min    cruda     PRUH                      20                  20   0.738   0.158   0.088 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo      15min anomalia     PRUH                      20                  20   0.686   0.138   0.087 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo         1h    cruda     PRUH                      18                   6   0.714   0.109   0.040      1 2 3 4 5 6 8 9 10 12 13 14 15 16 17 18 19 20
   hF2      todo         1h anomalia     PRUH                      20                  20   0.656   0.135   0.087 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado      15min    cruda     PRUH                      17                  14   0.666   0.124   0.068          1 2 3 4 5 6 7 8 9 10 11 12 13 14 17 18 20
   hF2 observado      15min anomalia     PRUH                      20                  20   0.578   0.081   0.051 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado         1h    cruda     PRUH                      18                   3   0.602   0.058   0.004      1 2 3 5 6 7 8 9 10 11 12 14 15 16 17 18 19 20
   hF2 observado         1h anomalia     PRUH                      20                  20   0.464   0.036   0.031 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo      15min    cruda     EGLI                      18                   8   0.905   0.162   0.045      1 2 3 4 5 6 7 8 11 12 13 14 15 16 17 18 19 20
  hmF2      todo      15min anomalia     EGLI                      20                  20   0.836   0.161   0.091 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h    cruda     EGLI                      19                   2   0.863  -0.089  -0.059   1 2 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2      todo         1h anomalia     EGLI                      20                  20   0.805   0.046   0.074 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min    cruda     EGLI                      19                   8   0.891   0.165   0.044   1 2 3 4 5 6 7 8 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado      15min anomalia     EGLI                      20                  20   0.781   0.146   0.085 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h    cruda     EGLI                      20                  20   0.850  -0.093  -0.070 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
  hmF2 observado         1h anomalia     EGLI                      20                  20   0.742   0.042   0.094 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo      15min    cruda     EGLI                      19                  16   0.794   0.164   0.061    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 18 19 20
   hF2      todo      15min anomalia     EGLI                      20                  20   0.745   0.150   0.066 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo         1h    cruda     EGLI                      16                   4   0.746   0.022   0.026         1 2 3 4 9 10 11 12 13 14 15 16 17 18 19 20
   hF2      todo         1h anomalia     EGLI                      20                  20   0.693   0.045   0.056 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
   hF2 observado      15min    cruda     EGLI                      16                  14   0.743   0.146   0.052             1 2 3 4 5 6 7 8 9 10 11 12 13 14 17 20
   hF2 observado      15min anomalia     EGLI                      18                  16   0.664   0.114   0.046       1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 18 19
   hF2 observado         1h    cruda     EGLI                      17                   1   0.676  -0.001   0.006         1 3 4 5 6 7 8 9 10 11 12 15 16 17 18 19 20
   hF2 observado         1h anomalia     EGLI                      20                  20   0.565  -0.009   0.027 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
```
