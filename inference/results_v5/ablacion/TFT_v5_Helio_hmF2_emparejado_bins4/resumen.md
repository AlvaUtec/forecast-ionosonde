# Ablación y Shapley — TFT_v5_Helio_hmF2 (checkpoint last-epoch=2.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'forzantes', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.9918 | 0.0309 | 3.6504 | 4.3686 | 18.6695 | 19.0142 | 40.3957 | 900 |
| bloques | Entrenamiento | otros_iono | 0.803 | 0.0274 | 0.6089 | 1.0111 | 3.7556 | 19.0142 | 40.3957 | 900 |
| bloques | Entrenamiento | banderas | 0.0709 | 0.0141 | 0.0075 | 0.1249 | 0.3315 | 19.0142 | 40.3957 | 900 |
| bloques | Entrenamiento | forzantes | -0.0915 | 0.0138 | -0.2162 | 0.0423 | -0.428 | 19.0142 | 40.3957 | 900 |
| bloques | Entrenamiento | geografia | 16.6073 | 0.0562 | 15.81 | 17.5881 | 77.6715 | 19.0142 | 40.3957 | 900 |
| bloques | Zero-shot | historia | 3.3915 | 0.0365 | 3.0021 | 3.7186 | 36.5727 | 23.5401 | 32.8135 | 600 |
| bloques | Zero-shot | otros_iono | 0.3886 | 0.0256 | 0.2742 | 0.4963 | 4.19 | 23.5401 | 32.8135 | 600 |
| bloques | Zero-shot | banderas | -0.0267 | 0.0073 | -0.0639 | 0.009 | -0.2875 | 23.5401 | 32.8135 | 600 |
| bloques | Zero-shot | forzantes | -0.0637 | 0.0152 | -0.2017 | 0.0749 | -0.6874 | 23.5401 | 32.8135 | 600 |
| bloques | Zero-shot | geografia | 5.5837 | 0.0977 | 4.8228 | 6.4139 | 60.2123 | 23.5401 | 32.8135 | 600 |
| futuro | Entrenamiento | historia | 5.7797 | 0.0647 | 5.2245 | 6.3482 | 24.6933 | 18.0042 | 41.4102 | 300 |
| futuro | Entrenamiento | otros_iono | 1.2658 | 0.0309 | 0.999 | 1.5646 | 5.4081 | 18.0042 | 41.4102 | 300 |
| futuro | Entrenamiento | banderas | -0.2276 | 0.0194 | -0.358 | -0.1024 | -0.9723 | 18.0042 | 41.4102 | 300 |
| futuro | Entrenamiento | forzantes | 0.2253 | 0.0274 | -0.0299 | 0.5084 | 0.9624 | 18.0042 | 41.4102 | 300 |
| futuro | Entrenamiento | geografia | 16.3628 | 0.1195 | 15.2726 | 17.6213 | 69.9085 | 18.0042 | 41.4102 | 300 |
| futuro | Zero-shot | historia | 5.3435 | 0.1391 | 4.652 | 6.0845 | 40.6476 | 15.3283 | 28.4743 | 200 |
| futuro | Zero-shot | otros_iono | -0.0534 | 0.0363 | -0.2824 | 0.2052 | -0.4061 | 15.3283 | 28.4743 | 200 |
| futuro | Zero-shot | banderas | -0.0221 | 0.0149 | -0.1122 | 0.0561 | -0.1684 | 15.3283 | 28.4743 | 200 |
| futuro | Zero-shot | forzantes | 0.3607 | 0.0321 | 0.0727 | 0.7251 | 2.7441 | 15.3283 | 28.4743 | 200 |
| futuro | Zero-shot | geografia | 7.5172 | 0.2608 | 6.24 | 8.6594 | 57.1829 | 15.3283 | 28.4743 | 200 |
| ambas | Entrenamiento | historia | 4.4179 | 0.0271 | 4.1208 | 4.7169 | 20.2061 | 18.7735 | 40.6374 | 1200 |
| ambas | Entrenamiento | otros_iono | 0.9133 | 0.0235 | 0.7568 | 1.0898 | 4.1771 | 18.7735 | 40.6374 | 1200 |
| ambas | Entrenamiento | banderas | -0.0002 | 0.0105 | -0.0519 | 0.054 | -0.0011 | 18.7735 | 40.6374 | 1200 |
| ambas | Entrenamiento | forzantes | -0.016 | 0.0135 | -0.1372 | 0.1089 | -0.0733 | 18.7735 | 40.6374 | 1200 |
| ambas | Entrenamiento | geografia | 16.5491 | 0.0634 | 15.8444 | 17.3482 | 75.6912 | 18.7735 | 40.6374 | 1200 |
| ambas | Zero-shot | historia | 3.916 | 0.0389 | 3.559 | 4.2988 | 37.9683 | 21.3336 | 31.6476 | 800 |
| ambas | Zero-shot | otros_iono | 0.2698 | 0.0181 | 0.1753 | 0.3662 | 2.6159 | 21.3336 | 31.6476 | 800 |
| ambas | Zero-shot | banderas | -0.0254 | 0.0057 | -0.0631 | 0.0063 | -0.2467 | 21.3336 | 31.6476 | 800 |
| ambas | Zero-shot | forzantes | 0.0503 | 0.0152 | -0.0892 | 0.182 | 0.4878 | 21.3336 | 31.6476 | 800 |
| ambas | Zero-shot | geografia | 6.1033 | 0.1277 | 5.381 | 6.8155 | 59.1748 | 21.3336 | 31.6476 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.8456 | 0.0425 | 20.2247 |
| bloques | Entrenamiento | foF2 | 0.512 | 0.0222 | 2.6928 |
| bloques | Entrenamiento | hF2 | 0.0099 | 0.0016 | 0.0519 |
| bloques | Entrenamiento | yF2 | 0.0335 | 0.0078 | 0.1764 |
| bloques | Entrenamiento | m_hmF2 | -0.0287 | 0.0048 | -0.1508 |
| bloques | Entrenamiento | m_foF2 | 0.0105 | 0.0019 | 0.055 |
| bloques | Entrenamiento | m_hF2 | 0.0165 | 0.0067 | 0.0868 |
| bloques | Entrenamiento | m_yF2 | -0.0109 | 0.0032 | -0.0571 |
| bloques | Entrenamiento | Kp_prev | -0.0399 | 0.0131 | -0.2097 |
| bloques | Entrenamiento | F107P_prev | 0.0104 | 0.0011 | 0.0546 |
| bloques | Entrenamiento | Dst_prev | 0.0012 | 0.001 | 0.0064 |
| bloques | Entrenamiento | SN_prev | 0.0079 | 0.0006 | 0.0417 |
| bloques | Entrenamiento | estaticas | 15.4922 | 0.0793 | 81.477 |
| bloques | Zero-shot | historia | 2.6217 | 0.0226 | 11.1373 |
| bloques | Zero-shot | foF2 | 0.2649 | 0.0091 | 1.1254 |
| bloques | Zero-shot | hF2 | -0.0259 | 0.0015 | -0.1099 |
| bloques | Zero-shot | yF2 | -0.0079 | 0.0045 | -0.0334 |
| bloques | Zero-shot | m_hmF2 | -0.0005 | 0.0054 | -0.0021 |
| bloques | Zero-shot | m_foF2 | 0.0345 | 0.0018 | 0.1467 |
| bloques | Zero-shot | m_hF2 | 0.0065 | 0.0021 | 0.0276 |
| bloques | Zero-shot | m_yF2 | 0.0247 | 0.0009 | 0.1048 |
| bloques | Zero-shot | Kp_prev | -0.1247 | 0.0098 | -0.5297 |
| bloques | Zero-shot | F107P_prev | -0.0027 | 0.0005 | -0.0117 |
| bloques | Zero-shot | Dst_prev | -0.0021 | 0.0006 | -0.009 |
| bloques | Zero-shot | SN_prev | 0.0033 | 0.0003 | 0.0141 |
| bloques | Zero-shot | estaticas | 4.7327 | 0.1218 | 20.1049 |
| futuro | Entrenamiento | historia | 4.4934 | 0.0427 | 24.9576 |
| futuro | Entrenamiento | foF2 | 1.629 | 0.0206 | 9.0477 |
| futuro | Entrenamiento | hF2 | 0.0315 | 0.0033 | 0.1752 |
| futuro | Entrenamiento | yF2 | 0.0369 | 0.0068 | 0.205 |
| futuro | Entrenamiento | m_hmF2 | -0.2333 | 0.0161 | -1.296 |
| futuro | Entrenamiento | m_foF2 | -0.0246 | 0.0023 | -0.1367 |
| futuro | Entrenamiento | m_hF2 | 0.0246 | 0.008 | 0.1369 |
| futuro | Entrenamiento | m_yF2 | -0.0147 | 0.0095 | -0.0817 |
| futuro | Entrenamiento | Kp_prev | 0.2764 | 0.0111 | 1.535 |
| futuro | Entrenamiento | F107P_prev | 0.0747 | 0.0028 | 0.4151 |
| futuro | Entrenamiento | Dst_prev | 0.0084 | 0.0012 | 0.0468 |
| futuro | Entrenamiento | SN_prev | 0.0056 | 0.0013 | 0.031 |
| futuro | Entrenamiento | estaticas | 14.8772 | 0.1114 | 82.632 |
| futuro | Zero-shot | historia | 3.402 | 0.0457 | 22.1943 |
| futuro | Zero-shot | foF2 | 0.4236 | 0.0183 | 2.7633 |
| futuro | Zero-shot | hF2 | 0.0245 | 0.0018 | 0.1601 |
| futuro | Zero-shot | yF2 | -0.0121 | 0.0095 | -0.0789 |
| futuro | Zero-shot | m_hmF2 | -0.0878 | 0.007 | -0.5729 |
| futuro | Zero-shot | m_foF2 | -0.0193 | 0.0022 | -0.1259 |
| futuro | Zero-shot | m_hF2 | 0.0054 | 0.0052 | 0.035 |
| futuro | Zero-shot | m_yF2 | -0.019 | 0.0016 | -0.1242 |
| futuro | Zero-shot | Kp_prev | 0.4251 | 0.0128 | 2.7731 |
| futuro | Zero-shot | F107P_prev | -0.0193 | 0.0011 | -0.1256 |
| futuro | Zero-shot | Dst_prev | 0.0449 | 0.0019 | 0.2932 |
| futuro | Zero-shot | SN_prev | 0.0032 | 0.0005 | 0.021 |
| futuro | Zero-shot | estaticas | 5.7687 | 0.2111 | 37.6341 |
| ambas | Entrenamiento | historia | 3.9999 | 0.0313 | 21.3063 |
| ambas | Entrenamiento | foF2 | 0.7782 | 0.0173 | 4.145 |
| ambas | Entrenamiento | hF2 | 0.015 | 0.0018 | 0.08 |
| ambas | Entrenamiento | yF2 | 0.0343 | 0.0065 | 0.183 |
| ambas | Entrenamiento | m_hmF2 | -0.0774 | 0.0056 | -0.4125 |
| ambas | Entrenamiento | m_foF2 | 0.0021 | 0.0016 | 0.0112 |
| ambas | Entrenamiento | m_hF2 | 0.0184 | 0.0056 | 0.0983 |
| ambas | Entrenamiento | m_yF2 | -0.0118 | 0.0037 | -0.0627 |
| ambas | Entrenamiento | Kp_prev | 0.0355 | 0.012 | 0.189 |
| ambas | Entrenamiento | F107P_prev | 0.0257 | 0.0013 | 0.1369 |
| ambas | Entrenamiento | Dst_prev | 0.0029 | 0.0009 | 0.0156 |
| ambas | Entrenamiento | SN_prev | 0.0074 | 0.0005 | 0.0393 |
| ambas | Entrenamiento | estaticas | 15.3456 | 0.0837 | 81.7409 |
| ambas | Zero-shot | historia | 2.8314 | 0.023 | 13.272 |
| ambas | Zero-shot | foF2 | 0.3076 | 0.0056 | 1.4416 |
| ambas | Zero-shot | hF2 | -0.0123 | 0.0013 | -0.0578 |
| ambas | Zero-shot | yF2 | -0.009 | 0.0042 | -0.0422 |
| ambas | Zero-shot | m_hmF2 | -0.024 | 0.0036 | -0.1123 |
| ambas | Zero-shot | m_foF2 | 0.0201 | 0.0015 | 0.0941 |
| ambas | Zero-shot | m_hF2 | 0.0062 | 0.0017 | 0.029 |
| ambas | Zero-shot | m_yF2 | 0.0129 | 0.0007 | 0.0606 |
| ambas | Zero-shot | Kp_prev | 0.023 | 0.008 | 0.1079 |
| ambas | Zero-shot | F107P_prev | -0.0072 | 0.0004 | -0.0337 |
| ambas | Zero-shot | Dst_prev | 0.0105 | 0.0007 | 0.0493 |
| ambas | Zero-shot | SN_prev | 0.0033 | 0.0003 | 0.0154 |
| ambas | Zero-shot | estaticas | 5.0111 | 0.1223 | 23.4892 |

Tiempo: 2646 s.
