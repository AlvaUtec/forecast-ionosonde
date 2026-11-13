# Cierre de Fase 0, punto 5: climatología

Máscara: actual. Medias sobre estaciones.

```
target  climatologia  r2_dentro  r2_fuera_2024_2025  gt005_mas_72h  ultimo_gt005_h  pacf_24k1  pacf_resto  estaciones_con_residuo
  foF2   armonica_k3     0.7890              0.7066            6.6           159.0     0.0366      0.0049                       5
  foF2   armonica_k6     0.8304              0.7416            5.2           145.0     0.0337      0.0047                       5
  foF2   armonica_k8     0.8370              0.7460            4.2           125.8     0.0308      0.0046                       5
  foF2      mes_hora     0.5694              0.6778            0.0            47.4     0.0115      0.0046                       5
  foF2 mes_hora_F107     0.8154              0.7668            0.0            23.8     0.0064      0.0030                       5
   hF2   armonica_k3     0.2684              0.2700            0.4            66.4     0.0109      0.0045                       4
   hF2   armonica_k6     0.2980              0.2928            0.0            52.2     0.0102      0.0042                       4
   hF2   armonica_k8     0.3070              0.3010            0.0            38.2     0.0093      0.0040                       4
   hF2      mes_hora     0.2918              0.3216            0.0            33.2     0.0046      0.0038                       1
   hF2 mes_hora_F107     0.3234              0.3426            0.0            19.4     0.0038      0.0033                       1
  hmF2   armonica_k3     0.6272              0.5184            0.8            81.0     0.0168      0.0047                       5
  hmF2   armonica_k6     0.6456              0.5242            0.0            57.2     0.0157      0.0044                       5
  hmF2   armonica_k8     0.6512              0.5286            0.0            52.4     0.0142      0.0042                       5
  hmF2      mes_hora     0.4688              0.5242            0.0            38.0     0.0037      0.0040                       0
  hmF2 mes_hora_F107     0.6428              0.5610            0.0            23.6     0.0031      0.0029                       0
```

Elegida por la regla del encabezado: foF2: **mes_hora_F107** (R² fuera 0.767, estaciones con residuo diurno 5); hF2: **mes_hora_F107** (R² fuera 0.343, estaciones con residuo diurno 1); hmF2: **mes_hora_F107** (R² fuera 0.561, estaciones con residuo diurno 0)

## Por estación

