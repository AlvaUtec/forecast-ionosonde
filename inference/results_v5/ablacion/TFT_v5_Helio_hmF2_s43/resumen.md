# Ablación y Shapley — TFT_v5_Helio_hmF2_s43 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 5.2722 | 0.0661 | 4.8177 | 5.7472 | 25.6131 | 18.2487 | 38.8326 | 900 |
| bloques | Entrenamiento | otros_iono | 0.6204 | 0.0277 | 0.4968 | 0.7451 | 3.0142 | 18.2487 | 38.8326 | 900 |
| bloques | Entrenamiento | banderas | 0.0369 | 0.0083 | -0.0029 | 0.0797 | 0.1792 | 18.2487 | 38.8326 | 900 |
| bloques | Entrenamiento | forzantes | 0.0705 | 0.0119 | -0.0395 | 0.182 | 0.3426 | 18.2487 | 38.8326 | 900 |
| bloques | Entrenamiento | geografia | 14.5839 | 0.0565 | 13.7394 | 15.425 | 70.8509 | 18.2487 | 38.8326 | 900 |
| bloques | Zero-shot | historia | 6.5822 | 0.0502 | 6.1034 | 7.0346 | 62.4162 | 23.333 | 33.8787 | 600 |
| bloques | Zero-shot | otros_iono | 0.3786 | 0.019 | 0.24 | 0.5281 | 3.5904 | 23.333 | 33.8787 | 600 |
| bloques | Zero-shot | banderas | -0.0473 | 0.01 | -0.1321 | 0.022 | -0.4486 | 23.333 | 33.8787 | 600 |
| bloques | Zero-shot | forzantes | 0.1591 | 0.0159 | -0.009 | 0.3401 | 1.5088 | 23.333 | 33.8787 | 600 |
| bloques | Zero-shot | geografia | 3.473 | 0.1098 | 2.6457 | 4.2132 | 32.9331 | 23.333 | 33.8787 | 600 |
| futuro | Entrenamiento | historia | 6.3886 | 0.0714 | 5.6675 | 7.1743 | 26.5477 | 18.8562 | 42.9208 | 300 |
| futuro | Entrenamiento | otros_iono | 0.4534 | 0.0499 | 0.2052 | 0.6908 | 1.884 | 18.8562 | 42.9208 | 300 |
| futuro | Entrenamiento | banderas | 0.0304 | 0.0201 | -0.0802 | 0.1508 | 0.1264 | 18.8562 | 42.9208 | 300 |
| futuro | Entrenamiento | forzantes | 0.1816 | 0.0309 | -0.0753 | 0.4955 | 0.7545 | 18.8562 | 42.9208 | 300 |
| futuro | Entrenamiento | geografia | 17.0106 | 0.1742 | 15.5639 | 18.3598 | 70.6875 | 18.8562 | 42.9208 | 300 |
| futuro | Zero-shot | historia | 5.8529 | 0.0944 | 4.9289 | 6.9157 | 66.1432 | 25.681 | 34.5298 | 200 |
| futuro | Zero-shot | otros_iono | 0.0568 | 0.063 | -0.2609 | 0.3675 | 0.6416 | 25.681 | 34.5298 | 200 |
| futuro | Zero-shot | banderas | -0.122 | 0.0164 | -0.2034 | -0.0378 | -1.3789 | 25.681 | 34.5298 | 200 |
| futuro | Zero-shot | forzantes | 0.2522 | 0.0371 | -0.0764 | 0.6272 | 2.8498 | 25.681 | 34.5298 | 200 |
| futuro | Zero-shot | geografia | 2.809 | 0.3599 | 0.8858 | 4.3578 | 31.7443 | 25.681 | 34.5298 | 200 |
| ambas | Entrenamiento | historia | 5.5389 | 0.055 | 5.1601 | 5.9587 | 25.864 | 18.3939 | 39.8094 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.5805 | 0.0268 | 0.4571 | 0.6975 | 2.7108 | 18.3939 | 39.8094 | 1200 |
| ambas | Entrenamiento | banderas | 0.0353 | 0.0072 | -0.0014 | 0.0728 | 0.165 | 18.3939 | 39.8094 | 1200 |
| ambas | Entrenamiento | forzantes | 0.0971 | 0.012 | -0.0158 | 0.1966 | 0.4532 | 18.3939 | 39.8094 | 1200 |
| ambas | Entrenamiento | geografia | 15.1637 | 0.0576 | 14.4899 | 15.892 | 70.807 | 18.3939 | 39.8094 | 1200 |
| ambas | Zero-shot | historia | 6.3958 | 0.0343 | 6.0009 | 6.7975 | 63.25 | 23.9333 | 34.0452 | 800 |
| ambas | Zero-shot | otros_iono | 0.2964 | 0.0127 | 0.1579 | 0.4378 | 2.9307 | 23.9333 | 34.0452 | 800 |
| ambas | Zero-shot | banderas | -0.0664 | 0.0072 | -0.1355 | -0.0141 | -0.6567 | 23.9333 | 34.0452 | 800 |
| ambas | Zero-shot | forzantes | 0.1829 | 0.019 | 0.0377 | 0.3422 | 1.8088 | 23.9333 | 34.0452 | 800 |
| ambas | Zero-shot | geografia | 3.3033 | 0.1174 | 2.5581 | 4.032 | 32.6671 | 23.9333 | 34.0452 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 5.7618 | 0.0826 | 31.5736 |
| bloques | Entrenamiento | foF2 | 0.6625 | 0.0213 | 3.6305 |
| bloques | Entrenamiento | hF2 | -0.0001 | 0.001 | -0.0005 |
| bloques | Entrenamiento | yF2 | -0.0017 | 0.0005 | -0.0094 |
| bloques | Entrenamiento | m_hmF2 | 0.023 | 0.0073 | 0.126 |
| bloques | Entrenamiento | m_foF2 | -0.0055 | 0.002 | -0.0301 |
| bloques | Entrenamiento | m_hF2 | 0.0375 | 0.0027 | 0.2053 |
| bloques | Entrenamiento | m_yF2 | 0.0393 | 0.0029 | 0.2154 |
| bloques | Entrenamiento | Kp_prev | 0.2183 | 0.0071 | 1.1963 |
| bloques | Entrenamiento | F107P_prev | 0.0107 | 0.0005 | 0.0586 |
| bloques | Entrenamiento | Dst_prev | -0.0014 | 0.0001 | -0.0079 |
| bloques | Entrenamiento | SN_prev | 0.0132 | 0.0005 | 0.0722 |
| bloques | Entrenamiento | estaticas | 14.7951 | 0.0469 | 81.0748 |
| bloques | Zero-shot | historia | 5.9625 | 0.0235 | 25.5537 |
| bloques | Zero-shot | foF2 | 0.6931 | 0.0094 | 2.9703 |
| bloques | Zero-shot | hF2 | -0.0292 | 0.0015 | -0.1251 |
| bloques | Zero-shot | yF2 | 0.0039 | 0.0003 | 0.0166 |
| bloques | Zero-shot | m_hmF2 | -0.0245 | 0.0111 | -0.1051 |
| bloques | Zero-shot | m_foF2 | 0.0365 | 0.0029 | 0.1563 |
| bloques | Zero-shot | m_hF2 | 0.0084 | 0.005 | 0.036 |
| bloques | Zero-shot | m_yF2 | 0.0235 | 0.0027 | 0.1009 |
| bloques | Zero-shot | Kp_prev | 0.2791 | 0.0103 | 1.1962 |
| bloques | Zero-shot | F107P_prev | -0.0015 | 0.0002 | -0.0065 |
| bloques | Zero-shot | Dst_prev | 0.0018 | 0.0001 | 0.0075 |
| bloques | Zero-shot | SN_prev | -0.0056 | 0.0004 | -0.024 |
| bloques | Zero-shot | estaticas | 2.5667 | 0.1079 | 11.0004 |
| futuro | Entrenamiento | historia | 5.632 | 0.0586 | 29.8679 |
| futuro | Entrenamiento | foF2 | 0.5504 | 0.029 | 2.9187 |
| futuro | Entrenamiento | hF2 | -0.0037 | 0.0015 | -0.0195 |
| futuro | Entrenamiento | yF2 | -0.0136 | 0.0009 | -0.0719 |
| futuro | Entrenamiento | m_hmF2 | 0.0334 | 0.0217 | 0.1774 |
| futuro | Entrenamiento | m_foF2 | -0.0212 | 0.0034 | -0.1126 |
| futuro | Entrenamiento | m_hF2 | 0.031 | 0.0068 | 0.1645 |
| futuro | Entrenamiento | m_yF2 | -0.0128 | 0.0101 | -0.0679 |
| futuro | Entrenamiento | Kp_prev | 0.2099 | 0.0159 | 1.113 |
| futuro | Entrenamiento | F107P_prev | -0.003 | 0.0012 | -0.0159 |
| futuro | Entrenamiento | Dst_prev | -0.0003 | 0.0001 | -0.0018 |
| futuro | Entrenamiento | SN_prev | -0.006 | 0.0007 | -0.0316 |
| futuro | Entrenamiento | estaticas | 16.3694 | 0.193 | 86.8115 |
| futuro | Zero-shot | historia | 4.847 | 0.0482 | 18.8739 |
| futuro | Zero-shot | foF2 | 0.2128 | 0.0544 | 0.8286 |
| futuro | Zero-shot | hF2 | -0.0391 | 0.0032 | -0.1524 |
| futuro | Zero-shot | yF2 | 0.0018 | 0.0008 | 0.0069 |
| futuro | Zero-shot | m_hmF2 | 0.0093 | 0.0099 | 0.0364 |
| futuro | Zero-shot | m_foF2 | 0.0069 | 0.0032 | 0.0269 |
| futuro | Zero-shot | m_hF2 | -0.0479 | 0.0085 | -0.1865 |
| futuro | Zero-shot | m_yF2 | -0.0048 | 0.0045 | -0.0188 |
| futuro | Zero-shot | Kp_prev | 0.2888 | 0.0253 | 1.1245 |
| futuro | Zero-shot | F107P_prev | -0.0159 | 0.0008 | -0.0619 |
| futuro | Zero-shot | Dst_prev | -0.0025 | 0.0003 | -0.0098 |
| futuro | Zero-shot | SN_prev | -0.0003 | 0.0008 | -0.001 |
| futuro | Zero-shot | estaticas | 1.3133 | 0.3071 | 5.114 |
| ambas | Entrenamiento | historia | 5.7308 | 0.0723 | 31.1558 |
| ambas | Entrenamiento | foF2 | 0.6357 | 0.0183 | 3.4562 |
| ambas | Entrenamiento | hF2 | -0.0009 | 0.0008 | -0.0052 |
| ambas | Entrenamiento | yF2 | -0.0046 | 0.0003 | -0.0247 |
| ambas | Entrenamiento | m_hmF2 | 0.0255 | 0.0067 | 0.1386 |
| ambas | Entrenamiento | m_foF2 | -0.0093 | 0.0018 | -0.0503 |
| ambas | Entrenamiento | m_hF2 | 0.0359 | 0.0028 | 0.1953 |
| ambas | Entrenamiento | m_yF2 | 0.0269 | 0.0021 | 0.146 |
| ambas | Entrenamiento | Kp_prev | 0.2163 | 0.0061 | 1.1759 |
| ambas | Entrenamiento | F107P_prev | 0.0074 | 0.0005 | 0.0403 |
| ambas | Entrenamiento | Dst_prev | -0.0012 | 0.0001 | -0.0064 |
| ambas | Entrenamiento | SN_prev | 0.0086 | 0.0004 | 0.0468 |
| ambas | Entrenamiento | estaticas | 15.1712 | 0.0636 | 82.4799 |
| ambas | Zero-shot | historia | 5.6773 | 0.0236 | 23.7214 |
| ambas | Zero-shot | foF2 | 0.5703 | 0.0134 | 2.3828 |
| ambas | Zero-shot | hF2 | -0.0317 | 0.0015 | -0.1326 |
| ambas | Zero-shot | yF2 | 0.0033 | 0.0003 | 0.014 |
| ambas | Zero-shot | m_hmF2 | -0.0159 | 0.0081 | -0.0663 |
| ambas | Zero-shot | m_foF2 | 0.0289 | 0.0021 | 0.1208 |
| ambas | Zero-shot | m_hF2 | -0.006 | 0.0032 | -0.0251 |
| ambas | Zero-shot | m_yF2 | 0.0163 | 0.0016 | 0.068 |
| ambas | Zero-shot | Kp_prev | 0.2816 | 0.0116 | 1.1765 |
| ambas | Zero-shot | F107P_prev | -0.0052 | 0.0002 | -0.0217 |
| ambas | Zero-shot | Dst_prev | 0.0007 | 0.0001 | 0.0028 |
| ambas | Zero-shot | SN_prev | -0.0042 | 0.0003 | -0.0177 |
| ambas | Zero-shot | estaticas | 2.2463 | 0.1095 | 9.3856 |

Tiempo: 2658 s.
