# Cierre de Fase 0, punto 2: máscara corregida

Alineación a la medición más cercana (±7.5 min), máscara por variable, interpolación solo en huecos de longitud total <= 12. Conteos sobre el índice de los chunks actuales.

## Fidelidad de la reconstrucción del preprocesamiento actual

```
station  pasos_chunks  pct_en_rejilla  pct_cortados_en_reconstruccion  concordancia_is_missing  falsos_pos  falsos_neg
   ASCE        337825           100.0                             0.0                    100.0           0           0
   BOA_        274382           100.0                             0.0                    100.0           0           0
   CACH        324806           100.0                             0.0                    100.0           0           0
   CHIL        553522           100.0                             0.0                    100.0           0           0
   FORT        515965           100.0                             0.0                    100.0           0           0
   GUAM        358583           100.0                             0.0                    100.0           0           0
   HERM        566669           100.0                             0.0                    100.0           0           0
   JEJU        542988           100.0                             0.0                    100.0           0           0
   KWAJ        236775           100.0                             0.0                    100.0           0           0
   LEAR        308570           100.0                             0.0                    100.0           0           0
   LOUI        387901           100.0                             0.0                    100.0           0           0
   LUAL        272782           100.0                             0.0                    100.0           0           0
   MADI        371240           100.0                             0.0                    100.0           0           0
   MOSC          6827           100.0                             0.0                    100.0           0           0
   NICO        285097           100.0                             0.0                    100.0           0           0
   PORT        383486           100.0                             0.0                    100.0           0           0
```

Si la concordancia de is_missing es ~100 %, la descripción de los defectos es exacta y las máscaras derivadas son fieles.

## Pasos válidos hoy frente a la máscara corregida (targets)

