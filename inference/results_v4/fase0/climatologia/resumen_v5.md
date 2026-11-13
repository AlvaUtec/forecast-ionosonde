# Cierre de Fase 0, punto 5: climatología

Máscara: corregida. Medias sobre estaciones.

```
target  climatologia  r2_dentro  r2_fuera_2024_2025  gt005_mas_72h  ultimo_gt005_h  pacf_24k1  pacf_resto  estaciones_con_residuo
  foF2   armonica_k3     0.7990              0.7176            6.0           159.4     0.0361      0.0051                       5
  foF2   armonica_k6     0.8406              0.7542            5.0           149.8     0.0338      0.0048                       5
  foF2   armonica_k8     0.8472              0.7594            3.6           125.8     0.0313      0.0047                       5
  foF2      mes_hora     0.5710              0.6894            0.2            52.8     0.0138      0.0047                       5
  foF2 mes_hora_F107     0.8250              0.7818            0.0            38.8     0.0073      0.0032                       5
   hF2   armonica_k3     0.3292              0.3002            1.2           105.2     0.0083      0.0049                       2
   hF2   armonica_k6     0.3644              0.3336            0.4            81.4     0.0078      0.0045                       2
   hF2   armonica_k8     0.3754              0.3432            0.4            67.2     0.0072      0.0043                       2
   hF2      mes_hora     0.3586              0.3782            0.0            38.2     0.0051      0.0040                       1
   hF2 mes_hora_F107     0.3952              0.3886            0.0            33.4     0.0043      0.0035                       1
  hmF2   armonica_k3     0.7058              0.5912            2.4           115.2     0.0155      0.0049                       5
  hmF2   armonica_k6     0.7264              0.6008            2.0           110.4     0.0147      0.0046                       5
  hmF2   armonica_k8     0.7328              0.6056            0.6            86.4     0.0136      0.0044                       5
  hmF2      mes_hora     0.5250              0.5990            0.0            52.4     0.0050      0.0041                       1
  hmF2 mes_hora_F107     0.7214              0.6390            0.0            33.6     0.0036      0.0030                       1
```

Elegida por la regla del encabezado: foF2: **mes_hora_F107** (R² fuera 0.782, estaciones con residuo diurno 5); hF2: **mes_hora_F107** (R² fuera 0.389, estaciones con residuo diurno 1); hmF2: **mes_hora_F107** (R² fuera 0.639, estaciones con residuo diurno 1)

## Por estación

