# Ablación y Shapley — TFT_v5_Base_foF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.601 | 0.0033 | 0.5584 | 0.6442 | 43.5003 | 0.5063 | 1.8878 | 900 |
| bloques | Entrenamiento | otros_iono | 0.0125 | 0.0007 | 0.0072 | 0.0176 | 0.906 | 0.5063 | 1.8878 | 900 |
| bloques | Entrenamiento | banderas | 0.0035 | 0.0006 | 0.0008 | 0.0061 | 0.25 | 0.5063 | 1.8878 | 900 |
| bloques | Entrenamiento | geografia | 0.7646 | 0.0038 | 0.729 | 0.802 | 55.3437 | 0.5063 | 1.8878 | 900 |
| bloques | Zero-shot | historia | 0.3566 | 0.0052 | 0.3092 | 0.4116 | 71.8579 | 0.949 | 1.4452 | 600 |
| bloques | Zero-shot | otros_iono | -0.003 | 0.0004 | -0.0064 | 0.0001 | -0.5976 | 0.949 | 1.4452 | 600 |
| bloques | Zero-shot | banderas | -0.0012 | 0.0005 | -0.0035 | 0.0009 | -0.2361 | 0.949 | 1.4452 | 600 |
| bloques | Zero-shot | geografia | 0.1438 | 0.0066 | 0.1156 | 0.1741 | 28.9758 | 0.949 | 1.4452 | 600 |
| futuro | Entrenamiento | historia | 0.8569 | 0.0064 | 0.7711 | 0.9532 | 45.7601 | 0.6243 | 2.4968 | 300 |
| futuro | Entrenamiento | otros_iono | 0.0207 | 0.0022 | 0.0107 | 0.0309 | 1.1077 | 0.6243 | 2.4968 | 300 |
| futuro | Entrenamiento | banderas | -0.0113 | 0.0013 | -0.0186 | -0.0053 | -0.6048 | 0.6243 | 2.4968 | 300 |
| futuro | Entrenamiento | geografia | 1.0063 | 0.0116 | 0.9159 | 1.0844 | 53.737 | 0.6243 | 2.4968 | 300 |
| futuro | Zero-shot | historia | 0.7687 | 0.009 | 0.6368 | 0.8976 | 79.1924 | 1.0988 | 2.0695 | 200 |
| futuro | Zero-shot | otros_iono | -0.0013 | 0.0011 | -0.0108 | 0.0063 | -0.135 | 1.0988 | 2.0695 | 200 |
| futuro | Zero-shot | banderas | -0.0043 | 0.0009 | -0.0096 | 0.0007 | -0.4467 | 1.0988 | 2.0695 | 200 |
| futuro | Zero-shot | geografia | 0.2076 | 0.014 | 0.1332 | 0.2838 | 21.3893 | 1.0988 | 2.0695 | 200 |
| ambas | Entrenamiento | historia | 0.6619 | 0.0034 | 0.6264 | 0.7031 | 44.173 | 0.5344 | 2.0329 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.0145 | 0.0004 | 0.0102 | 0.0193 | 0.966 | 0.5344 | 2.0329 | 1200 |
| ambas | Entrenamiento | banderas | -0.0001 | 0.0004 | -0.0024 | 0.0027 | -0.0044 | 0.5344 | 2.0329 | 1200 |
| ambas | Entrenamiento | geografia | 0.8222 | 0.0045 | 0.7877 | 0.8604 | 54.8654 | 0.5344 | 2.0329 | 1200 |
| ambas | Zero-shot | historia | 0.4616 | 0.0037 | 0.4145 | 0.5138 | 74.797 | 0.9872 | 1.6043 | 800 |
| ambas | Zero-shot | otros_iono | -0.0025 | 0.0005 | -0.0061 | 0.0008 | -0.4122 | 0.9872 | 1.6043 | 800 |
| ambas | Zero-shot | banderas | -0.002 | 0.0005 | -0.0038 | -0 | -0.3205 | 0.9872 | 1.6043 | 800 |
| ambas | Zero-shot | geografia | 0.1601 | 0.0074 | 0.1284 | 0.1907 | 25.9357 | 0.9872 | 1.6043 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.6412 | 0.0028 | 126.656 |
| bloques | Entrenamiento | hF2 | -0.0001 | 0 | -0.0126 |
| bloques | Entrenamiento | hmF2 | 0.0124 | 0.0005 | 2.4526 |
| bloques | Entrenamiento | yF2 | -0 | 0 | -0.0028 |
| bloques | Entrenamiento | scaleF2 | 0.0216 | 0.0007 | 4.2703 |
| bloques | Entrenamiento | m_foF2 | 0.0007 | 0.0001 | 0.148 |
| bloques | Entrenamiento | m_hF2 | -0.0004 | 0.0002 | -0.0763 |
| bloques | Entrenamiento | m_hmF2 | 0.0007 | 0.0002 | 0.1291 |
| bloques | Entrenamiento | m_yF2 | 0.0007 | 0.0001 | 0.1319 |
| bloques | Entrenamiento | m_scaleF2 | -0.0005 | 0.0002 | -0.0973 |
| bloques | Entrenamiento | estaticas | 0.7908 | 0.0041 | 156.202 |
| bloques | Zero-shot | historia | 0.3588 | 0.0057 | 37.8105 |
| bloques | Zero-shot | hF2 | 0.0002 | 0 | 0.0198 |
| bloques | Zero-shot | hmF2 | 0.0045 | 0.0003 | 0.4787 |
| bloques | Zero-shot | yF2 | 0.0003 | 0 | 0.0268 |
| bloques | Zero-shot | scaleF2 | 0.007 | 0.0003 | 0.7326 |
| bloques | Zero-shot | m_foF2 | 0.0001 | 0.0001 | 0.0099 |
| bloques | Zero-shot | m_hF2 | -0.0001 | 0.0001 | -0.0115 |
| bloques | Zero-shot | m_hmF2 | -0.0004 | 0.0001 | -0.0406 |
| bloques | Zero-shot | m_yF2 | 0.0004 | 0.0001 | 0.0454 |
| bloques | Zero-shot | m_scaleF2 | -0.0002 | 0.0001 | -0.0234 |
| bloques | Zero-shot | estaticas | 0.135 | 0.0081 | 14.2251 |
| futuro | Entrenamiento | historia | 0.8897 | 0.0079 | 142.512 |
| futuro | Entrenamiento | hF2 | -0.0002 | 0 | -0.0254 |
| futuro | Entrenamiento | hmF2 | 0.0084 | 0.001 | 1.3422 |
| futuro | Entrenamiento | yF2 | 0 | 0.0001 | 0.0002 |
| futuro | Entrenamiento | scaleF2 | 0.0206 | 0.0017 | 3.3054 |
| futuro | Entrenamiento | m_foF2 | -0.0002 | 0.0004 | -0.0396 |
| futuro | Entrenamiento | m_hF2 | 0.0038 | 0.0005 | 0.6059 |
| futuro | Entrenamiento | m_hmF2 | 0.0019 | 0.0004 | 0.3068 |
| futuro | Entrenamiento | m_yF2 | 0.0029 | 0.0003 | 0.4574 |
| futuro | Entrenamiento | m_scaleF2 | 0.0024 | 0.0006 | 0.3832 |
| futuro | Entrenamiento | estaticas | 1.0349 | 0.0119 | 165.768 |
| futuro | Zero-shot | historia | 0.7741 | 0.0105 | 70.4526 |
| futuro | Zero-shot | hF2 | 0 | 0 | 0.0009 |
| futuro | Zero-shot | hmF2 | -0.0035 | 0.0004 | -0.3174 |
| futuro | Zero-shot | yF2 | 0.0005 | 0.0001 | 0.0451 |
| futuro | Zero-shot | scaleF2 | 0.0032 | 0.0005 | 0.2943 |
| futuro | Zero-shot | m_foF2 | 0.0008 | 0.0001 | 0.0689 |
| futuro | Zero-shot | m_hF2 | -0 | 0.0002 | -0.0042 |
| futuro | Zero-shot | m_hmF2 | 0.0005 | 0.0001 | 0.0477 |
| futuro | Zero-shot | m_yF2 | -0.0004 | 0.0001 | -0.0337 |
| futuro | Zero-shot | m_scaleF2 | -0.0003 | 0.0002 | -0.0297 |
| futuro | Zero-shot | estaticas | 0.2008 | 0.0185 | 18.2737 |
| ambas | Entrenamiento | historia | 0.7004 | 0.0027 | 131.068 |
| ambas | Entrenamiento | hF2 | -0.0001 | 0 | -0.0161 |
| ambas | Entrenamiento | hmF2 | 0.0115 | 0.0006 | 2.1436 |
| ambas | Entrenamiento | yF2 | -0 | 0 | -0.002 |
| ambas | Entrenamiento | scaleF2 | 0.0214 | 0.0008 | 4.0018 |
| ambas | Entrenamiento | m_foF2 | 0.0005 | 0.0002 | 0.0958 |
| ambas | Entrenamiento | m_hF2 | 0.0006 | 0.0002 | 0.1135 |
| ambas | Entrenamiento | m_hmF2 | 0.001 | 0.0002 | 0.1785 |
| ambas | Entrenamiento | m_yF2 | 0.0012 | 0.0001 | 0.2225 |
| ambas | Entrenamiento | m_scaleF2 | 0.0002 | 0.0001 | 0.0364 |
| ambas | Entrenamiento | estaticas | 0.8489 | 0.0039 | 158.864 |
| ambas | Zero-shot | historia | 0.4646 | 0.0041 | 47.067 |
| ambas | Zero-shot | hF2 | 0.0001 | 0 | 0.0144 |
| ambas | Zero-shot | hmF2 | 0.0025 | 0.0002 | 0.253 |
| ambas | Zero-shot | yF2 | 0.0003 | 0 | 0.032 |
| ambas | Zero-shot | scaleF2 | 0.006 | 0.0003 | 0.6083 |
| ambas | Zero-shot | m_foF2 | 0.0003 | 0.0001 | 0.0266 |
| ambas | Zero-shot | m_hF2 | -0.0001 | 0.0001 | -0.0095 |
| ambas | Zero-shot | m_hmF2 | -0.0002 | 0.0001 | -0.0156 |
| ambas | Zero-shot | m_yF2 | 0.0002 | 0 | 0.023 |
| ambas | Zero-shot | m_scaleF2 | -0.0002 | 0.0001 | -0.0252 |
| ambas | Zero-shot | estaticas | 0.1518 | 0.0082 | 15.3732 |

Tiempo: 1493 s.
