# Geografía del Shapley: UT contra SZA contra LST (A3)

A3 (20-nov): ¿qué es la "geografía" del Shapley? Helio (hora UT) contra LST (hora solar local), hmF2 y foF2, sobre las
ablaciones existentes. Dos lecturas, porque en el modelo LST la ablación baraja lst_sin/lst_cos JUNTO con las estáticas
dentro del grupo "geografia" (ablacion_v5.py: las covariables futuras van con geografía):
  1. Shapley por grupo (shapley_mae.csv): fracción de geografía, historia y resto, con IC. En LST "geografia" = coordenadas + reloj.
  2. Barajado de una sola variable (por_variable.csv): coordenadas solas (estaticas: se cambian por las de otra estación de
     entrenamiento), reloj solo (lst_sin, lst_cos) y cosSZA. Es la comparación limpia de "cuánto dependen las coordenadas"
     cuando el reloj está explícito frente a cuando el modelo tiene que deducirlo de ellas.
Salida: results_v5/tablas/geografia_helio_vs_lst.csv y geografia_helio_vs_lst.md

## Shapley por grupo (% del total) y barajado de una sola variable (% del MAE del modelo completo)

| target | reloj | fuente | grupo_est | MAE_completo | shap_geografia_pct | shap_geografia_pct_lo | shap_geografia_pct_hi | shap_historia_pct | shap_resto_pct | solo_estaticas_pct | solo_estaticas_se_pct | solo_lst_sin_pct | solo_lst_cos_pct | solo_cosSZA_pct | solo_historia_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hmF2 | UT | ambas | Entrenamiento | 18.5 | 74.6 | 71.5 | 77.9 | 22.1 | 3.2 | 81.8 | 0.4 | nan | nan | nan | 24.1 |
| hmF2 | UT | ambas | Zero-shot | 25.8 | 41.9 | 32.1 | 52.4 | 57.9 | 0.1 | 9.5 | 0.4 | nan | nan | nan | 13.9 |
| hmF2 | UT | bloques | Entrenamiento | 18.3 | 76.1 | 71.9 | 80.2 | 20.9 | 3.0 | 80.9 | 0.6 | nan | nan | nan | 23.0 |
| hmF2 | UT | bloques | Zero-shot | 25.5 | 43.6 | 31.5 | 56.1 | 56.0 | 0.4 | 10.4 | 0.5 | nan | nan | nan | 13.4 |
| hmF2 | UT | futuro | Entrenamiento | 18.9 | 70.7 | 65.1 | 75.9 | 25.4 | 3.9 | 84.6 | 0.9 | nan | nan | nan | 27.5 |
| hmF2 | UT | futuro | Zero-shot | 26.5 | 37.6 | 16.0 | 56.1 | 62.9 | -0.5 | 7.1 | 1.1 | nan | nan | nan | 15.4 |
| hmF2 | SZA | ambas | Entrenamiento | 18.6 | 84.1 | 80.2 | 88.0 | 13.4 | 2.5 | 57.1 | 0.2 | nan | nan | 50.2 | 22.7 |
| hmF2 | SZA | ambas | Zero-shot | 20.4 | 73.7 | 67.7 | 79.7 | 22.4 | 3.8 | 18.1 | 0.7 | nan | nan | 39.1 | 22.5 |
| hmF2 | SZA | bloques | Entrenamiento | 18.5 | 84.2 | 79.4 | 89.2 | 13.4 | 2.4 | 55.5 | 0.3 | nan | nan | 46.7 | 22.8 |
| hmF2 | SZA | bloques | Zero-shot | 20.1 | 76.6 | 69.3 | 83.4 | 20.4 | 3.1 | 17.3 | 0.6 | nan | nan | 41.8 | 21.6 |
| hmF2 | SZA | futuro | Entrenamiento | 18.9 | 83.9 | 75.2 | 91.9 | 13.3 | 2.8 | 62.0 | 0.6 | nan | nan | 61.2 | 22.5 |
| hmF2 | SZA | futuro | Zero-shot | 21.5 | 65.2 | 52.0 | 76.5 | 28.7 | 6.1 | 20.3 | 1.2 | nan | nan | 31.5 | 24.8 |
| hmF2 | LST | ambas | Entrenamiento | 18.9 | 90.0 | 86.3 | 93.9 | 8.0 | 2.0 | 63.2 | 0.6 | 54.0 | 57.3 | nan | 19.9 |
| hmF2 | LST | ambas | Zero-shot | 17.1 | 89.4 | 85.9 | 92.8 | 9.7 | 0.9 | 33.7 | 0.8 | 15.7 | 107.0 | nan | 25.5 |
| hmF2 | LST | bloques | Entrenamiento | 18.8 | 90.2 | 85.5 | 95.2 | 8.2 | 1.6 | 61.7 | 0.5 | 50.9 | 56.3 | nan | 19.9 |
| hmF2 | LST | bloques | Zero-shot | 16.5 | 89.9 | 86.2 | 93.6 | 9.3 | 0.8 | 34.0 | 0.5 | 14.9 | 115.0 | nan | 26.8 |
| hmF2 | LST | futuro | Entrenamiento | 19.2 | 89.7 | 82.7 | 95.9 | 7.4 | 2.9 | 67.8 | 1.0 | 63.5 | 60.4 | nan | 19.8 |
| hmF2 | LST | futuro | Zero-shot | 18.9 | 88.0 | 80.2 | 95.5 | 10.8 | 1.2 | 33.2 | 2.0 | 17.7 | 86.5 | nan | 22.2 |
| foF2 | UT | ambas | Entrenamiento | 0.5 | 72.4 | 69.8 | 75.2 | 26.7 | 0.9 | 227.6 | 1.0 | nan | nan | nan | 90.2 |
| foF2 | UT | ambas | Zero-shot | 0.9 | 52.6 | 47.8 | 56.8 | 46.4 | 1.0 | 39.3 | 1.0 | nan | nan | nan | 34.4 |
| foF2 | UT | bloques | Entrenamiento | 0.5 | 73.4 | 70.3 | 76.7 | 25.8 | 0.8 | 224.6 | 1.3 | nan | nan | nan | 85.0 |
| foF2 | UT | bloques | Zero-shot | 0.9 | 58.5 | 53.3 | 63.7 | 40.7 | 0.8 | 37.7 | 0.8 | nan | nan | nan | 26.1 |
| foF2 | UT | futuro | Entrenamiento | 0.6 | 70.1 | 64.5 | 75.3 | 29.0 | 1.0 | 235.7 | 2.2 | nan | nan | nan | 104.0 |
| foF2 | UT | futuro | Zero-shot | 1.0 | 42.5 | 35.4 | 49.9 | 56.1 | 1.3 | 43.3 | 2.4 | nan | nan | nan | 55.8 |
| foF2 | SZA | ambas | Entrenamiento | 0.5 | 70.1 | 67.3 | 73.0 | 29.8 | 0.1 | 35.9 | 0.3 | nan | nan | 202.1 | 120.6 |
| foF2 | SZA | ambas | Zero-shot | 0.5 | 59.5 | 56.5 | 62.7 | 41.5 | -1.0 | 18.0 | 0.4 | nan | nan | 158.7 | 122.8 |
| foF2 | SZA | bloques | Entrenamiento | 0.5 | 71.6 | 68.3 | 75.5 | 28.5 | -0.1 | 35.2 | 0.3 | nan | nan | 198.2 | 116.1 |
| foF2 | SZA | bloques | Zero-shot | 0.5 | 64.2 | 60.5 | 68.0 | 37.0 | -1.1 | 19.3 | 0.3 | nan | nan | 158.8 | 107.5 |
| foF2 | SZA | futuro | Entrenamiento | 0.6 | 66.6 | 61.1 | 71.8 | 32.9 | 0.5 | 37.7 | 0.6 | nan | nan | 212.8 | 132.9 |
| foF2 | SZA | futuro | Zero-shot | 0.7 | 50.3 | 44.8 | 55.7 | 50.3 | -0.7 | 14.9 | 1.1 | nan | nan | 158.7 | 157.7 |
| foF2 | LST | ambas | Entrenamiento | 0.5 | 77.1 | 74.8 | 79.4 | 22.7 | 0.2 | 73.1 | 0.4 | 32.0 | 208.8 | nan | 100.5 |
| foF2 | LST | ambas | Zero-shot | 0.5 | 78.7 | 75.6 | 82.2 | 20.8 | 0.6 | 39.8 | 0.8 | 17.5 | 182.4 | nan | 77.1 |
| foF2 | LST | bloques | Entrenamiento | 0.5 | 78.4 | 76.0 | 81.6 | 21.1 | 0.4 | 74.7 | 0.6 | 31.4 | 209.7 | nan | 96.7 |
| foF2 | LST | bloques | Zero-shot | 0.5 | 83.2 | 79.6 | 86.7 | 16.2 | 0.5 | 40.2 | 0.9 | 16.5 | 183.8 | nan | 60.1 |
| foF2 | LST | futuro | Entrenamiento | 0.6 | 73.6 | 68.5 | 77.7 | 26.7 | -0.4 | 68.8 | 0.6 | 33.6 | 206.5 | nan | 110.4 |
| foF2 | LST | futuro | Zero-shot | 0.6 | 69.4 | 64.1 | 74.8 | 30.0 | 0.6 | 38.9 | 1.8 | 19.9 | 178.9 | nan | 118.9 |

