# Ablación y Shapley — TFT_v5_Helio_SZA_hmF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 2.6771 | 0.0296 | 2.3303 | 3.0518 | 13.4146 | 18.4615 | 38.4185 | 900 |
| bloques | Entrenamiento | otros_iono | 0.5156 | 0.0202 | 0.3654 | 0.6674 | 2.5838 | 18.4615 | 38.4185 | 900 |
| bloques | Entrenamiento | banderas | -0.0936 | 0.014 | -0.1592 | -0.0286 | -0.4692 | 18.4615 | 38.4185 | 900 |
| bloques | Entrenamiento | forzantes | 0.0482 | 0.0169 | -0.0933 | 0.163 | 0.2413 | 18.4615 | 38.4185 | 900 |
| bloques | Entrenamiento | geografia | 16.8097 | 0.0543 | 15.8555 | 17.8017 | 84.2295 | 18.4615 | 38.4185 | 900 |
| bloques | Zero-shot | historia | 2.855 | 0.0345 | 2.5579 | 3.1594 | 20.357 | 20.0626 | 34.0871 | 600 |
| bloques | Zero-shot | otros_iono | 0.4566 | 0.0213 | 0.3451 | 0.5762 | 3.2555 | 20.0626 | 34.0871 | 600 |
| bloques | Zero-shot | banderas | -0.0068 | 0.0112 | -0.0467 | 0.0352 | -0.0483 | 20.0626 | 34.0871 | 600 |
| bloques | Zero-shot | forzantes | -0.0195 | 0.0176 | -0.2473 | 0.188 | -0.1389 | 20.0626 | 34.0871 | 600 |
| bloques | Zero-shot | geografia | 10.7393 | 0.1335 | 9.7235 | 11.6995 | 76.5747 | 20.0626 | 34.0871 | 600 |
| futuro | Entrenamiento | historia | 2.8302 | 0.0499 | 2.2506 | 3.4447 | 13.3359 | 18.9131 | 40.1359 | 300 |
| futuro | Entrenamiento | otros_iono | 0.2876 | 0.0195 | 0.104 | 0.5087 | 1.3549 | 18.9131 | 40.1359 | 300 |
| futuro | Entrenamiento | banderas | -0.0094 | 0.0253 | -0.159 | 0.1346 | -0.0443 | 18.9131 | 40.1359 | 300 |
| futuro | Entrenamiento | forzantes | 0.3158 | 0.0375 | 0.0735 | 0.605 | 1.4878 | 18.9131 | 40.1359 | 300 |
| futuro | Entrenamiento | geografia | 17.7987 | 0.1176 | 15.9663 | 19.5047 | 83.8657 | 18.9131 | 40.1359 | 300 |
| futuro | Zero-shot | historia | 3.8852 | 0.0568 | 3.1683 | 4.6523 | 28.6955 | 21.5049 | 35.0445 | 200 |
| futuro | Zero-shot | otros_iono | 0.7086 | 0.0256 | 0.4059 | 1.0093 | 5.2338 | 21.5049 | 35.0445 | 200 |
| futuro | Zero-shot | banderas | -0.0934 | 0.0145 | -0.1934 | 0.0063 | -0.69 | 21.5049 | 35.0445 | 200 |
| futuro | Zero-shot | forzantes | 0.2137 | 0.032 | -0.0725 | 0.5496 | 1.5785 | 21.5049 | 35.0445 | 200 |
| futuro | Zero-shot | geografia | 8.8254 | 0.2261 | 7.0372 | 10.354 | 65.1823 | 21.5049 | 35.0445 | 200 |
| ambas | Entrenamiento | historia | 2.7137 | 0.0236 | 2.4 | 3.0278 | 13.3949 | 18.5694 | 38.8288 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.4611 | 0.0145 | 0.348 | 0.58 | 2.2762 | 18.5694 | 38.8288 | 1200 |
| ambas | Entrenamiento | banderas | -0.0735 | 0.0137 | -0.134 | -0.0149 | -0.3628 | 18.5694 | 38.8288 | 1200 |
| ambas | Entrenamiento | forzantes | 0.1121 | 0.0157 | -0.0096 | 0.2304 | 0.5533 | 18.5694 | 38.8288 | 1200 |
| ambas | Entrenamiento | geografia | 17.046 | 0.0504 | 16.2427 | 17.8383 | 84.1384 | 18.5694 | 38.8288 | 1200 |
| ambas | Zero-shot | historia | 3.1184 | 0.0331 | 2.8288 | 3.4058 | 22.4333 | 20.4313 | 34.3319 | 800 |
| ambas | Zero-shot | otros_iono | 0.521 | 0.0126 | 0.4125 | 0.6174 | 3.7481 | 20.4313 | 34.3319 | 800 |
| ambas | Zero-shot | banderas | -0.0289 | 0.0091 | -0.0754 | 0.0135 | -0.2081 | 20.4313 | 34.3319 | 800 |
| ambas | Zero-shot | forzantes | 0.0401 | 0.0168 | -0.1434 | 0.2319 | 0.2888 | 20.4313 | 34.3319 | 800 |
| ambas | Zero-shot | geografia | 10.25 | 0.136 | 9.4093 | 11.0728 | 73.7379 | 20.4313 | 34.3319 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.2102 | 0.0423 | 22.8055 |
| bloques | Entrenamiento | foF2 | 0.8033 | 0.0155 | 4.3513 |
| bloques | Entrenamiento | hF2 | -0.0118 | 0.001 | -0.0637 |
| bloques | Entrenamiento | yF2 | 0.0404 | 0.0056 | 0.2186 |
| bloques | Entrenamiento | m_hmF2 | -0.0452 | 0.0037 | -0.2448 |
| bloques | Entrenamiento | m_foF2 | 0.021 | 0.0024 | 0.114 |
| bloques | Entrenamiento | m_hF2 | 0.0007 | 0.0127 | 0.0036 |
| bloques | Entrenamiento | m_yF2 | -0.0103 | 0.0016 | -0.0558 |
| bloques | Entrenamiento | Kp_prev | 0.2703 | 0.0101 | 1.4643 |
| bloques | Entrenamiento | F107P_prev | 0.0153 | 0.0013 | 0.0829 |
| bloques | Entrenamiento | Dst_prev | 0.0023 | 0.0003 | 0.0126 |
| bloques | Entrenamiento | SN_prev | 0.0006 | 0.0003 | 0.0035 |
| bloques | Entrenamiento | cosSZA | 8.6241 | 0.0784 | 46.7137 |
| bloques | Entrenamiento | estaticas | 10.2379 | 0.0557 | 55.4555 |
| bloques | Zero-shot | historia | 4.3347 | 0.0258 | 21.6057 |
| bloques | Zero-shot | foF2 | 0.4732 | 0.0071 | 2.3585 |
| bloques | Zero-shot | hF2 | 0.0009 | 0.0006 | 0.0046 |
| bloques | Zero-shot | yF2 | 0.0432 | 0.0015 | 0.2155 |
| bloques | Zero-shot | m_hmF2 | 0.0593 | 0.0022 | 0.2956 |
| bloques | Zero-shot | m_foF2 | -0.0291 | 0.0016 | -0.145 |
| bloques | Zero-shot | m_hF2 | 0.0259 | 0.0069 | 0.129 |
| bloques | Zero-shot | m_yF2 | 0.0432 | 0.0025 | 0.2151 |
| bloques | Zero-shot | Kp_prev | 0.1083 | 0.0145 | 0.5398 |
| bloques | Zero-shot | F107P_prev | 0.0053 | 0.0007 | 0.0265 |
| bloques | Zero-shot | Dst_prev | -0.0149 | 0.0003 | -0.0745 |
| bloques | Zero-shot | SN_prev | 0.0019 | 0.0002 | 0.0094 |
| bloques | Zero-shot | cosSZA | 8.3904 | 0.0544 | 41.8209 |
| bloques | Zero-shot | estaticas | 3.4783 | 0.1127 | 17.3373 |
| futuro | Entrenamiento | historia | 4.2553 | 0.0844 | 22.4993 |
| futuro | Entrenamiento | foF2 | 0.8328 | 0.0295 | 4.4031 |
| futuro | Entrenamiento | hF2 | -0.0344 | 0.004 | -0.1821 |
| futuro | Entrenamiento | yF2 | -0.0648 | 0.0112 | -0.3426 |
| futuro | Entrenamiento | m_hmF2 | 0.0773 | 0.007 | 0.4087 |
| futuro | Entrenamiento | m_foF2 | 0.0414 | 0.007 | 0.2189 |
| futuro | Entrenamiento | m_hF2 | -0.2497 | 0.0162 | -1.3202 |
| futuro | Entrenamiento | m_yF2 | -0.0215 | 0.0042 | -0.1135 |
| futuro | Entrenamiento | Kp_prev | 0.3419 | 0.0199 | 1.8079 |
| futuro | Entrenamiento | F107P_prev | 0.0068 | 0.0031 | 0.0361 |
| futuro | Entrenamiento | Dst_prev | 0.0151 | 0.0007 | 0.0798 |
| futuro | Entrenamiento | SN_prev | 0.0031 | 0.0011 | 0.0165 |
| futuro | Entrenamiento | cosSZA | 11.5752 | 0.1447 | 61.2019 |
| futuro | Entrenamiento | estaticas | 11.7319 | 0.1184 | 62.0305 |
| futuro | Zero-shot | historia | 5.3402 | 0.0666 | 24.8325 |
| futuro | Zero-shot | foF2 | 0.9232 | 0.0403 | 4.2928 |
| futuro | Zero-shot | hF2 | 0.0301 | 0.0008 | 0.14 |
| futuro | Zero-shot | yF2 | 0.048 | 0.0021 | 0.2233 |
| futuro | Zero-shot | m_hmF2 | 0.0379 | 0.0034 | 0.1764 |
| futuro | Zero-shot | m_foF2 | 0.0016 | 0.0044 | 0.0076 |
| futuro | Zero-shot | m_hF2 | 0.0623 | 0.0122 | 0.2897 |
| futuro | Zero-shot | m_yF2 | 0.0213 | 0.0038 | 0.0989 |
| futuro | Zero-shot | Kp_prev | 0.2209 | 0.0154 | 1.0273 |
| futuro | Zero-shot | F107P_prev | 0.0013 | 0.0018 | 0.0059 |
| futuro | Zero-shot | Dst_prev | 0.0077 | 0.0009 | 0.0356 |
| futuro | Zero-shot | SN_prev | 0.011 | 0.0004 | 0.051 |
| futuro | Zero-shot | cosSZA | 6.7827 | 0.0679 | 31.5404 |
| futuro | Zero-shot | estaticas | 4.3613 | 0.2622 | 20.2805 |
| ambas | Entrenamiento | historia | 4.221 | 0.0419 | 22.731 |
| ambas | Entrenamiento | foF2 | 0.8104 | 0.0152 | 4.3639 |
| ambas | Entrenamiento | hF2 | -0.0172 | 0.0011 | -0.0925 |
| ambas | Entrenamiento | yF2 | 0.0152 | 0.0057 | 0.082 |
| ambas | Entrenamiento | m_hmF2 | -0.0159 | 0.0036 | -0.0858 |
| ambas | Entrenamiento | m_foF2 | 0.0259 | 0.0021 | 0.1395 |
| ambas | Entrenamiento | m_hF2 | -0.0591 | 0.0113 | -0.3185 |
| ambas | Entrenamiento | m_yF2 | -0.013 | 0.0019 | -0.0698 |
| ambas | Entrenamiento | Kp_prev | 0.2874 | 0.0071 | 1.5479 |
| ambas | Entrenamiento | F107P_prev | 0.0133 | 0.0014 | 0.0715 |
| ambas | Entrenamiento | Dst_prev | 0.0054 | 0.0003 | 0.029 |
| ambas | Entrenamiento | SN_prev | 0.0012 | 0.0004 | 0.0066 |
| ambas | Entrenamiento | cosSZA | 9.3292 | 0.079 | 50.2394 |
| ambas | Entrenamiento | estaticas | 10.5949 | 0.0313 | 57.0555 |
| ambas | Zero-shot | historia | 4.5917 | 0.0184 | 22.474 |
| ambas | Zero-shot | foF2 | 0.5882 | 0.0115 | 2.879 |
| ambas | Zero-shot | hF2 | 0.0084 | 0.0005 | 0.041 |
| ambas | Zero-shot | yF2 | 0.0445 | 0.0014 | 0.2176 |
| ambas | Zero-shot | m_hmF2 | 0.0538 | 0.0014 | 0.2635 |
| ambas | Zero-shot | m_foF2 | -0.0212 | 0.002 | -0.104 |
| ambas | Zero-shot | m_hF2 | 0.0352 | 0.0041 | 0.1722 |
| ambas | Zero-shot | m_yF2 | 0.0376 | 0.0016 | 0.1838 |
| ambas | Zero-shot | Kp_prev | 0.1371 | 0.0128 | 0.671 |
| ambas | Zero-shot | F107P_prev | 0.0043 | 0.0006 | 0.0209 |
| ambas | Zero-shot | Dst_prev | -0.0092 | 0.0004 | -0.0449 |
| ambas | Zero-shot | SN_prev | 0.0042 | 0.0003 | 0.0206 |
| ambas | Zero-shot | cosSZA | 7.9794 | 0.0437 | 39.0547 |
| ambas | Zero-shot | estaticas | 3.704 | 0.1339 | 18.1292 |

Tiempo: 2907 s.
