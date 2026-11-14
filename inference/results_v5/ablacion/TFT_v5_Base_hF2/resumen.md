# Ablación y Shapley — TFT_v5_Base_hF2 (checkpoint last-epoch=3.ckpt)

**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide **cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan lado a lado y no se combinan.

Grupos: ['historia', 'otros_iono', 'banderas', 'geografia']. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − error(modelo completo). 10 permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % por bootstrap de días (500). Ventanas: 2000 ({'bloques': 1500, 'futuro': 500}); "bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); "futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.

## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)

| fuente | grupo | grupo_entrada | aporte | se_permutacion | ic_lo | ic_hi | pct_del_total | error_modelo_completo | error_todo_barajado | n_ventanas |
|---|---|---|---|---|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 3.8897 | 0.0582 | 3.3869 | 4.3598 | 21.0048 | 21.7486 | 40.2666 | 900 |
| bloques | Entrenamiento | otros_iono | 1.9337 | 0.0212 | 1.6047 | 2.2752 | 10.4425 | 21.7486 | 40.2666 | 900 |
| bloques | Entrenamiento | banderas | 0.221 | 0.0183 | 0.1113 | 0.3235 | 1.1933 | 21.7486 | 40.2666 | 900 |
| bloques | Entrenamiento | geografia | 12.4736 | 0.0865 | 11.719 | 13.2289 | 67.3595 | 21.7486 | 40.2666 | 900 |
| bloques | Zero-shot | historia | 2.038 | 0.0369 | 1.5958 | 2.5388 | 29.8586 | 28.0781 | 34.9037 | 600 |
| bloques | Zero-shot | otros_iono | 0.9112 | 0.0219 | 0.6625 | 1.1442 | 13.3492 | 28.0781 | 34.9037 | 600 |
| bloques | Zero-shot | banderas | -0.0008 | 0.0171 | -0.0784 | 0.0725 | -0.0124 | 28.0781 | 34.9037 | 600 |
| bloques | Zero-shot | geografia | 3.8773 | 0.1196 | 3.2686 | 4.4001 | 56.8046 | 28.0781 | 34.9037 | 600 |
| futuro | Entrenamiento | historia | 3.0178 | 0.0681 | 2.3543 | 3.5759 | 18.3831 | 20.9472 | 37.3631 | 300 |
| futuro | Entrenamiento | otros_iono | 1.372 | 0.0864 | 0.8729 | 1.7763 | 8.3578 | 20.9472 | 37.3631 | 300 |
| futuro | Entrenamiento | banderas | 0.027 | 0.0504 | -0.1584 | 0.1948 | 0.1646 | 20.9472 | 37.3631 | 300 |
| futuro | Entrenamiento | geografia | 11.9991 | 0.1469 | 10.8174 | 13.217 | 73.0945 | 20.9472 | 37.3631 | 300 |
| futuro | Zero-shot | historia | 3.1093 | 0.1165 | 2.2648 | 4.0264 | 43.6061 | 31.9517 | 39.0822 | 200 |
| futuro | Zero-shot | otros_iono | 0.9125 | 0.098 | 0.4191 | 1.3362 | 12.7977 | 31.9517 | 39.0822 | 200 |
| futuro | Zero-shot | banderas | -0.1925 | 0.0311 | -0.3614 | -0.0091 | -2.6991 | 31.9517 | 39.0822 | 200 |
| futuro | Zero-shot | geografia | 3.3011 | 0.252 | 2.07 | 4.4432 | 46.2953 | 31.9517 | 39.0822 | 200 |
| ambas | Entrenamiento | historia | 3.6819 | 0.0427 | 3.2998 | 4.1252 | 20.4357 | 21.5577 | 39.5748 | 1200 |
| ambas | Entrenamiento | otros_iono | 1.7999 | 0.0249 | 1.562 | 2.0823 | 9.9899 | 21.5577 | 39.5748 | 1200 |
| ambas | Entrenamiento | banderas | 0.1748 | 0.0142 | 0.0814 | 0.2681 | 0.97 | 21.5577 | 39.5748 | 1200 |
| ambas | Entrenamiento | geografia | 12.3606 | 0.0595 | 11.7589 | 12.9709 | 68.6044 | 21.5577 | 39.5748 | 1200 |
| ambas | Zero-shot | historia | 2.3105 | 0.0307 | 1.913 | 2.753 | 33.4701 | 29.0633 | 35.9664 | 800 |
| ambas | Zero-shot | otros_iono | 0.9115 | 0.0235 | 0.7121 | 1.125 | 13.2043 | 29.0633 | 35.9664 | 800 |
| ambas | Zero-shot | banderas | -0.0496 | 0.0171 | -0.1246 | 0.0265 | -0.7182 | 29.0633 | 35.9664 | 800 |
| ambas | Zero-shot | geografia | 3.7307 | 0.1203 | 3.2013 | 4.2942 | 54.0438 | 29.0633 | 35.9664 | 800 |

## Una variable a la vez (ΔMAE al barajar solo esa entrada)

