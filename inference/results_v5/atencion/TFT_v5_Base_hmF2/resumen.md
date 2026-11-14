# Atención y selección de variables — TFT_v5_Base_hmF2 (checkpoint last-epoch=1.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0827 | 0.397 | 0.3922 | 0.2108 | 0.1278 | 34.4058 | 0.7767 | 0.0029 |
| bloques | 1 | 0.0931 | 0.3839 | 0.3779 | 0.2382 | 0.0826 | 33.0568 | 0.7147 | 0.0038 |
| bloques | 2 | 0.0814 | 0.3275 | 0.3258 | 0.3467 | 0.0622 | 38.0833 | 0.778 | 0.004 |
| bloques | 3 | 0.0613 | 0.3697 | 0.3628 | 0.2675 | 0.086 | 36.077 | 0.7728 | 0.0215 |
| bloques | media | 0.0798 | 0.3696 | 0.3647 | 0.2657 | 0.0896 | 35.3949 | 0.8777 | 0.008 |
| futuro | 0 | 0.0735 | 0.3803 | 0.374 | 0.2458 | 0.1146 | 35.9986 | 0.7726 | 0.0024 |
| futuro | 1 | 0.0893 | 0.3786 | 0.3832 | 0.2382 | 0.0811 | 33.0256 | 0.6995 | 0.0015 |
| futuro | 2 | 0.087 | 0.3418 | 0.3327 | 0.3254 | 0.0898 | 37.2856 | 0.7785 | 0.0023 |
| futuro | 3 | 0.0553 | 0.3496 | 0.3399 | 0.3105 | 0.0667 | 37.4159 | 0.7627 | 0.0323 |
| futuro | media | 0.0764 | 0.3627 | 0.3575 | 0.2797 | 0.0882 | 35.9169 | 0.8703 | 0.0097 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| hmF2 | 0.1577 | 0.1571 |
| foF2 | 0.1527 | 0.1509 |
| hour_sin | 0.1253 | 0.1281 |
| yF2 | 0.089 | 0.0891 |
| hour_cos | 0.0802 | 0.08 |
| m_hF2 | 0.0794 | 0.0791 |
| dayofyear_sin | 0.0768 | 0.0768 |
| dayofyear_cos | 0.0737 | 0.0722 |
| m_hmF2 | 0.0533 | 0.0534 |
| hF2 | 0.0498 | 0.0492 |
| m_yF2 | 0.0422 | 0.0422 |
| m_foF2 | 0.0202 | 0.0219 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.4962 | 0.4962 |
| Longitude | 0.3157 | 0.3157 |
| QD_Lat | 0.1881 | 0.1881 |

Tiempo: 32 s.
