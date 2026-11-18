# Atención y selección de variables — TFT_v5_Helio_LST_hF2 (checkpoint last-epoch=2.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0431 | 0.4077 | 0.398 | 0.1943 | 0.1156 | 37.0501 | 0.6725 | 0.0055 |
| bloques | 1 | 0.0329 | 0.3238 | 0.3213 | 0.3549 | 0.0836 | 43.042 | 0.683 | 0.0099 |
| bloques | 2 | 0.052 | 0.3236 | 0.3215 | 0.3549 | 0.0665 | 39.7368 | 0.6551 | 0.0639 |
| bloques | 3 | 0.0403 | 0.4316 | 0.4315 | 0.1369 | 0.1317 | 35.1045 | 0.6608 | 0.0317 |
| bloques | media | 0.0415 | 0.3729 | 0.3694 | 0.2577 | 0.0987 | 38.6769 | 0.7859 | 0.0277 |
| futuro | 0 | 0.044 | 0.4072 | 0.4127 | 0.1801 | 0.1138 | 36.5985 | 0.6901 | 0.0041 |
| futuro | 1 | 0.0279 | 0.3208 | 0.3139 | 0.3652 | 0.0826 | 43.8425 | 0.6839 | 0.0112 |
| futuro | 2 | 0.0386 | 0.3333 | 0.3378 | 0.3289 | 0.0607 | 39.1657 | 0.6605 | 0.1047 |
| futuro | 3 | 0.0439 | 0.4171 | 0.4189 | 0.164 | 0.1344 | 35.9864 | 0.6752 | 0.0354 |
| futuro | media | 0.0383 | 0.3713 | 0.3726 | 0.2561 | 0.0984 | 38.834 | 0.7899 | 0.0389 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| hF2 | 0.1808 | 0.1633 |
| lst_sin | 0.1149 | 0.1213 |
| F107P_prev | 0.0851 | 0.0832 |
| Kp_prev | 0.0819 | 0.0933 |
| m_hmF2 | 0.0749 | 0.0771 |
| lst_cos | 0.0696 | 0.0713 |
| dayofyear_cos | 0.0666 | 0.0715 |
| yF2 | 0.063 | 0.0689 |
| foF2 | 0.0504 | 0.0542 |
| dayofyear_sin | 0.0488 | 0.0419 |
| SN_prev | 0.0417 | 0.0313 |
| m_foF2 | 0.0372 | 0.0409 |
| m_yF2 | 0.0332 | 0.0334 |
| hmF2 | 0.0251 | 0.0224 |
| Dst_prev | 0.0235 | 0.0209 |
| m_hF2 | 0.0031 | 0.0051 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.2572 | 0.2572 |
| Longitude | 0.2845 | 0.2845 |
| QD_Lat | 0.4583 | 0.4583 |

Tiempo: 28 s.