| fuente | grupo | variable | delta_MAE | se_permutacion | delta_MAE_pct |
|---|---|---|---|---|---|
| bloques | Entrenamiento | historia | 4.9139 | 0.0575 | 22.5942 |
| bloques | Entrenamiento | foF2 | 2.2588 | 0.0378 | 10.3857 |
| bloques | Entrenamiento | hmF2 | 0.0731 | 0.0052 | 0.3361 |
| bloques | Entrenamiento | yF2 | -0.0147 | 0.002 | -0.0676 |
| bloques | Entrenamiento | m_hF2 | 0.3697 | 0.0232 | 1.6997 |
| bloques | Entrenamiento | m_foF2 | 0.1469 | 0.0163 | 0.6755 |
| bloques | Entrenamiento | m_hmF2 | 0.1626 | 0.0096 | 0.7476 |
| bloques | Entrenamiento | m_yF2 | 0.0528 | 0.0139 | 0.2428 |
| bloques | Entrenamiento | estaticas | 13.5092 | 0.0674 | 62.1154 |
| bloques | Zero-shot | historia | 1.7817 | 0.0336 | 6.3453 |
| bloques | Zero-shot | foF2 | 0.6649 | 0.0258 | 2.3682 |
| bloques | Zero-shot | hmF2 | -0.0082 | 0.001 | -0.0292 |
| bloques | Zero-shot | yF2 | 0.001 | 0.0007 | 0.0037 |
| bloques | Zero-shot | m_hF2 | 0.0361 | 0.0114 | 0.1287 |
| bloques | Zero-shot | m_foF2 | -0.0147 | 0.0012 | -0.0524 |
| bloques | Zero-shot | m_hmF2 | 0.0593 | 0.0092 | 0.2111 |
| bloques | Zero-shot | m_yF2 | 0.0342 | 0.0034 | 0.1219 |
| bloques | Zero-shot | estaticas | 3.0869 | 0.1233 | 10.994 |
| futuro | Entrenamiento | historia | 4.0053 | 0.0439 | 19.1209 |
| futuro | Entrenamiento | foF2 | 1.5163 | 0.0798 | 7.2385 |
| futuro | Entrenamiento | hmF2 | -0.1021 | 0.0096 | -0.4874 |
| futuro | Entrenamiento | yF2 | 0.0049 | 0.0049 | 0.0234 |
| futuro | Entrenamiento | m_hF2 | 0.1834 | 0.0444 | 0.8757 |
| futuro | Entrenamiento | m_foF2 | 0.1702 | 0.023 | 0.8127 |
| futuro | Entrenamiento | m_hmF2 | 0.2227 | 0.0365 | 1.0632 |
| futuro | Entrenamiento | m_yF2 | 0.0639 | 0.0215 | 0.305 |
| futuro | Entrenamiento | estaticas | 12.4573 | 0.1714 | 59.4699 |
| futuro | Zero-shot | historia | 2.0675 | 0.0652 | 6.4708 |
| futuro | Zero-shot | foF2 | 0.0432 | 0.0586 | 0.1352 |
| futuro | Zero-shot | hmF2 | -0.0361 | 0.0032 | -0.1131 |
| futuro | Zero-shot | yF2 | -0.0036 | 0.0017 | -0.0113 |
| futuro | Zero-shot | m_hF2 | -0.2435 | 0.023 | -0.7621 |
| futuro | Zero-shot | m_foF2 | -0.0472 | 0.0025 | -0.1478 |
| futuro | Zero-shot | m_hmF2 | -0.1291 | 0.0166 | -0.4039 |
| futuro | Zero-shot | m_yF2 | -0.0003 | 0.0077 | -0.0008 |
| futuro | Zero-shot | estaticas | 1.8844 | 0.3631 | 5.8978 |
| ambas | Entrenamiento | historia | 4.6975 | 0.0469 | 21.7902 |
| ambas | Entrenamiento | foF2 | 2.0819 | 0.0359 | 9.6572 |
| ambas | Entrenamiento | hmF2 | 0.0314 | 0.0036 | 0.1455 |
| ambas | Entrenamiento | yF2 | -0.01 | 0.0017 | -0.0466 |
| ambas | Entrenamiento | m_hF2 | 0.3253 | 0.0221 | 1.5089 |
| ambas | Entrenamiento | m_foF2 | 0.1525 | 0.0129 | 0.7073 |
| ambas | Entrenamiento | m_hmF2 | 0.1769 | 0.0103 | 0.8207 |
| ambas | Entrenamiento | m_yF2 | 0.0555 | 0.0122 | 0.2572 |
| ambas | Entrenamiento | estaticas | 13.2586 | 0.0413 | 61.503 |
| ambas | Zero-shot | historia | 1.8544 | 0.0257 | 6.3804 |
| ambas | Zero-shot | foF2 | 0.5068 | 0.0235 | 1.7438 |
| ambas | Zero-shot | hmF2 | -0.0153 | 0.0012 | -0.0527 |
| ambas | Zero-shot | yF2 | -0.0001 | 0.0005 | -0.0005 |
| ambas | Zero-shot | m_hF2 | -0.035 | 0.0096 | -0.1204 |
| ambas | Zero-shot | m_foF2 | -0.023 | 0.0009 | -0.079 |
| ambas | Zero-shot | m_hmF2 | 0.0114 | 0.0069 | 0.0391 |
| ambas | Zero-shot | m_yF2 | 0.0255 | 0.0026 | 0.0876 |
| ambas | Zero-shot | estaticas | 2.7811 | 0.1471 | 9.5691 |

Tiempo: 1240 s.
