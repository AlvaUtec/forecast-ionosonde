# Fase 0, bloque 5: calibración de los intervalos (PICP)

Intervalo [q0.10, q0.90], nominal 80 %. Solo pasos observados. IC 95 % por bootstrap de bloques de 1 día. LIFT reporta 89.0 % para un nominal de 90 % (desvío −1.0 pp); aquí el desvío es PICP − 80.

## foF2

```
modelo         scope        periodo      n         PICP [IC]  bajo_q10  sobre_q90  bajo_q50  ancho_medio  interval_score  pct_cruzados
  Base          MILL      2024-2025  61255 72.3 [71.2, 73.3]     13.18      14.56     47.66         1.64            3.16          0.00
  Base          JICA      2024-2025  12010 65.7 [63.6, 67.6]     17.59      16.68     49.54         2.46            5.62          0.00
  Base          GRAH      2024-2025  58098 70.9 [69.7, 72.0]     12.22      16.91     45.33         1.49            3.26          0.00
  Base          PRUH      2024-2025  68462 50.6 [49.5, 51.8]     27.90      21.46     57.39         2.02            8.68          0.01
  Base          EGLI      2024-2025  57018 65.5 [64.6, 66.4]     13.10      21.37     44.95         1.71            3.51          0.00
  Base Entrenamiento      2024-2025 131363 71.1 [70.3, 71.8]     13.16      15.79     46.80         1.65            3.43          0.00
  Base     Zero-shot      2024-2025 125480 57.4 [56.5, 58.3]     21.17      21.42     51.73         1.88            6.33          0.01
  Base          PRUH todos_los_años 645783 51.6 [51.3, 51.9]     26.09      22.32     52.18         1.51            5.69          0.00
  Base          EGLI todos_los_años 464148 67.0 [66.6, 67.3]     11.73      21.29     40.19         1.46            2.95          0.00
 Helio          MILL      2024-2025  61255 70.9 [69.9, 71.9]     18.23      10.86     54.54         1.58            3.20          0.00
 Helio          JICA      2024-2025  12010 69.0 [67.0, 71.0]     19.59      11.39     55.86         2.61            5.63          0.00
 Helio          GRAH      2024-2025  58098 72.5 [71.3, 73.6]     16.88      10.65     50.52         1.48            3.20          0.00
 Helio          PRUH      2024-2025  68462 38.0 [37.2, 38.8]     35.72      26.31     57.94         1.75           12.20          0.00
 Helio          EGLI      2024-2025  57018 62.7 [61.7, 63.6]     16.07      21.28     45.26         1.72            3.88          0.00
 Helio Entrenamiento      2024-2025 131363 71.4 [70.7, 72.1]     17.76      10.82     52.88         1.63            3.42          0.00
 Helio     Zero-shot      2024-2025 125480 49.2 [48.3, 50.1]     26.79      24.02     52.18         1.73            8.42          0.00
 Helio          PRUH todos_los_años 645783 37.5 [37.2, 37.7]     34.17      28.37     53.21         1.34            8.80          0.00
 Helio          EGLI todos_los_años 464148 65.4 [65.1, 65.7]     14.94      19.64     42.82         1.43            3.11          0.00
```

Tormenta frente a calma:

```
modelo         scope  regimen      n  picp  picp_lo  picp_hi  bajo_q10  sobre_q90  ancho_medio
  Base Entrenamiento    calma 125641 71.71    70.99    72.46     12.50      15.79         1.64
  Base Entrenamiento tormenta   5722 56.64    53.29    60.02     27.60      15.76         1.93
  Base     Zero-shot    calma 120134 57.84    56.93    58.77     20.61      21.55         1.88
  Base     Zero-shot tormenta   5346 47.72    44.54    51.03     33.86      18.42         1.93
 Helio Entrenamiento    calma 125641 71.89    71.18    72.69     17.40      10.70         1.60
 Helio Entrenamiento tormenta   5722 61.22    58.14    64.42     25.53      13.25         2.15
 Helio     Zero-shot    calma 120134 49.23    48.33    50.10     26.72      24.05         1.71
 Helio     Zero-shot tormenta   5346 48.19    44.44    51.73     28.43      23.38         2.22
```

PICP por horizonte (h):

