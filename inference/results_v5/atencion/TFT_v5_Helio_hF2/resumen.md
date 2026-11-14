# Atención y selección de variables — TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0424 | 0.3789 | 0.3724 | 0.2487 | 0.1065 | 38.5677 | 0.7563 | 0.008 |
| bloques | 1 | 0.0704 | 0.3456 | 0.3331 | 0.3213 | 0.0851 | 38.3504 | 0.7382 | 0.1225 |
| bloques | 2 | 0.0462 | 0.3138 | 0.3151 | 0.3711 | 0.0816 | 42.5492 | 0.7848 | 0.0055 |
| bloques | 3 | 0.0594 | 0.4126 | 0.4004 | 0.187 | 0.1214 | 35.5923 | 0.7505 | 0.0007 |
| bloques | media | 0.0534 | 0.364 | 0.3564 | 0.2796 | 0.0985 | 38.7465 | 0.8357 | 0.0342 |
| futuro | 0 | 0.0424 | 0.3661 | 0.3623 | 0.2716 | 0.1095 | 39.2201 | 0.7624 | 0.009 |
| futuro | 1 | 0.0786 | 0.3318 | 0.3309 | 0.3372 | 0.0908 | 38.8276 | 0.7695 | 0.0734 |
| futuro | 2 | 0.0519 | 0.3203 | 0.3106 | 0.3691 | 0.1005 | 42.1061 | 0.7846 | 0.0025 |
| futuro | 3 | 0.0622 | 0.3916 | 0.3672 | 0.2412 | 0.1211 | 37.0732 | 0.7592 | 0.0011 |
| futuro | media | 0.0579 | 0.3534 | 0.3435 | 0.3032 | 0.1057 | 39.2868 | 0.8384 | 0.0215 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| hF2 | 0.2231 | 0.2033 |
| hour_sin | 0.1164 | 0.1123 |
| m_hmF2 | 0.0726 | 0.075 |
| F107P_prev | 0.0715 | 0.0663 |
| Kp_prev | 0.0686 | 0.0792 |
| yF2 | 0.0633 | 0.0846 |
| foF2 | 0.0609 | 0.0653 |
| dayofyear_cos | 0.0582 | 0.059 |
| m_foF2 | 0.0563 | 0.0592 |
| hour_cos | 0.0514 | 0.0532 |
| dayofyear_sin | 0.0409 | 0.037 |
| SN_prev | 0.039 | 0.0302 |
| m_yF2 | 0.0366 | 0.0339 |
| hmF2 | 0.0207 | 0.0206 |
| Dst_prev | 0.0175 | 0.016 |
| m_hF2 | 0.0031 | 0.0049 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.2492 | 0.2492 |
| Longitude | 0.3279 | 0.3279 |
| QD_Lat | 0.4229 | 0.4229 |

Tiempo: 25 s.
