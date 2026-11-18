# Atención y selección de variables — TFT_v5_Helio_LST_foF2 (checkpoint last-epoch=1.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0421 | 0.337 | 0.2396 | 0.4234 | 0.0608 | 44.206 | 0.6668 | 0.0141 |
| bloques | 1 | 0.0919 | 0.375 | 0.2886 | 0.3364 | 0.0858 | 38.082 | 0.7656 | 0.0603 |
| bloques | 2 | 0.0631 | 0.3748 | 0.2761 | 0.3492 | 0.0791 | 40.4739 | 0.6852 | 0.0092 |
| bloques | 3 | 0.1196 | 0.3657 | 0.3495 | 0.2848 | 0.079 | 34.0457 | 0.8483 | 0.09 |
| bloques | media | 0.0774 | 0.3607 | 0.2843 | 0.3551 | 0.0748 | 39.5846 | 0.8478 | 0.0434 |
| futuro | 0 | 0.0366 | 0.2905 | 0.2734 | 0.4361 | 0.0532 | 45.2884 | 0.7003 | 0.0431 |
| futuro | 1 | 0.0755 | 0.3598 | 0.3274 | 0.3129 | 0.0775 | 37.6941 | 0.7791 | 0.0545 |
| futuro | 2 | 0.0519 | 0.3458 | 0.3097 | 0.3445 | 0.0559 | 40.3856 | 0.7194 | 0.0089 |
| futuro | 3 | 0.1016 | 0.3554 | 0.3474 | 0.2972 | 0.0881 | 35.2306 | 0.8491 | 0.064 |
| futuro | media | 0.065 | 0.3349 | 0.3122 | 0.3529 | 0.0679 | 39.93 | 0.8677 | 0.0426 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| foF2 | 0.4887 | 0.4798 |
| F107P_prev | 0.0856 | 0.0946 |
| Kp_prev | 0.0592 | 0.0594 |
| Dst_prev | 0.0465 | 0.047 |
| lst_sin | 0.0406 | 0.0408 |
| dayofyear_sin | 0.0406 | 0.0406 |
| scaleF2 | 0.0364 | 0.0365 |
| lst_cos | 0.0347 | 0.0349 |
| m_scaleF2 | 0.0343 | 0.0344 |
| SN_prev | 0.0269 | 0.0246 |
| hF2 | 0.0257 | 0.0256 |
| hmF2 | 0.0198 | 0.0193 |
| m_hF2 | 0.0185 | 0.0194 |
| m_yF2 | 0.0116 | 0.0116 |
| m_hmF2 | 0.0103 | 0.0107 |
| m_foF2 | 0.0094 | 0.0089 |
| yF2 | 0.0083 | 0.0092 |
| dayofyear_cos | 0.003 | 0.003 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.1487 | 0.1487 |
| Longitude | 0.3383 | 0.3383 |
| QD_Lat | 0.513 | 0.513 |

Tiempo: 44 s.