```
station variable  validos_hoy  obs_hoy  spline_corto_hoy  spline_prefijo_sin_bandera  obs_corregido  recuperado_fuera_de_rejilla  recuperado_fila_descartada  interp_corregido  validos_corregido  cambio_validos_pct  cambio_obs_pct  obs_fuera_de_chunks
   ASCE     foF2       317545   268687             37374                       11484         293906                        12581                       12638             26625             320531               0.940           9.386               225325
   ASCE      hF2       317545   268687             37374                       11484         293912                        12581                       12644             26619             320531               0.940           9.388               225324
   ASCE     hmF2       317545   268687             37374                       11484         280867                        12169                          11             39293             320160               0.824           4.533               209794
   BOA_     foF2       264196   120706            139158                        4332         252121                       126784                        4631             10815             262936              -0.477         108.872                 4396
   BOA_      hF2       264196   120706            139158                        4332         252121                       126784                        4631             10815             262936              -0.477         108.872                 4396
   BOA_     hmF2       264196   120706            139158                        4332         246299                       125587                           6             16502             262801              -0.528         104.049                 4285
   CACH     foF2       311189   143058            163835                        4296         297549                       150121                        4370             12117             309666              -0.489         107.992               152653
   CACH      hF2       311189   143058            163835                        4296         297551                       150121                        4372             12115             309666              -0.489         107.993               152653
   CACH     hmF2       311189   143058            163835                        4296         292053                       148993                           2             17600             309653              -0.494         104.150               143726
   CHIL     foF2       524318   219637            290365                       14316         487880                       258995                        9248             43769             531649               1.398         122.130               142755
   CHIL      hF2       524318   219637            290365                       14316         487898                       258995                        9266             43784             531682               1.404         122.138               142754
   CHIL     hmF2       524318   219637            290365                       14316         479806                       256735                        3434             51585             531391               1.349         118.454               140513
   FORT     foF2       485959   210065            257510                       18384         460034                       235737                       14232             23702             483736              -0.457         118.996                 2624
   FORT      hF2       485959   210065            257510                       18384         460032                       235736                       14231             23688             483720              -0.461         118.995                 2624
   FORT     hmF2       485959   210065            257510                       18384         440746                       230679                           2             42475             483221              -0.563         109.814                 2592
   GUAM     foF2       347851   293700             47527                        6624         301192                            6                        7486             40194             341386              -1.859           2.551                    4
   GUAM      hF2       347851   293700             47527                        6624         301196                            6                        7490             40190             341386              -1.859           2.552                    4
   GUAM     hmF2       347851   293700             47527                        6624         293726                            6                          20             47501             341227              -1.904           0.009                    1
   HERM     foF2       491456   458956             22336                       10164         479663                         9995                       10712             18791             498454               1.424           4.512                 9473
   HERM      hF2       491456   458956             22336                       10164         479663                         9993                       10714             18791             498454               1.424           4.512                 9473
   HERM     hmF2       491456   458956             22336                       10164         470489                        11526                           7             27864             498353               1.403           2.513                 9028
   JEJU     foF2       508197   397317             97848                       13032         440066                          145                       42604             58233             498299              -1.948          10.759                 1418
   JEJU      hF2       508197   397317             97848                       13032         440068                          145                       42606             58231             498299              -1.948          10.760                 1418
   JEJU     hmF2       508197   397317             97848                       13032         397499                          137                          45             97832             495331              -2.532           0.046                 1295
   KWAJ     foF2       229096   170337             52327                        6432         211017                        26303                       14377             16197             227214              -0.821          23.882                10899
   KWAJ      hF2       229096   170337             52327                        6432         211028                        26294                       14397             16186             227214              -0.821          23.889                10899
   KWAJ     hmF2       229096   170337             52327                        6432         206580                        36228                          15             19695             226275              -1.231          21.277                10877
   LEAR     foF2       303961   276101             26672                        1188         283410                           12                        7297             19400             302810              -0.379           2.647               180032
   LEAR      hF2       303961   276101             26672                        1188         283410                           12                        7297             19400             302810              -0.379           2.647               180032
   LEAR     hmF2       303961   276101             26672                        1188         276118                           12                           5             26670             302788              -0.386           0.006               173479
   LOUI     foF2       269725   197213             56528                       15984         241410                        36145                        8052             89233             330643              22.585          22.411                15082
   LOUI      hF2       269725   197213             56528                       15984         241411                        36146                        8052             89232             330643              22.585          22.411                15082
   LOUI     hmF2       269725   197213             56528                       15984         231588                        34373                           2             98377             329965              22.334          17.430                14649
   LUAL     foF2       268015   234721             30402                        2892         249281                            4                       14556             16031             265312              -1.009           6.203                 1113
   LUAL      hF2       268015   234721             30402                        2892         249284                            4                       14559             16028             265312              -1.009           6.204                 1113
   LUAL     hmF2       268015   234721             30402                        2892         234737                            4                          12             30386             265123              -1.079           0.007                 1113
   MADI     foF2       287446   167083            104271                       16092         202331                        28437                        6811            116528             318859              10.928          21.096                 3634
   MADI      hF2       287446   167083            104271                       16092         202327                        28434                        6810            116532             318859              10.928          21.094                 3634
   MADI     hmF2       287446   167083            104271                       16092         194713                        27630                           0            123952             318665              10.861          16.537                 3541
   MOSC     foF2         3927     2584               311                        1032           5623                         3039                           0               813               6436              63.891         117.608               382799
   MOSC      hF2         3927     2584               311                        1032           5623                         3039                           0               813               6436              63.891         117.608               382801
   MOSC     hmF2         3927     2584               311                        1032           5623                         3039                           0               813               6436              63.891         117.608               382691
   NICO     foF2       268690   234469             31773                        2448         257574                         9670                       13435              9738             267312              -0.513           9.854                68462
   NICO      hF2       268690   234469             31773                        2448         257575                         9668                       13438              9737             267312              -0.513           9.855                68462
   NICO     hmF2       268690   234469             31773                        2448         251645                        17161                          15             15340             266985              -0.635           7.325                68015
   PORT     foF2       346556   116944            209332                       20280         175617                        47748                       10925            188346             363963               5.023          50.172                88365
   PORT      hF2       346556   116944            209332                       20280         175598                        47743                       10911            188365             363963               5.023          50.156                88354
   PORT     hmF2       346556   116944            209332                       20280         169624                        46220                        6460            194080             363704               4.948          45.047                85599
```

