# Atención y selección de variables — TFT_v5_Helio_SZA_foF2 (checkpoint last-epoch=2.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.072 | 0.4359 | 0.214 | 0.3501 | 0.0719 | 37.1058 | 0.7906 | 0.0273 |
| bloques | 1 | 0.1153 | 0.6511 | 0.2388 | 0.11 | 0.1893 | 26.952 | 0.7051 | 0.0382 |
| bloques | 2 | 0.1452 | 0.6501 | 0.2482 | 0.1018 | 0.1624 | 25.1897 | 0.7303 | 0.0653 |
| bloques | 3 | 0.0473 | 0.2784 | 0.2763 | 0.4453 | 0.0683 | 44.9824 | 0.7117 | 0.007 |
| bloques | media | 0.0939 | 0.5032 | 0.2442 | 0.2526 | 0.1225 | 33.6136 | 0.8437 | 0.0345 |
| futuro | 0 | 0.0826 | 0.4183 | 0.2613 | 0.3204 | 0.0746 | 36.0039 | 0.8108 | 0.0429 |
| futuro | 1 | 0.1192 | 0.605 | 0.2923 | 0.1027 | 0.1786 | 27.5674 | 0.7225 | 0.0263 |
| futuro | 2 | 0.1314 | 0.5463 | 0.2572 | 0.1965 | 0.1408 | 30.3883 | 0.7445 | 0.0814 |
| futuro | 3 | 0.038 | 0.2306 | 0.2485 | 0.5209 | 0.0556 | 48.3302 | 0.7115 | 0.0071 |
| futuro | media | 0.0917 | 0.4488 | 0.2645 | 0.2866 | 0.1117 | 35.6579 | 0.853 | 0.0394 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| foF2 | 0.3288 | 0.3131 |
| cosSZA | 0.0988 | 0.1001 |
| Kp_prev | 0.0888 | 0.0981 |
| dayofyear_cos | 0.0747 | 0.0848 |
| F107P_prev | 0.0622 | 0.0628 |
| hmF2 | 0.0498 | 0.0413 |
| hour_cos | 0.0457 | 0.0464 |
| m_hF2 | 0.0365 | 0.0371 |
| m_yF2 | 0.036 | 0.0356 |
| hour_sin | 0.0355 | 0.036 |
| hF2 | 0.0316 | 0.0323 |
| SN_prev | 0.03 | 0.0303 |
| scaleF2 | 0.0264 | 0.0296 |
| Dst_prev | 0.0172 | 0.0139 |
| m_hmF2 | 0.0133 | 0.0123 |
| dayofyear_sin | 0.0088 | 0.0092 |
| m_foF2 | 0.0076 | 0.009 |
| yF2 | 0.0054 | 0.0053 |
| m_scaleF2 | 0.0027 | 0.0029 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.6098 | 0.6098 |
| Longitude | 0.1731 | 0.1731 |
| QD_Lat | 0.2171 | 0.2171 |

Tiempo: 34 s.
