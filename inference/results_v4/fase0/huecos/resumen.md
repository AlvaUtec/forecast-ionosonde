# Fase 0, bloque 1: auditoría de huecos (TFT_Chunks_Ready)

21 estaciones. Rachas = tramos con is_missing = 1 (forward-fill de huecos de 3 h a 1 semana). Los huecos <= 3 h se interpolaron con spline y no están marcados.

## Pasos rellenados y rachas (todos los años)

```
station  pasos  pct_rellenado  n_rachas  mediana   p90  maxima  pct_pasos_en_rachas_ge_96  pct_pasos_en_rachas_ge_288  n_<=12  n_=672  n_>672
   MILL 822791           3.00       694      9.0  64.7   670.0                       60.1                        39.5   408.0     0.0     0.0
   JICA 686302           9.53      2424      9.0  55.0   610.0                       51.2                        20.4  1467.0     0.0     0.0
   GRAH 806847           4.83      1983      8.0  36.8   671.0                       39.6                        19.7  1339.0     0.0     0.0
   PRUH 693913           2.75       275     16.0 254.6   659.0                       76.2                        47.4   131.0     0.0     0.0
   EGLI 515381           2.53       471      8.0  52.0   656.0                       57.2                        27.6   299.0     0.0     0.0
   ASCE 337825           6.00       938     12.5  32.0   504.0                       19.9                        10.2   469.0     0.0     0.0
   BOA_ 274382           3.71       344      7.0  80.4   577.0                       62.0                        28.8   230.0     0.0     0.0
   CACH 324806           4.19       345      5.0  85.0   583.0                       66.1                        42.5   215.0     0.0     0.0
   CHIL 553522           5.28      1176      5.0  45.0   671.0                       55.8                        29.2   811.0     0.0     0.0
   FORT 515965           5.82      1512      7.0  37.0   567.0                       33.1                        18.2   963.0     0.0     0.0
   GUAM 358583           2.99       540      8.0  46.2   665.0                       34.0                        15.0   349.0     0.0     0.0
   HERM 566669          13.27       837     56.0 219.8   601.0                       73.5                        21.3   142.0     0.0     0.0
   JEJU 542988           6.41      1073     10.0  75.8   636.0                       44.5                        19.7   584.0     0.0     0.0
   KWAJ 236775           3.24       531      6.0  34.0   300.0                       15.3                         3.9   381.0     0.0     0.0
   LEAR 308570           1.49        85     10.0 154.6   632.0                       66.0                        38.5    46.0     0.0     0.0
   LOUI 387901          30.47      1287     25.0 248.6   665.0                       81.8                        37.7   242.0     0.0     0.0
   LUAL 272782           1.75       235      7.0  42.6   600.0                       25.5                        12.6   147.0     0.0     0.0
   MADI 371240          22.57      1295      3.0 285.0   653.0                       89.0                        55.6   883.0     0.0     0.0
   MOSC   6827          42.48        84     36.0  48.7    81.0                        0.0                         0.0    14.0     0.0     0.0
   NICO 285097           5.76       183     12.0 325.8   651.0                       87.7                        55.4    92.0     0.0     0.0
   PORT 383486           9.63      1665      5.0  55.0   671.0                       38.5                        18.7  1167.0     0.0     0.0
```

Coherencia: `n_<=12` debería ser 0 (huecos cortos con spline) y `n_>672` debería ser 0 (corte a 1 semana).

## Pasos rellenados por periodo (5 estaciones del proyecto)

```
station   test  train    val
   EGLI  4.027  2.182  4.112
   GRAH 10.043  3.503 21.692
   JICA  5.521  9.643    NaN
   MILL  2.604  3.058  2.600
   PRUH  2.442  2.658  5.157
```

## Ventanas limpias por contexto (5 estaciones, periodo de entrenamiento y de prueba)

