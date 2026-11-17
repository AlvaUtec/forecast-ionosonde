# Ablación y Shapley — TFT_v5_Helio_hmF2_s44 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 5.5534 | 0.0477 | 5.0839 | 6.1079 | 27.8053 | 18.5387 | 38.5113 | 900 |
| bloques | Entrenamiento | otros_iono | 0.2199 | 0.0188 | 0.109 | 0.3327 | 1.1008 | 18.5387 | 38.5113 | 900 |
| bloques | Entrenamiento | banderas | 0.0099 | 0.0082 | -0.0342 | 0.0519 | 0.0496 | 18.5387 | 38.5113 | 900 |
| bloques | Entrenamiento | forzantes | -0.0208 | 0.0076 | -0.1389 | 0.0839 | -0.104 | 18.5387 | 38.5113 | 900 |
| bloques | Entrenamiento | geografia | 14.2102 | 0.0962 | 13.3928 | 15.0424 | 71.1483 | 18.5387 | 38.5113 | 900 |
| bloques | Zero-shot | historia | 5.4109 | 0.0479 | 5.0268 | 5.8664 | 62.3977 | 25.2278 | 33.8994 | 600 |
| bloques | Zero-shot | otros_iono | -0.1861 | 0.0134 | -0.2765 | -0.0954 | -2.1455 | 25.2278 | 33.8994 | 600 |
| bloques | Zero-shot | banderas | 0.004 | 0.0046 | -0.0371 | 0.0426 | 0.0464 | 25.2278 | 33.8994 | 600 |
| bloques | Zero-shot | forzantes | 0.1012 | 0.0177 | -0.0827 | 0.2694 | 1.1675 | 25.2278 | 33.8994 | 600 |
| bloques | Zero-shot | geografia | 3.3415 | 0.0818 | 2.4873 | 4.0823 | 38.5339 | 25.2278 | 33.8994 | 600 |
| futuro | Entrenamiento | historia | 6.5296 | 0.043 | 5.8047 | 7.2415 | 27.5742 | 19.342 | 43.0223 | 300 |
| futuro | Entrenamiento | otros_iono | 0.056 | 0.0518 | -0.1676 | 0.2915 | 0.2363 | 19.342 | 43.0223 | 300 |
| futuro | Entrenamiento | banderas | -0.0531 | 0.0196 | -0.1572 | 0.062 | -0.2241 | 19.342 | 43.0223 | 300 |
| futuro | Entrenamiento | forzantes | 0.1979 | 0.0195 | -0.034 | 0.4633 | 0.8358 | 19.342 | 43.0223 | 300 |
| futuro | Entrenamiento | geografia | 16.9498 | 0.1814 | 15.4922 | 18.2439 | 71.5779 | 19.342 | 43.0223 | 300 |
| futuro | Zero-shot | historia | 6.273 | 0.0559 | 5.2432 | 7.3891 | 67.3803 | 26.9222 | 36.2321 | 200 |
| futuro | Zero-shot | otros_iono | -0.2949 | 0.0326 | -0.4845 | -0.1269 | -3.1675 | 26.9222 | 36.2321 | 200 |
| futuro | Zero-shot | banderas | -0.0794 | 0.0203 | -0.1707 | 0.0117 | -0.8528 | 26.9222 | 36.2321 | 200 |
| futuro | Zero-shot | forzantes | 0.1698 | 0.0186 | -0.1319 | 0.5053 | 1.8243 | 26.9222 | 36.2321 | 200 |
| futuro | Zero-shot | geografia | 3.2413 | 0.3201 | 1.5009 | 4.8106 | 34.8157 | 26.9222 | 36.2321 | 200 |
| ambas | Entrenamiento | historia | 5.7867 | 0.0331 | 5.376 | 6.1943 | 27.7426 | 18.7306 | 39.5891 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.1807 | 0.0157 | 0.0797 | 0.2815 | 0.8663 | 18.7306 | 39.5891 | 1200 |
| ambas | Entrenamiento | banderas | -0.0051 | 0.0062 | -0.0467 | 0.0388 | -0.0246 | 18.7306 | 39.5891 | 1200 |
| ambas | Entrenamiento | forzantes | 0.0315 | 0.0071 | -0.0814 | 0.131 | 0.1509 | 18.7306 | 39.5891 | 1200 |
| ambas | Entrenamiento | geografia | 14.8648 | 0.0571 | 14.2449 | 15.5897 | 71.2648 | 18.7306 | 39.5891 | 1200 |
| ambas | Zero-shot | historia | 5.6313 | 0.035 | 5.1864 | 6.0585 | 63.74 | 25.661 | 34.4957 | 800 |
| ambas | Zero-shot | otros_iono | -0.2139 | 0.0113 | -0.2939 | -0.1383 | -2.4208 | 25.661 | 34.4957 | 800 |
| ambas | Zero-shot | banderas | -0.0173 | 0.006 | -0.0556 | 0.0168 | -0.1958 | 25.661 | 34.4957 | 800 |
| ambas | Zero-shot | forzantes | 0.1188 | 0.0145 | -0.0392 | 0.2768 | 1.3444 | 25.661 | 34.4957 | 800 |
| ambas | Zero-shot | geografia | 3.3159 | 0.1085 | 2.5958 | 4.0988 | 37.5322 | 25.661 | 34.4957 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 6.2846 | 0.0542 | 33.8998 |
| bloques | Entrenamiento | foF2 | 0.2464 | 0.0093 | 1.3292 |
| bloques | Entrenamiento | hF2 | 0.0091 | 0.0042 | 0.0492 |
| bloques | Entrenamiento | yF2 | 0.0052 | 0.0001 | 0.0282 |
| bloques | Entrenamiento | m_hmF2 | 0.047 | 0.0029 | 0.2533 |
| bloques | Entrenamiento | m_foF2 | 0.0108 | 0.0015 | 0.058 |
| bloques | Entrenamiento | m_hF2 | 0.0386 | 0.0037 | 0.2085 |
| bloques | Entrenamiento | m_yF2 | 0.0157 | 0.0039 | 0.0848 |
| bloques | Entrenamiento | Kp_prev | 0.1098 | 0.0047 | 0.5923 |
| bloques | Entrenamiento | F107P_prev | 0.0213 | 0.0005 | 0.1148 |
| bloques | Entrenamiento | Dst_prev | -0.0009 | 0.0012 | -0.0051 |
| bloques | Entrenamiento | SN_prev | -0.0058 | 0.0006 | -0.031 |
| bloques | Entrenamiento | estaticas | 14.9166 | 0.1085 | 80.4618 |
| bloques | Zero-shot | historia | 4.2297 | 0.0329 | 16.7662 |
| bloques | Zero-shot | foF2 | -0.1594 | 0.0063 | -0.632 |
| bloques | Zero-shot | hF2 | 0.0768 | 0.0015 | 0.3046 |
| bloques | Zero-shot | yF2 | 0.0001 | 0 | 0.0005 |
| bloques | Zero-shot | m_hmF2 | 0.0047 | 0.0016 | 0.0187 |
| bloques | Zero-shot | m_foF2 | 0.0315 | 0.0022 | 0.125 |
| bloques | Zero-shot | m_hF2 | -0.0093 | 0.002 | -0.037 |
| bloques | Zero-shot | m_yF2 | 0.0031 | 0.0013 | 0.0124 |
| bloques | Zero-shot | Kp_prev | 0.183 | 0.006 | 0.7253 |
| bloques | Zero-shot | F107P_prev | 0.0037 | 0.0007 | 0.0145 |
| bloques | Zero-shot | Dst_prev | 0.0138 | 0.0007 | 0.0547 |
| bloques | Zero-shot | SN_prev | -0.0007 | 0 | -0.0029 |
| bloques | Zero-shot | estaticas | 2.1894 | 0.0941 | 8.6785 |
| futuro | Entrenamiento | historia | 6.4391 | 0.0397 | 33.291 |
| futuro | Entrenamiento | foF2 | 0.2091 | 0.0135 | 1.0811 |
| futuro | Entrenamiento | hF2 | -0.0518 | 0.0046 | -0.2679 |
| futuro | Entrenamiento | yF2 | 0.0078 | 0.0007 | 0.0402 |
| futuro | Entrenamiento | m_hmF2 | 0.0097 | 0.007 | 0.0503 |
| futuro | Entrenamiento | m_foF2 | 0.0552 | 0.0044 | 0.2854 |
| futuro | Entrenamiento | m_hF2 | 0.0445 | 0.0091 | 0.23 |
| futuro | Entrenamiento | m_yF2 | -0.0086 | 0.0065 | -0.0445 |
| futuro | Entrenamiento | Kp_prev | 0.4541 | 0.0252 | 2.3477 |
| futuro | Entrenamiento | F107P_prev | 0.0138 | 0.0018 | 0.0715 |
| futuro | Entrenamiento | Dst_prev | 0.007 | 0.0008 | 0.0362 |
| futuro | Entrenamiento | SN_prev | -0.0217 | 0.0019 | -0.1122 |
| futuro | Entrenamiento | estaticas | 16.9753 | 0.169 | 87.764 |
| futuro | Zero-shot | historia | 4.672 | 0.0385 | 17.3538 |
| futuro | Zero-shot | foF2 | -0.4564 | 0.017 | -1.6953 |
| futuro | Zero-shot | hF2 | 0.0919 | 0.0025 | 0.3415 |
| futuro | Zero-shot | yF2 | 0.0002 | 0.0001 | 0.0009 |
| futuro | Zero-shot | m_hmF2 | -0.0905 | 0.007 | -0.336 |
| futuro | Zero-shot | m_foF2 | -0.0315 | 0.0037 | -0.1168 |
| futuro | Zero-shot | m_hF2 | -0.064 | 0.0052 | -0.2379 |
| futuro | Zero-shot | m_yF2 | -0.0411 | 0.0045 | -0.1527 |
| futuro | Zero-shot | Kp_prev | 0.0834 | 0.0181 | 0.3096 |
| futuro | Zero-shot | F107P_prev | 0.0124 | 0.0007 | 0.0462 |
| futuro | Zero-shot | Dst_prev | 0.0554 | 0.0026 | 0.2056 |
| futuro | Zero-shot | SN_prev | -0.0009 | 0.0001 | -0.0035 |
| futuro | Zero-shot | estaticas | 1.7805 | 0.2969 | 6.6135 |
| ambas | Entrenamiento | historia | 6.3215 | 0.0445 | 33.7496 |
| ambas | Entrenamiento | foF2 | 0.2375 | 0.0072 | 1.268 |
| ambas | Entrenamiento | hF2 | -0.0054 | 0.0037 | -0.029 |
| ambas | Entrenamiento | yF2 | 0.0058 | 0.0002 | 0.0312 |
| ambas | Entrenamiento | m_hmF2 | 0.0381 | 0.003 | 0.2032 |
| ambas | Entrenamiento | m_foF2 | 0.0214 | 0.0014 | 0.1141 |
| ambas | Entrenamiento | m_hF2 | 0.04 | 0.0026 | 0.2138 |
| ambas | Entrenamiento | m_yF2 | 0.0099 | 0.0035 | 0.0529 |
| ambas | Entrenamiento | Kp_prev | 0.1921 | 0.0074 | 1.0254 |
| ambas | Entrenamiento | F107P_prev | 0.0195 | 0.0007 | 0.1041 |
| ambas | Entrenamiento | Dst_prev | 0.001 | 0.001 | 0.0051 |
| ambas | Entrenamiento | SN_prev | -0.0096 | 0.0005 | -0.0511 |
| ambas | Entrenamiento | estaticas | 15.4085 | 0.0697 | 82.2635 |
| ambas | Zero-shot | historia | 4.3428 | 0.0251 | 16.9238 |
| ambas | Zero-shot | foF2 | -0.2354 | 0.0066 | -0.9172 |
| ambas | Zero-shot | hF2 | 0.0807 | 0.0012 | 0.3145 |
| ambas | Zero-shot | yF2 | 0.0002 | 0 | 0.0006 |
| ambas | Zero-shot | m_hmF2 | -0.0196 | 0.0023 | -0.0764 |
| ambas | Zero-shot | m_foF2 | 0.0154 | 0.0018 | 0.0601 |
| ambas | Zero-shot | m_hF2 | -0.0233 | 0.0021 | -0.0909 |
| ambas | Zero-shot | m_yF2 | -0.0082 | 0.0017 | -0.0319 |
| ambas | Zero-shot | Kp_prev | 0.1575 | 0.0074 | 0.6138 |
| ambas | Zero-shot | F107P_prev | 0.0059 | 0.0006 | 0.023 |
| ambas | Zero-shot | Dst_prev | 0.0244 | 0.0006 | 0.0952 |
| ambas | Zero-shot | SN_prev | -0.0008 | 0.0001 | -0.0031 |
| ambas | Zero-shot | estaticas | 2.0849 | 0.1044 | 8.1246 |

Tiempo: 2663 s.
