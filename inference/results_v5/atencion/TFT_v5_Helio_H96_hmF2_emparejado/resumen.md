# Atención y selección de variables — TFT_v5_Helio_H96_hmF2 (checkpoint last-epoch=0.ckpt)

2000 ventanas ({'bloques': 1500, 'futuro': 500}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y causalidad).

## Perfil de atención (promedio de cabezas y por cabeza)

| fuente | cabeza | masa_0_6h | masa_0_24h | masa_24_48h | masa_48_72h | masa_banda_22_26h | centro_masa_h | entropia | masa_decoder |
|---|---|---|---|---|---|---|---|---|---|
| bloques | 0 | 0.105 | 0.4525 | 0.4249 | 0.1226 | 0.0845 | 28.1204 | 0.8975 | 0.0363 |
| bloques | 1 | 0.1099 | 0.3961 | 0.3849 | 0.219 | 0.0677 | 31.4851 | 0.9206 | 0.032 |
| bloques | 2 | 0.1084 | 0.399 | 0.3936 | 0.2074 | 0.0732 | 30.7309 | 0.913 | 0.0606 |
| bloques | 3 | 0.1161 | 0.4596 | 0.4206 | 0.1198 | 0.0828 | 27.9178 | 0.8762 | 0.0917 |
| bloques | media | 0.1096 | 0.4268 | 0.4061 | 0.1672 | 0.0768 | 29.5628 | 0.9419 | 0.0551 |
| futuro | 0 | 0.0775 | 0.3967 | 0.3919 | 0.2114 | 0.0588 | 32.403 | 0.8938 | 0.0789 |
| futuro | 1 | 0.0807 | 0.3714 | 0.3703 | 0.2583 | 0.0645 | 33.7975 | 0.9121 | 0.0405 |
| futuro | 2 | 0.0835 | 0.3859 | 0.3792 | 0.2349 | 0.061 | 32.9304 | 0.9127 | 0.0633 |
| futuro | 3 | 0.0868 | 0.4106 | 0.3981 | 0.1913 | 0.0546 | 31.1367 | 0.8858 | 0.0956 |
| futuro | media | 0.0825 | 0.3909 | 0.3851 | 0.2239 | 0.0604 | 32.5506 | 0.9419 | 0.0696 |

## Selección de variables del encoder (media por fuente)

| variable | bloques | futuro |
|---|---|---|
| F107P_prev | 0.1507 | 0.1239 |
| m_hF2 | 0.1281 | 0.1377 |
| hour_sin | 0.1277 | 0.1392 |
| hmF2 | 0.1114 | 0.1031 |
| yF2 | 0.0934 | 0.0941 |
| dayofyear_cos | 0.0712 | 0.0743 |
| m_foF2 | 0.0635 | 0.0699 |
| hour_cos | 0.0374 | 0.0373 |
| Kp_prev | 0.0359 | 0.0403 |
| foF2 | 0.0332 | 0.037 |
| m_yF2 | 0.0325 | 0.0319 |
| Dst_prev | 0.0318 | 0.0358 |
| SN_prev | 0.0305 | 0.0234 |
| dayofyear_sin | 0.0273 | 0.0248 |
| m_hmF2 | 0.0175 | 0.0199 |
| hF2 | 0.0078 | 0.0073 |

## Estáticas

| variable | bloques | futuro |
|---|---|---|
| Latitude | 0.2749 | 0.2749 |
| Longitude | 0.2827 | 0.2827 |
| QD_Lat | 0.4424 | 0.4424 |

Tiempo: 26 s.
