# Ablación y Shapley — TFT_v5_Base_hmF2 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.1216 | 0.0428 | 2.7407 | 3.5148 | 16.7597 | 18.8578 | 37.4833 | 900 |
| bloques | Entrenamiento | otros_iono | 1.4238 | 0.0298 | 1.1224 | 1.7165 | 7.6444 | 18.8578 | 37.4833 | 900 |
| bloques | Entrenamiento | banderas | -0.0386 | 0.0077 | -0.0838 | 0.0061 | -0.2074 | 18.8578 | 37.4833 | 900 |
| bloques | Entrenamiento | geografia | 14.1187 | 0.0529 | 13.3244 | 14.8507 | 75.8033 | 18.8578 | 37.4833 | 900 |
| bloques | Zero-shot | historia | 2.8789 | 0.0416 | 2.4441 | 3.3362 | 46.1811 | 27.4625 | 33.6965 | 600 |
| bloques | Zero-shot | otros_iono | 0.5599 | 0.0321 | 0.3434 | 0.805 | 8.9821 | 27.4625 | 33.6965 | 600 |
| bloques | Zero-shot | banderas | 0.003 | 0.0065 | -0.0319 | 0.0443 | 0.0488 | 27.4625 | 33.6965 | 600 |
| bloques | Zero-shot | geografia | 2.7921 | 0.1094 | 1.7193 | 3.6941 | 44.788 | 27.4625 | 33.6965 | 600 |
| futuro | Entrenamiento | historia | 4.0502 | 0.0698 | 3.4764 | 4.7812 | 19.2838 | 20.4169 | 41.4202 | 300 |
| futuro | Entrenamiento | otros_iono | 1.4385 | 0.0654 | 0.9548 | 1.9715 | 6.8489 | 20.4169 | 41.4202 | 300 |
| futuro | Entrenamiento | banderas | -0.2863 | 0.0289 | -0.462 | -0.1174 | -1.3634 | 20.4169 | 41.4202 | 300 |
| futuro | Entrenamiento | geografia | 15.8009 | 0.2172 | 14.4664 | 17.2669 | 75.2306 | 20.4169 | 41.4202 | 300 |
| futuro | Zero-shot | historia | 5.4687 | 0.1089 | 4.387 | 6.5928 | 56.0695 | 25.6123 | 35.3658 | 200 |
| futuro | Zero-shot | otros_iono | 0.5967 | 0.0554 | 0.0857 | 1.1879 | 6.1181 | 25.6123 | 35.3658 | 200 |
| futuro | Zero-shot | banderas | 0.0063 | 0.016 | -0.0675 | 0.0934 | 0.0644 | 25.6123 | 35.3658 | 200 |
| futuro | Zero-shot | geografia | 3.6817 | 0.3054 | 1.754 | 5.2101 | 37.748 | 25.6123 | 35.3658 | 200 |
| ambas | Entrenamiento | historia | 3.3435 | 0.0371 | 3.0279 | 3.6652 | 17.4196 | 19.2303 | 38.4239 | 1200 |
| ambas | Entrenamiento | otros_iono | 1.4273 | 0.0249 | 1.1536 | 1.6708 | 7.4364 | 19.2303 | 38.4239 | 1200 |
| ambas | Entrenamiento | banderas | -0.0978 | 0.0106 | -0.1533 | -0.049 | -0.5096 | 19.2303 | 38.4239 | 1200 |
| ambas | Entrenamiento | geografia | 14.5207 | 0.0751 | 13.9022 | 15.2732 | 75.6536 | 19.2303 | 38.4239 | 1200 |
| ambas | Zero-shot | historia | 3.541 | 0.0328 | 3.1164 | 4.0005 | 49.6374 | 26.9895 | 34.1232 | 800 |
| ambas | Zero-shot | otros_iono | 0.5693 | 0.0292 | 0.3207 | 0.7654 | 7.981 | 26.9895 | 34.1232 | 800 |
| ambas | Zero-shot | banderas | 0.0039 | 0.0071 | -0.0313 | 0.0398 | 0.0543 | 26.9895 | 34.1232 | 800 |
| ambas | Zero-shot | geografia | 3.0195 | 0.1161 | 2.1558 | 3.8408 | 42.3273 | 26.9895 | 34.1232 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.9657 | 0.0573 | 21.0295 |
| bloques | Entrenamiento | foF2 | 1.8801 | 0.0299 | 9.9697 |
| bloques | Entrenamiento | hF2 | -0.0396 | 0.0054 | -0.2098 |
| bloques | Entrenamiento | yF2 | 0.0007 | 0.0043 | 0.0036 |
| bloques | Entrenamiento | m_hmF2 | 0.0054 | 0.0034 | 0.0288 |
| bloques | Entrenamiento | m_foF2 | -0.0421 | 0.0053 | -0.2233 |
| bloques | Entrenamiento | m_hF2 | -0.0486 | 0.0032 | -0.2577 |
| bloques | Entrenamiento | m_yF2 | -0.0084 | 0.0012 | -0.0448 |
| bloques | Entrenamiento | estaticas | 14.9396 | 0.0879 | 79.2225 |
| bloques | Zero-shot | historia | 2.272 | 0.0354 | 8.273 |
| bloques | Zero-shot | foF2 | 0.9693 | 0.0303 | 3.5295 |
| bloques | Zero-shot | hF2 | 0.11 | 0.0088 | 0.4005 |
| bloques | Zero-shot | yF2 | -0.1559 | 0.0091 | -0.5677 |
| bloques | Zero-shot | m_hmF2 | -0.1134 | 0.0063 | -0.4129 |
| bloques | Zero-shot | m_foF2 | -0.0136 | 0.0007 | -0.0495 |
| bloques | Zero-shot | m_hF2 | -0.0868 | 0.0069 | -0.3161 |
| bloques | Zero-shot | m_yF2 | -0.0041 | 0.0028 | -0.0149 |
| bloques | Zero-shot | estaticas | 2.1601 | 0.1255 | 7.8657 |
| futuro | Entrenamiento | historia | 4.1609 | 0.0574 | 20.3799 |
| futuro | Entrenamiento | foF2 | 1.0079 | 0.0451 | 4.9366 |
| futuro | Entrenamiento | hF2 | -0.1269 | 0.0073 | -0.6215 |
| futuro | Entrenamiento | yF2 | -0.0381 | 0.0161 | -0.1867 |
| futuro | Entrenamiento | m_hmF2 | -0.054 | 0.0105 | -0.2643 |
| futuro | Entrenamiento | m_foF2 | -0.3422 | 0.0296 | -1.6761 |
| futuro | Entrenamiento | m_hF2 | -0.1801 | 0.0136 | -0.8823 |
| futuro | Entrenamiento | m_yF2 | -0.0914 | 0.004 | -0.4479 |
| futuro | Entrenamiento | estaticas | 15.4455 | 0.2497 | 75.6506 |
| futuro | Zero-shot | historia | 6.0932 | 0.0771 | 23.79 |
| futuro | Zero-shot | foF2 | 0.8333 | 0.0873 | 3.2533 |
| futuro | Zero-shot | hF2 | 0.5629 | 0.0465 | 2.1979 |
| futuro | Zero-shot | yF2 | -0.0879 | 0.038 | -0.3433 |
| futuro | Zero-shot | m_hmF2 | 0.1753 | 0.0182 | 0.6844 |
| futuro | Zero-shot | m_foF2 | 0.0041 | 0.0019 | 0.0162 |
| futuro | Zero-shot | m_hF2 | -0.0822 | 0.0144 | -0.3208 |
| futuro | Zero-shot | m_yF2 | 0.0083 | 0.0094 | 0.0325 |
| futuro | Zero-shot | estaticas | 4.0878 | 0.2731 | 15.9604 |
| ambas | Entrenamiento | historia | 4.0123 | 0.0506 | 20.8647 |
| ambas | Entrenamiento | foF2 | 1.6717 | 0.023 | 8.6929 |
| ambas | Entrenamiento | hF2 | -0.0604 | 0.005 | -0.3142 |
| ambas | Entrenamiento | yF2 | -0.0086 | 0.0057 | -0.0447 |
| ambas | Entrenamiento | m_hmF2 | -0.0088 | 0.0022 | -0.0455 |
| ambas | Entrenamiento | m_foF2 | -0.1138 | 0.0088 | -0.5918 |
| ambas | Entrenamiento | m_hF2 | -0.08 | 0.0038 | -0.4161 |
| ambas | Entrenamiento | m_yF2 | -0.0283 | 0.001 | -0.147 |
| ambas | Entrenamiento | estaticas | 15.0605 | 0.1027 | 78.3164 |
| ambas | Zero-shot | historia | 3.2488 | 0.0327 | 12.0374 |
| ambas | Zero-shot | foF2 | 0.9345 | 0.0338 | 3.4625 |
| ambas | Zero-shot | hF2 | 0.2258 | 0.0128 | 0.8365 |
| ambas | Zero-shot | yF2 | -0.1385 | 0.0118 | -0.5132 |
| ambas | Zero-shot | m_hmF2 | -0.0396 | 0.0076 | -0.1467 |
| ambas | Zero-shot | m_foF2 | -0.0091 | 0.0006 | -0.0336 |
| ambas | Zero-shot | m_hF2 | -0.0856 | 0.0052 | -0.3173 |
| ambas | Zero-shot | m_yF2 | -0.0009 | 0.0029 | -0.0034 |
| ambas | Zero-shot | estaticas | 2.6529 | 0.1208 | 9.8295 |

Tiempo: 1275 s.
