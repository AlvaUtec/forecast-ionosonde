# Ablación y Shapley — TFT_v5_Helio_LST_foF2 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.3054 | 0.0023 | 0.275 | 0.3341 | 21.1188 | 0.5098 | 1.9559 | 900 |
| bloques | Entrenamiento | otros_iono | 0.0018 | 0.0004 | -0.0007 | 0.0044 | 0.1273 | 0.5098 | 1.9559 | 900 |
| bloques | Entrenamiento | banderas | 0.0011 | 0.0002 | 0.0001 | 0.0022 | 0.0741 | 0.5098 | 1.9559 | 900 |
| bloques | Entrenamiento | forzantes | 0.0035 | 0.0002 | 0.0001 | 0.0068 | 0.24 | 0.5098 | 1.9559 | 900 |
| bloques | Entrenamiento | geografia | 1.1343 | 0.0045 | 1.0985 | 1.1797 | 78.4397 | 0.5098 | 1.9559 | 900 |
| bloques | Zero-shot | historia | 0.1855 | 0.0037 | 0.1576 | 0.2161 | 16.2345 | 0.5077 | 1.6503 | 600 |
| bloques | Zero-shot | otros_iono | 0.0026 | 0.0001 | 0.0015 | 0.0035 | 0.2272 | 0.5077 | 1.6503 | 600 |
| bloques | Zero-shot | banderas | 0 | 0.0001 | -0.0007 | 0.001 | 0.0039 | 0.5077 | 1.6503 | 600 |
| bloques | Zero-shot | forzantes | 0.0036 | 0.0003 | -0.0004 | 0.0081 | 0.3152 | 0.5077 | 1.6503 | 600 |
| bloques | Zero-shot | geografia | 0.9509 | 0.0031 | 0.9091 | 0.9903 | 83.2191 | 0.5077 | 1.6503 | 600 |
| futuro | Entrenamiento | historia | 0.4961 | 0.0075 | 0.4391 | 0.5588 | 26.7484 | 0.6367 | 2.4913 | 300 |
| futuro | Entrenamiento | otros_iono | -0.0073 | 0.0008 | -0.0123 | -0.0026 | -0.3919 | 0.6367 | 2.4913 | 300 |
| futuro | Entrenamiento | banderas | -0.0017 | 0.0005 | -0.0041 | 0.0002 | -0.0895 | 0.6367 | 2.4913 | 300 |
| futuro | Entrenamiento | forzantes | 0.0024 | 0.0004 | -0.0029 | 0.0095 | 0.1306 | 0.6367 | 2.4913 | 300 |
| futuro | Entrenamiento | geografia | 1.365 | 0.008 | 1.2696 | 1.4407 | 73.6023 | 0.6367 | 2.4913 | 300 |
| futuro | Zero-shot | historia | 0.4912 | 0.0087 | 0.4187 | 0.5732 | 29.988 | 0.6065 | 2.2444 | 200 |
| futuro | Zero-shot | otros_iono | -0.0011 | 0.0004 | -0.0045 | 0.0022 | -0.0698 | 0.6065 | 2.2444 | 200 |
| futuro | Zero-shot | banderas | -0.0018 | 0.0004 | -0.0033 | -0.0005 | -0.1092 | 0.6065 | 2.2444 | 200 |
| futuro | Zero-shot | forzantes | 0.0122 | 0.0007 | 0.0035 | 0.0207 | 0.7445 | 0.6065 | 2.2444 | 200 |
| futuro | Zero-shot | geografia | 1.1374 | 0.0134 | 1.0494 | 1.2244 | 69.4465 | 0.6065 | 2.2444 | 200 |
| ambas | Entrenamiento | historia | 0.3508 | 0.003 | 0.324 | 0.3803 | 22.7302 | 0.5401 | 2.0834 | 1200 |
| ambas | Entrenamiento | otros_iono | -0.0003 | 0.0004 | -0.0023 | 0.0021 | -0.0213 | 0.5401 | 2.0834 | 1200 |
| ambas | Entrenamiento | banderas | 0.0004 | 0.0002 | -0.0005 | 0.0013 | 0.0273 | 0.5401 | 2.0834 | 1200 |
| ambas | Entrenamiento | forzantes | 0.0032 | 0.0002 | 0.0005 | 0.0062 | 0.2087 | 0.5401 | 2.0834 | 1200 |
| ambas | Entrenamiento | geografia | 1.1892 | 0.0047 | 1.1547 | 1.2253 | 77.0551 | 0.5401 | 2.0834 | 1200 |
| ambas | Zero-shot | historia | 0.2634 | 0.004 | 0.2347 | 0.2988 | 20.7576 | 0.5329 | 1.8016 | 800 |
| ambas | Zero-shot | otros_iono | 0.0016 | 0.0001 | 0.0005 | 0.0028 | 0.1296 | 0.5329 | 1.8016 | 800 |
| ambas | Zero-shot | banderas | -0.0004 | 0.0001 | -0.001 | 0.0003 | -0.0333 | 0.5329 | 1.8016 | 800 |
| ambas | Zero-shot | forzantes | 0.0058 | 0.0003 | 0.0024 | 0.0097 | 0.4564 | 0.5329 | 1.8016 | 800 |
| ambas | Zero-shot | geografia | 0.9984 | 0.0036 | 0.9587 | 1.0435 | 78.6897 | 0.5329 | 1.8016 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.4929 | 0.0026 | 96.6698 |
| bloques | Entrenamiento | hF2 | 0 | 0 | 0.0034 |
| bloques | Entrenamiento | hmF2 | -0.0001 | 0 | -0.0171 |
| bloques | Entrenamiento | yF2 | 0 | 0 | 0.0024 |
| bloques | Entrenamiento | scaleF2 | 0.0119 | 0.0003 | 2.3363 |
| bloques | Entrenamiento | m_foF2 | 0 | 0 | 0.0096 |
| bloques | Entrenamiento | m_hF2 | -0.0001 | 0 | -0.0245 |
| bloques | Entrenamiento | m_hmF2 | 0.0003 | 0 | 0.0546 |
| bloques | Entrenamiento | m_yF2 | 0.0004 | 0 | 0.0692 |
| bloques | Entrenamiento | m_scaleF2 | 0.0027 | 0.0001 | 0.5321 |
| bloques | Entrenamiento | Kp_prev | 0.0029 | 0.0003 | 0.5598 |
| bloques | Entrenamiento | F107P_prev | 0.0009 | 0 | 0.1833 |
| bloques | Entrenamiento | Dst_prev | 0 | 0 | 0.0074 |
| bloques | Entrenamiento | SN_prev | 0.0002 | 0 | 0.0356 |
| bloques | Entrenamiento | lst_sin | 0.16 | 0.0009 | 31.3903 |
| bloques | Entrenamiento | lst_cos | 1.0692 | 0.0031 | 209.72 |
| bloques | Entrenamiento | estaticas | 0.381 | 0.0029 | 74.7368 |
| bloques | Zero-shot | historia | 0.3049 | 0.0043 | 60.051 |
| bloques | Zero-shot | hF2 | 0 | 0 | 0.0044 |
| bloques | Zero-shot | hmF2 | 0.0004 | 0 | 0.0729 |
| bloques | Zero-shot | yF2 | -0 | 0 | -0.004 |
| bloques | Zero-shot | scaleF2 | 0.0013 | 0.0002 | 0.2509 |
| bloques | Zero-shot | m_foF2 | -0.0004 | 0 | -0.0741 |
| bloques | Zero-shot | m_hF2 | -0.0004 | 0 | -0.0753 |
| bloques | Zero-shot | m_hmF2 | -0.0001 | 0 | -0.0268 |
| bloques | Zero-shot | m_yF2 | -0.0003 | 0 | -0.0498 |
| bloques | Zero-shot | m_scaleF2 | -0.0005 | 0.0001 | -0.0952 |
| bloques | Zero-shot | Kp_prev | 0.0048 | 0.0002 | 0.9407 |
| bloques | Zero-shot | F107P_prev | 0.0003 | 0 | 0.0661 |
| bloques | Zero-shot | Dst_prev | -0.0001 | 0 | -0.0262 |
| bloques | Zero-shot | SN_prev | 0.0002 | 0 | 0.0492 |
| bloques | Zero-shot | lst_sin | 0.0838 | 0.0008 | 16.4972 |
| bloques | Zero-shot | lst_cos | 0.9334 | 0.003 | 183.835 |
| bloques | Zero-shot | estaticas | 0.2043 | 0.0047 | 40.2296 |
| futuro | Entrenamiento | historia | 0.7028 | 0.0094 | 110.374 |
| futuro | Entrenamiento | hF2 | 0.0006 | 0 | 0.0929 |
| futuro | Entrenamiento | hmF2 | 0.0006 | 0.0001 | 0.0876 |
| futuro | Entrenamiento | yF2 | 0.0002 | 0 | 0.0372 |
| futuro | Entrenamiento | scaleF2 | 0.0104 | 0.0012 | 1.6257 |
| futuro | Entrenamiento | m_foF2 | -0.0006 | 0.0001 | -0.0889 |
| futuro | Entrenamiento | m_hF2 | -0.0004 | 0.0001 | -0.0607 |
| futuro | Entrenamiento | m_hmF2 | -0.0008 | 0.0001 | -0.1211 |
| futuro | Entrenamiento | m_yF2 | -0.0003 | 0.0001 | -0.0424 |
| futuro | Entrenamiento | m_scaleF2 | -0.0011 | 0.0005 | -0.1743 |
| futuro | Entrenamiento | Kp_prev | 0.0113 | 0.0004 | 1.772 |
| futuro | Entrenamiento | F107P_prev | 0.0019 | 0 | 0.2973 |
| futuro | Entrenamiento | Dst_prev | 0.0001 | 0 | 0.009 |
| futuro | Entrenamiento | SN_prev | 0.0002 | 0 | 0.0388 |
| futuro | Entrenamiento | lst_sin | 0.2141 | 0.0027 | 33.6226 |
| futuro | Entrenamiento | lst_cos | 1.3147 | 0.0049 | 206.487 |
| futuro | Entrenamiento | estaticas | 0.4382 | 0.0037 | 68.8267 |
| futuro | Zero-shot | historia | 0.7211 | 0.0096 | 118.898 |
| futuro | Zero-shot | hF2 | -0.0002 | 0 | -0.0304 |
| futuro | Zero-shot | hmF2 | -0.0004 | 0 | -0.0732 |
| futuro | Zero-shot | yF2 | 0 | 0 | 0.0076 |
| futuro | Zero-shot | scaleF2 | -0.0007 | 0.0005 | -0.1195 |
| futuro | Zero-shot | m_foF2 | -0.0007 | 0.0001 | -0.1104 |
| futuro | Zero-shot | m_hF2 | -0.0011 | 0 | -0.1863 |
| futuro | Zero-shot | m_hmF2 | -0.0004 | 0 | -0.0591 |
| futuro | Zero-shot | m_yF2 | -0.0006 | 0 | -0.0936 |
| futuro | Zero-shot | m_scaleF2 | -0.0016 | 0.0002 | -0.259 |
| futuro | Zero-shot | Kp_prev | 0.0176 | 0.0004 | 2.9085 |
| futuro | Zero-shot | F107P_prev | -0.0001 | 0.0001 | -0.0178 |
| futuro | Zero-shot | Dst_prev | 0.0001 | 0 | 0.0227 |
| futuro | Zero-shot | SN_prev | -0.0003 | 0 | -0.0521 |
| futuro | Zero-shot | lst_sin | 0.1207 | 0.0025 | 19.8952 |
| futuro | Zero-shot | lst_cos | 1.085 | 0.0076 | 178.891 |
| futuro | Zero-shot | estaticas | 0.2357 | 0.011 | 38.8646 |
| ambas | Entrenamiento | historia | 0.5429 | 0.0035 | 100.518 |
| ambas | Entrenamiento | hF2 | 0.0002 | 0 | 0.0285 |
| ambas | Entrenamiento | hmF2 | 0.0001 | 0 | 0.0123 |
| ambas | Entrenamiento | yF2 | 0.0001 | 0 | 0.0122 |
| ambas | Entrenamiento | scaleF2 | 0.0115 | 0.0004 | 2.1367 |
| ambas | Entrenamiento | m_foF2 | -0.0001 | 0 | -0.0181 |
| ambas | Entrenamiento | m_hF2 | -0.0002 | 0 | -0.0347 |
| ambas | Entrenamiento | m_hmF2 | 0 | 0 | 0.0052 |
| ambas | Entrenamiento | m_yF2 | 0.0002 | 0.0001 | 0.0379 |
| ambas | Entrenamiento | m_scaleF2 | 0.0018 | 0.0002 | 0.3337 |
| ambas | Entrenamiento | Kp_prev | 0.0049 | 0.0002 | 0.9002 |
| ambas | Entrenamiento | F107P_prev | 0.0012 | 0 | 0.2153 |
| ambas | Entrenamiento | Dst_prev | 0 | 0 | 0.0078 |
| ambas | Entrenamiento | SN_prev | 0.0002 | 0 | 0.0365 |
| ambas | Entrenamiento | lst_sin | 0.1729 | 0.0005 | 32.0172 |
| ambas | Entrenamiento | lst_cos | 1.1277 | 0.002 | 208.812 |
| ambas | Entrenamiento | estaticas | 0.3947 | 0.0022 | 73.0771 |
| ambas | Zero-shot | historia | 0.4109 | 0.0045 | 77.1141 |
| ambas | Zero-shot | hF2 | -0 | 0 | -0.0057 |
| ambas | Zero-shot | hmF2 | 0.0002 | 0 | 0.0305 |
| ambas | Zero-shot | yF2 | -0 | 0 | -0.0006 |
| ambas | Zero-shot | scaleF2 | 0.0008 | 0.0001 | 0.1435 |
| ambas | Zero-shot | m_foF2 | -0.0005 | 0 | -0.0846 |
| ambas | Zero-shot | m_hF2 | -0.0006 | 0 | -0.1075 |
| ambas | Zero-shot | m_hmF2 | -0.0002 | 0 | -0.0361 |
| ambas | Zero-shot | m_yF2 | -0.0003 | 0 | -0.0625 |
| ambas | Zero-shot | m_scaleF2 | -0.0008 | 0.0001 | -0.1427 |
| ambas | Zero-shot | Kp_prev | 0.0081 | 0.0002 | 1.5113 |
| ambas | Zero-shot | F107P_prev | 0.0002 | 0 | 0.0418 |
| ambas | Zero-shot | Dst_prev | -0.0001 | 0 | -0.012 |
| ambas | Zero-shot | SN_prev | 0.0001 | 0 | 0.0198 |
| ambas | Zero-shot | lst_sin | 0.0932 | 0.001 | 17.4825 |
| ambas | Zero-shot | lst_cos | 0.972 | 0.0018 | 182.401 |
| ambas | Zero-shot | estaticas | 0.2123 | 0.0044 | 39.8339 |

Tiempo: 3061 s.