```
modelo         scope  0.25  1.0  3.0  6.0
  Base Entrenamiento  81.1 74.1 69.4 71.1
  Base     Zero-shot  78.3 58.4 56.5 55.4
 Helio Entrenamiento  84.0 74.9 69.7 69.6
 Helio     Zero-shot  78.5 53.0 45.0 44.0
```

## hmF2

```
modelo         scope        periodo      n         PICP [IC]  bajo_q10  sobre_q90  bajo_q50  ancho_medio  interval_score  pct_cruzados
  Base          MILL      2024-2025  61255 78.1 [77.3, 78.8]     10.90      10.99     52.25        62.21          116.39           0.0
  Base          JICA      2024-2025  12010 76.5 [75.0, 77.8]     14.00       9.53     53.21        84.56          140.20           0.0
  Base          GRAH      2024-2025  58098 71.2 [70.2, 72.3]     11.86      16.89     45.47        53.07          119.06           0.0
  Base          PRUH      2024-2025  68462 57.5 [56.9, 58.2]     21.15      21.30     52.96        64.51          179.57           0.0
  Base          EGLI      2024-2025  57018 69.6 [68.7, 70.4]     16.23      14.15     56.64        54.65          122.88           0.0
  Base Entrenamiento      2024-2025 131363 74.9 [74.3, 75.5]     11.61      13.47     49.34        60.21          119.75           0.0
  Base     Zero-shot      2024-2025 125480 63.0 [62.3, 63.7]     18.92      18.05     54.63        60.03          153.81           0.0
  Base          PRUH todos_los_años 645783 53.1 [52.9, 53.3]     26.19      20.72     53.07        60.67          185.24           0.0
  Base          EGLI todos_los_años 464148 70.6 [70.4, 70.9]     15.15      14.21     51.51        51.65          108.61           0.0
 Helio          MILL      2024-2025  61255 84.0 [83.3, 84.7]      6.79       9.19     50.88        72.21          111.83           0.0
 Helio          JICA      2024-2025  12010 74.3 [72.7, 75.6]     11.13      14.61     45.31        82.54          149.62           0.0
 Helio          GRAH      2024-2025  58098 76.6 [75.7, 77.5]     11.13      12.25     53.44        59.15          108.75           0.0
 Helio          PRUH      2024-2025  68462 72.2 [71.5, 72.9]     11.10      16.67     53.18        73.45          145.24           0.0
 Helio          EGLI      2024-2025  57018 82.2 [81.4, 83.0]      6.47      11.30     49.52        70.54          110.77           0.0
 Helio Entrenamiento      2024-2025 131363 79.9 [79.3, 80.4]      9.11      11.04     51.50        67.38          113.92           0.0
 Helio     Zero-shot      2024-2025 125480 76.8 [76.2, 77.4]      9.00      14.23     51.52        72.13          129.58           0.0
 Helio          PRUH todos_los_años 645783 67.5 [67.3, 67.7]     15.57      16.94     54.26        65.74          141.30           0.0
 Helio          EGLI todos_los_años 464148 77.4 [77.2, 77.7]      8.79      13.79     49.85        58.34          102.72           0.0
```

Tormenta frente a calma:

```
modelo         scope  regimen      n  picp  picp_lo  picp_hi  bajo_q10  sobre_q90  ancho_medio
  Base Entrenamiento    calma 125641 75.63    75.02    76.20     11.62      12.75        59.57
  Base Entrenamiento tormenta   5722 59.40    56.36    62.31     11.34      29.26        74.26
  Base     Zero-shot    calma 120134 63.56    62.87    64.24     18.93      17.52        59.59
  Base     Zero-shot tormenta   5346 51.25    48.38    54.08     18.69      30.06        69.98
 Helio Entrenamiento    calma 125641 80.45    79.93    80.97      8.99      10.56        66.53
 Helio Entrenamiento tormenta   5722 66.74    63.94    69.40     11.73      21.53        85.98
 Helio     Zero-shot    calma 120134 77.37    76.84    77.91      8.87      13.76        71.40
 Helio     Zero-shot tormenta   5346 63.41    60.32    66.70     11.84      24.75        88.32
```

PICP por horizonte (h):

```
modelo         scope  0.25  1.0  3.0  6.0
  Base Entrenamiento  83.3 76.5 74.9 74.1
  Base     Zero-shot  77.3 64.9 63.4 55.8
 Helio Entrenamiento  83.7 79.1 79.6 79.9
 Helio     Zero-shot  83.7 78.5 79.8 67.4
```