## Diferencias respecto del modelo con hora UT

| target | fuente | grupo_est | comparacion | d_shap_geografia_pct | d_shap_geografia_km | d_shap_geografia_km_se | d_shap_historia_pct | d_solo_estaticas_pct | d_solo_estaticas_se | d_MAE_completo |
|---|---|---|---|---|---|---|---|---|---|---|
| foF2 | ambas | Entrenamiento | SZA menos UT | -2.3 | -0.1 | 0.0 | 3.1 | -191.7 | 1.1 | 0.0 |
| foF2 | ambas | Entrenamiento | LST menos UT | 4.6 | 0.0 | 0.0 | -4.0 | -154.6 | 1.1 | 0.0 |
| foF2 | ambas | Zero-shot | SZA menos UT | 6.9 | 0.3 | 0.0 | -5.0 | -21.3 | 1.1 | -0.4 |
| foF2 | ambas | Zero-shot | LST menos UT | 26.1 | 0.6 | 0.0 | -25.7 | 0.5 | 1.3 | -0.4 |
| foF2 | bloques | Entrenamiento | SZA menos UT | -1.8 | -0.1 | 0.0 | 2.8 | -189.4 | 1.3 | 0.0 |
| foF2 | bloques | Entrenamiento | LST menos UT | 5.0 | 0.0 | 0.0 | -4.6 | -149.9 | 1.4 | -0.0 |
| foF2 | bloques | Zero-shot | SZA menos UT | 5.7 | 0.3 | 0.0 | -3.8 | -18.4 | 0.9 | -0.4 |
| foF2 | bloques | Zero-shot | LST menos UT | 24.7 | 0.6 | 0.0 | -24.5 | 2.5 | 1.2 | -0.4 |
| foF2 | futuro | Entrenamiento | SZA menos UT | -3.5 | -0.2 | 0.0 | 4.0 | -197.9 | 2.3 | -0.0 |
| foF2 | futuro | Entrenamiento | LST menos UT | 3.5 | -0.0 | 0.0 | -2.2 | -166.8 | 2.3 | 0.0 |
| foF2 | futuro | Zero-shot | SZA menos UT | 7.8 | 0.3 | 0.0 | -5.8 | -28.4 | 2.6 | -0.4 |
| foF2 | futuro | Zero-shot | LST menos UT | 26.9 | 0.7 | 0.0 | -26.1 | -4.4 | 3.0 | -0.4 |
| hmF2 | ambas | Entrenamiento | SZA menos UT | 9.5 | 1.4 | 0.1 | -8.7 | -24.8 | 0.5 | 0.1 |
| hmF2 | ambas | Entrenamiento | LST menos UT | 15.4 | 4.7 | 0.1 | -14.2 | -18.6 | 0.7 | 0.4 |
| hmF2 | ambas | Zero-shot | SZA menos UT | 31.8 | 7.0 | 0.2 | -35.5 | 8.6 | 0.8 | -5.3 |
| hmF2 | ambas | Zero-shot | LST menos UT | 47.5 | 15.4 | 0.2 | -48.3 | 24.2 | 0.9 | -8.7 |
| hmF2 | bloques | Entrenamiento | SZA menos UT | 8.1 | 1.5 | 0.1 | -7.5 | -25.5 | 0.7 | 0.1 |
| hmF2 | bloques | Entrenamiento | LST menos UT | 14.0 | 4.2 | 0.1 | -12.7 | -19.2 | 0.8 | 0.5 |
| hmF2 | bloques | Zero-shot | SZA menos UT | 32.9 | 7.4 | 0.2 | -35.7 | 7.0 | 0.7 | -5.5 |
| hmF2 | bloques | Zero-shot | LST menos UT | 46.3 | 15.4 | 0.2 | -46.7 | 23.6 | 0.7 | -9.1 |
| hmF2 | futuro | Entrenamiento | SZA menos UT | 13.2 | 0.9 | 0.2 | -12.0 | -22.6 | 1.1 | 0.0 |
| hmF2 | futuro | Entrenamiento | LST menos UT | 19.0 | 6.2 | 0.2 | -18.0 | -16.8 | 1.3 | 0.3 |
| hmF2 | futuro | Zero-shot | SZA menos UT | 27.6 | 5.6 | 0.4 | -34.2 | 13.2 | 1.6 | -5.0 |
| hmF2 | futuro | Zero-shot | LST menos UT | 50.4 | 15.3 | 0.4 | -52.1 | 26.1 | 2.3 | -7.6 |
