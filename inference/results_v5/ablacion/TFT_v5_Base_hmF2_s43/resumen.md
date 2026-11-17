# Ablación y Shapley — TFT_v5_Base_hmF2_s43 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.1619 | 0.0589 | 3.6956 | 4.6411 | 24.4089 | 18.4889 | 35.5398 | 900 |
| bloques | Entrenamiento | otros_iono | 1.7801 | 0.0227 | 1.557 | 2.0137 | 10.4399 | 18.4889 | 35.5398 | 900 |
| bloques | Entrenamiento | banderas | -0.0068 | 0.0084 | -0.0667 | 0.0446 | -0.0397 | 18.4889 | 35.5398 | 900 |
| bloques | Entrenamiento | geografia | 11.1156 | 0.0465 | 10.5042 | 11.7236 | 65.1909 | 18.4889 | 35.5398 | 900 |
| bloques | Zero-shot | historia | 4.4051 | 0.0388 | 3.9615 | 4.8489 | 57.0647 | 25.337 | 33.0565 | 600 |
| bloques | Zero-shot | otros_iono | 0.6551 | 0.043 | 0.4569 | 0.8453 | 8.4868 | 25.337 | 33.0565 | 600 |
| bloques | Zero-shot | banderas | 0.0472 | 0.015 | 0.0078 | 0.0942 | 0.6111 | 25.337 | 33.0565 | 600 |
| bloques | Zero-shot | geografia | 2.6121 | 0.0625 | 1.8186 | 3.391 | 33.8374 | 25.337 | 33.0565 | 600 |
| futuro | Entrenamiento | historia | 4.7707 | 0.0768 | 3.9066 | 5.714 | 24.9328 | 19.3704 | 38.5047 | 300 |
| futuro | Entrenamiento | otros_iono | 2.1545 | 0.0979 | 1.7619 | 2.5579 | 11.26 | 19.3704 | 38.5047 | 300 |
| futuro | Entrenamiento | banderas | -0.2057 | 0.0261 | -0.3388 | -0.1049 | -1.075 | 19.3704 | 38.5047 | 300 |
| futuro | Entrenamiento | geografia | 12.4147 | 0.1435 | 11.3351 | 13.5765 | 64.8822 | 19.3704 | 38.5047 | 300 |
| futuro | Zero-shot | historia | 5.2471 | 0.0888 | 4.2396 | 6.2285 | 65.8682 | 26.6269 | 34.593 | 200 |
| futuro | Zero-shot | otros_iono | 0.2762 | 0.0672 | -0.22 | 0.738 | 3.4675 | 26.6269 | 34.593 | 200 |
| futuro | Zero-shot | banderas | -0.0006 | 0.0108 | -0.0884 | 0.1023 | -0.0074 | 26.6269 | 34.593 | 200 |
| futuro | Zero-shot | geografia | 2.4433 | 0.2988 | 0.8608 | 3.8012 | 30.6717 | 26.6269 | 34.593 | 200 |
| ambas | Entrenamiento | historia | 4.3074 | 0.0544 | 3.8868 | 4.7486 | 24.5454 | 18.6996 | 36.2482 | 1200 |
| ambas | Entrenamiento | otros_iono | 1.8695 | 0.0299 | 1.6755 | 2.0945 | 10.6535 | 18.6996 | 36.2482 | 1200 |
| ambas | Entrenamiento | banderas | -0.0543 | 0.0072 | -0.1029 | -0.0082 | -0.3094 | 18.6996 | 36.2482 | 1200 |
| ambas | Entrenamiento | geografia | 11.426 | 0.0439 | 10.9327 | 12.0152 | 65.1105 | 18.6996 | 36.2482 | 1200 |
| ambas | Zero-shot | historia | 4.6204 | 0.041 | 4.1778 | 5.0174 | 59.3683 | 25.6667 | 33.4493 | 800 |
| ambas | Zero-shot | otros_iono | 0.5583 | 0.0362 | 0.3478 | 0.7699 | 7.1734 | 25.6667 | 33.4493 | 800 |
| ambas | Zero-shot | banderas | 0.035 | 0.0109 | -0.003 | 0.0796 | 0.4493 | 25.6667 | 33.4493 | 800 |
| ambas | Zero-shot | geografia | 2.5689 | 0.0946 | 1.933 | 3.2683 | 33.009 | 25.6667 | 33.4493 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 5.5413 | 0.0787 | 29.9707 |
| bloques | Entrenamiento | foF2 | 1.6894 | 0.0314 | 9.1375 |
| bloques | Entrenamiento | hF2 | 0.0317 | 0.008 | 0.1715 |
| bloques | Entrenamiento | yF2 | -0.0024 | 0.0004 | -0.013 |
| bloques | Entrenamiento | m_hmF2 | 0.0031 | 0.0067 | 0.017 |
| bloques | Entrenamiento | m_foF2 | -0.003 | 0.0049 | -0.0161 |
| bloques | Entrenamiento | m_hF2 | -0.0034 | 0.0029 | -0.0186 |
| bloques | Entrenamiento | m_yF2 | -0.0048 | 0.0032 | -0.0258 |
| bloques | Entrenamiento | estaticas | 12.6465 | 0.0488 | 68.4002 |
| bloques | Zero-shot | historia | 3.8984 | 0.0565 | 15.3864 |
| bloques | Zero-shot | foF2 | 0.7946 | 0.0295 | 3.1362 |
| bloques | Zero-shot | hF2 | -0.0004 | 0.0014 | -0.0017 |
| bloques | Zero-shot | yF2 | 0.0031 | 0.0004 | 0.0121 |
| bloques | Zero-shot | m_hmF2 | 0.0119 | 0.0038 | 0.0471 |
| bloques | Zero-shot | m_foF2 | -0.0185 | 0.0022 | -0.073 |
| bloques | Zero-shot | m_hF2 | 0.0325 | 0.0019 | 0.1282 |
| bloques | Zero-shot | m_yF2 | -0.0039 | 0.0021 | -0.0155 |
| bloques | Zero-shot | estaticas | 2.368 | 0.0747 | 9.3461 |
| futuro | Entrenamiento | historia | 6.2614 | 0.0827 | 32.3243 |
| futuro | Entrenamiento | foF2 | 2.3342 | 0.046 | 12.0501 |
| futuro | Entrenamiento | hF2 | -0.056 | 0.0072 | -0.2891 |
| futuro | Entrenamiento | yF2 | 0.0075 | 0.0008 | 0.0386 |
| futuro | Entrenamiento | m_hmF2 | 0.0202 | 0.0165 | 0.1044 |
| futuro | Entrenamiento | m_foF2 | -0.0599 | 0.0125 | -0.309 |
| futuro | Entrenamiento | m_hF2 | 0.0786 | 0.0063 | 0.4059 |
| futuro | Entrenamiento | m_yF2 | 0.1516 | 0.0086 | 0.7828 |
| futuro | Entrenamiento | estaticas | 14.3513 | 0.1884 | 74.0889 |
| futuro | Zero-shot | historia | 3.7839 | 0.0773 | 14.2106 |
| futuro | Zero-shot | foF2 | -0.3079 | 0.0667 | -1.1564 |
| futuro | Zero-shot | hF2 | -0.0307 | 0.0037 | -0.1154 |
| futuro | Zero-shot | yF2 | -0.0021 | 0.0006 | -0.008 |
| futuro | Zero-shot | m_hmF2 | 0.0547 | 0.0065 | 0.2053 |
| futuro | Zero-shot | m_foF2 | -0.0262 | 0.0035 | -0.0984 |
| futuro | Zero-shot | m_hF2 | 0.0259 | 0.0032 | 0.0974 |
| futuro | Zero-shot | m_yF2 | 0.0373 | 0.0048 | 0.1402 |
| futuro | Zero-shot | estaticas | 1.6429 | 0.363 | 6.1701 |
| ambas | Entrenamiento | historia | 5.7133 | 0.0685 | 30.5532 |
| ambas | Entrenamiento | foF2 | 1.8435 | 0.0263 | 9.8584 |
| ambas | Entrenamiento | hF2 | 0.0108 | 0.0055 | 0.0575 |
| ambas | Entrenamiento | yF2 | -0 | 0.0003 | -0.0003 |
| ambas | Entrenamiento | m_hmF2 | 0.0072 | 0.0053 | 0.0386 |
| ambas | Entrenamiento | m_foF2 | -0.0166 | 0.0045 | -0.0886 |
| ambas | Entrenamiento | m_hF2 | 0.0162 | 0.0029 | 0.0864 |
| ambas | Entrenamiento | m_yF2 | 0.0326 | 0.0039 | 0.1743 |
| ambas | Entrenamiento | estaticas | 13.0538 | 0.0607 | 69.8081 |
| ambas | Zero-shot | historia | 3.8691 | 0.0455 | 15.0745 |
| ambas | Zero-shot | foF2 | 0.5128 | 0.0209 | 1.9978 |
| ambas | Zero-shot | hF2 | -0.0082 | 0.0013 | -0.0319 |
| ambas | Zero-shot | yF2 | 0.0017 | 0.0004 | 0.0068 |
| ambas | Zero-shot | m_hmF2 | 0.0229 | 0.0032 | 0.089 |
| ambas | Zero-shot | m_foF2 | -0.0205 | 0.002 | -0.0798 |
| ambas | Zero-shot | m_hF2 | 0.0308 | 0.0015 | 0.1201 |
| ambas | Zero-shot | m_yF2 | 0.0066 | 0.002 | 0.0258 |
| ambas | Zero-shot | estaticas | 2.1827 | 0.1037 | 8.5038 |

Tiempo: 1278 s.
