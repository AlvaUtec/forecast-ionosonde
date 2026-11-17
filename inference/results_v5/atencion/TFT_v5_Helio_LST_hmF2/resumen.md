# Atención y selección de variables — TFT_v5_Helio_LST_hmF2 (checkpoint last-epoch=2.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0735 | 0.3752 | 0.357 | 0.2679 | 0.1129 | 37.5587 | 0.7182 | 0.0988 |
| bloques | 1 | 0.0794 | 0.3812 | 0.3753 | 0.2434 | 0.1203 | 36.1831 | 0.7403 | 0.0115 |
| bloques | 2 | 0.0622 | 0.3884 | 0.3662 | 0.2453 | 0.104 | 37.3058 | 0.6947 | 0.1111 |
| bloques | 3 | 0.0398 | 0.373 | 0.3665 | 0.2605 | 0.095 | 38.7658 | 0.6949 | 0.0059 |
| bloques | media | 0.0624 | 0.3804 | 0.3667 | 0.2528 | 0.1083 | 37.4209 | 0.8115 | 0.0569 |
| futuro | 0 | 0.0738 | 0.3454 | 0.3707 | 0.284 | 0.1049 | 38.5853 | 0.7358 | 0.0252 |
| futuro | 1 | 0.0839 | 0.3319 | 0.3507 | 0.3174 | 0.1137 | 38.962 | 0.7352 | 0.0074 |
| futuro | 2 | 0.0567 | 0.3524 | 0.3505 | 0.2972 | 0.0925 | 39.1779 | 0.6921 | 0.1248 |
| futuro | 3 | 0.0371 | 0.3468 | 0.3572 | 0.2961 | 0.0864 | 40.2554 | 0.691 | 0.0254 |
| futuro | media | 0.063 | 0.346 | 0.3612 | 0.2928 | 0.1011 | 39.05 | 0.8193 | 0.0457 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| yF2 | 0.128 | 0.1305 |
| F107P_prev | 0.1276 | 0.12 |
| hmF2 | 0.1227 | 0.1204 |
| m_hF2 | 0.1064 | 0.1116 |
| lst_sin | 0.096 | 0.0992 |
| Kp_prev | 0.0744 | 0.0743 |
| foF2 | 0.0572 | 0.0603 |
| dayofyear_sin | 0.0538 | 0.052 |
| SN_prev | 0.0534 | 0.0464 |
| dayofyear_cos | 0.0441 | 0.0458 |
| m_yF2 | 0.0417 | 0.0432 |
| Dst_prev | 0.0333 | 0.0348 |
| lst_cos | 0.0219 | 0.0219 |
| m_foF2 | 0.0191 | 0.0196 |
| hF2 | 0.0146 | 0.0138 |
| m_hmF2 | 0.0056 | 0.0061 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.1965 | 0.1965 |
| Longitude | 0.2667 | 0.2667 |
| QD_Lat | 0.5368 | 0.5368 |

Tiempo: 36 s.
