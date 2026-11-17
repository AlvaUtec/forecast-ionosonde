# Ablación y Shapley — TFT_v5_Helio_SZA_foF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.3854 | 0.0022 | 0.3498 | 0.4225 | 28.5205 | 0.5129 | 1.864 | 900 |
| bloques | Entrenamiento | otros_iono | -0.0034 | 0.0005 | -0.0068 | -0 | -0.2518 | 0.5129 | 1.864 | 900 |
| bloques | Entrenamiento | banderas | 0.0001 | 0.0004 | -0.0016 | 0.0018 | 0.0038 | 0.5129 | 1.864 | 900 |
| bloques | Entrenamiento | forzantes | 0.0018 | 0.0004 | -0.0027 | 0.0065 | 0.1352 | 0.5129 | 1.864 | 900 |
| bloques | Entrenamiento | geografia | 0.9673 | 0.0047 | 0.9229 | 1.0196 | 71.5922 | 0.5129 | 1.864 | 900 |
| bloques | Zero-shot | historia | 0.3843 | 0.0029 | 0.3429 | 0.4285 | 36.9726 | 0.5104 | 1.5499 | 600 |
| bloques | Zero-shot | otros_iono | -0.0161 | 0.0003 | -0.0185 | -0.0138 | -1.5454 | 0.5104 | 1.5499 | 600 |
| bloques | Zero-shot | banderas | 0.0011 | 0.0004 | 0.0001 | 0.0021 | 0.1045 | 0.5104 | 1.5499 | 600 |
| bloques | Zero-shot | forzantes | 0.0031 | 0.0003 | -0.0024 | 0.0088 | 0.2956 | 0.5104 | 1.5499 | 600 |
| bloques | Zero-shot | geografia | 0.6671 | 0.0041 | 0.6294 | 0.7065 | 64.1727 | 0.5104 | 1.5499 | 600 |
| futuro | Entrenamiento | historia | 0.5842 | 0.0063 | 0.5142 | 0.6541 | 32.9378 | 0.6116 | 2.3854 | 300 |
| futuro | Entrenamiento | otros_iono | -0.0032 | 0.0014 | -0.0086 | 0.0028 | -0.1795 | 0.6116 | 2.3854 | 300 |
| futuro | Entrenamiento | banderas | -0.0001 | 0.0009 | -0.0043 | 0.0038 | -0.0064 | 0.6116 | 2.3854 | 300 |
| futuro | Entrenamiento | forzantes | 0.0121 | 0.001 | 0.0024 | 0.0235 | 0.6821 | 0.6116 | 2.3854 | 300 |
| futuro | Entrenamiento | geografia | 1.1807 | 0.0098 | 1.0837 | 1.2741 | 66.566 | 0.6116 | 2.3854 | 300 |
| futuro | Zero-shot | historia | 0.7776 | 0.0077 | 0.6784 | 0.8817 | 50.3494 | 0.6505 | 2.195 | 200 |
| futuro | Zero-shot | otros_iono | -0.015 | 0.001 | -0.0205 | -0.0091 | -0.9714 | 0.6505 | 2.195 | 200 |
| futuro | Zero-shot | banderas | -0.0022 | 0.0007 | -0.006 | 0.0008 | -0.1408 | 0.6505 | 2.195 | 200 |
| futuro | Zero-shot | forzantes | 0.0066 | 0.0017 | -0.0063 | 0.0209 | 0.4277 | 0.6505 | 2.195 | 200 |
| futuro | Zero-shot | geografia | 0.7774 | 0.0191 | 0.6925 | 0.8603 | 50.3351 | 0.6505 | 2.195 | 200 |
| ambas | Entrenamiento | historia | 0.4327 | 0.0026 | 0.4008 | 0.4661 | 29.8061 | 0.5364 | 1.9882 | 1200 |
| ambas | Entrenamiento | otros_iono | -0.0034 | 0.0006 | -0.0061 | -0.0004 | -0.2308 | 0.5364 | 1.9882 | 1200 |
| ambas | Entrenamiento | banderas | 0 | 0.0002 | -0.0018 | 0.0014 | 0.0009 | 0.5364 | 1.9882 | 1200 |
| ambas | Entrenamiento | forzantes | 0.0043 | 0.0003 | 0.0005 | 0.0083 | 0.2944 | 0.5364 | 1.9882 | 1200 |
| ambas | Entrenamiento | geografia | 1.0182 | 0.0046 | 0.9771 | 1.0605 | 70.1294 | 0.5364 | 1.9882 | 1200 |
| ambas | Zero-shot | historia | 0.4845 | 0.0033 | 0.4454 | 0.5309 | 41.4784 | 0.5461 | 1.7143 | 800 |
| ambas | Zero-shot | otros_iono | -0.0158 | 0.0003 | -0.0182 | -0.0133 | -1.352 | 0.5461 | 1.7143 | 800 |
| ambas | Zero-shot | banderas | 0.0003 | 0.0003 | -0.001 | 0.0015 | 0.0219 | 0.5461 | 1.7143 | 800 |
| ambas | Zero-shot | forzantes | 0.004 | 0.0004 | -0.001 | 0.0099 | 0.3401 | 0.5461 | 1.7143 | 800 |
| ambas | Zero-shot | geografia | 0.6952 | 0.0051 | 0.6598 | 0.7324 | 59.5117 | 0.5461 | 1.7143 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 0.5954 | 0.0022 | 116.085 |
| bloques | Entrenamiento | hF2 | 0.0002 | 0.0001 | 0.0361 |
| bloques | Entrenamiento | hmF2 | 0.004 | 0.0004 | 0.7821 |
| bloques | Entrenamiento | yF2 | 0.0001 | 0 | 0.011 |
| bloques | Entrenamiento | scaleF2 | 0.0182 | 0.0008 | 3.5546 |
| bloques | Entrenamiento | m_foF2 | -0.0002 | 0.0001 | -0.0339 |
| bloques | Entrenamiento | m_hF2 | -0.0004 | 0.0001 | -0.0827 |
| bloques | Entrenamiento | m_hmF2 | -0.0004 | 0.0001 | -0.0727 |
| bloques | Entrenamiento | m_yF2 | 0.0008 | 0.0001 | 0.16 |
| bloques | Entrenamiento | m_scaleF2 | -0.0007 | 0.0001 | -0.1384 |
| bloques | Entrenamiento | Kp_prev | 0.005 | 0.0007 | 0.9735 |
| bloques | Entrenamiento | F107P_prev | -0.0003 | 0 | -0.0617 |
| bloques | Entrenamiento | Dst_prev | 0.0001 | 0 | 0.0157 |
| bloques | Entrenamiento | SN_prev | 0.0007 | 0.0001 | 0.1372 |
| bloques | Entrenamiento | cosSZA | 1.0163 | 0.0031 | 198.159 |
| bloques | Entrenamiento | estaticas | 0.1806 | 0.0015 | 35.2203 |
| bloques | Zero-shot | historia | 0.5488 | 0.0034 | 107.528 |
| bloques | Zero-shot | hF2 | 0.0007 | 0.0001 | 0.1447 |
| bloques | Zero-shot | hmF2 | 0.0076 | 0.0003 | 1.4815 |
| bloques | Zero-shot | yF2 | 0 | 0 | 0.0065 |
| bloques | Zero-shot | scaleF2 | 0.0007 | 0.0002 | 0.1401 |
| bloques | Zero-shot | m_foF2 | 0.0002 | 0 | 0.035 |
| bloques | Zero-shot | m_hF2 | 0.0002 | 0.0001 | 0.0302 |
| bloques | Zero-shot | m_hmF2 | 0.0001 | 0 | 0.0119 |
| bloques | Zero-shot | m_yF2 | 0.0005 | 0.0001 | 0.0929 |
| bloques | Zero-shot | m_scaleF2 | 0 | 0 | 0.005 |
| bloques | Zero-shot | Kp_prev | 0.0073 | 0.0003 | 1.4362 |
| bloques | Zero-shot | F107P_prev | 0.0007 | 0 | 0.1446 |
| bloques | Zero-shot | Dst_prev | 0 | 0 | 0 |
| bloques | Zero-shot | SN_prev | 0.0003 | 0 | 0.0605 |
| bloques | Zero-shot | cosSZA | 0.8105 | 0.0031 | 158.79 |
| bloques | Zero-shot | estaticas | 0.0985 | 0.0018 | 19.302 |
| futuro | Entrenamiento | historia | 0.8128 | 0.0087 | 132.882 |
| futuro | Entrenamiento | hF2 | 0.0006 | 0.0001 | 0.0955 |
| futuro | Entrenamiento | hmF2 | 0.0023 | 0.0007 | 0.3679 |
| futuro | Entrenamiento | yF2 | -0.0001 | 0 | -0.0194 |
| futuro | Entrenamiento | scaleF2 | 0.0221 | 0.002 | 3.6156 |
| futuro | Entrenamiento | m_foF2 | -0.0001 | 0.0001 | -0.0165 |
| futuro | Entrenamiento | m_hF2 | -0.0011 | 0.0004 | -0.1876 |
| futuro | Entrenamiento | m_hmF2 | -0.0012 | 0.0002 | -0.1985 |
| futuro | Entrenamiento | m_yF2 | -0.0005 | 0.0005 | -0.0782 |
| futuro | Entrenamiento | m_scaleF2 | -0.0008 | 0.0002 | -0.1388 |
| futuro | Entrenamiento | Kp_prev | 0.0315 | 0.0007 | 5.1459 |
| futuro | Entrenamiento | F107P_prev | 0.0005 | 0.0001 | 0.0899 |
| futuro | Entrenamiento | Dst_prev | 0.0001 | 0 | 0.023 |
| futuro | Entrenamiento | SN_prev | -0.0009 | 0.0001 | -0.1419 |
| futuro | Entrenamiento | cosSZA | 1.3014 | 0.0073 | 212.769 |
| futuro | Entrenamiento | estaticas | 0.2309 | 0.0036 | 37.7451 |
| futuro | Zero-shot | historia | 1.0261 | 0.0069 | 157.729 |
| futuro | Zero-shot | hF2 | 0.001 | 0.0001 | 0.1481 |
| futuro | Zero-shot | hmF2 | 0.0042 | 0.0006 | 0.6422 |
| futuro | Zero-shot | yF2 | -0.0001 | 0 | -0.0144 |
| futuro | Zero-shot | scaleF2 | 0.0013 | 0.0002 | 0.1925 |
| futuro | Zero-shot | m_foF2 | -0.0012 | 0.0001 | -0.1801 |
| futuro | Zero-shot | m_hF2 | -0.0045 | 0.0002 | -0.6841 |
| futuro | Zero-shot | m_hmF2 | -0.0009 | 0 | -0.1318 |
| futuro | Zero-shot | m_yF2 | -0.0029 | 0.0002 | -0.4476 |
| futuro | Zero-shot | m_scaleF2 | -0.0003 | 0 | -0.0525 |
| futuro | Zero-shot | Kp_prev | 0.0093 | 0.0009 | 1.4347 |
| futuro | Zero-shot | F107P_prev | -0.0007 | 0.0001 | -0.1116 |
| futuro | Zero-shot | Dst_prev | -0 | 0 | -0.0018 |
| futuro | Zero-shot | SN_prev | -0.001 | 0.0001 | -0.1555 |
| futuro | Zero-shot | cosSZA | 1.0321 | 0.0102 | 158.651 |
| futuro | Zero-shot | estaticas | 0.0969 | 0.007 | 14.896 |
| ambas | Entrenamiento | historia | 0.6472 | 0.0026 | 120.648 |
| ambas | Entrenamiento | hF2 | 0.0003 | 0 | 0.0522 |
| ambas | Entrenamiento | hmF2 | 0.0036 | 0.0004 | 0.6696 |
| ambas | Entrenamiento | yF2 | 0 | 0 | 0.0027 |
| ambas | Entrenamiento | scaleF2 | 0.0192 | 0.0007 | 3.5712 |
| ambas | Entrenamiento | m_foF2 | -0.0002 | 0 | -0.0292 |
| ambas | Entrenamiento | m_hF2 | -0.0006 | 0.0002 | -0.1112 |
| ambas | Entrenamiento | m_hmF2 | -0.0006 | 0.0001 | -0.1069 |
| ambas | Entrenamiento | m_yF2 | 0.0005 | 0.0002 | 0.0953 |
| ambas | Entrenamiento | m_scaleF2 | -0.0007 | 0.0001 | -0.1385 |
| ambas | Entrenamiento | Kp_prev | 0.0113 | 0.0006 | 2.1067 |
| ambas | Entrenamiento | F107P_prev | -0.0001 | 0 | -0.0205 |
| ambas | Entrenamiento | Dst_prev | 0.0001 | 0 | 0.0177 |
| ambas | Entrenamiento | SN_prev | 0.0003 | 0.0001 | 0.0614 |
| ambas | Entrenamiento | cosSZA | 1.0842 | 0.0031 | 202.127 |
| ambas | Entrenamiento | estaticas | 0.1926 | 0.0016 | 35.906 |
| ambas | Zero-shot | historia | 0.6704 | 0.0031 | 122.762 |
| ambas | Zero-shot | hF2 | 0.0008 | 0.0001 | 0.1458 |
| ambas | Zero-shot | hmF2 | 0.0067 | 0.0004 | 1.2268 |
| ambas | Zero-shot | yF2 | 0 | 0 | 0.0001 |
| ambas | Zero-shot | scaleF2 | 0.0009 | 0.0001 | 0.156 |
| ambas | Zero-shot | m_foF2 | -0.0002 | 0 | -0.0303 |
| ambas | Zero-shot | m_hF2 | -0.001 | 0.0001 | -0.1866 |
| ambas | Zero-shot | m_hmF2 | -0.0002 | 0 | -0.0317 |
| ambas | Zero-shot | m_yF2 | -0.0004 | 0.0001 | -0.0711 |
| ambas | Zero-shot | m_scaleF2 | -0.0001 | 0 | -0.0124 |
| ambas | Zero-shot | Kp_prev | 0.0078 | 0.0004 | 1.4358 |
| ambas | Zero-shot | F107P_prev | 0.0004 | 0 | 0.0669 |
| ambas | Zero-shot | Dst_prev | -0 | 0 | -0.0005 |
| ambas | Zero-shot | SN_prev | -0 | 0 | -0.005 |
| ambas | Zero-shot | cosSZA | 0.8669 | 0.0029 | 158.748 |
| ambas | Zero-shot | estaticas | 0.0981 | 0.0022 | 17.9649 |

Tiempo: 3249 s.