```
station periodo  contexto  n_ventanas  pct_ctx_limpio  pct_todo_limpio  pct_hor_con_relleno  pct_hor_entero_relleno  pct_medio_relleno_ctx
   EGLI   train      2016      383570           50.29            49.98                 4.27                   1.255                  2.158
   EGLI   train       672      406476           73.09            72.54                 4.22                   1.243                  2.148
   EGLI   train       288      413388           83.52            82.75                 4.20                   1.222                  2.161
   GRAH   train      2016      646356           38.99            38.72                 4.90                   2.256                  3.374
   GRAH   train       672      685332           64.98            64.21                 5.06                   2.379                  3.468
   GRAH   train       288      696468           80.18            79.05                 5.12                   2.444                  3.514
   JICA   train      2016      628816           11.84            11.66                17.41                   5.541                  9.494
   JICA   train       672      654352           31.29            30.61                17.65                   5.613                  9.605
   JICA   train       288      661648           47.76            46.33                17.67                   5.602                  9.640
   MILL   train      2016      686681           42.21            41.87                 4.63                   1.771                  2.706
   MILL   train       672      709420           68.46            67.80                 4.86                   1.884                  2.929
   MILL   train       288      715948           81.19            80.25                 4.97                   1.961                  3.012
   PRUH   train      2016      563604           65.97            65.69                 3.43                   2.163                  2.629
   PRUH   train       672      581954           83.57            83.19                 3.36                   2.108                  2.630
   PRUH   train       288      587330           90.35            89.87                 3.44                   2.161                  2.647
   EGLI    test      2016       59146           42.00            41.61                 6.26                   2.394                  3.433
   EGLI    test       672       61834           67.08            66.46                 6.16                   2.295                  3.754
   EGLI    test       288       62602           78.59            77.74                 6.67                   2.781                  3.950
   GRAH    test      2016       64281           21.45            21.33                33.71                   0.874                 10.033
   GRAH    test       672       65625           30.65            30.50                34.28                   0.879                 10.000
   GRAH    test       288       66009           33.92            33.67                34.48                   0.874                 10.033
   JICA    test      2016       12628           82.14            82.14                 5.53                   4.625                  2.747
   JICA    test       672       16660           84.87            84.44                 6.85                   5.612                  4.400
   JICA    test       288       17812           90.16            89.76                 6.41                   5.249                  5.164
   MILL    test      2016       62438           66.62            66.32                 2.56                   1.427                  2.131
   MILL    test       672       65126           84.74            84.33                 2.66                   1.437                  2.427
   MILL    test       288       65894           91.21            90.81                 3.21                   1.993                  2.618
   PRUH    test      2016       70153           36.41            36.00                 3.75                   1.534                  2.907
   PRUH    test       672       70153           67.14            66.32                 3.75                   1.534                  2.817
   PRUH    test       288       70153           83.02            81.96                 3.75                   1.534                  2.649
```

## Coste de cada política de huecos

ventanas_utiles = ventanas de entrenamiento disponibles; pct_vs_actual = respecto de hoy; pct_targets_rellenados = porcentaje de pasos del horizonte que siguen siendo relleno.

