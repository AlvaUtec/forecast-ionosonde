# Fase 0, bloque 4a: estacionariedad (ADF y KPSS)

Segmentos horarios de 30–90 días con solo pasos observados (huecos <= 3 h interpolados para el test). Porcentaje de segmentos en cada clase. ADF rechaza = no hay raíz unitaria; KPSS rechaza = no es estacionaria en nivel. Con 720–2160 horas por segmento el KPSS tiene mucha potencia: "ambos rechazan" indica en general una serie sin raíz unitaria pero con memoria larga o cambios de nivel.

## Agregado sobre estaciones

```
variable           version periodo  ambos_rechazan  estacionaria  no_concluyente  raiz_unitaria
F10.7obs             cruda    test            28.6          14.3             0.0           57.1
F10.7obs             cruda   train            17.8           7.8             5.6           68.9
F10.7obs sin_tendencia_81d    test            14.3          28.6             0.0           57.1
F10.7obs sin_tendencia_81d   train            11.1          16.7             3.3           68.9
      Kp             cruda    test            42.9          57.1             0.0            0.0
      Kp             cruda   train            26.7          73.3             0.0            0.0
    foF2     anom_completa    test            46.9          31.2             3.1           18.8
    foF2     anom_completa   train            49.6          25.9             7.0           17.5
    foF2      anom_meshora    test            37.5          34.4             6.2           21.9
    foF2      anom_meshora   train            45.8          33.4             5.7           15.1
    foF2             cruda    test            28.1          34.4            15.6           21.9
    foF2             cruda   train            31.8          15.4            16.4           36.4
     hF2     anom_completa    test            46.9          40.6             0.0           12.5
     hF2     anom_completa   train            45.0          43.7             4.0            7.3
     hF2      anom_meshora    test            43.8          46.9             0.0            9.4
     hF2      anom_meshora   train            42.6          47.2             3.0            7.3
     hF2             cruda    test            34.4          37.5            15.6           12.5
     hF2             cruda   train            36.9          42.0             9.7           11.3
    hmF2     anom_completa    test            28.1          59.4             9.4            3.1
    hmF2     anom_completa   train            37.2          51.8             4.6            6.5
    hmF2      anom_meshora    test            53.1          37.5             3.1            6.2
    hmF2      anom_meshora   train            49.9          38.0             3.2            8.9
    hmF2             cruda    test            34.4          21.9            21.9           21.9
    hmF2             cruda   train            33.7          31.0            13.5           21.8
```

## Por estación

