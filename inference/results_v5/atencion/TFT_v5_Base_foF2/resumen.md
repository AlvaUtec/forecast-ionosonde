# Atención y selección de variables — TFT_v5_Base_foF2 (checkpoint last-epoch=2.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0547 | 0.4153 | 0.3934 | 0.1913 | 0.1204 | 35.81 | 0.7528 | 0.0043 |
| bloques | 1 | 0.0908 | 0.4013 | 0.3796 | 0.2191 | 0.0909 | 32.4449 | 0.7599 | 0.0082 |
| bloques | 2 | 0.0385 | 0.1854 | 0.1827 | 0.6319 | 0.0345 | 51.808 | 0.7317 | 0.0563 |
| bloques | 3 | 0.053 | 0.4393 | 0.4021 | 0.1587 | 0.1177 | 34.2755 | 0.7366 | 0.0249 |
| bloques | media | 0.059 | 0.3625 | 0.3414 | 0.2961 | 0.0909 | 38.4286 | 0.8618 | 0.0234 |
| futuro | 0 | 0.0585 | 0.3988 | 0.3807 | 0.2205 | 0.1062 | 36.6305 | 0.7364 | 0.0025 |
| futuro | 1 | 0.0819 | 0.4104 | 0.3759 | 0.2137 | 0.0817 | 32.6482 | 0.7616 | 0.0088 |
| futuro | 2 | 0.0502 | 0.2355 | 0.2237 | 0.5409 | 0.0369 | 46.9661 | 0.7678 | 0.0409 |
| futuro | 3 | 0.0543 | 0.4449 | 0.4057 | 0.1494 | 0.1067 | 34.0718 | 0.7232 | 0.0263 |
| futuro | media | 0.0611 | 0.3736 | 0.3473 | 0.2792 | 0.0828 | 37.5055 | 0.8611 | 0.0196 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| foF2 | 0.4271 | 0.4259 |
| hour_cos | 0.0966 | 0.095 |
| scaleF2 | 0.0685 | 0.069 |
| hour_sin | 0.0523 | 0.0529 |
| m_hF2 | 0.0478 | 0.0482 |
| m_scaleF2 | 0.0473 | 0.0477 |
| dayofyear_sin | 0.0462 | 0.0467 |
| hmF2 | 0.0453 | 0.0451 |
| dayofyear_cos | 0.0425 | 0.0424 |
| m_foF2 | 0.0341 | 0.0345 |
| yF2 | 0.0336 | 0.0344 |
| m_yF2 | 0.0331 | 0.0332 |
| m_hmF2 | 0.0224 | 0.0217 |
| hF2 | 0.0032 | 0.0033 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.6183 | 0.6183 |
| Longitude | 0.1668 | 0.1668 |
| QD_Lat | 0.2148 | 0.2148 |

Tiempo: 29 s.
