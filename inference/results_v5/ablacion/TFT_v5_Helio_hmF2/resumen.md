# Ablación y Shapley — TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.2013 | 0.0493 | 3.8364 | 4.5923 | 20.9272 | 18.323 | 38.3987 | 900 |
| bloques | Entrenamiento | otros_iono | 0.5022 | 0.0163 | 0.342 | 0.7081 | 2.5015 | 18.323 | 38.3987 | 900 |
| bloques | Entrenamiento | banderas | 0.0016 | 0.0112 | -0.0548 | 0.0589 | 0.0078 | 18.323 | 38.3987 | 900 |
| bloques | Entrenamiento | forzantes | 0.0919 | 0.0163 | -0.027 | 0.2182 | 0.458 | 18.323 | 38.3987 | 900 |
| bloques | Entrenamiento | geografia | 15.2787 | 0.0947 | 14.4359 | 16.0986 | 76.1055 | 18.323 | 38.3987 | 900 |
| bloques | Zero-shot | historia | 4.2312 | 0.0385 | 3.8433 | 4.6494 | 56.011 | 25.527 | 33.0812 | 600 |
| bloques | Zero-shot | otros_iono | -0.0857 | 0.0136 | -0.1876 | 0.0123 | -1.135 | 25.527 | 33.0812 | 600 |
| bloques | Zero-shot | banderas | 0.0275 | 0.0067 | -0.0195 | 0.0759 | 0.3645 | 25.527 | 33.0812 | 600 |
| bloques | Zero-shot | forzantes | 0.0849 | 0.019 | -0.103 | 0.25 | 1.1244 | 25.527 | 33.0812 | 600 |
| bloques | Zero-shot | geografia | 3.2963 | 0.1046 | 2.3766 | 4.2411 | 43.635 | 25.527 | 33.0812 | 600 |
| futuro | Entrenamiento | historia | 6.0777 | 0.0505 | 5.4769 | 6.85 | 25.3721 | 18.9123 | 42.8666 | 300 |
| futuro | Entrenamiento | otros_iono | 0.5903 | 0.0295 | 0.3081 | 0.9046 | 2.4643 | 18.9123 | 42.8666 | 300 |
| futuro | Entrenamiento | banderas | -0.0027 | 0.0182 | -0.1254 | 0.099 | -0.0113 | 18.9123 | 42.8666 | 300 |
| futuro | Entrenamiento | forzantes | 0.3582 | 0.0275 | 0.1068 | 0.6504 | 1.4954 | 18.9123 | 42.8666 | 300 |
| futuro | Entrenamiento | geografia | 16.9308 | 0.2026 | 15.584 | 18.1707 | 70.6795 | 18.9123 | 42.8666 | 300 |
| futuro | Zero-shot | historia | 5.3467 | 0.1356 | 4.5506 | 6.2607 | 62.9203 | 26.4845 | 34.982 | 200 |
| futuro | Zero-shot | otros_iono | -0.4972 | 0.0401 | -0.8533 | -0.1407 | -5.8506 | 26.4845 | 34.982 | 200 |
| futuro | Zero-shot | banderas | 0.1165 | 0.0114 | 0.0125 | 0.2265 | 1.3714 | 26.4845 | 34.982 | 200 |
| futuro | Zero-shot | forzantes | 0.3387 | 0.0355 | -0.0609 | 0.7514 | 3.9856 | 26.4845 | 34.982 | 200 |
| futuro | Zero-shot | geografia | 3.1928 | 0.337 | 1.3595 | 4.7685 | 37.5732 | 26.4845 | 34.982 | 200 |
| ambas | Entrenamiento | historia | 4.6496 | 0.0323 | 4.3089 | 5.0308 | 22.1385 | 18.4638 | 39.4662 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.5232 | 0.0139 | 0.3848 | 0.6683 | 2.4914 | 18.4638 | 39.4662 | 1200 |
| ambas | Entrenamiento | banderas | 0.0005 | 0.0103 | -0.0493 | 0.0495 | 0.0026 | 18.4638 | 39.4662 | 1200 |
| ambas | Entrenamiento | forzantes | 0.1556 | 0.0148 | 0.0377 | 0.2638 | 0.7407 | 18.4638 | 39.4662 | 1200 |
| ambas | Entrenamiento | geografia | 15.6734 | 0.0524 | 15.0192 | 16.3687 | 74.6268 | 18.4638 | 39.4662 | 1200 |
| ambas | Zero-shot | historia | 4.5164 | 0.046 | 4.151 | 4.8771 | 57.9365 | 25.7717 | 33.5672 | 800 |
| ambas | Zero-shot | otros_iono | -0.1909 | 0.0137 | -0.3159 | -0.0781 | -2.4491 | 25.7717 | 33.5672 | 800 |
| ambas | Zero-shot | banderas | 0.0503 | 0.0059 | 0.005 | 0.0992 | 0.6451 | 25.7717 | 33.5672 | 800 |
| ambas | Zero-shot | forzantes | 0.1498 | 0.0165 | -0.0099 | 0.3235 | 1.9217 | 25.7717 | 33.5672 | 800 |
| ambas | Zero-shot | geografia | 3.2698 | 0.1197 | 2.4994 | 4.0879 | 41.9458 | 25.7717 | 33.5672 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.2065 | 0.0481 | 22.9575 |
| bloques | Entrenamiento | foF2 | 0.4046 | 0.0216 | 2.208 |
| bloques | Entrenamiento | hF2 | 0.0232 | 0.0031 | 0.1265 |
| bloques | Entrenamiento | yF2 | 0.018 | 0.005 | 0.0984 |
| bloques | Entrenamiento | m_hmF2 | -0.0692 | 0.0079 | -0.3778 |
| bloques | Entrenamiento | m_foF2 | -0.0081 | 0.0012 | -0.0445 |
| bloques | Entrenamiento | m_hF2 | -0.0288 | 0.003 | -0.1569 |
| bloques | Entrenamiento | m_yF2 | -0.0387 | 0.0038 | -0.2114 |
| bloques | Entrenamiento | Kp_prev | 0.1993 | 0.0075 | 1.0876 |
| bloques | Entrenamiento | F107P_prev | 0.0161 | 0.0011 | 0.0877 |
| bloques | Entrenamiento | Dst_prev | -0.0086 | 0.0008 | -0.0472 |
| bloques | Entrenamiento | SN_prev | -0.0011 | 0.0004 | -0.0058 |
| bloques | Entrenamiento | estaticas | 14.8272 | 0.1128 | 80.921 |
| bloques | Zero-shot | historia | 3.4112 | 0.0206 | 13.3631 |
| bloques | Zero-shot | foF2 | -0.2768 | 0.0078 | -1.0842 |
| bloques | Zero-shot | hF2 | 0.0042 | 0.0009 | 0.0164 |
| bloques | Zero-shot | yF2 | -0.0179 | 0.0058 | -0.0701 |
| bloques | Zero-shot | m_hmF2 | -0.0083 | 0.0053 | -0.0326 |
| bloques | Zero-shot | m_foF2 | 0.0137 | 0.0019 | 0.0538 |
| bloques | Zero-shot | m_hF2 | -0.0111 | 0.0046 | -0.0436 |
| bloques | Zero-shot | m_yF2 | 0.0046 | 0.001 | 0.0179 |
| bloques | Zero-shot | Kp_prev | 0.1575 | 0.0111 | 0.6169 |
| bloques | Zero-shot | F107P_prev | 0.0068 | 0.0009 | 0.0267 |
| bloques | Zero-shot | Dst_prev | -0.0063 | 0.0007 | -0.0246 |
| bloques | Zero-shot | SN_prev | -0.0046 | 0.0002 | -0.0181 |
| bloques | Zero-shot | estaticas | 2.6515 | 0.1149 | 10.3872 |
| futuro | Entrenamiento | historia | 5.1982 | 0.0449 | 27.4857 |
| futuro | Entrenamiento | foF2 | 0.8282 | 0.029 | 4.3791 |
| futuro | Entrenamiento | hF2 | -0.0197 | 0.0026 | -0.1041 |
| futuro | Entrenamiento | yF2 | 0.0486 | 0.0115 | 0.2569 |
| futuro | Entrenamiento | m_hmF2 | 0.0794 | 0.0135 | 0.42 |
| futuro | Entrenamiento | m_foF2 | 0.0064 | 0.0033 | 0.0341 |
| futuro | Entrenamiento | m_hF2 | -0.031 | 0.0088 | -0.164 |
| futuro | Entrenamiento | m_yF2 | 0.055 | 0.0091 | 0.2908 |
| futuro | Entrenamiento | Kp_prev | 0.4416 | 0.022 | 2.3348 |
| futuro | Entrenamiento | F107P_prev | -0.0012 | 0.0028 | -0.0065 |
| futuro | Entrenamiento | Dst_prev | 0.0255 | 0.0026 | 0.135 |
| futuro | Entrenamiento | SN_prev | 0.0107 | 0.001 | 0.0566 |
| futuro | Entrenamiento | estaticas | 16.0004 | 0.1716 | 84.603 |
| futuro | Zero-shot | historia | 4.0669 | 0.057 | 15.3557 |
| futuro | Zero-shot | foF2 | -0.3896 | 0.032 | -1.4712 |
| futuro | Zero-shot | hF2 | 0.0096 | 0.0025 | 0.0361 |
| futuro | Zero-shot | yF2 | -0.1395 | 0.0192 | -0.5268 |
| futuro | Zero-shot | m_hmF2 | 0.0411 | 0.01 | 0.155 |
| futuro | Zero-shot | m_foF2 | 0.002 | 0.0034 | 0.0075 |
| futuro | Zero-shot | m_hF2 | -0.0159 | 0.0032 | -0.0602 |
| futuro | Zero-shot | m_yF2 | -0.0279 | 0.0075 | -0.1054 |
| futuro | Zero-shot | Kp_prev | 0.3586 | 0.0185 | 1.3539 |
| futuro | Zero-shot | F107P_prev | -0.0024 | 0.0017 | -0.0092 |
| futuro | Zero-shot | Dst_prev | 0.025 | 0.0018 | 0.0945 |
| futuro | Zero-shot | SN_prev | 0.0014 | 0.0012 | 0.0055 |
| futuro | Zero-shot | estaticas | 1.882 | 0.2856 | 7.1059 |
| ambas | Entrenamiento | historia | 4.4434 | 0.0361 | 24.0657 |
| ambas | Entrenamiento | foF2 | 0.5058 | 0.0169 | 2.7394 |
| ambas | Entrenamiento | hF2 | 0.0129 | 0.0027 | 0.0701 |
| ambas | Entrenamiento | yF2 | 0.0253 | 0.0043 | 0.1372 |
| ambas | Entrenamiento | m_hmF2 | -0.0337 | 0.0079 | -0.1825 |
| ambas | Entrenamiento | m_foF2 | -0.0047 | 0.0013 | -0.0252 |
| ambas | Entrenamiento | m_hF2 | -0.0293 | 0.0027 | -0.1587 |
| ambas | Entrenamiento | m_yF2 | -0.0163 | 0.0045 | -0.0885 |
| ambas | Entrenamiento | Kp_prev | 0.2572 | 0.0046 | 1.3928 |
| ambas | Entrenamiento | F107P_prev | 0.0119 | 0.0012 | 0.0646 |
| ambas | Entrenamiento | Dst_prev | -0.0005 | 0.001 | -0.0026 |
| ambas | Entrenamiento | SN_prev | 0.0017 | 0.0004 | 0.0095 |
| ambas | Entrenamiento | estaticas | 15.1075 | 0.0828 | 81.8221 |
| ambas | Zero-shot | historia | 3.5788 | 0.0215 | 13.8866 |
| ambas | Zero-shot | foF2 | -0.3056 | 0.0083 | -1.1858 |
| ambas | Zero-shot | hF2 | 0.0056 | 0.001 | 0.0216 |
| ambas | Zero-shot | yF2 | -0.049 | 0.0065 | -0.1901 |
| ambas | Zero-shot | m_hmF2 | 0.0043 | 0.005 | 0.0167 |
| ambas | Zero-shot | m_foF2 | 0.0107 | 0.0015 | 0.0416 |
| ambas | Zero-shot | m_hF2 | -0.0124 | 0.0031 | -0.048 |
| ambas | Zero-shot | m_yF2 | -0.0037 | 0.0024 | -0.0145 |
| ambas | Zero-shot | Kp_prev | 0.2089 | 0.0081 | 0.8105 |
| ambas | Zero-shot | F107P_prev | 0.0044 | 0.0009 | 0.0172 |
| ambas | Zero-shot | Dst_prev | 0.0017 | 0.0005 | 0.0067 |
| ambas | Zero-shot | SN_prev | -0.0031 | 0.0002 | -0.0119 |
| ambas | Zero-shot | estaticas | 2.4548 | 0.108 | 9.5251 |

Tiempo: 2665 s.
