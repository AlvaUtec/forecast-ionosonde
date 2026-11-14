# Atención y selección de variables — TFT_v5_Base_hF2 (checkpoint last-epoch=3.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0583 | 0.3761 | 0.3657 | 0.2582 | 0.1007 | 37.096 | 0.7341 | 0.0083 |
| bloques | 1 | 0.0624 | 0.3463 | 0.3364 | 0.3173 | 0.0893 | 39.3903 | 0.7287 | 0.0946 |
| bloques | 2 | 0.084 | 0.4143 | 0.4012 | 0.1845 | 0.1213 | 33.4651 | 0.678 | 0.0035 |
| bloques | 3 | 0.0662 | 0.3869 | 0.3807 | 0.2325 | 0.0787 | 34.728 | 0.7172 | 0.0392 |
| bloques | media | 0.0676 | 0.3824 | 0.3723 | 0.2453 | 0.0973 | 36.0727 | 0.8224 | 0.0364 |
| futuro | 0 | 0.05 | 0.3834 | 0.3845 | 0.2321 | 0.0989 | 36.2243 | 0.7399 | 0.007 |
| futuro | 1 | 0.074 | 0.3349 | 0.317 | 0.3481 | 0.0806 | 40.134 | 0.7248 | 0.1048 |
| futuro | 2 | 0.0796 | 0.4271 | 0.4233 | 0.1496 | 0.1174 | 32.3481 | 0.6766 | 0.0026 |
| futuro | 3 | 0.0644 | 0.3795 | 0.3738 | 0.2467 | 0.0797 | 35.1708 | 0.7195 | 0.0307 |
| futuro | media | 0.0666 | 0.384 | 0.3769 | 0.2391 | 0.0941 | 35.7908 | 0.8241 | 0.0363 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| hF2 | 0.1657 | 0.1641 |
| hour_sin | 0.1579 | 0.1565 |
| foF2 | 0.1365 | 0.1426 |
| dayofyear_cos | 0.1152 | 0.1112 |
| m_hmF2 | 0.098 | 0.0968 |
| dayofyear_sin | 0.079 | 0.0789 |
| m_hF2 | 0.0747 | 0.0754 |
| hour_cos | 0.058 | 0.0591 |
| yF2 | 0.0495 | 0.0494 |
| m_yF2 | 0.0388 | 0.0383 |
| m_foF2 | 0.021 | 0.0218 |
| hmF2 | 0.0059 | 0.0058 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.4864 | 0.4864 |
| Longitude | 0.2895 | 0.2895 |
| QD_Lat | 0.224 | 0.224 |

Tiempo: 25 s.
