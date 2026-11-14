# Ablación y Shapley — TFT_v5_Helio_foF2 (checkpoint last-epoch=1.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.3815 | 0.0029 | 0.3533 | 0.4091 | 25.7604 | 0.51 | 1.9911 | 900 |
| bloques | Entrenamiento | otros_iono | 0.0073 | 0.0004 | 0.0042 | 0.0107 | 0.4943 | 0.51 | 1.9911 | 900 |
| bloques | Entrenamiento | banderas | 0.0011 | 0.0003 | -0.0002 | 0.0023 | 0.0759 | 0.51 | 1.9911 | 900 |
| bloques | Entrenamiento | forzantes | 0.0039 | 0.0004 | 0.0002 | 0.0076 | 0.2611 | 0.51 | 1.9911 | 900 |
| bloques | Entrenamiento | geografia | 1.0872 | 0.0066 | 1.0411 | 1.1361 | 73.4083 | 0.51 | 1.9911 | 900 |
| bloques | Zero-shot | historia | 0.2385 | 0.0055 | 0.2072 | 0.2736 | 40.7321 | 0.9049 | 1.4905 | 600 |
| bloques | Zero-shot | otros_iono | -0.0002 | 0.0003 | -0.0009 | 0.0006 | -0.0326 | 0.9049 | 1.4905 | 600 |
| bloques | Zero-shot | banderas | 0.0004 | 0.0002 | -0.0006 | 0.0013 | 0.0648 | 0.9049 | 1.4905 | 600 |
| bloques | Zero-shot | forzantes | 0.0043 | 0.0006 | -0.0003 | 0.0092 | 0.7393 | 0.9049 | 1.4905 | 600 |
| bloques | Zero-shot | geografia | 0.3425 | 0.0082 | 0.3121 | 0.3729 | 58.4964 | 0.9049 | 1.4905 | 600 |
| futuro | Entrenamiento | historia | 0.5786 | 0.0083 | 0.5131 | 0.6452 | 28.9732 | 0.6207 | 2.6176 | 300 |
| futuro | Entrenamiento | otros_iono | 0.004 | 0.0007 | -0.0007 | 0.0091 | 0.202 | 0.6207 | 2.6176 | 300 |
| futuro | Entrenamiento | banderas | 0.003 | 0.0006 | 0.0001 | 0.0056 | 0.1481 | 0.6207 | 2.6176 | 300 |
| futuro | Entrenamiento | forzantes | 0.0124 | 0.0013 | 0.0034 | 0.021 | 0.6219 | 0.6207 | 2.6176 | 300 |
| futuro | Entrenamiento | geografia | 1.3989 | 0.0133 | 1.2884 | 1.5027 | 70.0548 | 0.6207 | 2.6176 | 300 |
| futuro | Zero-shot | historia | 0.5659 | 0.011 | 0.4857 | 0.6482 | 56.1118 | 1.0347 | 2.0432 | 200 |
| futuro | Zero-shot | otros_iono | -0.0012 | 0.0003 | -0.0034 | 0.0007 | -0.1204 | 1.0347 | 2.0432 | 200 |
| futuro | Zero-shot | banderas | 0.0037 | 0.0004 | 0.0016 | 0.0058 | 0.3709 | 1.0347 | 2.0432 | 200 |
| futuro | Zero-shot | forzantes | 0.011 | 0.0009 | -0.0016 | 0.0247 | 1.0878 | 1.0347 | 2.0432 | 200 |
| futuro | Zero-shot | geografia | 0.4291 | 0.0237 | 0.3571 | 0.5036 | 42.5499 | 1.0347 | 2.0432 | 200 |
| ambas | Entrenamiento | historia | 0.4285 | 0.0032 | 0.4041 | 0.4556 | 26.7132 | 0.5364 | 2.1403 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.0065 | 0.0004 | 0.0039 | 0.0096 | 0.4076 | 0.5364 | 2.1403 | 1200 |
| ambas | Entrenamiento | banderas | 0.0016 | 0.0002 | 0.0004 | 0.0028 | 0.0973 | 0.5364 | 2.1403 | 1200 |
| ambas | Entrenamiento | forzantes | 0.0059 | 0.0004 | 0.0027 | 0.0094 | 0.3681 | 0.5364 | 2.1403 | 1200 |
| ambas | Entrenamiento | geografia | 1.1615 | 0.0055 | 1.1196 | 1.2067 | 72.4138 | 0.5364 | 2.1403 | 1200 |
| ambas | Zero-shot | historia | 0.3219 | 0.0053 | 0.2894 | 0.3593 | 46.4315 | 0.938 | 1.6313 | 800 |
| ambas | Zero-shot | otros_iono | -0.0005 | 0.0002 | -0.0013 | 0.0004 | -0.0651 | 0.938 | 1.6313 | 800 |
| ambas | Zero-shot | banderas | 0.0012 | 0.0002 | 0.0003 | 0.0022 | 0.1782 | 0.938 | 1.6313 | 800 |
| ambas | Zero-shot | forzantes | 0.006 | 0.0005 | 0.002 | 0.0114 | 0.8684 | 0.938 | 1.6313 | 800 |
| ambas | Zero-shot | geografia | 0.3646 | 0.0096 | 0.3316 | 0.3939 | 52.587 | 0.938 | 1.6313 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.4334 | 0.0027 | 84.9729 |
| bloques | Entrenamiento | hF2 | 0 | 0 | 0.002 |
| bloques | Entrenamiento | hmF2 | -0.0001 | 0 | -0.0273 |
| bloques | Entrenamiento | yF2 | 0.0001 | 0 | 0.0106 |
| bloques | Entrenamiento | scaleF2 | 0.0176 | 0.0008 | 3.4533 |
| bloques | Entrenamiento | m_foF2 | -0.0002 | 0 | -0.036 |
| bloques | Entrenamiento | m_hF2 | -0.0008 | 0.0001 | -0.1643 |
| bloques | Entrenamiento | m_hmF2 | 0.0001 | 0.0002 | 0.0264 |
| bloques | Entrenamiento | m_yF2 | 0.0002 | 0.0001 | 0.0337 |
| bloques | Entrenamiento | m_scaleF2 | 0.0013 | 0.0001 | 0.2467 |
| bloques | Entrenamiento | Kp_prev | 0.0035 | 0.0004 | 0.6823 |
| bloques | Entrenamiento | F107P_prev | 0.0001 | 0 | 0.0282 |
| bloques | Entrenamiento | Dst_prev | -0 | 0 | -0.0023 |
| bloques | Entrenamiento | SN_prev | 0 | 0 | 0.0048 |
| bloques | Entrenamiento | estaticas | 1.1455 | 0.0065 | 224.593 |
| bloques | Zero-shot | historia | 0.2361 | 0.0053 | 26.0898 |
| bloques | Zero-shot | hF2 | -0.0001 | 0 | -0.0151 |
| bloques | Zero-shot | hmF2 | -0.0003 | 0 | -0.0359 |
| bloques | Zero-shot | yF2 | 0.0001 | 0 | 0.0089 |
| bloques | Zero-shot | scaleF2 | 0.0002 | 0 | 0.0257 |
| bloques | Zero-shot | m_foF2 | -0.0003 | 0 | -0.032 |
| bloques | Zero-shot | m_hF2 | -0.0003 | 0 | -0.0369 |
| bloques | Zero-shot | m_hmF2 | -0.0004 | 0 | -0.0403 |
| bloques | Zero-shot | m_yF2 | -0 | 0 | -0.0007 |
| bloques | Zero-shot | m_scaleF2 | -0.0004 | 0 | -0.0439 |
| bloques | Zero-shot | Kp_prev | 0.0041 | 0.0005 | 0.4551 |
| bloques | Zero-shot | F107P_prev | 0.0008 | 0 | 0.0915 |
| bloques | Zero-shot | Dst_prev | -0 | 0 | -0.0011 |
| bloques | Zero-shot | SN_prev | 0.0002 | 0 | 0.0176 |
| bloques | Zero-shot | estaticas | 0.3415 | 0.0072 | 37.7375 |
| futuro | Entrenamiento | historia | 0.6456 | 0.0094 | 104.008 |
| futuro | Entrenamiento | hF2 | 0.0002 | 0 | 0.0392 |
| futuro | Entrenamiento | hmF2 | 0.0001 | 0 | 0.0134 |
| futuro | Entrenamiento | yF2 | -0.0001 | 0.0001 | -0.0113 |
| futuro | Entrenamiento | scaleF2 | 0.0143 | 0.002 | 2.3054 |
| futuro | Entrenamiento | m_foF2 | -0.0004 | 0.0001 | -0.0651 |
| futuro | Entrenamiento | m_hF2 | 0.0026 | 0.0002 | 0.4264 |
| futuro | Entrenamiento | m_hmF2 | 0.0027 | 0.0002 | 0.4368 |
| futuro | Entrenamiento | m_yF2 | 0.0005 | 0.0001 | 0.0859 |
| futuro | Entrenamiento | m_scaleF2 | -0.001 | 0.0002 | -0.1574 |
| futuro | Entrenamiento | Kp_prev | 0.0282 | 0.0008 | 4.5472 |
| futuro | Entrenamiento | F107P_prev | 0.0017 | 0.0001 | 0.2774 |
| futuro | Entrenamiento | Dst_prev | -0.0003 | 0 | -0.0416 |
| futuro | Entrenamiento | SN_prev | 0.0004 | 0 | 0.0692 |
| futuro | Entrenamiento | estaticas | 1.4628 | 0.0135 | 235.67 |
| futuro | Zero-shot | historia | 0.5769 | 0.0102 | 55.7531 |
| futuro | Zero-shot | hF2 | 0.0001 | 0 | 0.0096 |
| futuro | Zero-shot | hmF2 | -0.0005 | 0 | -0.0463 |
| futuro | Zero-shot | yF2 | 0 | 0 | 0.0013 |
| futuro | Zero-shot | scaleF2 | -0.0022 | 0.0002 | -0.2111 |
| futuro | Zero-shot | m_foF2 | -0.0003 | 0 | -0.0307 |
| futuro | Zero-shot | m_hF2 | -0.0005 | 0.0001 | -0.0443 |
| futuro | Zero-shot | m_hmF2 | -0 | 0.0001 | -0.0005 |
| futuro | Zero-shot | m_yF2 | 0.0003 | 0.0001 | 0.025 |
| futuro | Zero-shot | m_scaleF2 | 0.0006 | 0.0001 | 0.0554 |
| futuro | Zero-shot | Kp_prev | 0.0149 | 0.0008 | 1.4404 |
| futuro | Zero-shot | F107P_prev | 0.0009 | 0.0001 | 0.0829 |
| futuro | Zero-shot | Dst_prev | 0.0001 | 0 | 0.0063 |
| futuro | Zero-shot | SN_prev | 0.0004 | 0 | 0.0383 |
| futuro | Zero-shot | estaticas | 0.448 | 0.0249 | 43.3022 |
| ambas | Entrenamiento | historia | 0.4839 | 0.0027 | 90.2197 |
| ambas | Entrenamiento | hF2 | 0.0001 | 0 | 0.0123 |
| ambas | Entrenamiento | hmF2 | -0.0001 | 0 | -0.0161 |
| ambas | Entrenamiento | yF2 | 0 | 0 | 0.0045 |
| ambas | Entrenamiento | scaleF2 | 0.0168 | 0.0008 | 3.1369 |
| ambas | Entrenamiento | m_foF2 | -0.0002 | 0 | -0.0441 |
| ambas | Entrenamiento | m_hF2 | -0 | 0.0001 | -0.0015 |
| ambas | Entrenamiento | m_hmF2 | 0.0007 | 0.0001 | 0.1395 |
| ambas | Entrenamiento | m_yF2 | 0.0003 | 0.0001 | 0.0481 |
| ambas | Entrenamiento | m_scaleF2 | 0.0007 | 0.0001 | 0.1353 |
| ambas | Entrenamiento | Kp_prev | 0.0094 | 0.0002 | 1.7476 |
| ambas | Entrenamiento | F107P_prev | 0.0005 | 0 | 0.0969 |
| ambas | Entrenamiento | Dst_prev | -0.0001 | 0 | -0.0132 |
| ambas | Entrenamiento | SN_prev | 0.0001 | 0 | 0.0226 |
| ambas | Entrenamiento | estaticas | 1.2211 | 0.0055 | 227.646 |
| ambas | Zero-shot | historia | 0.3229 | 0.005 | 34.4261 |
| ambas | Zero-shot | hF2 | -0.0001 | 0 | -0.0081 |
| ambas | Zero-shot | hmF2 | -0.0004 | 0 | -0.0388 |
| ambas | Zero-shot | yF2 | 0.0001 | 0 | 0.0067 |
| ambas | Zero-shot | scaleF2 | -0.0004 | 0.0001 | -0.0409 |
| ambas | Zero-shot | m_foF2 | -0.0003 | 0 | -0.0316 |
| ambas | Zero-shot | m_hF2 | -0.0004 | 0 | -0.039 |
| ambas | Zero-shot | m_hmF2 | -0.0003 | 0 | -0.0291 |
| ambas | Zero-shot | m_yF2 | 0.0001 | 0 | 0.0065 |
| ambas | Zero-shot | m_scaleF2 | -0.0001 | 0 | -0.016 |
| ambas | Zero-shot | Kp_prev | 0.0069 | 0.0005 | 0.732 |
| ambas | Zero-shot | F107P_prev | 0.0008 | 0 | 0.0891 |
| ambas | Zero-shot | Dst_prev | 0 | 0 | 0.001 |
| ambas | Zero-shot | SN_prev | 0.0002 | 0 | 0.0234 |
| ambas | Zero-shot | estaticas | 0.3686 | 0.0092 | 39.3014 |

Tiempo: 3123 s.
