# Fase 0, bloque 4b–e: auditoría de la causalidad

## Sobre qué series se calculó cada versión

```
         version target                                 carpeta periodo  mask_missing  anomalia  n_surrogates  granger_surrogates  toda_yamamoto                  f107_driver                   generado
       causality   hmF2        inference/results/causality/hmF2    test         False      none           200                   0          False                     F10.7obs 2026-09-19 23:53:24.834266
       causality    hF2         inference/results/causality/hF2    test         False      none           200                   0          False                     F10.7obs 2026-09-19 13:09:48.773415
    causality_v2   hmF2     inference/results/causality_v2/hmF2    test          True monthhour           200                   0          False                     F10.7obs 2026-10-31 09:27:05.219247
    causality_v2    hF2      inference/results/causality_v2/hF2    test          True monthhour           200                   0          False                     F10.7obs 2026-10-31 09:28:39.284846
    causality_v3   hmF2     inference/results/causality_v3/hmF2    test          True      full           999                 999          False F10.7obs - media 81 d previa 2026-11-12 10:02:50.773217
    causality_v3    hF2      inference/results/causality_v3/hF2    test          True      full           999                 999          False F10.7obs - media 81 d previa 2026-11-12 10:04:49.131553
    causality_v3   foF2     inference/results/causality_v3/foF2    test          True      full           999                 999          False F10.7obs - media 81 d previa 2026-11-12 10:01:16.722405
causality_v3_raw   hmF2 inference/results/causality_v3_raw/hmF2    test          True      none           999                 999           True                     F10.7obs 2026-11-12 10:04:14.665569
causality_v3_raw    hF2  inference/results/causality_v3_raw/hF2    test          True      none           999                 999           True                     F10.7obs 2026-11-12 10:01:12.804765
causality_v3_raw   foF2 inference/results/causality_v3_raw/foF2    test          True      none           999                 999           True                     F10.7obs 2026-11-12 10:02:23.209633
```

`causality` (v1) es la que lee el notebook 10 (job_notebooks.sh copia `results_v3/causality`): serie cruda, con el forward-fill y p paramétricos. Ahí salen las cifras de atención contra causalidad de v3 (ρ ≈ 0.8) y de E7.

## Pares (estación, driver) significativos

```
         version target  pares  Granger F paramétrico p<0.05  TE surrogates p<0.05  Granger surrogates p<0.05  Granger surrogates q<0.05 (BH)  TE q<0.05 (BH)  Toda-Yamamoto p<0.05  Toda-Yamamoto q<0.05 (BH)
       causality   hmF2     30                            27                    24                        NaN                             NaN             NaN                   NaN                        NaN
       causality    hF2     30                            26                    25                        NaN                             NaN             NaN                   NaN                        NaN
    causality_v2   hmF2     30                            27                    26                        NaN                             NaN             NaN                   NaN                        NaN
    causality_v2    hF2     30                            30                    29                        NaN                             NaN             NaN                   NaN                        NaN
    causality_v3   hmF2     30                            26                    25                       22.0                            21.0            25.0                   NaN                        NaN
    causality_v3    hF2     30                            27                    28                       25.0                            25.0            28.0                   NaN                        NaN
    causality_v3   foF2     30                            28                    28                       27.0                            27.0            28.0                   NaN                        NaN
causality_v3_raw   hmF2     30                            30                    26                       28.0                            28.0            26.0                  26.0                       26.0
causality_v3_raw    hF2     30                            27                    27                       26.0                            26.0            27.0                  26.0                       26.0
causality_v3_raw   foF2     30                            29                    25                       26.0                            26.0            25.0                  26.0                       26.0
```

## Spearman de cada métrica contra la ablación (Helio v4, aumento % del MAE)

