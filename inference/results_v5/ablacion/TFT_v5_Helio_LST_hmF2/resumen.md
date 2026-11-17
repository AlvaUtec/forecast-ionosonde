# Ablación y Shapley — TFT_v5_Helio_LST_hmF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 1.7772 | 0.0348 | 1.4714 | 2.0692 | 8.2139 | 18.7785 | 40.4149 | 900 |
| bloques | Entrenamiento | otros_iono | 0.1925 | 0.0137 | 0.0829 | 0.2985 | 0.8898 | 18.7785 | 40.4149 | 900 |
| bloques | Entrenamiento | banderas | 0.0388 | 0.0071 | -0.0108 | 0.0855 | 0.1793 | 18.7785 | 40.4149 | 900 |
| bloques | Entrenamiento | forzantes | 0.1221 | 0.0102 | 0.0277 | 0.2314 | 0.5643 | 18.7785 | 40.4149 | 900 |
| bloques | Entrenamiento | geografia | 19.5058 | 0.0724 | 18.5036 | 20.5976 | 90.1527 | 18.7785 | 40.4149 | 900 |
| bloques | Zero-shot | historia | 1.9324 | 0.0472 | 1.6734 | 2.2409 | 9.2802 | 16.4656 | 37.2882 | 600 |
| bloques | Zero-shot | otros_iono | 0.0165 | 0.0251 | -0.0455 | 0.0777 | 0.0793 | 16.4656 | 37.2882 | 600 |
| bloques | Zero-shot | banderas | -0.0243 | 0.0095 | -0.055 | 0.0031 | -0.1169 | 16.4656 | 37.2882 | 600 |
| bloques | Zero-shot | forzantes | 0.1795 | 0.019 | 0.0486 | 0.3169 | 0.8619 | 16.4656 | 37.2882 | 600 |
| bloques | Zero-shot | geografia | 18.7186 | 0.1172 | 17.9543 | 19.4824 | 89.8956 | 16.4656 | 37.2882 | 600 |
| futuro | Entrenamiento | historia | 1.9015 | 0.0471 | 1.3972 | 2.4549 | 7.371 | 19.1867 | 44.9843 | 300 |
| futuro | Entrenamiento | otros_iono | 0.2633 | 0.0195 | 0.057 | 0.4586 | 1.0207 | 19.1867 | 44.9843 | 300 |
| futuro | Entrenamiento | banderas | 0.0723 | 0.0252 | -0.052 | 0.2127 | 0.2803 | 19.1867 | 44.9843 | 300 |
| futuro | Entrenamiento | forzantes | 0.4209 | 0.0241 | 0.1969 | 0.6862 | 1.6317 | 19.1867 | 44.9843 | 300 |
| futuro | Entrenamiento | geografia | 23.1394 | 0.1264 | 21.3291 | 24.7273 | 89.6963 | 19.1867 | 44.9843 | 300 |
| futuro | Zero-shot | historia | 2.2741 | 0.0587 | 1.7185 | 2.8432 | 10.8261 | 18.8883 | 39.8939 | 200 |
| futuro | Zero-shot | otros_iono | 0.1321 | 0.0247 | -0.0727 | 0.3354 | 0.629 | 18.8883 | 39.8939 | 200 |
| futuro | Zero-shot | banderas | 0.0514 | 0.0112 | -0.0143 | 0.1123 | 0.2448 | 18.8883 | 39.8939 | 200 |
| futuro | Zero-shot | forzantes | 0.071 | 0.0278 | -0.2392 | 0.35 | 0.3381 | 18.8883 | 39.8939 | 200 |
| futuro | Zero-shot | geografia | 18.4769 | 0.2018 | 16.8533 | 20.0557 | 87.962 | 18.8883 | 39.8939 | 200 |
| ambas | Entrenamiento | historia | 1.8069 | 0.0325 | 1.5557 | 2.1127 | 7.9843 | 18.876 | 41.5066 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.2094 | 0.0122 | 0.1143 | 0.3039 | 0.9254 | 18.876 | 41.5066 | 1200 |
| ambas | Entrenamiento | banderas | 0.0468 | 0.0098 | -0.0005 | 0.0976 | 0.2068 | 18.876 | 41.5066 | 1200 |
| ambas | Entrenamiento | forzantes | 0.1935 | 0.0108 | 0.0998 | 0.2795 | 0.855 | 18.876 | 41.5066 | 1200 |
| ambas | Entrenamiento | geografia | 20.374 | 0.0767 | 19.5278 | 21.2392 | 90.0284 | 18.876 | 41.5066 | 1200 |
| ambas | Zero-shot | historia | 2.0197 | 0.0354 | 1.7455 | 2.3029 | 9.6779 | 17.085 | 37.9544 | 800 |
| ambas | Zero-shot | otros_iono | 0.0461 | 0.0228 | -0.0265 | 0.1174 | 0.2207 | 17.085 | 37.9544 | 800 |
| ambas | Zero-shot | banderas | -0.005 | 0.0085 | -0.0357 | 0.0308 | -0.0238 | 17.085 | 37.9544 | 800 |
| ambas | Zero-shot | forzantes | 0.1517 | 0.0152 | 0.0254 | 0.2689 | 0.7271 | 17.085 | 37.9544 | 800 |
| ambas | Zero-shot | geografia | 18.6568 | 0.125 | 17.9318 | 19.3695 | 89.3981 | 17.085 | 37.9544 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.74 | 0.0384 | 19.9162 |
| bloques | Entrenamiento | foF2 | 0.1858 | 0.0152 | 0.9893 |
| bloques | Entrenamiento | hF2 | -0.0188 | 0.0019 | -0.1 |
| bloques | Entrenamiento | yF2 | -0.0557 | 0.0061 | -0.2967 |
| bloques | Entrenamiento | m_hmF2 | 0.0712 | 0.0065 | 0.3793 |
| bloques | Entrenamiento | m_foF2 | 0.0143 | 0.0018 | 0.0761 |
| bloques | Entrenamiento | m_hF2 | 0.1022 | 0.0054 | 0.5443 |
| bloques | Entrenamiento | m_yF2 | 0.0405 | 0.0076 | 0.2157 |
| bloques | Entrenamiento | Kp_prev | 0.2555 | 0.0073 | 1.3605 |
| bloques | Entrenamiento | F107P_prev | 0.0134 | 0.0006 | 0.0715 |
| bloques | Entrenamiento | Dst_prev | 0.0102 | 0.0005 | 0.0541 |
| bloques | Entrenamiento | SN_prev | 0.013 | 0.0005 | 0.0694 |
| bloques | Entrenamiento | lst_sin | 9.5629 | 0.0585 | 50.925 |
| bloques | Entrenamiento | lst_cos | 10.57 | 0.0504 | 56.2879 |
| bloques | Entrenamiento | estaticas | 11.5865 | 0.1009 | 61.7008 |
| bloques | Zero-shot | historia | 4.4205 | 0.0282 | 26.847 |
| bloques | Zero-shot | foF2 | 0.3176 | 0.0083 | 1.9288 |
| bloques | Zero-shot | hF2 | -0.003 | 0.0006 | -0.0184 |
| bloques | Zero-shot | yF2 | 0.0926 | 0.0031 | 0.5621 |
| bloques | Zero-shot | m_hmF2 | -0.0067 | 0.0008 | -0.0406 |
| bloques | Zero-shot | m_foF2 | -0.0052 | 0.0007 | -0.0316 |
| bloques | Zero-shot | m_hF2 | -0.0127 | 0.0031 | -0.0773 |
| bloques | Zero-shot | m_yF2 | -0.0194 | 0.002 | -0.1177 |
| bloques | Zero-shot | Kp_prev | 0.3761 | 0.0063 | 2.2841 |
| bloques | Zero-shot | F107P_prev | -0.0202 | 0.0006 | -0.1229 |
| bloques | Zero-shot | Dst_prev | 0.0025 | 0.0002 | 0.0152 |
| bloques | Zero-shot | SN_prev | -0.003 | 0.0004 | -0.0182 |
| bloques | Zero-shot | lst_sin | 2.4591 | 0.0224 | 14.9349 |
| bloques | Zero-shot | lst_cos | 18.9387 | 0.0707 | 115.019 |
| bloques | Zero-shot | estaticas | 5.5917 | 0.0875 | 33.9599 |
| futuro | Entrenamiento | historia | 3.7972 | 0.0405 | 19.7909 |
| futuro | Entrenamiento | foF2 | 0.4357 | 0.0287 | 2.2708 |
| futuro | Entrenamiento | hF2 | -0.0226 | 0.002 | -0.1179 |
| futuro | Entrenamiento | yF2 | -0.1615 | 0.0097 | -0.8419 |
| futuro | Entrenamiento | m_hmF2 | 0.203 | 0.0161 | 1.058 |
| futuro | Entrenamiento | m_foF2 | 0.0514 | 0.0049 | 0.2678 |
| futuro | Entrenamiento | m_hF2 | 0.0754 | 0.0161 | 0.3928 |
| futuro | Entrenamiento | m_yF2 | 0.1515 | 0.0124 | 0.7895 |
| futuro | Entrenamiento | Kp_prev | 0.5434 | 0.0194 | 2.832 |
| futuro | Entrenamiento | F107P_prev | -0.0028 | 0.0022 | -0.0145 |
| futuro | Entrenamiento | Dst_prev | 0.0343 | 0.0007 | 0.1789 |
| futuro | Entrenamiento | SN_prev | 0.005 | 0.0021 | 0.0258 |
| futuro | Entrenamiento | lst_sin | 12.19 | 0.0963 | 63.5335 |
| futuro | Entrenamiento | lst_cos | 11.5906 | 0.0933 | 60.4096 |
| futuro | Entrenamiento | estaticas | 13.0172 | 0.187 | 67.8447 |
| futuro | Zero-shot | historia | 4.2005 | 0.057 | 22.2386 |
| futuro | Zero-shot | foF2 | 0.6584 | 0.0215 | 3.486 |
| futuro | Zero-shot | hF2 | 0.0234 | 0.0012 | 0.1239 |
| futuro | Zero-shot | yF2 | 0.1602 | 0.0049 | 0.8482 |
| futuro | Zero-shot | m_hmF2 | 0.0226 | 0.0035 | 0.1198 |
| futuro | Zero-shot | m_foF2 | -0.0048 | 0.0013 | -0.0257 |
| futuro | Zero-shot | m_hF2 | 0.0278 | 0.006 | 0.1472 |
| futuro | Zero-shot | m_yF2 | 0.0281 | 0.0047 | 0.1485 |
| futuro | Zero-shot | Kp_prev | -0.021 | 0.0086 | -0.1111 |
| futuro | Zero-shot | F107P_prev | 0.0375 | 0.0014 | 0.1985 |
| futuro | Zero-shot | Dst_prev | -0.0038 | 0.0005 | -0.0201 |
| futuro | Zero-shot | SN_prev | 0.0097 | 0.0006 | 0.0515 |
| futuro | Zero-shot | lst_sin | 3.3514 | 0.0352 | 17.7432 |
| futuro | Zero-shot | lst_cos | 16.3417 | 0.0956 | 86.5174 |
| futuro | Zero-shot | estaticas | 6.2732 | 0.3827 | 33.2121 |
| ambas | Entrenamiento | historia | 3.7536 | 0.0352 | 19.8858 |
| ambas | Entrenamiento | foF2 | 0.2455 | 0.0152 | 1.3005 |
| ambas | Entrenamiento | hF2 | -0.0197 | 0.0014 | -0.1043 |
| ambas | Entrenamiento | yF2 | -0.081 | 0.0054 | -0.4291 |
| ambas | Entrenamiento | m_hmF2 | 0.1027 | 0.0059 | 0.5441 |
| ambas | Entrenamiento | m_foF2 | 0.0231 | 0.0012 | 0.1226 |
| ambas | Entrenamiento | m_hF2 | 0.0958 | 0.0052 | 0.5075 |
| ambas | Entrenamiento | m_yF2 | 0.067 | 0.0059 | 0.3551 |
| ambas | Entrenamiento | Kp_prev | 0.3243 | 0.0076 | 1.7178 |
| ambas | Entrenamiento | F107P_prev | 0.0096 | 0.0007 | 0.0506 |
| ambas | Entrenamiento | Dst_prev | 0.0159 | 0.0004 | 0.0844 |
| ambas | Entrenamiento | SN_prev | 0.0111 | 0.0006 | 0.0588 |
| ambas | Entrenamiento | lst_sin | 10.1906 | 0.0572 | 53.9871 |
| ambas | Entrenamiento | lst_cos | 10.8139 | 0.0517 | 57.2889 |
| ambas | Entrenamiento | estaticas | 11.9283 | 0.104 | 63.1929 |
| ambas | Zero-shot | historia | 4.3643 | 0.0307 | 25.5445 |
| ambas | Zero-shot | foF2 | 0.4047 | 0.0097 | 2.3689 |
| ambas | Zero-shot | hF2 | 0.0037 | 0.0005 | 0.0219 |
| ambas | Zero-shot | yF2 | 0.1099 | 0.003 | 0.643 |
| ambas | Zero-shot | m_hmF2 | 0.0008 | 0.0009 | 0.0047 |
| ambas | Zero-shot | m_foF2 | -0.0051 | 0.0005 | -0.0299 |
| ambas | Zero-shot | m_hF2 | -0.0024 | 0.002 | -0.0138 |
| ambas | Zero-shot | m_yF2 | -0.0072 | 0.001 | -0.0424 |
| ambas | Zero-shot | Kp_prev | 0.2746 | 0.005 | 1.6071 |
| ambas | Zero-shot | F107P_prev | -0.0055 | 0.0004 | -0.0321 |
| ambas | Zero-shot | Dst_prev | 0.0009 | 0.0002 | 0.0052 |
| ambas | Zero-shot | SN_prev | 0.0003 | 0.0003 | 0.0015 |
| ambas | Zero-shot | lst_sin | 2.6872 | 0.0194 | 15.7286 |
| ambas | Zero-shot | lst_cos | 18.2748 | 0.0539 | 106.964 |
| ambas | Zero-shot | estaticas | 5.7659 | 0.135 | 33.7486 |

Tiempo: 2692 s.
