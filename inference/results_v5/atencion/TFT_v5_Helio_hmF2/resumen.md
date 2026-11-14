# Atención y selección de variables — TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.0441 | 0.3832 | 0.3851 | 0.2316 | 0.1021 | 38.2375 | 0.7209 | 0.0124 |
| bloques | 1 | 0.1142 | 0.3746 | 0.3663 | 0.2591 | 0.1043 | 33.5175 | 0.764 | 0.0324 |
| bloques | 2 | 0.0758 | 0.3885 | 0.385 | 0.2265 | 0.1103 | 34.9801 | 0.7262 | 0.0288 |
| bloques | 3 | 0.0416 | 0.3375 | 0.3451 | 0.3174 | 0.0843 | 40.7745 | 0.6974 | 0.0181 |
| bloques | media | 0.0686 | 0.3723 | 0.3717 | 0.256 | 0.1007 | 36.8046 | 0.8449 | 0.0229 |
| futuro | 0 | 0.0526 | 0.3823 | 0.3471 | 0.2706 | 0.1139 | 38.8971 | 0.7104 | 0.0092 |
| futuro | 1 | 0.1269 | 0.3641 | 0.3467 | 0.2892 | 0.0802 | 34.3072 | 0.7674 | 0.0445 |
| futuro | 2 | 0.0827 | 0.3748 | 0.373 | 0.2522 | 0.0961 | 35.8165 | 0.7222 | 0.0498 |
| futuro | 3 | 0.0474 | 0.3025 | 0.2977 | 0.3998 | 0.0836 | 43.6388 | 0.7054 | 0.0118 |
| futuro | media | 0.0771 | 0.3565 | 0.3425 | 0.301 | 0.0942 | 38.1354 | 0.8441 | 0.0288 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| hmF2 | 0.1309 | 0.1298 |
| yF2 | 0.1244 | 0.127 |
| hour_sin | 0.0937 | 0.0968 |
| F107P_prev | 0.0855 | 0.0826 |
| m_hF2 | 0.0833 | 0.0856 |
| Kp_prev | 0.0776 | 0.0767 |
| foF2 | 0.0717 | 0.0709 |
| dayofyear_cos | 0.0589 | 0.0615 |
| Dst_prev | 0.0587 | 0.0585 |
| dayofyear_sin | 0.0583 | 0.0568 |
| m_hmF2 | 0.0454 | 0.0452 |
| SN_prev | 0.0437 | 0.039 |
| m_foF2 | 0.0296 | 0.0312 |
| m_yF2 | 0.0277 | 0.0278 |
| hF2 | 0.0062 | 0.0062 |
| hour_cos | 0.0042 | 0.0044 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.2599 | 0.2599 |
| Longitude | 0.2895 | 0.2895 |
| QD_Lat | 0.4505 | 0.4505 |

Tiempo: 25 s.
