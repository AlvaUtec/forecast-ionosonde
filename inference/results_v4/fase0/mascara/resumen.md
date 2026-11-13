# Cierre de Fase 0, punto 2: máscara corregida

Alineación a la medición más cercana (±7.5 min), máscara por variable, interpolación solo en huecos de longitud total <= 12. Conteos sobre el índice de los chunks actuales.

## Fidelidad de la reconstrucción del preprocesamiento actual

```
station  pasos_chunks  pct_en_rejilla  pct_cortados_en_reconstruccion  concordancia_is_missing  falsos_pos  falsos_neg
   MILL        822791           100.0                             0.0                    100.0           0           0
   JICA        686302           100.0                             0.0                    100.0           0           0
   GRAH        806847           100.0                             0.0                    100.0           0           0
   PRUH        693913           100.0                             0.0                    100.0           0           0
   EGLI        515381           100.0                             0.0                    100.0           0           0
```

Si la concordancia de is_missing es ~100 %, la descripción de los defectos es exacta y las máscaras derivadas son fieles.

## Pasos válidos hoy frente a la máscara corregida (targets)

```
station variable  validos_hoy  obs_hoy  spline_corto_hoy  spline_prefijo_sin_bandera  obs_corregido  recuperado_fuera_de_rejilla  recuperado_fila_descartada  interp_corregido  validos_corregido  cambio_validos_pct  cambio_obs_pct  obs_fuera_de_chunks
   MILL     foF2       798092   687363            102185                        8544         754335                        38299                       28673             42091             796426              -0.209           9.743                 1885
   MILL      hF2       798092   687363            102185                        8544         754133                        38263                       28507             42261             796394              -0.213           9.714                 1885
   MILL     hmF2       798092   687363            102185                        8544         734197                        46287                         547             61818             796015              -0.260           6.814                 1874
   JICA     foF2       620895   480033            111510                       29352         528462                        27081                       21348             73969             602431              -2.974          10.089                 5407
   JICA      hF2       620895   480033            111510                       29352         528462                        27081                       21348             73965             602427              -2.974          10.089                 5407
   JICA     hmF2       620895   480033            111510                       29352         507914                        27867                          14             92900             600814              -3.234           5.808                 5224
   GRAH     foF2       767869   583087            160638                       24144         641058                        43564                       14407            133969             775027               0.932           9.942                  720
   GRAH      hF2       767869   583087            160638                       24144         641042                        43564                       14391            133985             775027               0.932           9.939                  720
   GRAH     hmF2       767869   583087            160638                       24144         627082                        43982                          13            147766             774848               0.909           7.545                  715
   PRUH     foF2       674820   619756             51596                        3468         646401                         2863                       23782             27044             673445              -0.204           4.299                36780
   PRUH      hF2       674820   619756             51596                        3468         646416                         2863                       23797             27029             673445              -0.204           4.302                36780
   PRUH     hmF2       674820   619756             51596                        3468         625690                         5924                          10             47255             672945              -0.278           0.957                34468
   EGLI     foF2       502327   441144             55303                        5880         464981                          871                       22966             31837             496818              -1.097           5.403               171050
   EGLI      hF2       502327   441144             55303                        5880         464990                          871                       22975             31828             496818              -1.097           5.405               171050
   EGLI     hmF2       502327   441144             55303                        5880         442017                          864                           9             54623             496640              -1.132           0.198               167513
```

## Ventanas de entrenamiento (contexto 288, horizonte 24, <= 2022)

`pct_origen_tras_interpolado` = orígenes cuyo último paso de contexto es interpolado: la interpolación usa el valor que viene después del hueco, que puede estar dentro del horizonte (fuga).

```
station target   mascara  ventanas_train  pct_horizonte_todo_valido  pct_targets_validos  pct_origen_tras_interpolado
   MILL   foF2       hoy          715948                      95.03                97.02                       13.688
   MILL   foF2 corregido          715948                      95.51                96.86                        5.360
   MILL    hF2       hoy          715948                      95.03                97.02                       13.688
   MILL    hF2 corregido          715948                      95.51                96.86                        5.383
   MILL   hmF2       hoy          715948                      95.03                97.02                       13.688
   MILL   hmF2 corregido          715948                      95.43                96.82                        7.057
   JICA   foF2       hoy          661648                      82.33                90.34                       20.756
   JICA   foF2 corregido          661648                      80.97                87.64                       10.980
   JICA    hF2       hoy          661648                      82.33                90.34                       20.756
   JICA    hF2 corregido          661648                      80.97                87.64                       10.979
   JICA   hmF2       hoy          661648                      82.33                90.34                       20.756
   JICA   hmF2 corregido          661648                      80.56                87.39                       13.633
   GRAH   foF2       hoy          696468                      94.88                96.51                       19.348
   GRAH   foF2 corregido          696468                      94.27                95.76                       13.951
   GRAH    hF2       hoy          696468                      94.88                96.51                       19.348
   GRAH    hF2 corregido          696468                      94.27                95.76                       13.953
   GRAH   hmF2       hoy          696468                      94.88                96.51                       19.348
   GRAH   hmF2 corregido          696468                      94.23                95.74                       15.872
   PRUH   foF2       hoy          587330                      96.56                97.37                        8.327
   PRUH   foF2 corregido          587330                      96.51                97.21                        4.413
   PRUH    hF2       hoy          587330                      96.56                97.37                        8.327
   PRUH    hF2 corregido          587330                      96.51                97.21                        4.410
   PRUH   hmF2       hoy          587330                      96.56                97.37                        8.327
   PRUH   hmF2 corregido          587330                      96.40                97.12                        7.782
   EGLI   foF2       hoy          413388                      95.80                97.84                       11.448
   EGLI   foF2 corregido          413388                      94.88                96.80                        7.114
   EGLI    hF2       hoy          413388                      95.80                97.84                       11.448
   EGLI    hF2 corregido          413388                      94.88                96.80                        7.112
   EGLI   hmF2       hoy          413388                      95.80                97.84                       11.448
   EGLI   hmF2 corregido          413388                      94.82                96.77                       10.198
```
