# Sensibilidad del bootstrap al largo del bloque


bootstrap_bloques_v5.py (pedido del profesor, revisión del 18-nov, pág. 49): sensibilidad de los IC al largo del bloque del
bootstrap. Hoy todos los IC de las tablas usan bloques de 1 día (se remuestrean días enteros, con sus sumas). Aquí se
recalculan las cifras principales con bloques de 1, 3 y 7 días de calendario (un bloque = los días consecutivos que caen en
la misma ventana de B días; se remuestrean bloques enteros), sobre las predicciones existentes, y se reporta si algún IC
cambia de significancia (si incluye o deja de incluir el 0) al alargar el bloque.

Cifras recalculadas (por target, conjunto y grupo de estaciones; régimen todos y tormenta donde aplica):
  - habilidad del TFT frente a IRI y a la persistencia diurna (Base, Helio, SZA, LST; también LST en las 18 estaciones);
  - pareado Helio contra Base (MAE e interval score 80 %), semillas 42, 43 y 44, en todos y en tormenta;
  - pareado hora local (LST) contra Helio y contra SZA, en zero-shot y entrenamiento.
Salida: results_v5/tablas/bootstrap_bloques.csv (una fila por cifra y largo de bloque) y bootstrap_bloques.md.
Uso: python inference/scripts/bootstrap_bloques_v5.py [--bloques 1 3 7] [--n_boot 400]

n_boot = 400; bloques = [1, 3, 7] días. 1092 filas; cifras distintas: 364.

## Resumen

- Ancho del IC con bloques de 3 días respecto de 1 día: mediana 1.17 (rango 0.78 a 1.68); con 7 días: mediana 1.23 (rango 0.71 a 2.51).
- Cifras cuyo IC cambia de significancia al alargar el bloque: **18** de 728 (bloque, cifra).

## Las que cambian

| cantidad | comparacion | modelo | target | set | grupo | regimen | bloque_dias | estimacion | ic_lo | ic_hi | sig_1d |
|---|---|---|---|---|---|---|---|---|---|---|---|
| habilidad_vs_PersDiurna_% |  | TFT_v5_Helio_SZA_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 7 | 1.76 | -0.01 | 3.61 | True |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test | Zero-shot | tormenta | 3 | 5.27 | -0.13 | 10.12 | True |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 3 | -1.68 | -3.42 | 0.11 | True |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 7 | -1.68 | -4.02 | 0.57 | True |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 3 | -0.64 | -1.36 | 0.09 | True |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 3 | 0.89 | -0.01 | 1.7 | True |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 7 | -0.64 | -1.42 | 0.16 | True |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 7 | 0.89 | -0.03 | 1.87 | True |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hF2 | hF2 | test | Entrenamiento | tormenta | 3 | 3.52 | 0.32 | 6.52 | False |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Zero-shot | todos | 3 | -1.65 | -3.23 | 0.26 | True |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Zero-shot | todos | 7 | -1.65 | -3.93 | 1.01 | True |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Zero-shot | tormenta | 7 | 5.88 | -0.05 | 11.47 | True |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Entrenamiento | todos | 3 | -0.98 | -2.32 | 0.3 | True |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Entrenamiento | todos | 7 | -0.98 | -2.14 | 0.19 | True |
| mejora_interval_score_% | hora local vs SZA | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | tormenta | 3 | 6.61 | -0.37 | 14.53 | True |
| mejora_interval_score_% | hora local vs SZA | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | tormenta | 7 | 6.61 | -0.36 | 13.95 | True |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test | Entrenamiento | todos | 3 | 1.01 | -0.09 | 2.03 | True |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test | Entrenamiento | todos | 7 | 1.01 | -0.05 | 2.03 | True |

## Cifras principales por largo de bloque

