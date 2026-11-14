# Ablación y Shapley — TFT_v5_Helio_hF2 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 5.4609 | 0.0622 | 4.907 | 5.9855 | 30.0905 | 21.2955 | 39.4439 | 900 |
| bloques | Entrenamiento | otros_iono | 0.1202 | 0.0104 | 0.0289 | 0.209 | 0.6621 | 21.2955 | 39.4439 | 900 |
| bloques | Entrenamiento | banderas | 0.0099 | 0.0089 | -0.0628 | 0.0884 | 0.0547 | 21.2955 | 39.4439 | 900 |
| bloques | Entrenamiento | forzantes | 0.145 | 0.0101 | 0.051 | 0.2399 | 0.7989 | 21.2955 | 39.4439 | 900 |
| bloques | Entrenamiento | geografia | 12.4124 | 0.0571 | 11.5657 | 13.1956 | 68.3938 | 21.2955 | 39.4439 | 900 |
| bloques | Zero-shot | historia | 3.8751 | 0.0393 | 3.4497 | 4.2839 | 56.2126 | 26.5752 | 33.4688 | 600 |
| bloques | Zero-shot | otros_iono | -0.0778 | 0.0139 | -0.1954 | 0.038 | -1.1288 | 26.5752 | 33.4688 | 600 |
| bloques | Zero-shot | banderas | 0.0454 | 0.0156 | -0.0162 | 0.1071 | 0.6592 | 26.5752 | 33.4688 | 600 |
| bloques | Zero-shot | forzantes | 0.0834 | 0.013 | -0.0738 | 0.2444 | 1.2091 | 26.5752 | 33.4688 | 600 |
| bloques | Zero-shot | geografia | 2.9675 | 0.1121 | 2.3909 | 3.5302 | 43.0479 | 26.5752 | 33.4688 | 600 |
| futuro | Entrenamiento | historia | 4.1855 | 0.0833 | 3.5448 | 4.8083 | 26.0596 | 21.0199 | 37.081 | 300 |
| futuro | Entrenamiento | otros_iono | 0.0718 | 0.0192 | -0.0682 | 0.1968 | 0.4469 | 21.0199 | 37.081 | 300 |
| futuro | Entrenamiento | banderas | -0.0001 | 0.0149 | -0.1022 | 0.101 | -0.0009 | 21.0199 | 37.081 | 300 |
| futuro | Entrenamiento | forzantes | 0.1618 | 0.0205 | -0.0838 | 0.4032 | 1.0074 | 21.0199 | 37.081 | 300 |
| futuro | Entrenamiento | geografia | 11.6423 | 0.1656 | 10.6032 | 12.8416 | 72.4869 | 21.0199 | 37.081 | 300 |
| futuro | Zero-shot | historia | 4.8766 | 0.0797 | 4.1524 | 5.6539 | 77.9208 | 31.13 | 37.3883 | 200 |
| futuro | Zero-shot | otros_iono | -0.0197 | 0.038 | -0.4461 | 0.2975 | -0.3154 | 31.13 | 37.3883 | 200 |
| futuro | Zero-shot | banderas | 0.149 | 0.0105 | 0.0829 | 0.2195 | 2.3816 | 31.13 | 37.3883 | 200 |
| futuro | Zero-shot | forzantes | -0.1914 | 0.0329 | -0.5299 | 0.1144 | -3.0576 | 31.13 | 37.3883 | 200 |
| futuro | Zero-shot | geografia | 1.4438 | 0.2786 | 0.2865 | 2.7251 | 23.0706 | 31.13 | 37.3883 | 200 |
| ambas | Entrenamiento | historia | 5.1571 | 0.053 | 4.726 | 5.6934 | 29.2167 | 21.2299 | 38.881 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.1086 | 0.0094 | 0.0313 | 0.191 | 0.6155 | 21.2299 | 38.881 | 1200 |
| ambas | Entrenamiento | banderas | 0.0075 | 0.0077 | -0.0545 | 0.0731 | 0.0426 | 21.2299 | 38.881 | 1200 |
| ambas | Entrenamiento | forzantes | 0.149 | 0.0059 | 0.0586 | 0.2462 | 0.8441 | 21.2299 | 38.881 | 1200 |
| ambas | Entrenamiento | geografia | 12.2289 | 0.0614 | 11.5433 | 12.9121 | 69.2811 | 21.2299 | 38.881 | 1200 |
| ambas | Zero-shot | historia | 4.1298 | 0.0255 | 3.7761 | 4.524 | 61.3451 | 27.7336 | 34.4656 | 800 |
| ambas | Zero-shot | otros_iono | -0.063 | 0.0154 | -0.1914 | 0.0589 | -0.9365 | 27.7336 | 34.4656 | 800 |
| ambas | Zero-shot | banderas | 0.0718 | 0.0125 | 0.0263 | 0.1175 | 1.0665 | 27.7336 | 34.4656 | 800 |
| ambas | Zero-shot | forzantes | 0.0135 | 0.0126 | -0.1287 | 0.1598 | 0.2003 | 27.7336 | 34.4656 | 800 |
| ambas | Zero-shot | geografia | 2.58 | 0.1257 | 2.0942 | 3.1167 | 38.3246 | 27.7336 | 34.4656 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 6.2 | 0.0633 | 29.1141 |
| bloques | Entrenamiento | foF2 | 0.3682 | 0.0115 | 1.729 |
| bloques | Entrenamiento | hmF2 | 0.0143 | 0.0006 | 0.067 |
| bloques | Entrenamiento | yF2 | -0.0065 | 0.0006 | -0.0304 |
| bloques | Entrenamiento | m_hF2 | 0.0302 | 0.0047 | 0.142 |
| bloques | Entrenamiento | m_foF2 | 0.0137 | 0.0024 | 0.0646 |
| bloques | Entrenamiento | m_hmF2 | 0.0416 | 0.0054 | 0.1955 |
| bloques | Entrenamiento | m_yF2 | 0.035 | 0.0048 | 0.1645 |
| bloques | Entrenamiento | Kp_prev | 0.1367 | 0.0059 | 0.6419 |
| bloques | Entrenamiento | F107P_prev | 0.0026 | 0.0006 | 0.0124 |
| bloques | Entrenamiento | Dst_prev | -0.0001 | 0.0001 | -0.0005 |
| bloques | Entrenamiento | SN_prev | -0.007 | 0.0003 | -0.0328 |
| bloques | Entrenamiento | estaticas | 13.001 | 0.0589 | 61.0506 |
| bloques | Zero-shot | historia | 4.0143 | 0.0508 | 15.1053 |
| bloques | Zero-shot | foF2 | -0.4038 | 0.009 | -1.5193 |
| bloques | Zero-shot | hmF2 | 0.0099 | 0.0003 | 0.0372 |
| bloques | Zero-shot | yF2 | -0.0041 | 0.0007 | -0.0153 |
| bloques | Zero-shot | m_hF2 | 0.0224 | 0.0016 | 0.0844 |
| bloques | Zero-shot | m_foF2 | 0.0149 | 0.0032 | 0.056 |
| bloques | Zero-shot | m_hmF2 | 0.0701 | 0.0039 | 0.2638 |
| bloques | Zero-shot | m_yF2 | 0.0167 | 0.0012 | 0.0627 |
| bloques | Zero-shot | Kp_prev | 0.1743 | 0.0073 | 0.656 |
| bloques | Zero-shot | F107P_prev | 0.0029 | 0.0004 | 0.0111 |
| bloques | Zero-shot | Dst_prev | -0.0003 | 0.0001 | -0.0013 |
| bloques | Zero-shot | SN_prev | -0.014 | 0.0004 | -0.0527 |
| bloques | Zero-shot | estaticas | 2.9968 | 0.1274 | 11.2766 |
| futuro | Entrenamiento | historia | 3.6471 | 0.0604 | 17.3505 |
| futuro | Entrenamiento | foF2 | 0.1726 | 0.019 | 0.821 |
| futuro | Entrenamiento | hmF2 | 0.0253 | 0.0017 | 0.1204 |
| futuro | Entrenamiento | yF2 | 0.007 | 0.0013 | 0.0333 |
| futuro | Entrenamiento | m_hF2 | -0.0304 | 0.0066 | -0.1448 |
| futuro | Entrenamiento | m_foF2 | -0.0241 | 0.0068 | -0.1148 |
| futuro | Entrenamiento | m_hmF2 | -0.0316 | 0.008 | -0.1503 |
| futuro | Entrenamiento | m_yF2 | -0.0353 | 0.0075 | -0.168 |
| futuro | Entrenamiento | Kp_prev | 0.2979 | 0.0113 | 1.4172 |
| futuro | Entrenamiento | F107P_prev | 0.0242 | 0.0017 | 0.1151 |
| futuro | Entrenamiento | Dst_prev | -0.0018 | 0.0003 | -0.0085 |
| futuro | Entrenamiento | SN_prev | -0.0019 | 0.0011 | -0.0092 |
| futuro | Entrenamiento | estaticas | 11.4402 | 0.1567 | 54.4257 |
| futuro | Zero-shot | historia | 4.059 | 0.0677 | 13.0388 |
| futuro | Zero-shot | foF2 | -0.4839 | 0.036 | -1.5546 |
| futuro | Zero-shot | hmF2 | 0.0268 | 0.0007 | 0.0861 |
| futuro | Zero-shot | yF2 | -0.019 | 0.0017 | -0.0611 |
| futuro | Zero-shot | m_hF2 | -0.011 | 0.0028 | -0.0353 |
| futuro | Zero-shot | m_foF2 | 0.1349 | 0.0026 | 0.4333 |
| futuro | Zero-shot | m_hmF2 | 0.1361 | 0.0046 | 0.4371 |
| futuro | Zero-shot | m_yF2 | 0.0528 | 0.0022 | 0.1698 |
| futuro | Zero-shot | Kp_prev | -0.28 | 0.0184 | -0.8996 |
| futuro | Zero-shot | F107P_prev | 0.0121 | 0.0016 | 0.0388 |
| futuro | Zero-shot | Dst_prev | 0.0003 | 0.0002 | 0.0011 |
| futuro | Zero-shot | SN_prev | 0.0118 | 0.0011 | 0.038 |
| futuro | Zero-shot | estaticas | 0.6327 | 0.2959 | 2.0325 |
| ambas | Entrenamiento | historia | 5.5918 | 0.0501 | 26.3392 |
| ambas | Entrenamiento | foF2 | 0.3216 | 0.0089 | 1.5148 |
| ambas | Entrenamiento | hmF2 | 0.0169 | 0.0006 | 0.0796 |
| ambas | Entrenamiento | yF2 | -0.0033 | 0.0006 | -0.0154 |
| ambas | Entrenamiento | m_hF2 | 0.0158 | 0.0038 | 0.0743 |
| ambas | Entrenamiento | m_foF2 | 0.0047 | 0.0029 | 0.0222 |
| ambas | Entrenamiento | m_hmF2 | 0.0242 | 0.0053 | 0.1139 |
| ambas | Entrenamiento | m_yF2 | 0.0183 | 0.0049 | 0.0861 |
| ambas | Entrenamiento | Kp_prev | 0.1751 | 0.0056 | 0.8248 |
| ambas | Entrenamiento | F107P_prev | 0.0078 | 0.0007 | 0.0366 |
| ambas | Entrenamiento | Dst_prev | -0.0005 | 0.0001 | -0.0024 |
| ambas | Entrenamiento | SN_prev | -0.0058 | 0.0004 | -0.0273 |
| ambas | Entrenamiento | estaticas | 12.6292 | 0.0399 | 59.4879 |
| ambas | Zero-shot | historia | 4.0256 | 0.0328 | 14.5154 |
| ambas | Zero-shot | foF2 | -0.4241 | 0.01 | -1.5294 |
| ambas | Zero-shot | hmF2 | 0.0142 | 0.0003 | 0.0512 |
| ambas | Zero-shot | yF2 | -0.0079 | 0.0006 | -0.0284 |
| ambas | Zero-shot | m_hF2 | 0.0139 | 0.0014 | 0.0502 |
| ambas | Zero-shot | m_foF2 | 0.0454 | 0.0028 | 0.1637 |
| ambas | Zero-shot | m_hmF2 | 0.0869 | 0.0032 | 0.3133 |
| ambas | Zero-shot | m_yF2 | 0.0259 | 0.0013 | 0.0933 |
| ambas | Zero-shot | Kp_prev | 0.0588 | 0.0093 | 0.2119 |
| ambas | Zero-shot | F107P_prev | 0.0053 | 0.0005 | 0.019 |
| ambas | Zero-shot | Dst_prev | -0.0002 | 0.0001 | -0.0006 |
| ambas | Zero-shot | SN_prev | -0.0074 | 0.0005 | -0.0268 |
| ambas | Zero-shot | estaticas | 2.3955 | 0.1356 | 8.6376 |

Tiempo: 2642 s.