```
station target  climatologia  r2_dentro  r2_fuera_2024_2025  gt005_mas_72h  ultimo_gt005_h  pacf_24k1  pacf_resto  residuo_diurno
   MILL   foF2   armonica_k3      0.775               0.681              7             145     0.0345      0.0050            True
   MILL   foF2   armonica_k6      0.818               0.717              5             145     0.0320      0.0048            True
   MILL   foF2   armonica_k8      0.823               0.722              4             121     0.0297      0.0048            True
   MILL   foF2      mes_hora      0.511               0.659              0              47     0.0097      0.0046            True
   MILL   foF2 mes_hora_F107      0.792               0.756              0              23     0.0060      0.0027            True
   MILL   hmF2   armonica_k3      0.650               0.592              0              48     0.0140      0.0041            True
   MILL   hmF2   armonica_k6      0.656               0.596              0              48     0.0140      0.0040            True
   MILL   hmF2   armonica_k8      0.661               0.598              0              24     0.0131      0.0038            True
   MILL   hmF2      mes_hora      0.548               0.545              0              24     0.0024      0.0036           False
   MILL   hmF2 mes_hora_F107      0.656               0.579              0              23     0.0020      0.0026           False
   MILL    hF2   armonica_k3      0.277               0.332              0              47     0.0088      0.0042            True
   MILL    hF2   armonica_k6      0.292               0.324              0              47     0.0085      0.0040            True
   MILL    hF2   armonica_k8      0.302               0.332              0              24     0.0078      0.0037            True
   MILL    hF2      mes_hora      0.300               0.356              0              24     0.0028      0.0034           False
   MILL    hF2 mes_hora_F107      0.315               0.372              0              24     0.0029      0.0031           False
   JICA   foF2   armonica_k3      0.784               0.714              5             145     0.0367      0.0048            True
   JICA   foF2   armonica_k6      0.807               0.724              2              97     0.0301      0.0045            True
   JICA   foF2   armonica_k8      0.815               0.727              0              49     0.0255      0.0040            True
   JICA   foF2      mes_hora      0.593               0.678              0              47     0.0130      0.0044            True
   JICA   foF2 mes_hora_F107      0.795               0.733              0              23     0.0063      0.0030            True
   JICA   hmF2   armonica_k3      0.486               0.594              1              95     0.0211      0.0051            True
   JICA   hmF2   armonica_k6      0.533               0.633              0              47     0.0173      0.0045            True
   JICA   hmF2   armonica_k8      0.541               0.647              0              47     0.0132      0.0040            True
   JICA   hmF2      mes_hora      0.330               0.566              0              47     0.0056      0.0044           False
   JICA   hmF2 mes_hora_F107      0.521               0.620              0              23     0.0037      0.0031           False
   JICA    hF2   armonica_k3      0.215               0.397              1              95     0.0183      0.0043            True
   JICA    hF2   armonica_k6      0.294               0.501              0              71     0.0164      0.0039            True
   JICA    hF2   armonica_k8      0.304               0.518              0              47     0.0136      0.0036            True
   JICA    hF2      mes_hora      0.260               0.458              0              47     0.0097      0.0038            True
   JICA    hF2 mes_hora_F107      0.314               0.545              0              47     0.0040      0.0033           False
   GRAH   foF2   armonica_k3      0.852               0.823              8             193     0.0424      0.0047            True
   GRAH   foF2   armonica_k6      0.881               0.846              8             193     0.0407      0.0046            True
   GRAH   foF2   armonica_k8      0.884               0.849              7             193     0.0389      0.0046            True
   GRAH   foF2      mes_hora      0.634               0.770              0              49     0.0170      0.0047            True
   GRAH   foF2 mes_hora_F107      0.869               0.851              0              25     0.0094      0.0030            True
   GRAH   hmF2   armonica_k3      0.617               0.443              1              95     0.0203      0.0047            True
   GRAH   hmF2   armonica_k6      0.635               0.449              0              72     0.0198      0.0043            True
   GRAH   hmF2   armonica_k8      0.639               0.448              0              72     0.0190      0.0043            True
   GRAH   hmF2      mes_hora      0.364               0.393              0              48     0.0038      0.0040           False
   GRAH   hmF2 mes_hora_F107      0.628               0.422              0              24     0.0033      0.0032           False
   GRAH    hF2   armonica_k3      0.333               0.143              1              96     0.0135      0.0044            True
   GRAH    hF2   armonica_k6      0.349               0.156              0              72     0.0128      0.0041            True
   GRAH    hF2   armonica_k8      0.354               0.158              0              72     0.0122      0.0039            True
   GRAH    hF2      mes_hora      0.330               0.220              0              48     0.0030      0.0038           False
   GRAH    hF2 mes_hora_F107      0.376               0.174              0              24     0.0030      0.0032           False
   PRUH   foF2   armonica_k3      0.747               0.658              6             143     0.0301      0.0050            True
   PRUH   foF2   armonica_k6      0.815               0.727              4             121     0.0290      0.0048            True
   PRUH   foF2   armonica_k8      0.825               0.734              3              97     0.0267      0.0047            True
   PRUH   foF2      mes_hora      0.564               0.623              0              47     0.0072      0.0044            True
   PRUH   foF2 mes_hora_F107      0.798               0.740              0              25     0.0050      0.0030            True
   PRUH   hmF2   armonica_k3      0.717               0.635              0              48     0.0110      0.0044            True
   PRUH   hmF2   armonica_k6      0.727               0.636              0              48     0.0110      0.0042            True
   PRUH   hmF2   armonica_k8      0.732               0.640              0              48     0.0102      0.0041            True
   PRUH   hmF2      mes_hora      0.574               0.584              0              47     0.0029      0.0037           False
   PRUH   hmF2 mes_hora_F107      0.722               0.633              0              24     0.0027      0.0026           False
   PRUH    hF2   armonica_k3      0.259               0.272              0              47     0.0043      0.0046           False
   PRUH    hF2   armonica_k6      0.278               0.291              0              47     0.0044      0.0043           False
   PRUH    hF2   armonica_k8      0.292               0.304              0              24     0.0044      0.0038           False
   PRUH    hF2      mes_hora      0.287               0.332              0              24     0.0031      0.0036           False
   PRUH    hF2 mes_hora_F107      0.305               0.351              0               1     0.0032      0.0031           False
   EGLI   foF2   armonica_k3      0.787               0.657              7             169     0.0394      0.0052            True
   EGLI   foF2   armonica_k6      0.831               0.694              7             169     0.0367      0.0050            True
   EGLI   foF2   armonica_k8      0.838               0.698              7             169     0.0334      0.0050            True
   EGLI   foF2      mes_hora      0.545               0.659              0              47     0.0106      0.0049            True
   EGLI   foF2 mes_hora_F107      0.823               0.754              0              23     0.0054      0.0034            True
   EGLI   hmF2   armonica_k3      0.666               0.328              2             119     0.0175      0.0052            True
   EGLI   hmF2   armonica_k6      0.677               0.307              0              71     0.0163      0.0048            True
   EGLI   hmF2   armonica_k8      0.683               0.310              0              71     0.0155      0.0047            True
   EGLI   hmF2      mes_hora      0.528               0.533              0              24     0.0037      0.0043           False
   EGLI   hmF2 mes_hora_F107      0.687               0.551              0              24     0.0039      0.0032           False
   EGLI    hF2   armonica_k3      0.258               0.206              0              47     0.0098      0.0052            True
   EGLI    hF2   armonica_k6      0.277               0.192              0              24     0.0090      0.0048            True
   EGLI    hF2   armonica_k8      0.283               0.193              0              24     0.0083      0.0048            True
   EGLI    hF2      mes_hora      0.282               0.242              0              23     0.0045      0.0042           False
   EGLI    hF2 mes_hora_F107      0.307               0.271              0               1     0.0058      0.0038            True
```