| cantidad | comparacion | modelo | target | set | grupo | regimen | estimacion | ic_hi_1 | ic_hi_3 | ic_hi_7 | ic_lo_1 | ic_lo_3 | ic_lo_7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2 | foF2 | test | Entrenamiento | todos | 34.14 | 35.18 | 35.86 | 35.97 | 32.99 | 32.55 | 32.22 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2 | foF2 | test | Zero-shot | todos | -40.34 | -37.07 | -35.5 | -34.72 | -44.06 | -45.53 | -47.27 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2 | foF2 | test_futuro | Entrenamiento | todos | 39.87 | 41.6 | 42.32 | 42.63 | 38.08 | 37.42 | 37.13 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2 | foF2 | test_futuro | Zero-shot | todos | -43.78 | -38.82 | -37.7 | -35.54 | -48.85 | -51.25 | -52.38 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2_zs18 | foF2 | test | Entrenamiento | todos | 34.14 | 35.18 | 35.86 | 35.97 | 32.99 | 32.55 | 32.22 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2_zs18 | foF2 | test | Zero-shot | todos | -53.35 | -51.48 | -50.15 | -49.43 | -55.45 | -56.36 | -57.23 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2_zs18 | foF2 | test_futuro | Entrenamiento | todos | 39.87 | 41.6 | 42.32 | 42.63 | 38.08 | 37.42 | 37.13 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_foF2_zs18 | foF2 | test_futuro | Zero-shot | todos | -45.19 | -41.86 | -40.63 | -38.52 | -48.68 | -50.51 | -52.25 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2 | hmF2 | test | Entrenamiento | todos | 38.4 | 39.04 | 39.35 | 39.7 | 37.66 | 37.33 | 37.03 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2 | hmF2 | test | Zero-shot | todos | -21.61 | -20.1 | -19.27 | -18.74 | -23.35 | -24.01 | -25.21 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 35.38 | 36.55 | 36.99 | 37.82 | 34.19 | 33.72 | 33.11 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2 | hmF2 | test_futuro | Zero-shot | todos | -13.57 | -11.54 | -10.51 | -9.77 | -15.72 | -16.47 | -17.32 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2_zs18 | hmF2 | test | Entrenamiento | todos | 38.4 | 39.04 | 39.35 | 39.7 | 37.66 | 37.33 | 37.03 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2_zs18 | hmF2 | test | Zero-shot | todos | -23.01 | -21.96 | -21.44 | -20.94 | -23.99 | -24.63 | -25.28 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2_zs18 | hmF2 | test_futuro | Entrenamiento | todos | 35.38 | 36.55 | 36.99 | 37.82 | 34.19 | 33.72 | 33.11 |
| habilidad_vs_IRI_% |  | TFT_v5_Base_hmF2_zs18 | hmF2 | test_futuro | Zero-shot | todos | -18.61 | -17.21 | -16.27 | -15.62 | -20.18 | -20.94 | -21.84 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2 | foF2 | test | Entrenamiento | todos | 35.72 | 36.75 | 37.37 | 37.37 | 34.63 | 34.3 | 34.04 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | todos | 25.72 | 27.21 | 27.65 | 28.3 | 23.99 | 23.48 | 23.17 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Entrenamiento | todos | 41.62 | 43.16 | 44.02 | 44.29 | 39.92 | 39.18 | 39.01 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Zero-shot | todos | 28.57 | 30.56 | 31.55 | 31.83 | 26.37 | 25.75 | 24.88 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2_zs18 | foF2 | test | Entrenamiento | todos | 35.72 | 36.75 | 37.37 | 37.37 | 34.63 | 34.3 | 34.04 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2_zs18 | foF2 | test | Zero-shot | todos | 11.75 | 12.88 | 13.51 | 14.06 | 10.6 | 10.06 | 9.17 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2_zs18 | foF2 | test_futuro | Entrenamiento | todos | 41.62 | 43.16 | 44.02 | 44.29 | 39.92 | 39.18 | 39.01 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_foF2_zs18 | foF2 | test_futuro | Zero-shot | todos | 21.28 | 22.85 | 23.58 | 24.46 | 19.78 | 18.62 | 18.2 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2 | hmF2 | test | Entrenamiento | todos | 39.58 | 40.25 | 40.53 | 40.73 | 38.83 | 38.56 | 38.27 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2 | hmF2 | test | Zero-shot | todos | 26.75 | 27.69 | 28.07 | 28.47 | 25.91 | 25.35 | 24.74 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 37.76 | 38.86 | 39.5 | 40.34 | 36.57 | 36.03 | 35.46 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 23.64 | 25.06 | 25.53 | 26.35 | 22.16 | 21.35 | 20.81 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_E5eq_zs18 | hmF2 | test | Entrenamiento | todos | 38.17 | 38.89 | 39.12 | 39.36 | 37.47 | 37.3 | 36.9 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_E5eq_zs18 | hmF2 | test | Zero-shot | todos | 30.21 | 30.83 | 31.14 | 31.34 | 29.63 | 29.36 | 29.01 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_E5eq_zs18 | hmF2 | test_futuro | Entrenamiento | todos | 37.77 | 38.8 | 39.1 | 39.91 | 36.6 | 36.09 | 35.86 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_E5eq_zs18 | hmF2 | test_futuro | Zero-shot | todos | 32.96 | 34.08 | 34.67 | 35.14 | 31.79 | 31.27 | 30.8 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_zs18 | hmF2 | test | Entrenamiento | todos | 39.58 | 40.25 | 40.53 | 40.73 | 38.83 | 38.56 | 38.27 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_zs18 | hmF2 | test | Zero-shot | todos | 15.29 | 16.1 | 16.56 | 16.98 | 14.52 | 13.99 | 13.48 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_zs18 | hmF2 | test_futuro | Entrenamiento | todos | 37.76 | 38.86 | 39.5 | 40.34 | 36.57 | 36.03 | 35.46 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_LST_hmF2_zs18 | hmF2 | test_futuro | Zero-shot | todos | 19.26 | 20.41 | 21.13 | 21.5 | 18.06 | 17.38 | 16.95 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_foF2 | foF2 | test | Entrenamiento | todos | 36.04 | 37.15 | 37.78 | 37.75 | 35.03 | 34.64 | 34.19 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_foF2 | foF2 | test | Zero-shot | todos | 25.95 | 27.51 | 28.04 | 28.72 | 24.23 | 23.64 | 23.24 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_foF2 | foF2 | test_futuro | Entrenamiento | todos | 42.55 | 44.17 | 45.04 | 45.21 | 40.82 | 40.3 | 39.77 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_foF2 | foF2 | test_futuro | Zero-shot | todos | 25.64 | 27.82 | 28.42 | 29.28 | 23.49 | 22.63 | 22.1 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_hmF2 | hmF2 | test | Entrenamiento | todos | 39.53 | 40.21 | 40.46 | 40.72 | 38.83 | 38.61 | 38.25 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_hmF2 | hmF2 | test | Zero-shot | todos | 11.79 | 12.95 | 13.66 | 14.01 | 10.46 | 9.75 | 9.48 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 38.09 | 39.29 | 39.8 | 40.59 | 36.81 | 36.39 | 35.8 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_SZA_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 7.17 | 8.93 | 9.64 | 10.57 | 5.18 | 4.31 | 3.72 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2 | foF2 | test | Entrenamiento | todos | 35.25 | 36.3 | 37.02 | 37.05 | 34.15 | 33.77 | 33.34 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2 | foF2 | test | Zero-shot | todos | -37.11 | -33.95 | -32.43 | -31.29 | -40.7 | -41.98 | -43.78 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2 | foF2 | test_futuro | Entrenamiento | todos | 41.89 | 43.35 | 44.09 | 44.44 | 40.32 | 39.58 | 39.17 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2 | foF2 | test_futuro | Zero-shot | todos | -37.65 | -31.98 | -30.6 | -27.67 | -43.46 | -46.51 | -49.87 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2_zs18 | foF2 | test | Entrenamiento | todos | 35.25 | 36.3 | 37.02 | 37.05 | 34.15 | 33.77 | 33.34 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2_zs18 | foF2 | test | Zero-shot | todos | -52.07 | -50.26 | -49.21 | -48.47 | -53.9 | -55.03 | -55.64 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2_zs18 | foF2 | test_futuro | Entrenamiento | todos | 41.89 | 43.35 | 44.09 | 44.44 | 40.32 | 39.58 | 39.17 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_foF2_zs18 | foF2 | test_futuro | Zero-shot | todos | -36.37 | -33.77 | -32.36 | -30.73 | -39.28 | -40.69 | -42.4 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2 | hmF2 | test | Entrenamiento | todos | 39.94 | 40.59 | 40.92 | 41.15 | 39.21 | 38.94 | 38.63 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2 | hmF2 | test | Zero-shot | todos | -12.79 | -11.15 | -10.64 | -9.95 | -14.29 | -15.11 | -15.95 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 38.1 | 39.24 | 39.89 | 40.65 | 36.79 | 36.24 | 35.75 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Zero-shot | todos | -15.52 | -13.47 | -12.39 | -12.1 | -17.32 | -18.59 | -19.14 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2_zs18 | hmF2 | test | Entrenamiento | todos | 39.94 | 40.59 | 40.92 | 41.15 | 39.21 | 38.94 | 38.63 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2_zs18 | hmF2 | test | Zero-shot | todos | -12.37 | -11.42 | -10.96 | -10.73 | -13.29 | -13.73 | -14.29 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2_zs18 | hmF2 | test_futuro | Entrenamiento | todos | 38.1 | 39.24 | 39.89 | 40.65 | 36.79 | 36.24 | 35.75 |
| habilidad_vs_IRI_% |  | TFT_v5_Helio_hmF2_zs18 | hmF2 | test_futuro | Zero-shot | todos | -10.69 | -9.29 | -8.42 | -7.67 | -12.17 | -12.85 | -13.74 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test | Entrenamiento | todos | 1.61 | 2.42 | 2.63 | 2.65 | 0.75 | 0.61 | 0.64 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test | Entrenamiento | tormenta | 7.09 | 12.36 | 11.14 | 11.1 | 1.85 | 2.4 | 2.81 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test_futuro | Entrenamiento | todos | 3.71 | 4.95 | 5.03 | 4.9 | 2.37 | 2.16 | 2.47 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test_futuro | Entrenamiento | tormenta | -0.34 | 4.49 | 4.44 | 4.2 | -5.63 | -5.53 | -5.89 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test | Entrenamiento | todos | 0.77 | 1.36 | 1.34 | 1.38 | 0.19 | 0.18 | 0.14 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test | Entrenamiento | tormenta | 0.37 | 2.82 | 2.75 | 2.87 | -2.09 | -2 | -2.51 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test_futuro | Entrenamiento | todos | 0.23 | 0.96 | 1.07 | 1.21 | -0.56 | -0.79 | -0.89 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test_futuro | Entrenamiento | tormenta | 2.44 | 6.4 | 5.59 | 5.77 | -1.27 | -0.96 | -0.97 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test | Entrenamiento | todos | 2.4 | 2.96 | 3.1 | 3.1 | 1.87 | 1.72 | 1.67 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test | Entrenamiento | tormenta | 2.82 | 5.62 | 5.48 | 5.13 | 0.37 | 0.11 | 0.21 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 4.16 | 4.86 | 5.2 | 5.44 | 3.4 | 3.16 | 2.98 |
| mejora_MAE_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Entrenamiento | tormenta | 3.82 | 6.44 | 6.34 | 6.74 | 1.03 | 1.39 | 0.48 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test | Entrenamiento | todos | 1.32 | 2.23 | 2.19 | 2.37 | 0.48 | 0.39 | 0.37 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test | Entrenamiento | tormenta | 7.01 | 10.67 | 11.08 | 10.99 | 2.88 | 2.58 | 2.37 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test_futuro | Entrenamiento | todos | 0.93 | 2.15 | 2.38 | 2.44 | -0.31 | -0.48 | -0.37 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test_futuro | Entrenamiento | tormenta | 2.38 | 6.85 | 6.69 | 6.96 | -1.88 | -2.04 | -3.07 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test | Entrenamiento | todos | -0.26 | 0.32 | 0.35 | 0.32 | -0.82 | -0.91 | -0.95 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test | Entrenamiento | tormenta | 4.93 | 7.63 | 7.62 | 7.81 | 2.51 | 2.31 | 2.02 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Entrenamiento | todos | -2.4 | -1.56 | -1.45 | -1.37 | -3.19 | -3.26 | -3.38 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Entrenamiento | tormenta | 1.13 | 4.17 | 4.15 | 4.28 | -1.92 | -1.42 | -2.01 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test | Entrenamiento | todos | 2.32 | 2.83 | 2.89 | 2.85 | 1.84 | 1.82 | 1.73 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test | Entrenamiento | tormenta | 5.08 | 7.64 | 8.22 | 8.18 | 2.57 | 2.28 | 2.3 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test_futuro | Entrenamiento | todos | 3.85 | 4.46 | 4.52 | 4.48 | 3.26 | 3.18 | 3.24 |
| mejora_MAE_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test_futuro | Entrenamiento | tormenta | 5.14 | 7.11 | 7.48 | 7.19 | 3.39 | 2.99 | 3.04 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test | Entrenamiento | todos | 1.01 | 1.88 | 2.03 | 2.03 | 0.06 | -0.09 | -0.05 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test | Entrenamiento | tormenta | 6.49 | 10.73 | 10.3 | 10.93 | 2.36 | 2 | 1.74 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test_futuro | Entrenamiento | todos | 0.41 | 1.72 | 1.77 | 1.76 | -0.85 | -0.92 | -1.15 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test_futuro | Entrenamiento | tormenta | 2.95 | 8.31 | 7.45 | 7.12 | -1.38 | -2.04 | -1.66 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test | Entrenamiento | todos | 2.14 | 2.74 | 2.71 | 2.84 | 1.57 | 1.49 | 1.4 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test | Entrenamiento | tormenta | 8.42 | 10.7 | 11.07 | 11.27 | 5.5 | 5.59 | 5.52 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test_futuro | Entrenamiento | todos | 2.11 | 2.75 | 2.99 | 3 | 1.36 | 1.31 | 1.31 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test_futuro | Entrenamiento | tormenta | 5.99 | 8.74 | 8.98 | 9.2 | 3 | 2.65 | 2.7 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test | Entrenamiento | todos | -0.98 | -0.42 | -0.41 | -0.35 | -1.49 | -1.57 | -1.62 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test | Entrenamiento | tormenta | 3.61 | 6.6 | 6.58 | 6.51 | 0.65 | 0.48 | 0.46 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test_futuro | Entrenamiento | todos | -0.76 | -0.05 | -0.01 | -0.04 | -1.46 | -1.55 | -1.69 |
| mejora_MAE_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test_futuro | Entrenamiento | tormenta | 3.35 | 5.74 | 6.02 | 5.92 | 0.63 | 0.96 | 1.18 |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | todos | 45.66 | 46.47 | 46.99 | 47.51 | 44.75 | 44.34 | 43.69 |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Zero-shot | todos | 47.05 | 48.5 | 49.48 | 50.11 | 45.51 | 44.98 | 43.83 |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_hF2 | hF2 | test | Zero-shot | todos | 19.13 | 20.03 | 20.45 | 20.89 | 18.24 | 17.9 | 17.54 |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_hF2 | hF2 | test_futuro | Zero-shot | todos | 22.25 | 23.45 | 24.04 | 24.64 | 21.07 | 20.64 | 20.14 |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test | Zero-shot | todos | 34.76 | 35.44 | 35.62 | 35.83 | 34.1 | 33.86 | 33.57 |
| mejora_MAE_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 32.74 | 33.72 | 34.16 | 34.51 | 31.72 | 31.33 | 31.1 |
| mejora_MAE_% | hora local vs SZA | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | todos | -0.33 | 0.97 | 1.17 | 1.35 | -1.5 | -1.75 | -2.3 |
| mejora_MAE_% | hora local vs SZA | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Zero-shot | todos | 3.91 | 5.24 | 5.67 | 6.25 | 2.67 | 2.23 | 1.36 |
| mejora_MAE_% | hora local vs SZA | TFT_v5_Helio_LST_hmF2 | hmF2 | test | Zero-shot | todos | 16.73 | 17.43 | 17.59 | 17.82 | 16.03 | 15.91 | 15.86 |
| mejora_MAE_% | hora local vs SZA | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 17 | 17.93 | 18.12 | 18.47 | 16.09 | 15.77 | 15.36 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test | Entrenamiento | todos | 2.01 | 3.01 | 3.23 | 3.09 | 1 | 0.89 | 0.85 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test | Entrenamiento | tormenta | 11.49 | 18.43 | 17.43 | 17.4 | 3.73 | 4.63 | 5.08 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test_futuro | Entrenamiento | todos | 3.67 | 5.26 | 5.26 | 5.07 | 2.05 | 1.88 | 2.22 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_foF2 | foF2 | test_futuro | Entrenamiento | tormenta | 0.47 | 6.71 | 7.27 | 6.71 | -7.35 | -6.02 | -5.88 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test | Entrenamiento | todos | 2.76 | 3.56 | 3.54 | 3.56 | 2.11 | 2.02 | 1.91 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test | Entrenamiento | tormenta | 10.54 | 13.75 | 13.47 | 14.07 | 7.87 | 7.43 | 6.98 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test_futuro | Entrenamiento | todos | 2.79 | 3.81 | 3.93 | 4.07 | 1.81 | 1.59 | 1.46 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hF2 | hF2 | test_futuro | Entrenamiento | tormenta | 11.7 | 16.98 | 16.47 | 16.45 | 5.95 | 6.16 | 6.33 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test | Entrenamiento | todos | 0.86 | 1.62 | 1.66 | 1.61 | 0.1 | 0.15 | 0.12 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test | Entrenamiento | tormenta | 7.6 | 11.17 | 11.09 | 11.11 | 3.72 | 3.76 | 3.81 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Entrenamiento | todos | 1.58 | 2.42 | 2.81 | 3.01 | 0.72 | 0.39 | 0.28 |
| mejora_interval_score_% | Helio vs Base | TFT_v5_Helio_hmF2 | hmF2 | test_futuro | Entrenamiento | tormenta | 6.85 | 10.42 | 10.39 | 10.44 | 3.24 | 3.36 | 2.51 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test | Entrenamiento | todos | 2.68 | 3.65 | 3.84 | 3.89 | 1.81 | 1.53 | 1.51 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test | Entrenamiento | tormenta | 14.45 | 19.41 | 19.19 | 18.41 | 9.63 | 9.74 | 9.44 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test_futuro | Entrenamiento | todos | 2.93 | 4.38 | 4.47 | 4.71 | 1.33 | 1.36 | 1.22 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_foF2_s43 | foF2 | test_futuro | Entrenamiento | tormenta | 11.18 | 17.18 | 16.81 | 17.59 | 5.39 | 5.41 | 3.67 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test | Entrenamiento | todos | 0.4 | 1.1 | 1.27 | 1.22 | -0.24 | -0.38 | -0.53 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test | Entrenamiento | tormenta | 9.61 | 13.84 | 13.64 | 14.14 | 5.09 | 5.74 | 5.05 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Entrenamiento | todos | -0.56 | 0.46 | 0.63 | 0.66 | -1.66 | -1.75 | -1.85 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hF2_s43 | hF2 | test_futuro | Entrenamiento | tormenta | 1.83 | 6.05 | 6.07 | 5.72 | -3.08 | -2.12 | -2.29 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test | Entrenamiento | todos | 0.85 | 1.46 | 1.61 | 1.51 | 0.25 | 0.25 | 0.07 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test | Entrenamiento | tormenta | 6.29 | 10.12 | 10.79 | 10.86 | 2.03 | 1.89 | 2.24 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test_futuro | Entrenamiento | todos | 2.23 | 2.92 | 2.99 | 2.99 | 1.5 | 1.45 | 1.41 |
| mejora_interval_score_% | Helio vs Base (semilla 43) | TFT_v5_Helio_hmF2_s43 | hmF2 | test_futuro | Entrenamiento | tormenta | 5.45 | 8.07 | 7.95 | 8.32 | 2.65 | 2.9 | 2.73 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test | Entrenamiento | todos | 1.86 | 3.04 | 3.25 | 3.09 | 0.6 | 0.56 | 0.56 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test | Entrenamiento | tormenta | 15.95 | 21.34 | 21.22 | 21.06 | 10.69 | 10.22 | 9.9 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test_futuro | Entrenamiento | todos | 3.25 | 5.36 | 5.02 | 5.46 | 1.59 | 1.48 | 1.24 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_foF2_s44 | foF2 | test_futuro | Entrenamiento | tormenta | 9.55 | 17.38 | 16.45 | 15.26 | 2.82 | 1.88 | 2.08 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test | Entrenamiento | todos | 0.52 | 1.25 | 1.31 | 1.29 | -0.2 | -0.24 | -0.37 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test | Entrenamiento | tormenta | 9.16 | 12.53 | 12.77 | 13.51 | 5.28 | 5.44 | 4.59 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test_futuro | Entrenamiento | todos | 0.52 | 1.31 | 1.5 | 1.55 | -0.42 | -0.53 | -0.41 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hF2_s44 | hF2 | test_futuro | Entrenamiento | tormenta | 4.55 | 7.65 | 7.92 | 8.42 | 0.6 | 0.55 | 0.27 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test | Entrenamiento | todos | 0.41 | 0.98 | 1.16 | 1.18 | -0.19 | -0.29 | -0.33 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test | Entrenamiento | tormenta | 8.96 | 12.62 | 13.35 | 12.98 | 4.97 | 4.98 | 4.56 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test_futuro | Entrenamiento | todos | 0.18 | 0.94 | 1.03 | 1.13 | -0.63 | -0.8 | -0.86 |
| mejora_interval_score_% | Helio vs Base (semilla 44) | TFT_v5_Helio_hmF2_s44 | hmF2 | test_futuro | Entrenamiento | tormenta | 6.83 | 9.98 | 9.81 | 9.75 | 3.55 | 3.96 | 4.37 |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | todos | 60.28 | 61.14 | 61.51 | 62.17 | 59.29 | 58.97 | 58.07 |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Zero-shot | todos | 61.51 | 62.98 | 63.93 | 64.63 | 59.93 | 59.35 | 58.09 |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hF2 | hF2 | test | Zero-shot | todos | 26.54 | 27.46 | 27.7 | 28.17 | 25.62 | 25.43 | 25.04 |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hF2 | hF2 | test_futuro | Zero-shot | todos | 30.37 | 31.37 | 32.11 | 32.71 | 29.16 | 28.85 | 28.12 |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test | Zero-shot | todos | 42.93 | 43.73 | 43.99 | 44.29 | 42.19 | 41.85 | 41.55 |
| mejora_interval_score_% | hora local vs Helio | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 40.42 | 41.56 | 42.1 | 42.39 | 39.22 | 38.87 | 38.5 |
| mejora_interval_score_% | hora local vs SZA | TFT_v5_Helio_LST_foF2 | foF2 | test | Zero-shot | todos | 6.57 | 8.04 | 8.42 | 8.67 | 5.26 | 4.8 | 4.16 |
| mejora_interval_score_% | hora local vs SZA | TFT_v5_Helio_LST_foF2 | foF2 | test_futuro | Zero-shot | todos | 9.26 | 10.89 | 11.32 | 12.09 | 7.75 | 7.08 | 6.3 |
| mejora_interval_score_% | hora local vs SZA | TFT_v5_Helio_LST_hmF2 | hmF2 | test | Zero-shot | todos | 20.92 | 21.78 | 22.02 | 22.27 | 20.11 | 19.81 | 19.78 |
| mejora_interval_score_% | hora local vs SZA | TFT_v5_Helio_LST_hmF2 | hmF2 | test_futuro | Zero-shot | todos | 18.26 | 19.33 | 19.66 | 20.21 | 17.1 | 16.63 | 16.2 |