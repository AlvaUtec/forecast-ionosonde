# Atención y selección de variables — TFT_v5_Helio_SZA_hmF2 (checkpoint last-epoch=2.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0662 | 0.3757 | 0.3653 | 0.259 | 0.0694 | 35.4107 | 0.7552 | 0.0062 |
| bloques | 1 | 0.0671 | 0.3224 | 0.312 | 0.3656 | 0.0588 | 39.4931 | 0.7171 | 0.0419 |
| bloques | 2 | 0.0719 | 0.3801 | 0.3823 | 0.2377 | 0.095 | 36.1738 | 0.7252 | 0.1045 |
| bloques | 3 | 0.0476 | 0.3572 | 0.3661 | 0.2767 | 0.077 | 38.0109 | 0.7418 | 0.024 |
| bloques | media | 0.0623 | 0.3599 | 0.3573 | 0.2828 | 0.0748 | 37.1881 | 0.8484 | 0.0442 |
| futuro | 0 | 0.0571 | 0.3546 | 0.3435 | 0.3019 | 0.0602 | 37.0729 | 0.738 | 0.0035 |
| futuro | 1 | 0.0886 | 0.3247 | 0.3144 | 0.3609 | 0.0642 | 38.4453 | 0.6994 | 0.0914 |
| futuro | 2 | 0.0846 | 0.3795 | 0.3572 | 0.2633 | 0.1041 | 36.2231 | 0.7144 | 0.1732 |
| futuro | 3 | 0.0528 | 0.3622 | 0.3346 | 0.3032 | 0.0764 | 38.5797 | 0.7386 | 0.0195 |
| futuro | media | 0.0682 | 0.3568 | 0.3403 | 0.3029 | 0.0739 | 37.4496 | 0.8419 | 0.0719 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| hmF2 | 0.1448 | 0.1497 |
| F107P_prev | 0.1159 | 0.0954 |
| cosSZA | 0.1073 | 0.1154 |
| dayofyear_cos | 0.0777 | 0.0659 |
| Kp_prev | 0.072 | 0.0745 |
| m_hF2 | 0.0704 | 0.0763 |
| hour_cos | 0.0658 | 0.0678 |
| foF2 | 0.0651 | 0.0674 |
| yF2 | 0.0649 | 0.068 |
| dayofyear_sin | 0.0537 | 0.0548 |
| m_foF2 | 0.0501 | 0.0519 |
| Dst_prev | 0.0341 | 0.0344 |
| m_yF2 | 0.0264 | 0.0264 |
| hour_sin | 0.0224 | 0.0226 |
| SN_prev | 0.0166 | 0.0161 |
| m_hmF2 | 0.0106 | 0.011 |
| hF2 | 0.0021 | 0.0021 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.402 | 0.402 |
| Longitude | 0.1978 | 0.1978 |
| QD_Lat | 0.4002 | 0.4002 |

Tiempo: 34 s.