```
  target          version           metrica  n    rho     p
    hmF2        causality         granger_F 25  0.224 0.282
    hmF2        causality granger_neglog10p 25  0.182 0.383
    hmF2        causality          delta_r2 25 -0.077 0.715
    hmF2        causality           te_nats 25  0.072 0.731
    hmF2        causality              te_z 25  0.388 0.055
    hmF2     causality_v2         granger_F 25  0.429 0.032
    hmF2     causality_v2 granger_neglog10p 25  0.402 0.046
    hmF2     causality_v2          delta_r2 25  0.268 0.196
    hmF2     causality_v2           te_nats 25  0.602 0.001
    hmF2     causality_v2              te_z 25  0.526 0.007
    hmF2     causality_v3         granger_F 25  0.391 0.053
    hmF2     causality_v3 granger_neglog10p 25  0.352 0.084
    hmF2     causality_v3          delta_r2 25  0.178 0.393
    hmF2     causality_v3           te_nats 25  0.595 0.002
    hmF2     causality_v3              te_z 25  0.513 0.009
    hmF2 causality_v3_raw         granger_F 25  0.287 0.164
    hmF2 causality_v3_raw granger_neglog10p 25  0.137 0.513
    hmF2 causality_v3_raw          delta_r2 25  0.100 0.634
    hmF2 causality_v3_raw           te_nats 25  0.294 0.154
    hmF2 causality_v3_raw              te_z 25  0.435 0.030
     hF2        causality         granger_F 25  0.202 0.332
     hF2        causality granger_neglog10p 25  0.212 0.308
     hF2        causality          delta_r2 25  0.054 0.798
     hF2        causality           te_nats 25  0.301 0.144
     hF2        causality              te_z 25  0.407 0.044
     hF2     causality_v2         granger_F 25  0.216 0.299
     hF2     causality_v2 granger_neglog10p 25  0.273 0.186
     hF2     causality_v2          delta_r2 25 -0.117 0.578
     hF2     causality_v2           te_nats 25  0.399 0.048
     hF2     causality_v2              te_z 25  0.289 0.161
     hF2     causality_v3         granger_F 25  0.197 0.345
     hF2     causality_v3 granger_neglog10p 25  0.297 0.149
     hF2     causality_v3          delta_r2 25  0.162 0.440
     hF2     causality_v3           te_nats 25  0.311 0.131
     hF2     causality_v3              te_z 25  0.179 0.391
     hF2 causality_v3_raw         granger_F 25  0.212 0.310
     hF2 causality_v3_raw granger_neglog10p 25  0.358 0.079
     hF2 causality_v3_raw          delta_r2 25 -0.238 0.253
     hF2 causality_v3_raw           te_nats 25  0.376 0.064
     hF2 causality_v3_raw              te_z 25  0.268 0.196
    foF2     causality_v3         granger_F 30  0.001 0.997
    foF2     causality_v3 granger_neglog10p 30 -0.038 0.841
    foF2     causality_v3          delta_r2 30  0.094 0.621
    foF2     causality_v3           te_nats 30  0.080 0.673
    foF2     causality_v3              te_z 30 -0.011 0.954
    foF2 causality_v3_raw         granger_F 30  0.060 0.753
    foF2 causality_v3_raw granger_neglog10p 30 -0.104 0.584
    foF2 causality_v3_raw          delta_r2 30 -0.075 0.695
    foF2 causality_v3_raw           te_nats 30  0.146 0.442
    foF2 causality_v3_raw              te_z 30  0.108 0.570
hmF2+hF2        causality         granger_F 50  0.224 0.118
hmF2+hF2        causality          delta_r2 50 -0.002 0.988
hmF2+hF2        causality           te_nats 50  0.212 0.139
hmF2+hF2        causality              te_z 50  0.431 0.002
hmF2+hF2     causality_v2         granger_F 50  0.318 0.024
hmF2+hF2     causality_v2          delta_r2 50  0.046 0.750
hmF2+hF2     causality_v2           te_nats 50  0.481 0.000
hmF2+hF2     causality_v2              te_z 50  0.390 0.005
hmF2+hF2     causality_v3         granger_F 50  0.295 0.037
hmF2+hF2     causality_v3          delta_r2 50  0.163 0.258
hmF2+hF2     causality_v3           te_nats 50  0.425 0.002
hmF2+hF2     causality_v3              te_z 50  0.364 0.009
hmF2+hF2 causality_v3_raw         granger_F 50  0.247 0.084
hmF2+hF2 causality_v3_raw          delta_r2 50 -0.117 0.418
hmF2+hF2 causality_v3_raw           te_nats 50  0.353 0.012
hmF2+hF2 causality_v3_raw              te_z 50  0.389 0.005
```
