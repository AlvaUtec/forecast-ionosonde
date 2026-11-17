# Ablación y Shapley — TFT_v5_Helio_H96_hmF2 (checkpoint last-epoch=0.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.3452 | 0.0173 | 4.0584 | 4.6495 | 18.5959 | 19.6415 | 43.0082 | 900 |
| bloques | Entrenamiento | otros_iono | 0.4141 | 0.0074 | 0.3359 | 0.4941 | 1.7722 | 19.6415 | 43.0082 | 900 |
| bloques | Entrenamiento | banderas | -0.0036 | 0.0049 | -0.0277 | 0.0191 | -0.0154 | 19.6415 | 43.0082 | 900 |
| bloques | Entrenamiento | forzantes | 0.0405 | 0.0038 | 0.0166 | 0.0653 | 0.1732 | 19.6415 | 43.0082 | 900 |
| bloques | Entrenamiento | geografia | 18.5705 | 0.0606 | 18.1101 | 19.004 | 79.4741 | 19.6415 | 43.0082 | 900 |
| bloques | Zero-shot | historia | 4.3774 | 0.0238 | 4.1953 | 4.5623 | 52.3134 | 25.915 | 34.2826 | 600 |
| bloques | Zero-shot | otros_iono | -0.2374 | 0.0037 | -0.2554 | -0.2211 | -2.8366 | 25.915 | 34.2826 | 600 |
| bloques | Zero-shot | banderas | 0.0442 | 0.0023 | 0.0248 | 0.0677 | 0.5283 | 25.915 | 34.2826 | 600 |
| bloques | Zero-shot | forzantes | 0.0258 | 0.0012 | 0.0036 | 0.0474 | 0.3079 | 25.915 | 34.2826 | 600 |
| bloques | Zero-shot | geografia | 4.1576 | 0.0775 | 3.6025 | 4.7744 | 49.687 | 25.915 | 34.2826 | 600 |
| futuro | Entrenamiento | historia | 4.3053 | 0.0288 | 3.8888 | 4.7282 | 16.9936 | 20.5502 | 45.8847 | 300 |
| futuro | Entrenamiento | otros_iono | 0.4726 | 0.0095 | 0.3327 | 0.6357 | 1.8654 | 20.5502 | 45.8847 | 300 |
| futuro | Entrenamiento | banderas | 0.0838 | 0.0102 | 0.0186 | 0.1581 | 0.3307 | 20.5502 | 45.8847 | 300 |
| futuro | Entrenamiento | forzantes | 0.0943 | 0.0103 | 0.0497 | 0.1446 | 0.3721 | 20.5502 | 45.8847 | 300 |
| futuro | Entrenamiento | geografia | 20.3787 | 0.095 | 19.4993 | 21.3042 | 80.4382 | 20.5502 | 45.8847 | 300 |
| futuro | Zero-shot | historia | 3.5874 | 0.0829 | 3.2291 | 3.9615 | 49.5473 | 27.8572 | 35.0976 | 200 |
| futuro | Zero-shot | otros_iono | -0.2309 | 0.0077 | -0.2763 | -0.1777 | -3.1884 | 27.8572 | 35.0976 | 200 |
| futuro | Zero-shot | banderas | 0.1868 | 0.012 | 0.1289 | 0.2491 | 2.5798 | 27.8572 | 35.0976 | 200 |
| futuro | Zero-shot | forzantes | 0.1119 | 0.0115 | 0.0634 | 0.1625 | 1.5458 | 27.8572 | 35.0976 | 200 |
| futuro | Zero-shot | geografia | 3.5851 | 0.1773 | 2.1363 | 4.9198 | 49.5156 | 27.8572 | 35.0976 | 200 |
| ambas | Entrenamiento | historia | 4.3359 | 0.019 | 4.0677 | 4.587 | 18.196 | 19.8548 | 43.6835 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.4278 | 0.0057 | 0.3564 | 0.4962 | 1.7954 | 19.8548 | 43.6835 | 1200 |
| ambas | Entrenamiento | banderas | 0.0169 | 0.0051 | -0.0057 | 0.0411 | 0.071 | 19.8548 | 43.6835 | 1200 |
| ambas | Entrenamiento | forzantes | 0.0531 | 0.0041 | 0.0315 | 0.0757 | 0.2229 | 19.8548 | 43.6835 | 1200 |
| ambas | Entrenamiento | geografia | 18.995 | 0.0393 | 18.5567 | 19.4199 | 79.7147 | 19.8548 | 43.6835 | 1200 |
| ambas | Zero-shot | historia | 4.1748 | 0.0333 | 3.9846 | 4.3321 | 51.6774 | 26.4132 | 34.4917 | 800 |
| ambas | Zero-shot | otros_iono | -0.2357 | 0.0037 | -0.2546 | -0.2175 | -2.9175 | 26.4132 | 34.4917 | 800 |
| ambas | Zero-shot | banderas | 0.0808 | 0.0037 | 0.0568 | 0.1026 | 1 | 26.4132 | 34.4917 | 800 |
| ambas | Zero-shot | forzantes | 0.0479 | 0.0026 | 0.0258 | 0.0697 | 0.5925 | 26.4132 | 34.4917 | 800 |
| ambas | Zero-shot | geografia | 4.0108 | 0.0525 | 3.4109 | 4.5538 | 49.6476 | 26.4132 | 34.4917 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.3432 | 0.0168 | 22.1125 |
| bloques | Entrenamiento | foF2 | 0.1109 | 0.0021 | 0.5647 |
| bloques | Entrenamiento | hF2 | 0.0192 | 0.0017 | 0.0975 |
| bloques | Entrenamiento | yF2 | 0.3032 | 0.003 | 1.5438 |
| bloques | Entrenamiento | m_hmF2 | 0.009 | 0.0014 | 0.0459 |
| bloques | Entrenamiento | m_foF2 | -0.0111 | 0.0009 | -0.0564 |
| bloques | Entrenamiento | m_hF2 | -0.0213 | 0.0036 | -0.1086 |
| bloques | Entrenamiento | m_yF2 | 0.0017 | 0.0013 | 0.0086 |
| bloques | Entrenamiento | Kp_prev | 0.0211 | 0.0017 | 0.1076 |
| bloques | Entrenamiento | F107P_prev | 0.0009 | 0.0004 | 0.0047 |
| bloques | Entrenamiento | Dst_prev | 0.0036 | 0.0002 | 0.0182 |
| bloques | Entrenamiento | SN_prev | -0.0007 | 0.0003 | -0.0036 |
| bloques | Entrenamiento | estaticas | 18.5749 | 0.0599 | 94.5694 |
| bloques | Zero-shot | historia | 3.7633 | 0.0066 | 14.5219 |
| bloques | Zero-shot | foF2 | -0.0306 | 0.0019 | -0.118 |
| bloques | Zero-shot | hF2 | 0.0149 | 0.0002 | 0.0575 |
| bloques | Zero-shot | yF2 | -0.0884 | 0.0012 | -0.3411 |
| bloques | Zero-shot | m_hmF2 | 0.0321 | 0.0006 | 0.1237 |
| bloques | Zero-shot | m_foF2 | -0.0782 | 0.0011 | -0.3016 |
| bloques | Zero-shot | m_hF2 | 0.0573 | 0.0015 | 0.221 |
| bloques | Zero-shot | m_yF2 | -0.0152 | 0.0008 | -0.0588 |
| bloques | Zero-shot | Kp_prev | 0.0443 | 0.0015 | 0.1708 |
| bloques | Zero-shot | F107P_prev | 0.0008 | 0.0002 | 0.0032 |
| bloques | Zero-shot | Dst_prev | -0.0001 | 0 | -0.0005 |
| bloques | Zero-shot | SN_prev | 0.0009 | 0.0002 | 0.0035 |
| bloques | Zero-shot | estaticas | 3.5932 | 0.0899 | 13.8653 |
| futuro | Entrenamiento | historia | 3.9567 | 0.0215 | 19.2538 |
| futuro | Entrenamiento | foF2 | 0.023 | 0.0028 | 0.1121 |
| futuro | Entrenamiento | hF2 | -0.0352 | 0.003 | -0.1715 |
| futuro | Entrenamiento | yF2 | 0.2323 | 0.007 | 1.1305 |
| futuro | Entrenamiento | m_hmF2 | -0.0281 | 0.0062 | -0.1369 |
| futuro | Entrenamiento | m_foF2 | -0.0353 | 0.0043 | -0.172 |
| futuro | Entrenamiento | m_hF2 | 0.111 | 0.0122 | 0.54 |
| futuro | Entrenamiento | m_yF2 | 0.0399 | 0.0087 | 0.1941 |
| futuro | Entrenamiento | Kp_prev | 0.09 | 0.0024 | 0.4379 |
| futuro | Entrenamiento | F107P_prev | -0.011 | 0.0009 | -0.0534 |
| futuro | Entrenamiento | Dst_prev | -0.0059 | 0.0004 | -0.0286 |
| futuro | Entrenamiento | SN_prev | -0.0008 | 0.0009 | -0.0038 |
| futuro | Entrenamiento | estaticas | 20.0596 | 0.1128 | 97.6126 |
| futuro | Zero-shot | historia | 3.4772 | 0.0249 | 12.4822 |
| futuro | Zero-shot | foF2 | 0.1551 | 0.0023 | 0.5569 |
| futuro | Zero-shot | hF2 | -0.0065 | 0.0007 | -0.0233 |
| futuro | Zero-shot | yF2 | -0.0918 | 0.0022 | -0.3295 |
| futuro | Zero-shot | m_hmF2 | 0.1029 | 0.0021 | 0.3694 |
| futuro | Zero-shot | m_foF2 | -0.0686 | 0.0022 | -0.2463 |
| futuro | Zero-shot | m_hF2 | 0.0768 | 0.0037 | 0.2757 |
| futuro | Zero-shot | m_yF2 | 0.0262 | 0.0018 | 0.0942 |
| futuro | Zero-shot | Kp_prev | 0.1641 | 0.0019 | 0.5892 |
| futuro | Zero-shot | F107P_prev | 0.0006 | 0.0005 | 0.0023 |
| futuro | Zero-shot | Dst_prev | -0.0019 | 0.0002 | -0.0066 |
| futuro | Zero-shot | SN_prev | 0.0002 | 0.0005 | 0.0008 |
| futuro | Zero-shot | estaticas | 3.5025 | 0.1876 | 12.5732 |
| ambas | Entrenamiento | historia | 4.2525 | 0.0152 | 21.4179 |
| ambas | Entrenamiento | foF2 | 0.0903 | 0.002 | 0.4548 |
| ambas | Entrenamiento | hF2 | 0.0064 | 0.0014 | 0.0321 |
| ambas | Entrenamiento | yF2 | 0.2866 | 0.0024 | 1.4434 |
| ambas | Entrenamiento | m_hmF2 | 0.0003 | 0.0019 | 0.0015 |
| ambas | Entrenamiento | m_foF2 | -0.0168 | 0.001 | -0.0845 |
| ambas | Entrenamiento | m_hF2 | 0.0097 | 0.0032 | 0.049 |
| ambas | Entrenamiento | m_yF2 | 0.0107 | 0.0021 | 0.0537 |
| ambas | Entrenamiento | Kp_prev | 0.0373 | 0.0015 | 0.1878 |
| ambas | Entrenamiento | F107P_prev | -0.0019 | 0.0002 | -0.0094 |
| ambas | Entrenamiento | Dst_prev | 0.0014 | 0.0002 | 0.0068 |
| ambas | Entrenamiento | SN_prev | -0.0007 | 0.0003 | -0.0036 |
| ambas | Entrenamiento | estaticas | 18.9234 | 0.0431 | 95.3088 |
| ambas | Zero-shot | historia | 3.6899 | 0.0074 | 13.9701 |
| ambas | Zero-shot | foF2 | 0.0171 | 0.0016 | 0.0646 |
| ambas | Zero-shot | hF2 | 0.0094 | 0.0002 | 0.0356 |
| ambas | Zero-shot | yF2 | -0.0893 | 0.0012 | -0.3379 |
| ambas | Zero-shot | m_hmF2 | 0.0502 | 0.0008 | 0.1902 |
| ambas | Zero-shot | m_foF2 | -0.0757 | 0.0011 | -0.2867 |
| ambas | Zero-shot | m_hF2 | 0.0623 | 0.0016 | 0.2358 |
| ambas | Zero-shot | m_yF2 | -0.0046 | 0.0006 | -0.0174 |
| ambas | Zero-shot | Kp_prev | 0.075 | 0.0011 | 0.284 |
| ambas | Zero-shot | F107P_prev | 0.0008 | 0.0002 | 0.0029 |
| ambas | Zero-shot | Dst_prev | -0.0006 | 0 | -0.0022 |
| ambas | Zero-shot | SN_prev | 0.0007 | 0.0002 | 0.0028 |
| ambas | Zero-shot | estaticas | 3.5699 | 0.0723 | 13.5158 |

Tiempo: 2859 s.
