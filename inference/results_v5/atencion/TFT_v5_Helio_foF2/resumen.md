# Atención y selección de variables — TFT_v5_Helio_foF2 (checkpoint last-epoch=1.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0675 | 0.4224 | 0.4051 | 0.1725 | 0.0978 | 33.7221 | 0.7936 | 0.0218 |
| bloques | 1 | 0.067 | 0.3285 | 0.3174 | 0.3541 | 0.0807 | 40.3002 | 0.7921 | 0.0926 |
| bloques | 2 | 0.0876 | 0.3542 | 0.3471 | 0.2986 | 0.077 | 36.5316 | 0.8326 | 0.0478 |
| bloques | 3 | 0.1033 | 0.4032 | 0.3757 | 0.2211 | 0.0705 | 31.9521 | 0.8138 | 0.0398 |
| bloques | media | 0.0814 | 0.3786 | 0.3634 | 0.258 | 0.0813 | 35.4853 | 0.8922 | 0.0505 |
| futuro | 0 | 0.0602 | 0.406 | 0.3945 | 0.1995 | 0.0968 | 35.1924 | 0.7877 | 0.0362 |
| futuro | 1 | 0.0527 | 0.3095 | 0.3072 | 0.3833 | 0.0784 | 42.3124 | 0.7755 | 0.1119 |
| futuro | 2 | 0.0818 | 0.3614 | 0.3515 | 0.2871 | 0.0837 | 36.0392 | 0.8479 | 0.0402 |
| futuro | 3 | 0.0744 | 0.3968 | 0.3669 | 0.2362 | 0.07 | 33.6544 | 0.8505 | 0.0192 |
| futuro | media | 0.0672 | 0.3706 | 0.3568 | 0.2727 | 0.0824 | 36.637 | 0.8934 | 0.0519 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| foF2 | 0.3775 | 0.3708 |
| F107P_prev | 0.1337 | 0.1367 |
| Kp_prev | 0.0988 | 0.0985 |
| hour_cos | 0.0888 | 0.0911 |
| dayofyear_sin | 0.0371 | 0.0369 |
| scaleF2 | 0.0342 | 0.0336 |
| m_hF2 | 0.0314 | 0.0326 |
| yF2 | 0.0311 | 0.0313 |
| m_scaleF2 | 0.0311 | 0.031 |
| SN_prev | 0.0267 | 0.0258 |
| dayofyear_cos | 0.0199 | 0.0225 |
| m_hmF2 | 0.0178 | 0.0186 |
| Dst_prev | 0.0168 | 0.0163 |
| m_yF2 | 0.0149 | 0.0145 |
| hour_sin | 0.0132 | 0.0126 |
| hF2 | 0.0107 | 0.0109 |
| m_foF2 | 0.0098 | 0.0098 |
| hmF2 | 0.0066 | 0.0064 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.1239 | 0.1239 |
| Longitude | 0.3476 | 0.3476 |
| QD_Lat | 0.5285 | 0.5285 |

Tiempo: 30 s.
