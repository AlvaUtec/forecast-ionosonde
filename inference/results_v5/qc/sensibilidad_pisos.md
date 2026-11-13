# Sensibilidad del filtro de Pignalberi a sus pisos

Pisos base: {'foF2': 0.5, 'hF2': 25.0, 'hmF2': 25.0, 'yF2': 10.0, 'scaleF2': 5.0}. `sin_foF2`: se escalan solo los pisos de criterio (foF2 fijo en 0.5 MHz, del artículo); `con_foF2`: también el de foF2, como referencia. `cambio_final_pct`: cambio en las observaciones que sobreviven todo el QC respecto de los pisos base.

```
escenario  factor variable  quitados    crudo    final  max_abs_cambio_final_pct_estacion  quitado_pct  cambio_final_pct_total
 con_foF2     0.5     foF2     46980 13739783 12550923                              0.478        0.342                  -0.170
 con_foF2     0.5      hF2     84453 13739547 12505111                              0.491        0.615                  -0.247
 con_foF2     0.5     hmF2     48495 13152487 12507456                              0.303        0.369                  -0.179
 con_foF2     0.5  scaleF2     43484 12760703 12122929                              0.664        0.341                  -0.098
 con_foF2     0.5      yF2     40528 13149343 12513380                              0.414        0.308                  -0.089
 con_foF2     2.0     foF2      4631 13739783 12593272                              0.338        0.034                   0.167
 con_foF2     2.0      hF2     20213 13739547 12569351                              0.378        0.147                   0.266
 con_foF2     2.0     hmF2      4558 13152487 12551393                              0.329        0.035                   0.172
 con_foF2     2.0  scaleF2     15632 12760703 12150781                              0.312        0.123                   0.132
 con_foF2     2.0      yF2     13100 13149343 12540808                              0.242        0.100                   0.130
 sin_foF2     0.5     foF2     25646 13739783 12572257                              0.000        0.187                   0.000
 sin_foF2     0.5      hF2     84453 13739547 12505111                              0.491        0.615                  -0.247
 sin_foF2     0.5     hmF2     48495 13152487 12507456                              0.303        0.369                  -0.179
 sin_foF2     0.5  scaleF2     43484 12760703 12122929                              0.664        0.341                  -0.098
 sin_foF2     0.5      yF2     40528 13149343 12513380                              0.414        0.308                  -0.089
 sin_foF2     1.0     foF2     25646 13739783 12572257                              0.000        0.187                   0.000
 sin_foF2     1.0      hF2     53536 13739547 12536028                              0.000        0.390                   0.000
 sin_foF2     1.0     hmF2     26126 13152487 12529825                              0.000        0.199                   0.000
 sin_foF2     1.0  scaleF2     31629 12760703 12134784                              0.000        0.248                   0.000
 sin_foF2     1.0      yF2     29437 13149343 12524471                              0.000        0.224                   0.000
 sin_foF2     2.0     foF2     25646 13739783 12572257                              0.000        0.187                   0.000
 sin_foF2     2.0      hF2     20213 13739547 12569351                              0.378        0.147                   0.266
 sin_foF2     2.0     hmF2      4558 13152487 12551393                              0.329        0.035                   0.172
 sin_foF2     2.0  scaleF2     15632 12760703 12150781                              0.312        0.123                   0.132
 sin_foF2     2.0      yF2     13100 13149343 12540808                              0.242        0.100                   0.130
```

## Peores casos por estación

```
escenario  factor station variable  quita_base  quita_pignalberi  cambio_final_pct
 sin_foF2     0.5    PORT  scaleF2         573              1655            -0.664
 con_foF2     0.5    PORT  scaleF2         573              1655            -0.664
 sin_foF2     0.5    MADI      hF2         889              1823            -0.491
 con_foF2     0.5    MADI      hF2         889              1823            -0.491
 con_foF2     0.5    LOUI      hF2        1060              2245            -0.489
 sin_foF2     0.5    LOUI      hF2        1060              2245            -0.489
 con_foF2     0.5    MADI     foF2         557              1469            -0.478
 sin_foF2     0.5    MADI  scaleF2         627              1494            -0.455
 con_foF2     0.5    MADI  scaleF2         627              1494            -0.455
 con_foF2     0.5    LOUI     foF2         730              1735            -0.414
 con_foF2     0.5    MADI      yF2         556              1344            -0.414
 sin_foF2     0.5    MADI      yF2         556              1344            -0.414
 con_foF2     0.5    JICA      hF2        2164              4444            -0.394
 sin_foF2     0.5    JICA      hF2        2164              4444            -0.394
 sin_foF2     2.0    CHIL      hF2        4430              1017             0.378
```

Tiempo: 132 s.