## Ventanas de entrenamiento (contexto 288, horizonte 24, <= 2022)

`pct_origen_tras_interpolado` = orígenes cuyo último paso de contexto es interpolado: la interpolación usa el valor que viene después del hueco, que puede estar dentro del horizonte (fuga).

```
station target   mascara  ventanas_train  pct_horizonte_todo_valido  pct_targets_validos  pct_origen_tras_interpolado
   ASCE   foF2       hoy          242188                      85.43                92.71                       14.613
   ASCE   foF2 corregido          242188                      89.80                94.48                        8.735
   ASCE    hF2       hoy          242188                      85.43                92.71                       14.613
   ASCE    hF2 corregido          242188                      89.80                94.48                        8.733
   ASCE   hmF2       hoy          242188                      85.43                92.71                       14.613
   ASCE   hmF2 corregido          242188                      89.65                94.39                       11.496
   BOA_   foF2       hoy          264477                      93.60                96.34                       52.298
   BOA_   foF2 corregido          264477                      94.32                95.93                        3.884
   BOA_    hF2       hoy          264477                      93.60                96.34                       52.298
   BOA_    hF2 corregido          264477                      94.32                95.93                        3.884
   BOA_   hmF2       hoy          264477                      93.60                96.34                       52.298
   BOA_   hmF2 corregido          264477                      94.23                95.89                        5.973
   CACH   foF2       hoy          222026                      92.36                95.46                       52.365
   CACH   foF2 corregido          222026                      93.33                94.95                        4.776
   CACH    hF2       hoy          222026                      92.36                95.46                       52.365
   CACH    hF2 corregido          222026                      93.33                94.95                        4.776
   CACH   hmF2       hoy          222026                      92.36                95.46                       52.365
   CACH   hmF2 corregido          222026                      93.32                94.94                        6.639
   CHIL   foF2       hoy          510032                      92.19                95.47                       54.683
   CHIL   foF2 corregido          510032                      95.57                96.63                        6.509
   CHIL    hF2       hoy          510032                      92.19                95.47                       54.683
   CHIL    hF2 corregido          510032                      95.58                96.64                        6.512
   CHIL   hmF2       hoy          510032                      92.19                95.47                       54.683
   CHIL   hmF2 corregido          510032                      95.51                96.61                        7.947
   FORT   foF2       hoy          456214                      86.92                94.04                       53.757
   FORT   foF2 corregido          456214                      88.86                93.50                        4.857
   FORT    hF2       hoy          456214                      86.92                94.04                       53.757
   FORT    hF2 corregido          456214                      88.85                93.50                        4.854
   FORT   hmF2       hoy          456214                      86.92                94.04                       53.757
   FORT   hmF2 corregido          456214                      88.66                93.40                        8.706
   GUAM   foF2       hoy          326204                      93.45                97.05                       15.701
   GUAM   foF2 corregido          326204                      91.71                95.16                       11.956
   GUAM    hF2       hoy          326204                      93.45                97.05                       15.701
   GUAM    hF2 corregido          326204                      91.71                95.16                       11.955
   GUAM   hmF2       hoy          326204                      93.45                97.05                       15.701
   GUAM   hmF2 corregido          326204                      91.64                95.12                       13.778
   HERM   foF2       hoy          458055                      97.19                97.81                        4.630
   HERM   foF2 corregido          458055                      97.24                97.70                        1.193
   HERM    hF2       hoy          458055                      97.19                97.81                        4.630
   HERM    hF2 corregido          458055                      97.24                97.70                        1.193
   HERM   hmF2       hoy          458055                      97.19                97.81                        4.630
   HERM   hmF2 corregido          458055                      97.24                97.70                        3.172
   JEJU   foF2       hoy          451681                      87.64                92.44                       22.144
   JEJU   foF2 corregido          451681                      86.76                90.32                       12.220
   JEJU    hF2       hoy          451681                      87.64                92.44                       22.144
   JEJU    hF2 corregido          451681                      86.76                90.32                       12.219
   JEJU   hmF2       hoy          451681                      87.64                92.44                       22.144
   JEJU   hmF2 corregido          451681                      85.89                89.69                       19.367
   KWAJ   foF2       hoy          234909                      91.90                96.77                       24.798
   KWAJ   foF2 corregido          234909                      93.33                96.00                        6.846
   KWAJ    hF2       hoy          234909                      91.90                96.77                       24.798
   KWAJ    hF2 corregido          234909                      93.33                96.00                        6.841
   KWAJ   hmF2       hoy          234909                      91.90                96.77                       24.798
   KWAJ   hmF2 corregido          234909                      92.58                95.60                        8.333
   LEAR   foF2       hoy          261673                      97.82                98.40                        9.115
   LEAR   foF2 corregido          261673                      97.49                98.09                        7.026
   LEAR    hF2       hoy          261673                      97.82                98.40                        9.115
   LEAR    hF2 corregido          261673                      97.49                98.09                        7.026
   LEAR   hmF2       hoy          261673                      97.82                98.40                        9.115
   LEAR   hmF2 corregido          261673                      97.48                98.09                        8.808
   LOUI   foF2       hoy          369607                      63.07                70.08                       18.261
   LOUI   foF2 corregido          369607                      82.29                86.23                       22.941
   LOUI    hF2       hoy          369607                      63.07                70.08                       18.261
   LOUI    hF2 corregido          369607                      82.29                86.23                       22.940
   LOUI   hmF2       hoy          369607                      63.07                70.08                       18.261
   LOUI   hmF2 corregido          369607                      82.05                86.05                       25.369
   LUAL   foF2       hoy          177087                      95.30                97.90                       13.548
   LUAL   foF2 corregido          177087                      94.25                96.57                        8.012
   LUAL    hF2       hoy          177087                      95.30                97.90                       13.548
   LUAL    hF2 corregido          177087                      94.25                96.57                        8.011
   LUAL   hmF2       hoy          177087                      95.30                97.90                       13.548
   LUAL   hmF2 corregido          177087                      94.07                96.47                       12.119
   MADI   foF2       hoy          356623                      69.76                77.12                       31.934
   MADI   foF2 corregido          356623                      83.16                85.87                       31.176
   MADI    hF2       hoy          356623                      69.76                77.12                       31.934
   MADI    hF2 corregido          356623                      83.16                85.87                       31.177
   MADI   hmF2       hoy          356623                      69.76                77.12                       31.934
   MADI   hmF2 corregido          356623                      83.06                85.82                       33.184
   MOSC   foF2       hoy            6205                      31.54                57.52                       19.194
   MOSC   foF2 corregido            6205                      88.27                94.72                       11.910
   MOSC    hF2       hoy            6205                      31.54                57.52                       19.194
   MOSC    hF2 corregido            6205                      88.27                94.72                       11.910
   MOSC   hmF2       hoy            6205                      31.54                57.52                       19.194
   MOSC   hmF2 corregido            6205                      88.27                94.72                       11.910
   NICO   foF2       hoy          196286                      90.66                92.60                       12.465
   NICO   foF2 corregido          196286                      90.68                92.02                        4.484
   NICO    hF2       hoy          196286                      90.66                92.60                       12.465
   NICO    hF2 corregido          196286                      90.68                92.02                        4.484
   NICO   hmF2       hoy          196286                      90.66                92.60                       12.465
   NICO   hmF2 corregido          196286                      90.33                91.85                        6.764
   PORT   foF2       hoy          375400                      81.45                90.43                       59.854
   PORT   foF2 corregido          375400                      94.27                94.99                       49.186
   PORT    hF2       hoy          375400                      81.45                90.43                       59.854
   PORT    hF2 corregido          375400                      94.27                94.99                       49.191
   PORT   hmF2       hoy          375400                      81.45                90.43                       59.854
   PORT   hmF2 corregido          375400                      94.13                94.94                       50.687
```