```
                                 grupo  contexto  n_ventanas_actual                                         politica  ventanas_utiles  pct_vs_actual  pct_targets_rellenados
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853               actual (pérdida puntúa rellenados)          1961853         100.00                   5.085
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853                            enmascarar la pérdida          1961853         100.00                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853          descartar si el horizonte tiene relleno          1788954          91.19                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853 descartar si contexto u horizonte tienen relleno           611167          31.15                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853             cortar en rachas > 672 pasos (168 h)          1961853         100.00                   5.085
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853              cortar en rachas > 288 pasos (72 h)          1822551          92.90                   3.657
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853               cortar en rachas > 96 pasos (24 h)          1602074          81.66                   1.971
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853               cortar en rachas > 48 pasos (12 h)          1379736          70.33                   1.173
entrenamiento (MILL+JICA+GRAH, <=2022)      2016            1961853                cortar en rachas > 24 pasos (6 h)          1197732          61.05                   0.586
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104               actual (pérdida puntúa rellenados)          2049104         100.00                   5.229
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104                            enmascarar la pérdida          2049104         100.00                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104          descartar si el horizonte tiene relleno          1864432          90.99                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104 descartar si contexto u horizonte tienen relleno          1121265          54.72                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104             cortar en rachas > 672 pasos (168 h)          2049104         100.00                   5.229
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104              cortar en rachas > 288 pasos (72 h)          1978979          96.58                   3.869
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104               cortar en rachas > 96 pasos (24 h)          1860084          90.78                   2.229
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104               cortar en rachas > 48 pasos (12 h)          1740837          84.96                   1.360
entrenamiento (MILL+JICA+GRAH, <=2022)       672            2049104                cortar en rachas > 24 pasos (6 h)          1622636          79.19                   0.764
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064               actual (pérdida puntúa rellenados)          2074064         100.00                   5.282
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064                            enmascarar la pérdida          2074064         100.00                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064          descartar si el horizonte tiene relleno          1885883          90.93                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064 descartar si contexto u horizonte tienen relleno          1431679          69.03                   0.000
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064             cortar en rachas > 672 pasos (168 h)          2074064         100.00                   5.282
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064              cortar en rachas > 288 pasos (72 h)          2026638          97.71                   3.954
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064               cortar en rachas > 96 pasos (24 h)          1947265          93.89                   2.338
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064               cortar en rachas > 48 pasos (12 h)          1876539          90.48                   1.468
entrenamiento (MILL+JICA+GRAH, <=2022)       288            2074064                cortar en rachas > 24 pasos (6 h)          1800783          86.82                   0.874
 todas (21 estaciones, todos los años)      2016            8432842               actual (pérdida puntúa rellenados)          8432842         100.00                   6.508
 todas (21 estaciones, todos los años)      2016            8432842                            enmascarar la pérdida          8432842         100.00                   0.000
 todas (21 estaciones, todos los años)      2016            8432842          descartar si el horizonte tiene relleno          7550324          89.53                   0.000
 todas (21 estaciones, todos los años)      2016            8432842 descartar si contexto u horizonte tienen relleno          3276281          38.85                   0.000
 todas (21 estaciones, todos los años)      2016            8432842             cortar en rachas > 672 pasos (168 h)          8432842         100.00                   6.508
 todas (21 estaciones, todos los años)      2016            8432842              cortar en rachas > 288 pasos (72 h)          7734552          91.72                   3.833
 todas (21 estaciones, todos los años)      2016            8432842               cortar en rachas > 96 pasos (24 h)          6915609          82.01                   2.026
 todas (21 estaciones, todos los años)      2016            8432842               cortar en rachas > 48 pasos (12 h)          6257532          74.20                   1.198
 todas (21 estaciones, todos los años)      2016            8432842                cortar en rachas > 24 pasos (6 h)          5617041          66.61                   0.486
 todas (21 estaciones, todos los años)       672            8969787               actual (pérdida puntúa rellenados)          8969787         100.00                   6.905
 todas (21 estaciones, todos los años)       672            8969787                            enmascarar la pérdida          8969787         100.00                   0.000
 todas (21 estaciones, todos los años)       672            8969787          descartar si el horizonte tiene relleno          7984514          89.02                   0.000
 todas (21 estaciones, todos los años)       672            8969787 descartar si contexto u horizonte tienen relleno          5255228          58.59                   0.000
 todas (21 estaciones, todos los años)       672            8969787             cortar en rachas > 672 pasos (168 h)          8969787         100.00                   6.905
 todas (21 estaciones, todos los años)       672            8969787              cortar en rachas > 288 pasos (72 h)          8520838          94.99                   4.501
 todas (21 estaciones, todos los años)       672            8969787               cortar en rachas > 96 pasos (24 h)          7976307          88.92                   2.281
 todas (21 estaciones, todos los años)       672            8969787               cortar en rachas > 48 pasos (12 h)          7591514          84.63                   1.385
 todas (21 estaciones, todos los años)       672            8969787                cortar en rachas > 24 pasos (6 h)          7164601          79.87                   0.657
 todas (21 estaciones, todos los años)       288            9126075               actual (pérdida puntúa rellenados)          9126075         100.00                   7.056
 todas (21 estaciones, todos los años)       288            9126075                            enmascarar la pérdida          9126075         100.00                   0.000
 todas (21 estaciones, todos los años)       288            9126075          descartar si el horizonte tiene relleno          8106410          88.83                   0.000
 todas (21 estaciones, todos los años)       288            9126075 descartar si contexto u horizonte tienen relleno          6356626          69.65                   0.000
 todas (21 estaciones, todos los años)       288            9126075             cortar en rachas > 672 pasos (168 h)          9126075         100.00                   7.056
 todas (21 estaciones, todos los años)       288            9126075              cortar en rachas > 288 pasos (72 h)          8789233          96.31                   4.800
 todas (21 estaciones, todos los años)       288            9126075               cortar en rachas > 96 pasos (24 h)          8359006          91.59                   2.439
 todas (21 estaciones, todos los años)       288            9126075               cortar en rachas > 48 pasos (12 h)          8101848          88.78                   1.505
 todas (21 estaciones, todos los años)       288            9126075                cortar en rachas > 24 pasos (6 h)          7802066          85.49                   0.771
```

## Rachas planas ocultas (is_missing = 0 y valor constante >= 8 pasos)

```
station  pasos_observados  pct_planos_ocultos_foF2  pct_planos_ocultos_hmF2  pct_planos_ocultos_hF2
   MILL            798092                    0.089                      0.0                   0.001
   JICA            620895                    0.016                      0.0                   0.007
   GRAH            767869                    0.001                      0.0                   0.000
   PRUH            674820                    0.010                      0.0                   0.000
   EGLI            502327                    0.002                      0.0                   0.003
```
