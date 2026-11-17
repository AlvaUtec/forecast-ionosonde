# Ablación y Shapley — TFT_v5_Base_hmF2_s44 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 6.1047 | 0.0334 | 5.5584 | 6.7148 | 35.3741 | 18.2472 | 35.5048 | 900 |
| bloques | Entrenamiento | otros_iono | 0.8923 | 0.0417 | 0.6131 | 1.1685 | 5.1703 | 18.2472 | 35.5048 | 900 |
| bloques | Entrenamiento | banderas | -0.0039 | 0.0115 | -0.0576 | 0.0483 | -0.0225 | 18.2472 | 35.5048 | 900 |
| bloques | Entrenamiento | geografia | 10.2645 | 0.0488 | 9.6555 | 10.882 | 59.4781 | 18.2472 | 35.5048 | 900 |
| bloques | Zero-shot | historia | 5.1714 | 0.0651 | 4.6823 | 5.6729 | 78.1168 | 25.9628 | 32.5829 | 600 |
| bloques | Zero-shot | otros_iono | 0.3191 | 0.0483 | 0.0399 | 0.5642 | 4.8205 | 25.9628 | 32.5829 | 600 |
| bloques | Zero-shot | banderas | 0.0318 | 0.0156 | -0.0193 | 0.0875 | 0.4799 | 25.9628 | 32.5829 | 600 |
| bloques | Zero-shot | geografia | 1.0978 | 0.0675 | 0.2379 | 1.8673 | 16.5828 | 25.9628 | 32.5829 | 600 |
| futuro | Entrenamiento | historia | 6.8995 | 0.0668 | 6.0614 | 7.7908 | 40.271 | 18.9371 | 36.0697 | 300 |
| futuro | Entrenamiento | otros_iono | 0.1904 | 0.0523 | -0.3481 | 0.6701 | 1.1114 | 18.9371 | 36.0697 | 300 |
| futuro | Entrenamiento | banderas | -0.1733 | 0.0414 | -0.2909 | -0.0562 | -1.0115 | 18.9371 | 36.0697 | 300 |
| futuro | Entrenamiento | geografia | 10.216 | 0.1389 | 9.2349 | 11.2463 | 59.6291 | 18.9371 | 36.0697 | 300 |
| futuro | Zero-shot | historia | 8.0712 | 0.0957 | 7.1225 | 9.0698 | 78.8245 | 24.0379 | 34.2773 | 200 |
| futuro | Zero-shot | otros_iono | -0.273 | 0.1132 | -0.8263 | 0.3019 | -2.6664 | 24.0379 | 34.2773 | 200 |
| futuro | Zero-shot | banderas | -0.0144 | 0.0268 | -0.1208 | 0.091 | -0.1406 | 24.0379 | 34.2773 | 200 |
| futuro | Zero-shot | geografia | 2.4557 | 0.2359 | 0.9918 | 3.6586 | 23.9826 | 24.0379 | 34.2773 | 200 |
| ambas | Entrenamiento | historia | 6.2946 | 0.0195 | 5.8302 | 6.8217 | 36.5377 | 18.412 | 35.6398 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.7246 | 0.0343 | 0.462 | 0.966 | 4.2058 | 18.412 | 35.6398 | 1200 |
| ambas | Entrenamiento | banderas | -0.0444 | 0.0104 | -0.0968 | 0.0046 | -0.2575 | 18.412 | 35.6398 | 1200 |
| ambas | Entrenamiento | geografia | 10.2529 | 0.049 | 9.7257 | 10.7863 | 59.514 | 18.412 | 35.6398 | 1200 |
| ambas | Zero-shot | historia | 5.9127 | 0.058 | 5.4255 | 6.3869 | 78.3623 | 25.4707 | 33.0161 | 800 |
| ambas | Zero-shot | otros_iono | 0.1677 | 0.0507 | -0.0755 | 0.4124 | 2.2232 | 25.4707 | 33.0161 | 800 |
| ambas | Zero-shot | banderas | 0.02 | 0.0092 | -0.0284 | 0.0711 | 0.2646 | 25.4707 | 33.0161 | 800 |
| ambas | Zero-shot | geografia | 1.4449 | 0.089 | 0.7542 | 2.1002 | 19.1499 | 25.4707 | 33.0161 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 6.2096 | 0.0515 | 34.0306 |
| bloques | Entrenamiento | foF2 | 1.7661 | 0.0267 | 9.6789 |
| bloques | Entrenamiento | hF2 | 0.024 | 0.0037 | 0.1315 |
| bloques | Entrenamiento | yF2 | 0.0004 | 0.0003 | 0.002 |
| bloques | Entrenamiento | m_hmF2 | 0 | 0.0036 | 0.0002 |
| bloques | Entrenamiento | m_foF2 | 0.0266 | 0.0046 | 0.1457 |
| bloques | Entrenamiento | m_hF2 | 0.0401 | 0.0045 | 0.22 |
| bloques | Entrenamiento | m_yF2 | -0.0112 | 0.0031 | -0.0615 |
| bloques | Entrenamiento | estaticas | 10.2473 | 0.0669 | 56.1583 |
| bloques | Zero-shot | historia | 3.2672 | 0.0385 | 12.5842 |
| bloques | Zero-shot | foF2 | 0.9099 | 0.0154 | 3.5046 |
| bloques | Zero-shot | hF2 | -0.0286 | 0.002 | -0.11 |
| bloques | Zero-shot | yF2 | -0.0026 | 0.0004 | -0.0099 |
| bloques | Zero-shot | m_hmF2 | 0.0469 | 0.0036 | 0.1805 |
| bloques | Zero-shot | m_foF2 | 0.0025 | 0.0046 | 0.0097 |
| bloques | Zero-shot | m_hF2 | 0.0542 | 0.0047 | 0.2087 |
| bloques | Zero-shot | m_yF2 | 0.0632 | 0.0039 | 0.2436 |
| bloques | Zero-shot | estaticas | -0.3953 | 0.0558 | -1.5227 |
| futuro | Entrenamiento | historia | 6.8733 | 0.0897 | 36.2952 |
| futuro | Entrenamiento | foF2 | 2.4386 | 0.0613 | 12.8771 |
| futuro | Entrenamiento | hF2 | 0.0067 | 0.0048 | 0.0355 |
| futuro | Entrenamiento | yF2 | 0.0011 | 0.0008 | 0.0057 |
| futuro | Entrenamiento | m_hmF2 | 0.0758 | 0.0048 | 0.4002 |
| futuro | Entrenamiento | m_foF2 | 0.0551 | 0.0098 | 0.291 |
| futuro | Entrenamiento | m_hF2 | 0.0636 | 0.0134 | 0.3357 |
| futuro | Entrenamiento | m_yF2 | 0.0365 | 0.0087 | 0.1925 |
| futuro | Entrenamiento | estaticas | 10.6953 | 0.1333 | 56.4779 |
| futuro | Zero-shot | historia | 6.123 | 0.1145 | 25.4724 |
| futuro | Zero-shot | foF2 | 0.2451 | 0.1121 | 1.0196 |
| futuro | Zero-shot | hF2 | -0.0737 | 0.0064 | -0.3067 |
| futuro | Zero-shot | yF2 | -0.0222 | 0.0007 | -0.0925 |
| futuro | Zero-shot | m_hmF2 | 0.0019 | 0.0072 | 0.0077 |
| futuro | Zero-shot | m_foF2 | -0.0041 | 0.0062 | -0.017 |
| futuro | Zero-shot | m_hF2 | 0.0694 | 0.0062 | 0.2888 |
| futuro | Zero-shot | m_yF2 | -0.0534 | 0.0066 | -0.2221 |
| futuro | Zero-shot | estaticas | 1.1804 | 0.2679 | 4.9105 |
| ambas | Entrenamiento | historia | 6.3682 | 0.0419 | 34.5871 |
| ambas | Entrenamiento | foF2 | 1.9268 | 0.0231 | 10.4649 |
| ambas | Entrenamiento | hF2 | 0.0199 | 0.0029 | 0.1079 |
| ambas | Entrenamiento | yF2 | 0.0005 | 0.0003 | 0.0029 |
| ambas | Entrenamiento | m_hmF2 | 0.0181 | 0.0024 | 0.0985 |
| ambas | Entrenamiento | m_foF2 | 0.0334 | 0.0043 | 0.1814 |
| ambas | Entrenamiento | m_hF2 | 0.0457 | 0.0058 | 0.2484 |
| ambas | Entrenamiento | m_yF2 | 0.0002 | 0.0025 | 0.0009 |
| ambas | Entrenamiento | estaticas | 10.3543 | 0.0566 | 56.2368 |
| ambas | Zero-shot | historia | 3.9973 | 0.0407 | 15.6936 |
| ambas | Zero-shot | foF2 | 0.7399 | 0.0282 | 2.905 |
| ambas | Zero-shot | hF2 | -0.0401 | 0.0027 | -0.1574 |
| ambas | Zero-shot | yF2 | -0.0076 | 0.0003 | -0.0298 |
| ambas | Zero-shot | m_hmF2 | 0.0354 | 0.0038 | 0.1388 |
| ambas | Zero-shot | m_foF2 | 0.0008 | 0.004 | 0.0033 |
| ambas | Zero-shot | m_hF2 | 0.0581 | 0.0036 | 0.228 |
| ambas | Zero-shot | m_yF2 | 0.0334 | 0.0031 | 0.1312 |
| ambas | Zero-shot | estaticas | 0.0075 | 0.0763 | 0.0295 |

Tiempo: 1278 s.