```
variable           version periodo station  n_segmentos  adf_rechaza  kpss_rechaza  adf_p_mediana  kpss_p_mediana  ambos_rechazan  estacionaria  no_concluyente  raiz_unitaria
F10.7obs             cruda    test  global            7         42.9          85.7          0.215           0.010            28.6          14.3             0.0           57.1
F10.7obs             cruda   train  global           90         25.6          86.7          0.126           0.010            17.8           7.8             5.6           68.9
F10.7obs sin_tendencia_81d    test  global            7         42.9          71.4          0.133           0.010            14.3          28.6             0.0           57.1
F10.7obs sin_tendencia_81d   train  global           90         27.8          80.0          0.142           0.010            11.1          16.7             3.3           68.9
      Kp             cruda    test  global            7        100.0          42.9          0.000           0.081            42.9          57.1             0.0            0.0
      Kp             cruda   train  global           90        100.0          26.7          0.000           0.100            26.7          73.3             0.0            0.0
    foF2     anom_completa    test    EGLI            9         77.8          55.6          0.003           0.038            44.4          33.3            11.1           11.1
    foF2     anom_completa    test    GRAH            5        100.0          60.0          0.005           0.015            60.0          40.0             0.0            0.0
    foF2     anom_completa    test    JICA            2         50.0         100.0          0.034           0.021            50.0           0.0             0.0           50.0
    foF2     anom_completa    test    MILL            7        100.0          71.4          0.002           0.010            71.4          28.6             0.0            0.0
    foF2     anom_completa    test    PRUH            9         55.6          66.7          0.029           0.046            22.2          33.3             0.0           44.4
    foF2     anom_completa   train    EGLI           53         75.5          66.0          0.007           0.013            45.3          30.2             3.8           20.8
    foF2     anom_completa   train    GRAH           81         67.9          69.1          0.016           0.018            43.2          24.7             6.2           25.9
    foF2     anom_completa   train    JICA           68         79.4          57.4          0.005           0.028            45.6          33.8             8.8           11.8
    foF2     anom_completa   train    MILL           95         73.7          69.5          0.011           0.010            51.6          22.1             8.4           17.9
    foF2     anom_completa   train    PRUH           74         82.4          71.6          0.013           0.010            60.8          21.6             6.8           10.8
    foF2      anom_meshora    test    EGLI            9         66.7          66.7          0.004           0.020            33.3          33.3             0.0           33.3
    foF2      anom_meshora    test    GRAH            5         60.0         100.0          0.030           0.010            60.0           0.0             0.0           40.0
    foF2      anom_meshora    test    JICA            2        100.0           0.0          0.000           0.100             0.0         100.0             0.0            0.0
    foF2      anom_meshora    test    MILL            7         85.7          57.1          0.000           0.046            57.1          28.6            14.3            0.0
    foF2      anom_meshora    test    PRUH            9         66.7          44.4          0.040           0.053            22.2          44.4            11.1           22.2
    foF2      anom_meshora   train    EGLI           53         84.9          73.6          0.011           0.010            62.3          22.6             3.8           11.3
    foF2      anom_meshora   train    GRAH           81         60.5          59.3          0.027           0.022            29.6          30.9             9.9           29.6
    foF2      anom_meshora   train    JICA           68         89.7          48.5          0.001           0.065            44.1          45.6             5.9            4.4
    foF2      anom_meshora   train    MILL           95         82.1          64.2          0.003           0.014            50.5          31.6             4.2           13.7
    foF2      anom_meshora   train    PRUH           74         82.4          60.8          0.002           0.010            47.3          35.1             4.1           13.5
    foF2             cruda    test    EGLI            9         66.7          44.4          0.006           0.095            44.4          22.2            33.3            0.0
    foF2             cruda    test    GRAH            5         60.0          60.0          0.006           0.010            20.0          40.0             0.0           40.0
    foF2             cruda    test    JICA            2        100.0          50.0          0.031           0.055            50.0          50.0             0.0            0.0
    foF2             cruda    test    MILL            7         71.4          71.4          0.001           0.020            42.9          28.6             0.0           28.6
    foF2             cruda    test    PRUH            9         44.4          33.3          0.095           0.089             0.0          44.4            22.2           33.3
    foF2             cruda   train    EGLI           53         56.6          79.2          0.043           0.010            45.3          11.3             9.4           34.0
    foF2             cruda   train    GRAH           81         38.3          63.0          0.078           0.010            21.0          17.3            19.8           42.0
    foF2             cruda   train    JICA           68         22.1          61.8          0.178           0.014            10.3          11.8            26.5           51.5
    foF2             cruda   train    MILL           95         54.7          67.4          0.035           0.010            35.8          18.9            13.7           31.6
    foF2             cruda   train    PRUH           74         63.5          73.0          0.031           0.010            48.6          14.9            12.2           24.3
     hF2     anom_completa    test    EGLI            9         77.8          55.6          0.000           0.021            33.3          44.4             0.0           22.2
     hF2     anom_completa    test    GRAH            5        100.0          40.0          0.000           0.082            40.0          60.0             0.0            0.0
     hF2     anom_completa    test    JICA            2        100.0          50.0          0.017           0.059            50.0          50.0             0.0            0.0
     hF2     anom_completa    test    MILL            7         85.7          71.4          0.000           0.044            57.1          28.6             0.0           14.3
     hF2     anom_completa    test    PRUH            9         88.9          66.7          0.002           0.030            55.6          33.3             0.0           11.1
     hF2     anom_completa   train    EGLI           53         86.8          47.2          0.000           0.058            41.5          45.3             7.5            5.7
     hF2     anom_completa   train    GRAH           81         90.1          56.8          0.001           0.031            49.4          40.7             2.5            7.4
     hF2     anom_completa   train    JICA           68         83.8          52.9          0.002           0.042            42.6          41.2             5.9           10.3
     hF2     anom_completa   train    MILL           95         90.5          53.7          0.000           0.040            46.3          44.2             2.1            7.4
     hF2     anom_completa   train    PRUH           74         90.5          48.6          0.000           0.063            43.2          47.3             4.1            5.4
     hF2      anom_meshora    test    EGLI            9         77.8          55.6          0.000           0.010            33.3          44.4             0.0           22.2
     hF2      anom_meshora    test    GRAH            5        100.0          60.0          0.000           0.048            60.0          40.0             0.0            0.0
     hF2      anom_meshora    test    JICA            2        100.0           0.0          0.013           0.095             0.0         100.0             0.0            0.0
     hF2      anom_meshora    test    MILL            7         85.7          71.4          0.000           0.030            57.1          28.6             0.0           14.3
     hF2      anom_meshora    test    PRUH            9        100.0          44.4          0.002           0.088            44.4          55.6             0.0            0.0
     hF2      anom_meshora   train    EGLI           53         92.5          49.1          0.000           0.050            43.4          49.1             1.9            5.7
     hF2      anom_meshora   train    GRAH           81         86.4          58.0          0.000           0.030            46.9          39.5             2.5           11.1
     hF2      anom_meshora   train    JICA           68         83.8          50.0          0.002           0.052            39.7          44.1             5.9           10.3
     hF2      anom_meshora   train    MILL           95         93.7          51.6          0.000           0.047            46.3          47.4             1.1            5.3
     hF2      anom_meshora   train    PRUH           74         91.9          39.2          0.000           0.078            35.1          56.8             4.1            4.1
     hF2             cruda    test    EGLI            9         55.6          44.4          0.006           0.067            22.2          33.3            22.2           22.2
     hF2             cruda    test    GRAH            5        100.0          60.0          0.000           0.041            60.0          40.0             0.0            0.0
     hF2             cruda    test    JICA            2         50.0          50.0          0.411           0.055             0.0          50.0             0.0           50.0
     hF2             cruda    test    MILL            7         85.7          42.9          0.002           0.074            42.9          42.9            14.3            0.0
     hF2             cruda    test    PRUH            9         66.7          44.4          0.006           0.100            33.3          33.3            22.2           11.1
     hF2             cruda   train    EGLI           53         79.2          45.3          0.002           0.078            34.0          45.3             9.4           11.3
     hF2             cruda   train    GRAH           81         71.6          49.4          0.006           0.051            35.8          35.8            14.8           13.6
     hF2             cruda   train    JICA           68         77.9          57.4          0.012           0.025            42.6          35.3             7.4           14.7
     hF2             cruda   train    MILL           95         83.2          44.2          0.003           0.065            32.6          50.5             5.3           11.6
     hF2             cruda   train    PRUH           74         82.4          45.9          0.001           0.053            40.5          41.9            12.2            5.4
    hmF2     anom_completa    test    EGLI            9         77.8          33.3          0.003           0.100            33.3          44.4            22.2            0.0
    hmF2     anom_completa    test    GRAH            5        100.0           0.0          0.000           0.100             0.0         100.0             0.0            0.0
    hmF2     anom_completa    test    JICA            2        100.0          50.0          0.020           0.070            50.0          50.0             0.0            0.0
    hmF2     anom_completa    test    MILL            7        100.0          42.9          0.000           0.100            42.9          57.1             0.0            0.0
    hmF2     anom_completa    test    PRUH            9         77.8          33.3          0.000           0.100            22.2          55.6            11.1           11.1
    hmF2     anom_completa   train    EGLI           53         81.1          50.9          0.000           0.049            37.7          43.4             5.7           13.2
    hmF2     anom_completa   train    GRAH           81         82.7          44.4          0.001           0.085            35.8          46.9             8.6            8.6
    hmF2     anom_completa   train    JICA           68         92.6          38.2          0.001           0.081            33.8          58.8             2.9            4.4
    hmF2     anom_completa   train    MILL           95         93.7          43.2          0.000           0.089            40.0          53.7             3.2            3.2
    hmF2     anom_completa   train    PRUH           74         91.9          43.2          0.000           0.095            37.8          54.1             2.7            5.4
    hmF2      anom_meshora    test    EGLI            9         88.9          77.8          0.000           0.010            66.7          22.2             0.0           11.1
    hmF2      anom_meshora    test    GRAH            5        100.0          40.0          0.000           0.100            40.0          60.0             0.0            0.0
    hmF2      anom_meshora    test    JICA            2         50.0           0.0          0.076           0.100             0.0          50.0            50.0            0.0
    hmF2      anom_meshora    test    MILL            7        100.0          57.1          0.000           0.010            57.1          42.9             0.0            0.0
    hmF2      anom_meshora    test    PRUH            9         88.9          66.7          0.001           0.021            55.6          33.3             0.0           11.1
    hmF2      anom_meshora   train    EGLI           53         84.9          66.0          0.000           0.010            52.8          32.1             1.9           13.2
    hmF2      anom_meshora   train    GRAH           81         81.5          66.7          0.000           0.012            53.1          28.4             4.9           13.6
    hmF2      anom_meshora   train    JICA           68         88.2          42.6          0.001           0.087            35.3          52.9             4.4            7.4
    hmF2      anom_meshora   train    MILL           95         94.7          55.8          0.000           0.032            51.6          43.2             1.1            4.2
    hmF2      anom_meshora   train    PRUH           74         87.8          63.5          0.000           0.017            55.4          32.4             4.1            8.1
    hmF2             cruda    test    EGLI            9         44.4          33.3          0.109           0.100            22.2          22.2            44.4           11.1
    hmF2             cruda    test    GRAH            5         80.0          80.0          0.014           0.010            60.0          20.0             0.0           20.0
    hmF2             cruda    test    JICA            2          0.0          50.0          0.107           0.055             0.0           0.0            50.0           50.0
    hmF2             cruda    test    MILL            7         71.4          71.4          0.010           0.010            42.9          28.6             0.0           28.6
    hmF2             cruda    test    PRUH            9         55.6          55.6          0.021           0.020            33.3          22.2            22.2           22.2
    hmF2             cruda   train    EGLI           53         58.5          60.4          0.023           0.010            39.6          18.9            20.8           20.8
    hmF2             cruda   train    GRAH           81         56.8          61.7          0.032           0.015            27.2          29.6             8.6           34.6
    hmF2             cruda   train    JICA           68         70.6          42.6          0.015           0.068            25.0          45.6            11.8           17.6
    hmF2             cruda   train    MILL           95         66.3          51.6          0.017           0.047            34.7          31.6            16.8           16.8
    hmF2             cruda   train    PRUH           74         70.3          62.2          0.013           0.013            43.2          27.0            10.8           18.9
```
