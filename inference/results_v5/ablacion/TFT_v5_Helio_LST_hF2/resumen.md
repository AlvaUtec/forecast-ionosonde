# Ablación y Shapley — TFT_v5_Helio_LST_hF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.5948 | 0.0491 | 3.1661 | 4.0726 | 21.46 | 22.0759 | 38.8269 | 900 |
| bloques | Entrenamiento | otros_iono | 0.0639 | 0.009 | -0.0226 | 0.1515 | 0.3813 | 22.0759 | 38.8269 | 900 |
| bloques | Entrenamiento | banderas | -0.078 | 0.0118 | -0.1683 | 0.0127 | -0.4655 | 22.0759 | 38.8269 | 900 |
| bloques | Entrenamiento | forzantes | 0.0264 | 0.0067 | -0.1168 | 0.1651 | 0.1576 | 22.0759 | 38.8269 | 900 |
| bloques | Entrenamiento | geografia | 13.144 | 0.0402 | 12.1229 | 13.9858 | 78.4665 | 22.0759 | 38.8269 | 900 |
| bloques | Zero-shot | historia | 2.5235 | 0.0406 | 2.1743 | 2.9164 | 18.2112 | 21.6701 | 35.5269 | 600 |
| bloques | Zero-shot | otros_iono | 0.0465 | 0.0083 | -0.0145 | 0.1108 | 0.3359 | 21.6701 | 35.5269 | 600 |
| bloques | Zero-shot | banderas | 0.0669 | 0.0158 | 0.0053 | 0.1343 | 0.4825 | 21.6701 | 35.5269 | 600 |
| bloques | Zero-shot | forzantes | -0.0269 | 0.0099 | -0.1619 | 0.1194 | -0.1938 | 21.6701 | 35.5269 | 600 |
| bloques | Zero-shot | geografia | 11.2468 | 0.0643 | 10.5466 | 11.9384 | 81.1643 | 21.6701 | 35.5269 | 600 |
| futuro | Entrenamiento | historia | 2.0934 | 0.0729 | 1.5329 | 2.5953 | 14.3192 | 20.8056 | 35.425 | 300 |
| futuro | Entrenamiento | otros_iono | 0.2004 | 0.0161 | 0.0669 | 0.3212 | 1.3706 | 20.8056 | 35.425 | 300 |
| futuro | Entrenamiento | banderas | 0.0594 | 0.0353 | -0.0531 | 0.1639 | 0.4064 | 20.8056 | 35.425 | 300 |
| futuro | Entrenamiento | forzantes | 0.35 | 0.0261 | 0.0623 | 0.6587 | 2.3943 | 20.8056 | 35.425 | 300 |
| futuro | Entrenamiento | geografia | 11.9162 | 0.0959 | 10.7215 | 13.1089 | 81.5095 | 20.8056 | 35.425 | 300 |
| futuro | Zero-shot | historia | 3.5464 | 0.0702 | 2.9629 | 4.1279 | 23.3932 | 23.838 | 38.9981 | 200 |
| futuro | Zero-shot | otros_iono | 0.3277 | 0.013 | 0.1946 | 0.4522 | 2.1618 | 23.838 | 38.9981 | 200 |
| futuro | Zero-shot | banderas | 0.0919 | 0.0176 | -0.0412 | 0.2194 | 0.6063 | 23.838 | 38.9981 | 200 |
| futuro | Zero-shot | forzantes | -0.1241 | 0.0209 | -0.6823 | 0.3404 | -0.8186 | 23.838 | 38.9981 | 200 |
| futuro | Zero-shot | geografia | 11.3181 | 0.1552 | 10.0602 | 12.4923 | 74.6573 | 23.838 | 38.9981 | 200 |
| ambas | Entrenamiento | historia | 3.2371 | 0.0416 | 2.8997 | 3.6725 | 19.9288 | 21.7732 | 38.0164 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.0964 | 0.0068 | 0.0278 | 0.1622 | 0.5934 | 21.7732 | 38.0164 | 1200 |
| ambas | Entrenamiento | banderas | -0.0452 | 0.012 | -0.1224 | 0.0219 | -0.2785 | 21.7732 | 38.0164 | 1200 |
| ambas | Entrenamiento | forzantes | 0.1035 | 0.009 | -0.0257 | 0.2267 | 0.6372 | 21.7732 | 38.0164 | 1200 |
| ambas | Entrenamiento | geografia | 12.8515 | 0.0253 | 12.1046 | 13.5561 | 79.1191 | 21.7732 | 38.0164 | 1200 |
| ambas | Zero-shot | historia | 2.7836 | 0.0339 | 2.4811 | 3.1064 | 19.6194 | 22.2215 | 36.4097 | 800 |
| ambas | Zero-shot | otros_iono | 0.1181 | 0.0075 | 0.064 | 0.1736 | 0.8321 | 22.2215 | 36.4097 | 800 |
| ambas | Zero-shot | banderas | 0.0732 | 0.0146 | 0.0162 | 0.1332 | 0.5162 | 22.2215 | 36.4097 | 800 |
| ambas | Zero-shot | forzantes | -0.0516 | 0.0077 | -0.2256 | 0.1305 | -0.3636 | 22.2215 | 36.4097 | 800 |
| ambas | Zero-shot | geografia | 11.2649 | 0.0747 | 10.6441 | 11.8608 | 79.396 | 22.2215 | 36.4097 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 6.5525 | 0.0853 | 29.6817 |
| bloques | Entrenamiento | foF2 | 0.246 | 0.0164 | 1.1145 |
| bloques | Entrenamiento | hmF2 | -0.0028 | 0.0018 | -0.0126 |
| bloques | Entrenamiento | yF2 | -0.0144 | 0.0011 | -0.0654 |
| bloques | Entrenamiento | m_hF2 | -0.1406 | 0.01 | -0.637 |
| bloques | Entrenamiento | m_foF2 | -0.0848 | 0.0051 | -0.3843 |
| bloques | Entrenamiento | m_hmF2 | -0.0447 | 0.012 | -0.2024 |
| bloques | Entrenamiento | m_yF2 | -0.0435 | 0.0078 | -0.1971 |
| bloques | Entrenamiento | Kp_prev | -0.1264 | 0.0135 | -0.5727 |
| bloques | Entrenamiento | F107P_prev | 0.0202 | 0.0013 | 0.0914 |
| bloques | Entrenamiento | Dst_prev | -0.0012 | 0.0003 | -0.0054 |
| bloques | Entrenamiento | SN_prev | -0.0069 | 0.0012 | -0.0311 |
| bloques | Entrenamiento | lst_sin | 7.2352 | 0.0464 | 32.7742 |
| bloques | Entrenamiento | lst_cos | 9.7239 | 0.0583 | 44.0477 |
| bloques | Entrenamiento | estaticas | 7.4854 | 0.1141 | 33.9074 |
| bloques | Zero-shot | historia | 5.3828 | 0.0243 | 24.8396 |
| bloques | Zero-shot | foF2 | 0.0516 | 0.0106 | 0.2382 |
| bloques | Zero-shot | hmF2 | -0.0024 | 0.0014 | -0.0109 |
| bloques | Zero-shot | yF2 | -0.0006 | 0.0012 | -0.0028 |
| bloques | Zero-shot | m_hF2 | 0.0189 | 0.0048 | 0.087 |
| bloques | Zero-shot | m_foF2 | 0.0035 | 0.003 | 0.0164 |
| bloques | Zero-shot | m_hmF2 | 0.1501 | 0.0051 | 0.6925 |
| bloques | Zero-shot | m_yF2 | 0.0175 | 0.0035 | 0.0806 |
| bloques | Zero-shot | Kp_prev | 0.0667 | 0.012 | 0.308 |
| bloques | Zero-shot | F107P_prev | -0.0025 | 0.0004 | -0.0117 |
| bloques | Zero-shot | Dst_prev | -0.0015 | 0.0001 | -0.0068 |
| bloques | Zero-shot | SN_prev | -0.0039 | 0.0004 | -0.018 |
| bloques | Zero-shot | lst_sin | 2.7576 | 0.0305 | 12.7253 |
| bloques | Zero-shot | lst_cos | 8.8829 | 0.0368 | 40.9916 |
| bloques | Zero-shot | estaticas | 3.4848 | 0.0893 | 16.0812 |
| futuro | Entrenamiento | historia | 4.1515 | 0.0657 | 19.9537 |
| futuro | Entrenamiento | foF2 | 0.3141 | 0.0212 | 1.5095 |
| futuro | Entrenamiento | hmF2 | 0.0138 | 0.0024 | 0.0661 |
| futuro | Entrenamiento | yF2 | -0.0098 | 0.0014 | -0.0469 |
| futuro | Entrenamiento | m_hF2 | 0.1053 | 0.0222 | 0.5063 |
| futuro | Entrenamiento | m_foF2 | 0.0547 | 0.0141 | 0.2627 |
| futuro | Entrenamiento | m_hmF2 | 0.1887 | 0.0186 | 0.9069 |
| futuro | Entrenamiento | m_yF2 | 0.1499 | 0.0198 | 0.7205 |
| futuro | Entrenamiento | Kp_prev | 0.648 | 0.0191 | 3.1147 |
| futuro | Entrenamiento | F107P_prev | -0 | 0.0038 | -0.0002 |
| futuro | Entrenamiento | Dst_prev | 0.0135 | 0.0006 | 0.0648 |
| futuro | Entrenamiento | SN_prev | 0.0274 | 0.0014 | 0.1315 |
| futuro | Entrenamiento | lst_sin | 6.3729 | 0.057 | 30.6305 |
| futuro | Entrenamiento | lst_cos | 8.5394 | 0.0679 | 41.0438 |
| futuro | Entrenamiento | estaticas | 8.3737 | 0.1633 | 40.2474 |
| futuro | Zero-shot | historia | 6.5006 | 0.0657 | 27.2698 |
| futuro | Zero-shot | foF2 | 0.5075 | 0.0203 | 2.129 |
| futuro | Zero-shot | hmF2 | 0.0266 | 0.0026 | 0.1114 |
| futuro | Zero-shot | yF2 | -0.0196 | 0.0029 | -0.082 |
| futuro | Zero-shot | m_hF2 | 0.2526 | 0.0146 | 1.0596 |
| futuro | Zero-shot | m_foF2 | 0.1122 | 0.0078 | 0.4708 |
| futuro | Zero-shot | m_hmF2 | 0.2154 | 0.0137 | 0.9037 |
| futuro | Zero-shot | m_yF2 | 0.1474 | 0.0115 | 0.6185 |
| futuro | Zero-shot | Kp_prev | 0.1243 | 0.0295 | 0.5215 |
| futuro | Zero-shot | F107P_prev | -0.0356 | 0.0013 | -0.1493 |
| futuro | Zero-shot | Dst_prev | 0.0063 | 0.0007 | 0.0264 |
| futuro | Zero-shot | SN_prev | -0.0043 | 0.0015 | -0.0182 |
| futuro | Zero-shot | lst_sin | 3.5583 | 0.062 | 14.9271 |
| futuro | Zero-shot | lst_cos | 9.2871 | 0.0907 | 38.9591 |
| futuro | Zero-shot | estaticas | 3.5013 | 0.1904 | 14.6879 |
| ambas | Entrenamiento | historia | 5.9805 | 0.055 | 27.4671 |
| ambas | Entrenamiento | foF2 | 0.2622 | 0.0122 | 1.2044 |
| ambas | Entrenamiento | hmF2 | 0.0012 | 0.0016 | 0.0053 |
| ambas | Entrenamiento | yF2 | -0.0133 | 0.0008 | -0.0612 |
| ambas | Entrenamiento | m_hF2 | -0.082 | 0.0099 | -0.3767 |
| ambas | Entrenamiento | m_foF2 | -0.0516 | 0.0063 | -0.237 |
| ambas | Entrenamiento | m_hmF2 | 0.0109 | 0.0112 | 0.0502 |
| ambas | Entrenamiento | m_yF2 | 0.0026 | 0.0084 | 0.0118 |
| ambas | Entrenamiento | Kp_prev | 0.0581 | 0.0109 | 0.2667 |
| ambas | Entrenamiento | F107P_prev | 0.0154 | 0.0014 | 0.0706 |
| ambas | Entrenamiento | Dst_prev | 0.0023 | 0.0003 | 0.0106 |
| ambas | Entrenamiento | SN_prev | 0.0013 | 0.001 | 0.0059 |
| ambas | Entrenamiento | lst_sin | 7.0297 | 0.0402 | 32.2862 |
| ambas | Entrenamiento | lst_cos | 9.4417 | 0.0536 | 43.3639 |
| ambas | Entrenamiento | estaticas | 7.697 | 0.1151 | 35.3508 |
| ambas | Zero-shot | historia | 5.6671 | 0.026 | 25.5026 |
| ambas | Zero-shot | foF2 | 0.1676 | 0.0097 | 0.754 |
| ambas | Zero-shot | hmF2 | 0.005 | 0.0011 | 0.0225 |
| ambas | Zero-shot | yF2 | -0.0054 | 0.0013 | -0.0244 |
| ambas | Zero-shot | m_hF2 | 0.0783 | 0.0031 | 0.3524 |
| ambas | Zero-shot | m_foF2 | 0.0312 | 0.0028 | 0.1403 |
| ambas | Zero-shot | m_hmF2 | 0.1667 | 0.0059 | 0.7501 |
| ambas | Zero-shot | m_yF2 | 0.0505 | 0.004 | 0.2273 |
| ambas | Zero-shot | Kp_prev | 0.0814 | 0.0128 | 0.3662 |
| ambas | Zero-shot | F107P_prev | -0.0109 | 0.0004 | -0.0492 |
| ambas | Zero-shot | Dst_prev | 0.0005 | 0.0002 | 0.0023 |
| ambas | Zero-shot | SN_prev | -0.004 | 0.0005 | -0.0181 |
| ambas | Zero-shot | lst_sin | 2.9612 | 0.0327 | 13.326 |
| ambas | Zero-shot | lst_cos | 8.9857 | 0.0362 | 40.4371 |
| ambas | Zero-shot | estaticas | 3.489 | 0.078 | 15.7011 |

Tiempo: 2700 s.