```
station target  climatologia  r2_dentro  r2_fuera_2024_2025  gt005_mas_72h  ultimo_gt005_h  pacf_24k1  pacf_resto  residuo_diurno
   MILL   foF2   armonica_k3      0.788               0.696              5             145     0.0330      0.0052            True
   MILL   foF2   armonica_k6      0.832               0.730              5             145     0.0309      0.0051            True
   MILL   foF2   armonica_k8      0.837               0.735              4             121     0.0289      0.0050            True
   MILL   foF2      mes_hora      0.515               0.666              0              47     0.0100      0.0047            True
   MILL   foF2 mes_hora_F107      0.806               0.767              0              26     0.0061      0.0028            True
   MILL   hmF2   armonica_k3      0.732               0.649              1              96     0.0119      0.0046            True
   MILL   hmF2   armonica_k6      0.738               0.654              1              96     0.0120      0.0044            True
   MILL   hmF2   armonica_k8      0.744               0.656              0              72     0.0113      0.0044            True
   MILL   hmF2      mes_hora      0.612               0.598              0              47     0.0027      0.0039           False
   MILL   hmF2 mes_hora_F107      0.737               0.635              0              24     0.0024      0.0029           False
   MILL    hF2   armonica_k3      0.335               0.363              0              72     0.0056      0.0046           False
   MILL    hF2   armonica_k6      0.351               0.360              0              72     0.0055      0.0044           False
   MILL    hF2   armonica_k8      0.364               0.368              0              48     0.0053      0.0040           False
   MILL    hF2      mes_hora      0.363               0.391              0              24     0.0027      0.0037           False
   MILL    hF2 mes_hora_F107      0.379               0.408              0              24     0.0030      0.0033           False
   JICA   foF2   armonica_k3      0.795               0.731              4             145     0.0381      0.0051            True
   JICA   foF2   armonica_k6      0.819               0.747              4             145     0.0330      0.0046            True
   JICA   foF2   armonica_k8      0.826               0.751              0              49     0.0293      0.0043            True
   JICA   foF2      mes_hora      0.576               0.698              0              48     0.0208      0.0049            True
   JICA   foF2 mes_hora_F107      0.805               0.761              0              47     0.0091      0.0035            True
   JICA   hmF2   armonica_k3      0.620               0.626              2              96     0.0258      0.0055            True
   JICA   hmF2   armonica_k6      0.674               0.671              1              96     0.0225      0.0049            True
   JICA   hmF2   armonica_k8      0.684               0.683              0              72     0.0190      0.0044            True
   JICA   hmF2      mes_hora      0.414               0.607              0              71     0.0114      0.0048            True
   JICA   hmF2 mes_hora_F107      0.657               0.658              0              48     0.0057      0.0034            True
   JICA    hF2   armonica_k3      0.283               0.402              1              95     0.0176      0.0048            True
   JICA    hF2   armonica_k6      0.382               0.519              0              71     0.0159      0.0045            True
   JICA    hF2   armonica_k8      0.395               0.538              0              48     0.0133      0.0042            True
   JICA    hF2      mes_hora      0.335               0.492              0              48     0.0093      0.0044            True
   JICA    hF2 mes_hora_F107      0.409               0.561              0              48     0.0046      0.0038           False
   GRAH   foF2   armonica_k3      0.858               0.834              8             193     0.0417      0.0047            True
   GRAH   foF2   armonica_k6      0.886               0.860              7             193     0.0405      0.0045            True
   GRAH   foF2   armonica_k8      0.890               0.865              7             193     0.0389      0.0046            True
   GRAH   foF2      mes_hora      0.636               0.784              1              73     0.0190      0.0046            True
   GRAH   foF2 mes_hora_F107      0.874               0.868              0              49     0.0104      0.0031            True
   GRAH   hmF2   armonica_k3      0.675               0.594              4             144     0.0171      0.0049            True
   GRAH   hmF2   armonica_k6      0.694               0.605              4             144     0.0170      0.0045            True
   GRAH   hmF2   armonica_k8      0.699               0.607              2             120     0.0164      0.0046            True
   GRAH   hmF2      mes_hora      0.397               0.538              0              48     0.0046      0.0041           False
   GRAH   hmF2 mes_hora_F107      0.686               0.581              0              24     0.0037      0.0032           False
   GRAH    hF2   armonica_k3      0.370               0.151              3             144     0.0103      0.0049            True
   GRAH    hF2   armonica_k6      0.387               0.186              2             144     0.0101      0.0045            True
   GRAH    hF2   armonica_k8      0.393               0.193              2             144     0.0098      0.0044            True
   GRAH    hF2      mes_hora      0.369               0.312              0              71     0.0040      0.0042           False
   GRAH    hF2 mes_hora_F107      0.418               0.231              0              47     0.0041      0.0036           False
   PRUH   foF2   armonica_k3      0.757               0.662              5             121     0.0301      0.0051            True
   PRUH   foF2   armonica_k6      0.825               0.731              3              97     0.0294      0.0049            True
   PRUH   foF2   armonica_k8      0.835               0.739              2              97     0.0270      0.0049            True
   PRUH   foF2      mes_hora      0.570               0.626              0              47     0.0088      0.0045            True
   PRUH   foF2 mes_hora_F107      0.808               0.745              0              25     0.0053      0.0031            True
   PRUH   hmF2   armonica_k3      0.771               0.696              1              96     0.0094      0.0045            True
   PRUH   hmF2   armonica_k6      0.781               0.700              1              96     0.0094      0.0043            True
   PRUH   hmF2   armonica_k8      0.786               0.704              0              72     0.0088      0.0041            True
   PRUH   hmF2      mes_hora      0.617               0.637              0              48     0.0029      0.0038           False
   PRUH   hmF2 mes_hora_F107      0.774               0.688              0              24     0.0027      0.0025           False
   PRUH    hF2   armonica_k3      0.323               0.305              0              71     0.0045      0.0047           False
   PRUH    hF2   armonica_k6      0.345               0.328              0              48     0.0044      0.0044           False
   PRUH    hF2   armonica_k8      0.362               0.341              0              48     0.0045      0.0039           False
   PRUH    hF2      mes_hora      0.356               0.376              0              24     0.0041      0.0036           False
   PRUH    hF2 mes_hora_F107      0.377               0.399              0              24     0.0040      0.0030           False
   EGLI   foF2   armonica_k3      0.797               0.665              8             193     0.0377      0.0052            True
   EGLI   foF2   armonica_k6      0.841               0.703              6             169     0.0353      0.0049            True
   EGLI   foF2   armonica_k8      0.848               0.707              5             169     0.0322      0.0049            True
   EGLI   foF2      mes_hora      0.558               0.673              0              49     0.0104      0.0049            True
   EGLI   foF2 mes_hora_F107      0.832               0.768              0              47     0.0056      0.0033            True
   EGLI   hmF2   armonica_k3      0.731               0.391              4             144     0.0134      0.0051            True
   EGLI   hmF2   armonica_k6      0.745               0.374              3             120     0.0128      0.0048            True
   EGLI   hmF2   armonica_k8      0.751               0.378              1              96     0.0123      0.0047            True
   EGLI   hmF2      mes_hora      0.585               0.615              0              48     0.0034      0.0041           False
   EGLI   hmF2 mes_hora_F107      0.753               0.633              0              48     0.0034      0.0030           False
   EGLI    hF2   armonica_k3      0.335               0.280              2             144     0.0033      0.0053           False
   EGLI    hF2   armonica_k6      0.357               0.275              0              72     0.0033      0.0049           False
   EGLI    hF2   armonica_k8      0.363               0.276              0              48     0.0033      0.0049           False
   EGLI    hF2      mes_hora      0.370               0.320              0              24     0.0054      0.0042           False
   EGLI    hF2 mes_hora_F107      0.393               0.344              0              24     0.0058      0.0038            True
```