## h'F2

```
modelo         scope        periodo      n         PICP [IC]  bajo_q10  sobre_q90  bajo_q50  ancho_medio  interval_score  pct_cruzados
  Base          MILL      2024-2025  61255 75.6 [74.9, 76.4]     11.04      13.31     56.30        66.58          144.82          0.09
  Base          JICA      2024-2025  12010 74.7 [72.9, 76.4]     11.06      14.29     54.40        74.14          133.94          0.03
  Base          GRAH      2024-2025  58098 69.4 [68.4, 70.5]     13.59      16.96     50.50        59.06          146.51          0.00
  Base          PRUH      2024-2025  68462 71.4 [70.6, 72.1]      9.32      19.28     40.91        75.15          186.06          0.00
  Base          EGLI      2024-2025  57018 70.9 [70.1, 71.6]     11.27      17.84     52.25        63.37          136.93          0.39
  Base Entrenamiento      2024-2025 131363 72.8 [72.2, 73.4]     12.17      15.01     53.56        63.95          144.58          0.04
  Base     Zero-shot      2024-2025 125480 71.2 [70.6, 71.7]     10.21      18.63     46.06        69.80          163.74          0.18
  Base          PRUH todos_los_años 645783 72.1 [71.9, 72.3]     10.31      17.58     44.13        76.08          177.81          0.01
  Base          EGLI todos_los_años 464148 70.8 [70.5, 71.0]     13.82      15.43     55.97        71.18          149.58          0.33
 Helio          MILL      2024-2025  61255 81.5 [80.9, 82.1]      9.02       9.47     46.88        75.31          139.16          0.00
 Helio          JICA      2024-2025  12010 82.5 [81.2, 83.8]      8.74       8.74     51.19        83.53          124.80          0.00
 Helio          GRAH      2024-2025  58098 76.8 [75.9, 77.9]     11.71      11.45     47.85        66.83          143.81          0.01
 Helio          PRUH      2024-2025  68462 70.2 [69.5, 70.9]     16.30      13.53     45.65        87.55          197.74          0.00
 Helio          EGLI      2024-2025  57018 77.6 [76.8, 78.4]     12.36      10.04     47.81        75.06          135.58          0.00
 Helio Entrenamiento      2024-2025 131363 79.5 [79.0, 80.1]     10.18      10.28     47.70        72.31          139.90          0.00
 Helio     Zero-shot      2024-2025 125480 73.5 [73.0, 74.1]     14.51      11.95     46.63        81.88          169.50          0.00
 Helio          PRUH todos_los_años 645783 70.9 [70.7, 71.1]     17.41      11.72     47.75        85.17          185.25          0.00
 Helio          EGLI todos_los_años 464148 76.8 [76.6, 77.1]     13.39       9.77     50.77        82.47          147.07          0.00
```

Tormenta frente a calma:

```
modelo         scope  regimen      n  picp  picp_lo  picp_hi  bajo_q10  sobre_q90  ancho_medio
  Base Entrenamiento    calma 125641 73.45    72.77    74.04     12.23      14.32        63.24
  Base Entrenamiento tormenta   5722 58.88    56.09    61.84     10.96      30.16        79.37
  Base     Zero-shot    calma 120134 71.75    71.20    72.27     10.24      18.00        69.06
  Base     Zero-shot tormenta   5346 57.91    54.97    60.68      9.43      32.66        86.55
 Helio Entrenamiento    calma 125641 79.89    79.35    80.45     10.19       9.92        71.17
 Helio Entrenamiento tormenta   5722 71.81    68.86    74.68     10.03      18.16        97.43
 Helio     Zero-shot    calma 120134 73.83    73.31    74.40     14.59      11.58        80.52
 Helio     Zero-shot tormenta   5346 67.27    64.25    70.06     12.59      20.15       112.44
```

PICP por horizonte (h):

```
modelo         scope  0.25  1.0  3.0  6.0
  Base Entrenamiento  74.6 71.7 73.2 73.2
  Base     Zero-shot  75.2 71.2 71.6 68.9
 Helio Entrenamiento  87.0 80.6 79.3 78.0
 Helio     Zero-shot  83.3 77.1 74.0 67.8
```
