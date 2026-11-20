# Concordancia de la interpretabilidad (A1, v5)

Spearman con IC 95 % (bootstrap) y p por permutación; n_boot = 1000, n_perm = 1000. Bloque a y b: 72 bins horarios, bloques de 6 h. c y d: variables como unidades. e: ventanas "bloques", bootstrap por día.

## a. Atención por rezago contra |ACF| y |PACF| (media de cabezas)

| modelo | station | ic_hi_abs_acf | ic_hi_abs_pacf | ic_lo_abs_acf | ic_lo_abs_pacf | p_perm_abs_acf | p_perm_abs_pacf | spearman_abs_acf | spearman_abs_pacf |
|---|---|---|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | EGLI | 0.95 | 0.8 | 0.57 | 0.16 | 0.0 | 0.03 | 0.86 | 0.57 |
| TFT_v5_Base_foF2 | GRAH | 0.86 | 0.81 | 0.31 | 0.05 | 0.0 | 0.05 | 0.69 | 0.53 |
| TFT_v5_Base_foF2 | JICA | 0.94 | 0.88 | 0.54 | 0.33 | 0.0 | 0.0 | 0.84 | 0.71 |
| TFT_v5_Base_foF2 | MILL | 0.92 | 0.88 | 0.53 | 0.34 | 0.0 | 0.0 | 0.8 | 0.69 |
| TFT_v5_Base_foF2 | PRUH | 0.97 | 0.82 | 0.6 | 0.13 | 0.0 | 0.04 | 0.86 | 0.55 |
| TFT_v5_Base_hF2 | EGLI | 0.94 | 0.95 | 0.64 | 0.67 | 0.0 | 0.0 | 0.84 | 0.87 |
| TFT_v5_Base_hF2 | GRAH | 0.95 | 0.93 | 0.68 | 0.61 | 0.0 | 0.0 | 0.88 | 0.83 |
| TFT_v5_Base_hF2 | JICA | 0.89 | 0.92 | 0.32 | 0.64 | 0.0 | 0.0 | 0.71 | 0.84 |
| TFT_v5_Base_hF2 | MILL | 0.94 | 0.86 | 0.64 | 0.37 | 0.0 | 0.0 | 0.85 | 0.71 |
| TFT_v5_Base_hF2 | PRUH | 0.96 | 0.94 | 0.66 | 0.71 | 0.0 | 0.0 | 0.86 | 0.89 |
| TFT_v5_Base_hmF2 | EGLI | 0.94 | 0.78 | 0.63 | 0.17 | 0.0 | 0.01 | 0.84 | 0.56 |
| TFT_v5_Base_hmF2 | GRAH | 0.91 | 0.93 | 0.64 | 0.69 | 0.0 | 0.0 | 0.82 | 0.85 |
| TFT_v5_Base_hmF2 | JICA | 0.87 | 0.82 | 0.42 | -0.0 | 0.0 | 0.03 | 0.71 | 0.48 |
| TFT_v5_Base_hmF2 | MILL | 0.89 | 0.78 | 0.58 | 0.15 | 0.0 | 0.01 | 0.8 | 0.59 |
| TFT_v5_Base_hmF2 | PRUH | 0.81 | 0.79 | 0.05 | 0.07 | 0.02 | 0.02 | 0.53 | 0.55 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | 0.91 | 0.84 | 0.53 | 0.12 | 0.0 | 0.02 | 0.8 | 0.6 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | 0.89 | 0.92 | 0.56 | 0.51 | 0.0 | 0.0 | 0.78 | 0.79 |
| TFT_v5_Helio_SZA_hmF2 | JICA | 0.88 | 0.84 | 0.39 | 0.44 | 0.0 | 0.0 | 0.7 | 0.69 |
| TFT_v5_Helio_SZA_hmF2 | MILL | 0.91 | 0.81 | 0.42 | 0.07 | 0.0 | 0.02 | 0.74 | 0.58 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | 0.79 | 0.8 | 0.1 | 0.19 | 0.02 | 0.01 | 0.57 | 0.59 |
| TFT_v5_Helio_foF2 | EGLI | 0.9 | 0.89 | 0.46 | 0.18 | 0.0 | 0.02 | 0.78 | 0.65 |
| TFT_v5_Helio_foF2 | GRAH | 0.91 | 0.76 | 0.34 | -0.11 | 0.0 | 0.11 | 0.73 | 0.38 |
| TFT_v5_Helio_foF2 | JICA | 0.92 | 0.9 | 0.29 | 0.18 | 0.0 | 0.0 | 0.72 | 0.66 |
| TFT_v5_Helio_foF2 | MILL | 0.91 | 0.88 | 0.59 | 0.15 | 0.0 | 0.01 | 0.81 | 0.63 |
| TFT_v5_Helio_foF2 | PRUH | 0.93 | 0.87 | 0.55 | 0.23 | 0.0 | 0.01 | 0.83 | 0.62 |
| TFT_v5_Helio_hF2 | EGLI | 0.94 | 0.93 | 0.58 | 0.64 | 0.0 | 0.0 | 0.83 | 0.84 |
| TFT_v5_Helio_hF2 | GRAH | 0.95 | 0.84 | 0.66 | 0.21 | 0.0 | 0.01 | 0.86 | 0.65 |
| TFT_v5_Helio_hF2 | JICA | 0.89 | 0.91 | 0.14 | 0.44 | 0.0 | 0.0 | 0.64 | 0.77 |
| TFT_v5_Helio_hF2 | MILL | 0.94 | 0.86 | 0.65 | 0.38 | 0.0 | 0.0 | 0.84 | 0.71 |
| TFT_v5_Helio_hF2 | PRUH | 0.95 | 0.92 | 0.65 | 0.7 | 0.0 | 0.0 | 0.87 | 0.85 |
| TFT_v5_Helio_hmF2 | EGLI | 0.94 | 0.85 | 0.59 | 0.13 | 0.0 | 0.0 | 0.84 | 0.62 |
| TFT_v5_Helio_hmF2 | GRAH | 0.93 | 0.94 | 0.61 | 0.57 | 0.0 | 0.0 | 0.85 | 0.83 |
| TFT_v5_Helio_hmF2 | JICA | 0.88 | 0.83 | 0.19 | -0.02 | 0.0 | 0.02 | 0.65 | 0.58 |
| TFT_v5_Helio_hmF2 | MILL | 0.94 | 0.84 | 0.61 | 0.23 | 0.0 | 0.0 | 0.82 | 0.64 |
| TFT_v5_Helio_hmF2 | PRUH | 0.87 | 0.87 | 0.27 | 0.34 | 0.0 | 0.0 | 0.67 | 0.68 |

## b. Atención contra correlación cruzada con cada forzante (con signo)

| modelo | station | p_perm_xc_Dst_prev | p_perm_xc_F107P_prev | p_perm_xc_Kp_prev | spearman_xc_Dst_prev | spearman_xc_F107P_prev | spearman_xc_Kp_prev |
|---|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | EGLI | 0.84 | 0.92 | 0.47 | -0.06 | -0.03 | -0.2 |
| TFT_v5_Base_foF2 | GRAH | 0.78 | 0.76 | 0.46 | 0.07 | 0.09 | 0.2 |
| TFT_v5_Base_foF2 | JICA | 0.69 | 0.99 | 0.81 | 0.11 | 0.01 | 0.06 |
| TFT_v5_Base_foF2 | MILL | 0.89 | 0.91 | 0.94 | -0.04 | -0.03 | -0.02 |
| TFT_v5_Base_foF2 | PRUH | 0.71 | 0.72 | 0.56 | -0.11 | -0.1 | -0.16 |
| TFT_v5_Base_hF2 | EGLI | 0.9 | 0.75 | 0.91 | 0.03 | -0.1 | 0.04 |
| TFT_v5_Base_hF2 | GRAH | 0.59 | 0.68 | 0.59 | 0.14 | 0.1 | 0.14 |
| TFT_v5_Base_hF2 | JICA | 0.32 | 0.83 | 0.38 | 0.26 | 0.06 | 0.23 |
| TFT_v5_Base_hF2 | MILL | 0.71 | 0.98 | 0.75 | -0.1 | 0.01 | -0.09 |
| TFT_v5_Base_hF2 | PRUH | 0.87 | 0.35 | 0.86 | -0.05 | -0.26 | -0.05 |
| TFT_v5_Base_hmF2 | EGLI | 0.21 | 0.9 | 0.93 | -0.33 | 0.04 | -0.02 |
| TFT_v5_Base_hmF2 | GRAH | 0.08 | 0.63 | 0.98 | -0.45 | 0.13 | 0.01 |
| TFT_v5_Base_hmF2 | JICA | 0.45 | 0.7 | 0.79 | 0.19 | 0.1 | 0.07 |
| TFT_v5_Base_hmF2 | MILL | 0.58 | 0.85 | 0.92 | -0.15 | -0.06 | -0.03 |
| TFT_v5_Base_hmF2 | PRUH | 0.81 | 0.76 | 0.35 | -0.07 | -0.08 | -0.25 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | 0.16 | 0.6 | 0.55 | -0.38 | -0.14 | -0.16 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | 0.18 | 0.99 | 0.88 | -0.37 | -0.0 | -0.04 |
| TFT_v5_Helio_SZA_hmF2 | JICA | 0.42 | 0.73 | 0.49 | 0.18 | 0.08 | 0.16 |
| TFT_v5_Helio_SZA_hmF2 | MILL | 0.42 | 0.57 | 0.59 | -0.23 | -0.17 | -0.16 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | 0.58 | 0.75 | 0.45 | -0.15 | -0.08 | -0.21 |
| TFT_v5_Helio_foF2 | EGLI | 0.63 | 0.54 | 0.92 | 0.15 | 0.18 | 0.03 |
| TFT_v5_Helio_foF2 | GRAH | 0.93 | 1.0 | 0.87 | -0.03 | -0.0 | 0.05 |
| TFT_v5_Helio_foF2 | JICA | 0.93 | 0.81 | 0.97 | 0.02 | -0.06 | 0.01 |
| TFT_v5_Helio_foF2 | MILL | 0.62 | 0.62 | 0.72 | 0.14 | 0.14 | 0.11 |
| TFT_v5_Helio_foF2 | PRUH | 0.91 | 0.87 | 0.93 | 0.04 | 0.05 | -0.03 |
| TFT_v5_Helio_hF2 | EGLI | 0.82 | 0.56 | 0.81 | -0.06 | -0.17 | -0.06 |
| TFT_v5_Helio_hF2 | GRAH | 0.5 | 0.41 | 0.51 | -0.19 | -0.23 | -0.19 |
| TFT_v5_Helio_hF2 | JICA | 0.64 | 0.58 | 0.88 | 0.13 | -0.15 | 0.04 |
| TFT_v5_Helio_hF2 | MILL | 0.59 | 0.88 | 0.63 | -0.15 | -0.04 | -0.15 |
| TFT_v5_Helio_hF2 | PRUH | 0.72 | 0.3 | 0.73 | -0.11 | -0.28 | -0.11 |
| TFT_v5_Helio_hmF2 | EGLI | 0.19 | 0.8 | 0.67 | -0.35 | -0.07 | -0.12 |
| TFT_v5_Helio_hmF2 | GRAH | 0.2 | 0.81 | 0.9 | -0.35 | -0.07 | -0.04 |
| TFT_v5_Helio_hmF2 | JICA | 0.36 | 0.76 | 0.96 | 0.26 | -0.09 | 0.02 |
| TFT_v5_Helio_hmF2 | MILL | 0.52 | 0.81 | 0.79 | -0.18 | -0.08 | -0.07 |
| TFT_v5_Helio_hmF2 | PRUH | 0.87 | 0.84 | 0.4 | -0.04 | -0.05 | -0.23 |

Filas con p < 0.05 en b (con signo o absoluto): 0 de 210.

## c. Pesos de selección del encoder contra Shapley por variable

| modelo | station | n | spearman | ic_lo | ic_hi | p_perm | peso_codificadores_hora_dia | peso_F107P | shapley_F107P_pct | top3_modelo | top3_datos |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | todas | 10 | 0.41 | -0.51 | 1.0 | 0.23 | 0.25 | nan | nan | historia>scaleF2>m_hF2 | historia>scaleF2>hmF2 |
| TFT_v5_Base_foF2 | EGLI | 10 | 0.47 | -0.33 | 0.96 | 0.16 | 0.21 | nan | nan | historia>scaleF2>m_scaleF2 | historia>scaleF2>hmF2 |
| TFT_v5_Base_foF2 | GRAH | 10 | 0.36 | -0.55 | 0.9 | 0.29 | 0.24 | nan | nan | historia>scaleF2>m_hF2 | historia>scaleF2>m_yF2 |
| TFT_v5_Base_foF2 | JICA | 10 | 0.48 | -0.3 | 0.96 | 0.15 | 0.31 | nan | nan | historia>scaleF2>hmF2 | historia>scaleF2>hmF2 |
| TFT_v5_Base_foF2 | MILL | 10 | 0.41 | -0.41 | 0.96 | 0.25 | 0.21 | nan | nan | historia>scaleF2>m_scaleF2 | historia>hmF2>m_hF2 |
| TFT_v5_Base_foF2 | PRUH | 10 | 0.47 | -0.32 | 0.96 | 0.18 | 0.21 | nan | nan | historia>scaleF2>m_scaleF2 | historia>scaleF2>hmF2 |
| TFT_v5_Base_hF2 | todas | 8 | 0.81 | 0.21 | 1.0 | 0.03 | 0.42 | nan | nan | historia>foF2>m_hmF2 | historia>foF2>m_hF2 |
| TFT_v5_Base_hF2 | EGLI | 8 | 0.93 | 0.41 | 1.0 | 0.0 | 0.39 | nan | nan | historia>foF2>m_hmF2 | historia>foF2>m_hmF2 |
| TFT_v5_Base_hF2 | GRAH | 8 | 0.26 | -0.58 | 1.0 | 0.54 | 0.41 | nan | nan | yF2>historia>foF2 | historia>foF2>m_hF2 |
| TFT_v5_Base_hF2 | JICA | 8 | 0.81 | 0.1 | 1.0 | 0.03 | 0.47 | nan | nan | foF2>historia>m_hF2 | historia>foF2>m_hF2 |
| TFT_v5_Base_hF2 | MILL | 8 | 0.86 | 0.38 | 1.0 | 0.01 | 0.39 | nan | nan | historia>foF2>m_hmF2 | historia>foF2>m_hF2 |
| TFT_v5_Base_hF2 | PRUH | 8 | 0.19 | -0.67 | 0.97 | 0.69 | 0.39 | nan | nan | historia>foF2>m_hmF2 | foF2>m_yF2>m_hmF2 |
| TFT_v5_Base_hmF2 | todas | 8 | 0.62 | -0.23 | 0.93 | 0.11 | 0.36 | nan | nan | foF2>historia>yF2 | historia>foF2>m_hmF2 |
| TFT_v5_Base_hmF2 | EGLI | 8 | 0.24 | -0.97 | 0.92 | 0.58 | 0.35 | nan | nan | historia>foF2>m_hF2 | historia>foF2>hF2 |
| TFT_v5_Base_hmF2 | GRAH | 8 | 0.88 | 0.38 | 1.0 | 0.01 | 0.36 | nan | nan | historia>foF2>yF2 | foF2>historia>m_foF2 |
| TFT_v5_Base_hmF2 | JICA | 8 | 0.62 | -0.28 | 0.97 | 0.1 | 0.37 | nan | nan | foF2>historia>yF2 | historia>foF2>yF2 |
| TFT_v5_Base_hmF2 | MILL | 8 | 0.21 | -0.93 | 0.92 | 0.63 | 0.35 | nan | nan | historia>foF2>m_hF2 | historia>foF2>m_foF2 |
| TFT_v5_Base_hmF2 | PRUH | 8 | 0.02 | -0.8 | 0.78 | 0.98 | 0.35 | nan | nan | historia>foF2>m_hF2 | foF2>hF2>m_yF2 |
| TFT_v5_Helio_LST_foF2 | todas | 16 | 0.62 | 0.2 | 0.84 | 0.01 | 0.04 | 0.1 | 0.18 | historia>F107P_prev>Kp_prev | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_foF2 | EGLI | 16 | 0.38 | -0.17 | 0.82 | 0.14 | 0.04 | 0.07 | 0.0 | historia>F107P_prev>Kp_prev | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_foF2 | GRAH | 16 | 0.32 | -0.19 | 0.73 | 0.2 | 0.04 | 0.08 | 0.01 | historia>F107P_prev>Kp_prev | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_foF2 | JICA | 16 | 0.63 | 0.17 | 0.88 | 0.01 | 0.04 | 0.14 | 0.42 | historia>F107P_prev>Kp_prev | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_foF2 | MILL | 16 | 0.46 | -0.06 | 0.8 | 0.07 | 0.04 | 0.07 | -0.05 | historia>F107P_prev>Kp_prev | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_foF2 | PRUH | 16 | 0.47 | -0.06 | 0.79 | 0.07 | 0.04 | 0.07 | 0.14 | historia>F107P_prev>Kp_prev | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_hmF2 | todas | 14 | 0.13 | -0.44 | 0.72 | 0.67 | 0.1 | 0.12 | 0.07 | F107P_prev>historia>m_hF2 | lst_cos>lst_sin>historia |
| TFT_v5_Helio_LST_hmF2 | EGLI | 14 | 0.2 | -0.39 | 0.77 | 0.49 | 0.09 | 0.13 | -0.13 | yF2>F107P_prev>historia | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_hmF2 | GRAH | 14 | 0.19 | -0.41 | 0.8 | 0.52 | 0.11 | 0.14 | 0.19 | F107P_prev>m_hF2>historia | lst_cos>lst_sin>historia |
| TFT_v5_Helio_LST_hmF2 | JICA | 14 | 0.21 | -0.51 | 0.71 | 0.48 | 0.11 | 0.1 | -0.0 | m_hF2>lst_sin>historia | lst_sin>historia>lst_cos |
| TFT_v5_Helio_LST_hmF2 | MILL | 14 | 0.38 | -0.18 | 0.79 | 0.19 | 0.09 | 0.13 | 0.08 | yF2>F107P_prev>historia | lst_cos>historia>lst_sin |
| TFT_v5_Helio_LST_hmF2 | PRUH | 14 | 0.14 | -0.39 | 0.66 | 0.62 | 0.09 | 0.13 | -0.11 | yF2>F107P_prev>historia | lst_cos>historia>lst_sin |
| TFT_v5_Helio_SZA_foF2 | todas | 15 | 0.62 | 0.12 | 0.95 | 0.02 | 0.17 | 0.06 | -0.06 | historia>cosSZA>Kp_prev | cosSZA>historia>scaleF2 |
| TFT_v5_Helio_SZA_foF2 | EGLI | 15 | 0.33 | -0.33 | 0.81 | 0.22 | 0.16 | 0.06 | 0.0 | historia>cosSZA>Kp_prev | cosSZA>historia>hmF2 |
| TFT_v5_Helio_SZA_foF2 | GRAH | 15 | 0.63 | 0.05 | 0.94 | 0.01 | 0.16 | 0.07 | -0.06 | historia>cosSZA>Kp_prev | cosSZA>historia>hmF2 |
| TFT_v5_Helio_SZA_foF2 | JICA | 15 | 0.32 | -0.35 | 0.82 | 0.24 | 0.2 | 0.06 | -0.09 | historia>Kp_prev>cosSZA | cosSZA>historia>scaleF2 |
| TFT_v5_Helio_SZA_foF2 | MILL | 15 | 0.55 | 0.06 | 0.91 | 0.03 | 0.16 | 0.06 | -0.02 | historia>cosSZA>Kp_prev | cosSZA>historia>Kp_prev |
| TFT_v5_Helio_SZA_foF2 | PRUH | 15 | 0.64 | 0.09 | 0.94 | 0.01 | 0.15 | 0.06 | 0.3 | historia>cosSZA>Kp_prev | cosSZA>historia>Kp_prev |
| TFT_v5_Helio_SZA_hmF2 | todas | 13 | 0.81 | 0.41 | 0.98 | 0.0 | 0.22 | 0.11 | 0.08 | historia>F107P_prev>cosSZA | cosSZA>historia>foF2 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | 13 | 0.69 | 0.26 | 0.9 | 0.02 | 0.22 | 0.12 | 0.09 | historia>F107P_prev>cosSZA | cosSZA>historia>foF2 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | 13 | 0.63 | 0.08 | 0.85 | 0.02 | 0.22 | 0.11 | 0.24 | historia>F107P_prev>cosSZA | cosSZA>historia>foF2 |
| TFT_v5_Helio_SZA_hmF2 | JICA | 13 | 0.81 | 0.37 | 0.97 | 0.0 | 0.23 | 0.11 | 0.07 | historia>F107P_prev>cosSZA | cosSZA>historia>foF2 |
| TFT_v5_Helio_SZA_hmF2 | MILL | 13 | 0.58 | 0.02 | 0.9 | 0.04 | 0.22 | 0.12 | -0.02 | historia>F107P_prev>cosSZA | cosSZA>historia>foF2 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | 13 | 0.11 | -0.54 | 0.67 | 0.74 | 0.21 | 0.12 | -0.03 | historia>F107P_prev>cosSZA | cosSZA>historia>m_hmF2 |
| TFT_v5_Helio_foF2 | todas | 14 | 0.66 | 0.14 | 0.94 | 0.01 | 0.17 | 0.13 | 0.03 | historia>F107P_prev>Kp_prev | historia>scaleF2>Kp_prev |
| TFT_v5_Helio_foF2 | EGLI | 14 | 0.67 | 0.16 | 0.92 | 0.02 | 0.13 | 0.14 | 0.08 | historia>F107P_prev>Kp_prev | historia>Kp_prev>scaleF2 |
| TFT_v5_Helio_foF2 | GRAH | 14 | 0.53 | -0.15 | 0.89 | 0.05 | 0.21 | 0.14 | 0.15 | historia>F107P_prev>Kp_prev | historia>Kp_prev>m_scaleF2 |
| TFT_v5_Helio_foF2 | JICA | 14 | 0.55 | -0.11 | 0.96 | 0.04 | 0.18 | 0.09 | 0.08 | historia>scaleF2>F107P_prev | historia>scaleF2>m_scaleF2 |
| TFT_v5_Helio_foF2 | MILL | 14 | 0.27 | -0.44 | 0.82 | 0.37 | 0.13 | 0.14 | -0.17 | historia>F107P_prev>Kp_prev | historia>Kp_prev>m_scaleF2 |
| TFT_v5_Helio_foF2 | PRUH | 14 | 0.53 | -0.04 | 0.88 | 0.06 | 0.14 | 0.14 | 0.1 | historia>F107P_prev>Kp_prev | historia>Kp_prev>F107P_prev |
| TFT_v5_Helio_hF2 | todas | 12 | 0.36 | -0.31 | 0.8 | 0.3 | 0.27 | 0.08 | 0.01 | historia>m_hmF2>F107P_prev | historia>foF2>Kp_prev |
| TFT_v5_Helio_hF2 | EGLI | 12 | 0.71 | 0.16 | 1.0 | 0.01 | 0.26 | 0.06 | 0.02 | historia>yF2>Kp_prev | historia>Kp_prev>foF2 |
| TFT_v5_Helio_hF2 | GRAH | 12 | 0.08 | -0.68 | 0.73 | 0.81 | 0.18 | 0.07 | -0.02 | historia>m_hmF2>Kp_prev | historia>Kp_prev>foF2 |
| TFT_v5_Helio_hF2 | JICA | 12 | 0.33 | -0.38 | 0.81 | 0.28 | 0.38 | 0.1 | 0.05 | historia>F107P_prev>m_hmF2 | historia>foF2>m_hmF2 |
| TFT_v5_Helio_hF2 | MILL | 12 | 0.52 | -0.12 | 0.91 | 0.09 | 0.26 | 0.06 | -0.0 | historia>Kp_prev>foF2 | historia>foF2>Kp_prev |
| TFT_v5_Helio_hF2 | PRUH | 12 | -0.13 | -0.77 | 0.58 | 0.7 | 0.25 | 0.06 | 0.01 | historia>yF2>Kp_prev | historia>m_hF2>m_hmF2 |
| TFT_v5_Helio_hmF2 | todas | 12 | 0.43 | -0.16 | 0.86 | 0.16 | 0.22 | 0.09 | 0.09 | historia>yF2>F107P_prev | historia>foF2>Kp_prev |
| TFT_v5_Helio_hmF2 | EGLI | 12 | 0.62 | 0.04 | 0.89 | 0.04 | 0.2 | 0.08 | 0.01 | yF2>historia>F107P_prev | historia>foF2>Kp_prev |
| TFT_v5_Helio_hmF2 | GRAH | 12 | 0.42 | -0.19 | 0.87 | 0.17 | 0.23 | 0.1 | 0.24 | historia>m_hF2>F107P_prev | historia>Kp_prev>foF2 |
| TFT_v5_Helio_hmF2 | JICA | 12 | 0.24 | -0.54 | 0.83 | 0.47 | 0.24 | 0.09 | 0.09 | historia>F107P_prev>m_hF2 | historia>foF2>hF2 |
| TFT_v5_Helio_hmF2 | MILL | 12 | 0.56 | -0.09 | 0.9 | 0.06 | 0.2 | 0.08 | -0.04 | yF2>historia>F107P_prev | historia>foF2>Kp_prev |
| TFT_v5_Helio_hmF2 | PRUH | 12 | -0.26 | -0.81 | 0.45 | 0.41 | 0.2 | 0.08 | 0.04 | yF2>historia>F107P_prev | historia>m_foF2>hF2 |

## d. Selección y Shapley contra Granger (F) y entropía de transferencia, 5 estaciones agrupadas

| modelo | medida_modelo | medida_datos | n | spearman | ic_lo | ic_hi | p_perm |
|---|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 20 | 0.72 | 0.52 | 0.88 | 0.0 |
| TFT_v5_Base_foF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 20 | 0.64 | 0.32 | 0.88 | 0.01 |
| TFT_v5_Base_foF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 20 | 0.72 | 0.64 | 0.8 | 0.0 |
| TFT_v5_Base_foF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 20 | 0.76 | 0.68 | 0.8 | 0.0 |
| TFT_v5_Base_hF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 15 | -0.3 | -0.5 | 0.1 | 0.4 |
| TFT_v5_Base_hF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 15 | 0.1 | -0.3 | 0.5 | 0.88 |
| TFT_v5_Base_hF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 15 | 0.6 | 0.5 | 0.8 | 0.07 |
| TFT_v5_Base_hF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 15 | 0.8 | 0.6 | 1.0 | 0.02 |
| TFT_v5_Base_hmF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 15 | 0.9 | 0.7 | 1.0 | 0.0 |
| TFT_v5_Base_hmF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 15 | 0.9 | 0.7 | 1.0 | 0.0 |
| TFT_v5_Base_hmF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 15 | 0.6 | 0.5 | 0.8 | 0.07 |
| TFT_v5_Base_hmF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 15 | 0.6 | 0.5 | 0.8 | 0.09 |
| TFT_v5_Helio_LST_foF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 40 | -0.39 | -0.58 | -0.06 | 0.01 |
| TFT_v5_Helio_LST_foF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 40 | -0.46 | -0.6 | -0.25 | 0.01 |
| TFT_v5_Helio_LST_foF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 40 | 0.04 | -0.26 | 0.3 | 0.79 |
| TFT_v5_Helio_LST_foF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 40 | -0.03 | -0.33 | 0.26 | 0.85 |
| TFT_v5_Helio_LST_foF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | 0.36 | 0.2 | 0.6 | 0.19 |
| TFT_v5_Helio_LST_foF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | 0.12 | -0.16 | 0.32 | 0.72 |
| TFT_v5_Helio_LST_foF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | -0.04 | -0.6 | 0.4 | 0.96 |
| TFT_v5_Helio_LST_foF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | -0.12 | -0.56 | 0.36 | 0.71 |
| TFT_v5_Helio_LST_hmF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 35 | -0.01 | -0.22 | 0.24 | 0.96 |
| TFT_v5_Helio_LST_hmF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 35 | 0.04 | -0.09 | 0.15 | 0.87 |
| TFT_v5_Helio_LST_hmF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 35 | 0.23 | -0.36 | 0.69 | 0.25 |
| TFT_v5_Helio_LST_hmF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 35 | 0.29 | -0.29 | 0.76 | 0.12 |
| TFT_v5_Helio_LST_hmF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | -0.08 | -0.32 | 0.16 | 0.82 |
| TFT_v5_Helio_LST_hmF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | -0.08 | -0.32 | 0.16 | 0.82 |
| TFT_v5_Helio_LST_hmF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | 0.16 | -0.36 | 0.64 | 0.61 |
| TFT_v5_Helio_LST_hmF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | 0.32 | 0.0 | 0.64 | 0.27 |
| TFT_v5_Helio_SZA_foF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 40 | -0.2 | -0.3 | -0.11 | 0.23 |
| TFT_v5_Helio_SZA_foF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 40 | -0.31 | -0.4 | -0.21 | 0.06 |
| TFT_v5_Helio_SZA_foF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 40 | 0.18 | 0.0 | 0.33 | 0.29 |
| TFT_v5_Helio_SZA_foF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 40 | 0.22 | 0.1 | 0.33 | 0.23 |
| TFT_v5_Helio_SZA_foF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | -0.04 | -0.2 | 0.2 | 0.96 |
| TFT_v5_Helio_SZA_foF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | -0.28 | -0.36 | -0.2 | 0.33 |
| TFT_v5_Helio_SZA_foF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | -0.32 | -0.68 | -0.04 | 0.26 |
| TFT_v5_Helio_SZA_foF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | -0.28 | -0.56 | -0.04 | 0.32 |
| TFT_v5_Helio_SZA_hmF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 35 | 0.16 | 0.05 | 0.26 | 0.41 |
| TFT_v5_Helio_SZA_hmF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 35 | 0.17 | 0.08 | 0.26 | 0.34 |
| TFT_v5_Helio_SZA_hmF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 35 | 0.04 | -0.34 | 0.32 | 0.81 |
| TFT_v5_Helio_SZA_hmF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 35 | 0.12 | -0.26 | 0.41 | 0.54 |
| TFT_v5_Helio_SZA_hmF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | 0.32 | 0.24 | 0.4 | 0.28 |
| TFT_v5_Helio_SZA_hmF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | 0.32 | 0.24 | 0.4 | 0.26 |
| TFT_v5_Helio_SZA_hmF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | -0.16 | -0.68 | 0.4 | 0.59 |
| TFT_v5_Helio_SZA_hmF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | -0.08 | -0.6 | 0.4 | 0.82 |
| TFT_v5_Helio_foF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 40 | -0.43 | -0.56 | -0.27 | 0.01 |
| TFT_v5_Helio_foF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 40 | -0.53 | -0.63 | -0.43 | 0.0 |
| TFT_v5_Helio_foF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 40 | -0.15 | -0.48 | 0.17 | 0.4 |
| TFT_v5_Helio_foF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 40 | -0.2 | -0.51 | 0.16 | 0.24 |
| TFT_v5_Helio_foF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | -0.16 | -0.4 | 0.16 | 0.58 |
| TFT_v5_Helio_foF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | -0.44 | -0.64 | -0.28 | 0.1 |
| TFT_v5_Helio_foF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | 0.32 | 0.04 | 0.52 | 0.26 |
| TFT_v5_Helio_foF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | 0.08 | -0.24 | 0.4 | 0.81 |
| TFT_v5_Helio_hF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 35 | -0.15 | -0.51 | 0.16 | 0.45 |
| TFT_v5_Helio_hF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 35 | -0.08 | -0.44 | 0.24 | 0.7 |
| TFT_v5_Helio_hF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 35 | 0.31 | 0.05 | 0.51 | 0.08 |
| TFT_v5_Helio_hF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 35 | 0.36 | 0.06 | 0.61 | 0.05 |
| TFT_v5_Helio_hF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | 0.04 | -0.44 | 0.4 | 0.94 |
| TFT_v5_Helio_hF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | 0.08 | -0.24 | 0.4 | 0.83 |
| TFT_v5_Helio_hF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | 0.16 | -0.16 | 0.4 | 0.6 |
| TFT_v5_Helio_hF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | 0.24 | -0.16 | 0.56 | 0.39 |
| TFT_v5_Helio_hmF2 | peso_seleccion_encoder | granger_F_todas_las_entradas | 35 | 0.21 | 0.13 | 0.31 | 0.24 |
| TFT_v5_Helio_hmF2 | peso_seleccion_encoder | te_nats_todas_las_entradas | 35 | 0.26 | 0.11 | 0.39 | 0.19 |
| TFT_v5_Helio_hmF2 | shapley_delta_MAE_pct | granger_F_todas_las_entradas | 35 | 0.16 | -0.3 | 0.58 | 0.39 |
| TFT_v5_Helio_hmF2 | shapley_delta_MAE_pct | te_nats_todas_las_entradas | 35 | 0.16 | -0.34 | 0.6 | 0.38 |
| TFT_v5_Helio_hmF2 | peso_seleccion_encoder | granger_F_solo_forzantes | 20 | 0.32 | 0.24 | 0.4 | 0.27 |
| TFT_v5_Helio_hmF2 | peso_seleccion_encoder | te_nats_solo_forzantes | 20 | 0.32 | 0.24 | 0.4 | 0.25 |
| TFT_v5_Helio_hmF2 | shapley_delta_MAE_pct | granger_F_solo_forzantes | 20 | 0.16 | -0.28 | 0.6 | 0.61 |
| TFT_v5_Helio_hmF2 | shapley_delta_MAE_pct | te_nats_solo_forzantes | 20 | 0.0 | -0.28 | 0.44 | 1.0 |

## e. Riesgo-cobertura en v5 (ventanas bloques)

| modelo | station | medida_modelo | n | spearman | ic_lo | ic_hi | p_perm | orden | MAE_sin_filtro | MAE_50pct_retenido | reduccion_50pct | reduccion_50pct_lo | reduccion_50pct_hi | reduccion_80pct | reduccion_50pct_oraculo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | todas | entropia_ventana | 1500 | -0.13 | -0.18 | -0.08 | 0.0 | descendente | 1.0 | 0.94 | 5.97 | 2.63 | 8.86 | 0.83 | 41.87 |
| TFT_v5_Base_foF2 | todas | masa_0_6h_ventana | 1500 | -0.03 | -0.08 | 0.02 | 0.16 | descendente | 1.0 | 0.97 | 2.58 | -0.39 | 5.66 | 1.59 | 41.87 |
| TFT_v5_Base_foF2 | todas | centro_masa_h_ventana | 1500 | -0.06 | -0.12 | -0.01 | 0.01 | descendente | 1.0 | 0.99 | 1.34 | -1.64 | 4.68 | 2.82 | 41.87 |
| TFT_v5_Base_foF2 | todas | masa_decoder_ventana | 1500 | -0.06 | -0.11 | -0.01 | 0.03 | descendente | 1.0 | 0.99 | 0.64 | -2.24 | 3.72 | 0.63 | 41.87 |
| TFT_v5_Base_foF2 | EGLI | entropia_ventana | 300 | -0.2 | -0.3 | -0.08 | 0.0 | descendente | 0.55 | 0.52 | 6.68 | 2.08 | 13.21 | 2.67 | 34.02 |
| TFT_v5_Base_foF2 | EGLI | masa_0_6h_ventana | 300 | 0.01 | -0.12 | 0.13 | 0.84 | ascendente | 0.55 | 0.55 | 0.26 | -4.55 | 5.96 | -1.11 | 34.02 |
| TFT_v5_Base_foF2 | EGLI | centro_masa_h_ventana | 300 | 0.02 | -0.11 | 0.14 | 0.76 | ascendente | 0.55 | 0.55 | -0.33 | -6.08 | 5.14 | 0.55 | 34.02 |
| TFT_v5_Base_foF2 | EGLI | masa_decoder_ventana | 300 | -0.05 | -0.19 | 0.07 | 0.34 | descendente | 0.55 | 0.53 | 4.67 | -0.67 | 9.85 | 0.59 | 34.02 |
| TFT_v5_Base_foF2 | GRAH | entropia_ventana | 300 | -0.22 | -0.33 | -0.11 | 0.0 | descendente | 0.43 | 0.38 | 13.28 | 5.33 | 20.92 | 2.02 | 44.71 |
| TFT_v5_Base_foF2 | GRAH | masa_0_6h_ventana | 300 | -0.01 | -0.12 | 0.11 | 0.93 | descendente | 0.43 | 0.43 | 0.19 | -7.9 | 10.73 | -0.33 | 44.71 |
| TFT_v5_Base_foF2 | GRAH | centro_masa_h_ventana | 300 | -0.24 | -0.34 | -0.12 | 0.0 | descendente | 0.43 | 0.39 | 10.32 | 0.49 | 17.35 | 5.16 | 44.71 |
| TFT_v5_Base_foF2 | GRAH | masa_decoder_ventana | 300 | 0.13 | 0.01 | 0.24 | 0.02 | ascendente | 0.43 | 0.41 | 5.8 | -4.19 | 13.9 | 10.54 | 44.71 |
| TFT_v5_Base_foF2 | JICA | entropia_ventana | 300 | 0.01 | -0.11 | 0.14 | 0.85 | ascendente | 0.67 | 0.66 | 1.87 | -4.5 | 9.14 | 1.19 | 42.72 |
| TFT_v5_Base_foF2 | JICA | masa_0_6h_ventana | 300 | 0.12 | -0.0 | 0.24 | 0.03 | ascendente | 0.67 | 0.63 | 6.24 | -2.92 | 11.31 | 2.87 | 42.72 |
| TFT_v5_Base_foF2 | JICA | centro_masa_h_ventana | 300 | -0.18 | -0.29 | -0.06 | 0.0 | descendente | 0.67 | 0.61 | 9.84 | 3.66 | 16.37 | 2.67 | 42.72 |
| TFT_v5_Base_foF2 | JICA | masa_decoder_ventana | 300 | 0.01 | -0.1 | 0.13 | 0.81 | ascendente | 0.67 | 0.66 | 1.54 | -5.48 | 9.37 | -0.08 | 42.72 |
| TFT_v5_Base_foF2 | MILL | entropia_ventana | 300 | -0.19 | -0.31 | -0.08 | 0.0 | descendente | 0.41 | 0.38 | 7.2 | 1.18 | 13.09 | 3.85 | 38.23 |
| TFT_v5_Base_foF2 | MILL | masa_0_6h_ventana | 300 | -0.17 | -0.29 | -0.04 | 0.0 | descendente | 0.41 | 0.38 | 8.1 | 1.88 | 14.27 | 3.16 | 38.23 |
| TFT_v5_Base_foF2 | MILL | centro_masa_h_ventana | 300 | 0.05 | -0.06 | 0.16 | 0.38 | ascendente | 0.41 | 0.41 | 2.08 | -4.46 | 7.49 | 3.54 | 38.23 |
| TFT_v5_Base_foF2 | MILL | masa_decoder_ventana | 300 | -0.19 | -0.3 | -0.08 | 0.0 | descendente | 0.41 | 0.39 | 6.77 | 1.51 | 13.08 | 2.73 | 38.23 |
| TFT_v5_Base_foF2 | PRUH | entropia_ventana | 300 | -0.31 | -0.41 | -0.2 | 0.0 | descendente | 1.34 | 1.15 | 14.43 | 5.67 | 24.02 | 1.7 | 48.95 |
| TFT_v5_Base_foF2 | PRUH | masa_0_6h_ventana | 300 | -0.11 | -0.23 | 0.01 | 0.06 | descendente | 1.34 | 1.21 | 10.0 | 2.89 | 17.67 | 8.03 | 48.95 |
| TFT_v5_Base_foF2 | PRUH | centro_masa_h_ventana | 300 | 0.07 | -0.05 | 0.18 | 0.24 | ascendente | 1.34 | 1.28 | 4.92 | -2.93 | 12.44 | 6.06 | 48.95 |
| TFT_v5_Base_foF2 | PRUH | masa_decoder_ventana | 300 | 0.03 | -0.06 | 0.12 | 0.58 | ascendente | 1.34 | 1.25 | 6.93 | -0.9 | 15.97 | -0.21 | 48.95 |
| TFT_v5_Base_hF2 | todas | entropia_ventana | 1500 | -0.22 | -0.27 | -0.17 | 0.0 | descendente | 1.0 | 0.87 | 12.89 | 9.66 | 15.7 | 8.68 | 43.03 |
| TFT_v5_Base_hF2 | todas | masa_0_6h_ventana | 1500 | 0.07 | 0.01 | 0.12 | 0.01 | ascendente | 1.0 | 0.96 | 3.57 | 0.44 | 6.96 | 2.96 | 43.03 |
| TFT_v5_Base_hF2 | todas | centro_masa_h_ventana | 1500 | -0.11 | -0.16 | -0.06 | 0.0 | descendente | 1.0 | 0.95 | 4.86 | 1.56 | 7.9 | 3.76 | 43.03 |
| TFT_v5_Base_hF2 | todas | masa_decoder_ventana | 1500 | 0.07 | 0.01 | 0.12 | 0.01 | ascendente | 1.0 | 0.96 | 3.75 | 0.21 | 7.16 | 5.94 | 43.03 |
| TFT_v5_Base_hF2 | EGLI | entropia_ventana | 300 | -0.07 | -0.18 | 0.05 | 0.22 | descendente | 21.99 | 20.96 | 4.71 | -0.76 | 11.67 | 3.66 | 36.61 |
| TFT_v5_Base_hF2 | EGLI | masa_0_6h_ventana | 300 | 0.04 | -0.09 | 0.16 | 0.48 | ascendente | 21.99 | 21.89 | 0.48 | -5.59 | 7.23 | 0.89 | 36.61 |
| TFT_v5_Base_hF2 | EGLI | centro_masa_h_ventana | 300 | -0.03 | -0.15 | 0.09 | 0.67 | descendente | 21.99 | 20.92 | 4.9 | -2.12 | 11.29 | 1.36 | 36.61 |
| TFT_v5_Base_hF2 | EGLI | masa_decoder_ventana | 300 | 0.0 | -0.11 | 0.12 | 0.96 | ascendente | 21.99 | 21.84 | 0.7 | -5.27 | 8.23 | 6.18 | 36.61 |
| TFT_v5_Base_hF2 | GRAH | entropia_ventana | 300 | -0.18 | -0.29 | -0.07 | 0.0 | descendente | 19.95 | 17.44 | 12.61 | 5.89 | 19.83 | 8.33 | 38.39 |
| TFT_v5_Base_hF2 | GRAH | masa_0_6h_ventana | 300 | -0.05 | -0.17 | 0.07 | 0.34 | descendente | 19.95 | 19.41 | 2.75 | -3.81 | 10.28 | 4.56 | 38.39 |
| TFT_v5_Base_hF2 | GRAH | centro_masa_h_ventana | 300 | 0.13 | 0.02 | 0.25 | 0.01 | ascendente | 19.95 | 18.41 | 7.72 | 0.37 | 14.4 | 2.37 | 38.39 |
| TFT_v5_Base_hF2 | GRAH | masa_decoder_ventana | 300 | 0.11 | -0.01 | 0.23 | 0.05 | ascendente | 19.95 | 19.54 | 2.07 | -4.0 | 9.94 | 3.43 | 38.39 |
| TFT_v5_Base_hF2 | JICA | entropia_ventana | 300 | -0.33 | -0.44 | -0.22 | 0.0 | descendente | 25.28 | 20.34 | 19.56 | 13.16 | 27.42 | 9.48 | 47.92 |
| TFT_v5_Base_hF2 | JICA | masa_0_6h_ventana | 300 | -0.07 | -0.18 | 0.03 | 0.21 | descendente | 25.28 | 24.7 | 2.28 | -6.08 | 10.48 | 3.98 | 47.92 |
| TFT_v5_Base_hF2 | JICA | centro_masa_h_ventana | 300 | -0.11 | -0.22 | 0.0 | 0.06 | descendente | 25.28 | 24.7 | 2.32 | -5.21 | 10.78 | 4.38 | 47.92 |
| TFT_v5_Base_hF2 | JICA | masa_decoder_ventana | 300 | 0.11 | -0.0 | 0.23 | 0.05 | ascendente | 25.28 | 23.47 | 7.15 | -0.12 | 15.45 | 6.03 | 47.92 |
| TFT_v5_Base_hF2 | MILL | entropia_ventana | 300 | -0.35 | -0.44 | -0.24 | 0.0 | descendente | 20.37 | 16.97 | 16.68 | 9.19 | 23.08 | 10.06 | 43.85 |
| TFT_v5_Base_hF2 | MILL | masa_0_6h_ventana | 300 | 0.02 | -0.11 | 0.15 | 0.69 | ascendente | 20.37 | 20.0 | 1.79 | -6.08 | 9.19 | 3.34 | 43.85 |
| TFT_v5_Base_hF2 | MILL | centro_masa_h_ventana | 300 | -0.18 | -0.3 | -0.07 | 0.0 | descendente | 20.37 | 17.85 | 12.33 | 4.73 | 19.47 | 7.74 | 43.85 |
| TFT_v5_Base_hF2 | MILL | masa_decoder_ventana | 300 | 0.17 | 0.05 | 0.28 | 0.0 | ascendente | 20.37 | 18.03 | 11.46 | 3.7 | 19.04 | 9.18 | 43.85 |
| TFT_v5_Base_hF2 | PRUH | entropia_ventana | 300 | -0.23 | -0.34 | -0.12 | 0.0 | descendente | 35.1 | 30.64 | 12.7 | 3.6 | 19.27 | 9.15 | 48.03 |
| TFT_v5_Base_hF2 | PRUH | masa_0_6h_ventana | 300 | 0.38 | 0.28 | 0.48 | 0.0 | ascendente | 35.1 | 27.94 | 20.39 | 13.14 | 28.03 | 10.55 | 48.03 |
| TFT_v5_Base_hF2 | PRUH | centro_masa_h_ventana | 300 | -0.31 | -0.4 | -0.21 | 0.0 | descendente | 35.1 | 29.27 | 16.6 | 7.9 | 22.59 | 7.67 | 48.03 |
| TFT_v5_Base_hF2 | PRUH | masa_decoder_ventana | 300 | -0.05 | -0.18 | 0.07 | 0.34 | descendente | 35.1 | 32.94 | 6.14 | -1.87 | 14.32 | 4.52 | 48.03 |
| TFT_v5_Base_hmF2 | todas | entropia_ventana | 1500 | 0.1 | 0.04 | 0.15 | 0.0 | ascendente | 1.0 | 0.97 | 2.68 | -0.0 | 5.06 | 3.12 | 35.48 |
| TFT_v5_Base_hmF2 | todas | masa_0_6h_ventana | 1500 | 0.13 | 0.08 | 0.19 | 0.0 | ascendente | 1.0 | 0.95 | 5.2 | 2.63 | 7.81 | 1.37 | 35.48 |
| TFT_v5_Base_hmF2 | todas | centro_masa_h_ventana | 1500 | -0.18 | -0.23 | -0.12 | 0.0 | descendente | 1.0 | 0.94 | 6.1 | 3.77 | 9.45 | 2.22 | 35.48 |
| TFT_v5_Base_hmF2 | todas | masa_decoder_ventana | 1500 | 0.09 | 0.03 | 0.14 | 0.0 | ascendente | 1.0 | 0.95 | 4.78 | 2.22 | 7.31 | 0.59 | 35.48 |
| TFT_v5_Base_hmF2 | EGLI | entropia_ventana | 300 | 0.14 | 0.01 | 0.25 | 0.02 | ascendente | 20.54 | 19.82 | 3.47 | -2.58 | 8.41 | 1.63 | 32.08 |
| TFT_v5_Base_hmF2 | EGLI | masa_0_6h_ventana | 300 | 0.23 | 0.1 | 0.35 | 0.0 | ascendente | 20.54 | 18.67 | 9.11 | 4.14 | 13.9 | 2.56 | 32.08 |
| TFT_v5_Base_hmF2 | EGLI | centro_masa_h_ventana | 300 | -0.31 | -0.41 | -0.2 | 0.0 | descendente | 20.54 | 18.26 | 11.06 | 6.22 | 15.8 | 2.97 | 32.08 |
| TFT_v5_Base_hmF2 | EGLI | masa_decoder_ventana | 300 | -0.08 | -0.2 | 0.05 | 0.16 | descendente | 20.54 | 19.44 | 5.34 | 0.36 | 10.25 | 0.49 | 32.08 |
| TFT_v5_Base_hmF2 | GRAH | entropia_ventana | 300 | 0.17 | 0.06 | 0.28 | 0.0 | ascendente | 14.67 | 13.85 | 5.62 | -0.07 | 10.47 | 0.91 | 31.84 |
| TFT_v5_Base_hmF2 | GRAH | masa_0_6h_ventana | 300 | 0.14 | 0.03 | 0.26 | 0.02 | ascendente | 14.67 | 14.51 | 1.08 | -3.93 | 6.84 | 2.05 | 31.84 |
| TFT_v5_Base_hmF2 | GRAH | centro_masa_h_ventana | 300 | -0.23 | -0.35 | -0.11 | 0.0 | descendente | 14.67 | 13.69 | 6.66 | 1.22 | 12.14 | 3.01 | 31.84 |
| TFT_v5_Base_hmF2 | GRAH | masa_decoder_ventana | 300 | 0.26 | 0.14 | 0.38 | 0.0 | ascendente | 14.67 | 13.2 | 10.01 | 4.37 | 15.14 | 2.92 | 31.84 |
| TFT_v5_Base_hmF2 | JICA | entropia_ventana | 300 | -0.3 | -0.4 | -0.19 | 0.0 | descendente | 24.87 | 21.92 | 11.88 | 4.95 | 17.79 | 4.64 | 35.7 |
| TFT_v5_Base_hmF2 | JICA | masa_0_6h_ventana | 300 | 0.04 | -0.09 | 0.15 | 0.51 | ascendente | 24.87 | 23.71 | 4.68 | -1.87 | 12.03 | -0.89 | 35.7 |
| TFT_v5_Base_hmF2 | JICA | centro_masa_h_ventana | 300 | 0.0 | -0.11 | 0.14 | 0.94 | ascendente | 24.87 | 25.59 | -2.89 | -9.44 | 3.89 | 0.66 | 35.7 |
| TFT_v5_Base_hmF2 | JICA | masa_decoder_ventana | 300 | -0.17 | -0.27 | -0.06 | 0.0 | descendente | 24.87 | 23.77 | 4.44 | -2.12 | 11.08 | 2.85 | 35.7 |
| TFT_v5_Base_hmF2 | MILL | entropia_ventana | 300 | -0.11 | -0.22 | 0.0 | 0.07 | descendente | 16.89 | 15.85 | 6.17 | -0.19 | 12.65 | 2.62 | 33.97 |
| TFT_v5_Base_hmF2 | MILL | masa_0_6h_ventana | 300 | 0.07 | -0.05 | 0.18 | 0.26 | ascendente | 16.89 | 16.93 | -0.22 | -6.13 | 5.64 | 0.85 | 33.97 |
| TFT_v5_Base_hmF2 | MILL | centro_masa_h_ventana | 300 | -0.12 | -0.24 | -0.0 | 0.04 | descendente | 16.89 | 16.56 | 1.93 | -4.18 | 9.19 | 2.28 | 33.97 |
| TFT_v5_Base_hmF2 | MILL | masa_decoder_ventana | 300 | 0.11 | -0.02 | 0.23 | 0.06 | ascendente | 16.89 | 16.01 | 5.23 | -1.31 | 11.18 | 3.95 | 33.97 |
| TFT_v5_Base_hmF2 | PRUH | entropia_ventana | 300 | 0.38 | 0.28 | 0.49 | 0.0 | ascendente | 34.99 | 28.68 | 18.02 | 12.4 | 24.06 | 11.55 | 43.16 |
| TFT_v5_Base_hmF2 | PRUH | masa_0_6h_ventana | 300 | 0.19 | 0.07 | 0.3 | 0.0 | ascendente | 34.99 | 32.78 | 6.32 | 0.28 | 12.24 | 1.67 | 43.16 |
| TFT_v5_Base_hmF2 | PRUH | centro_masa_h_ventana | 300 | -0.26 | -0.37 | -0.15 | 0.0 | descendente | 34.99 | 31.32 | 10.47 | 4.45 | 16.48 | 0.54 | 43.16 |
| TFT_v5_Base_hmF2 | PRUH | masa_decoder_ventana | 300 | 0.31 | 0.18 | 0.42 | 0.0 | ascendente | 34.99 | 29.46 | 15.79 | 10.21 | 22.1 | 2.11 | 43.16 |
| TFT_v5_Helio_LST_foF2 | todas | entropia_ventana | 1500 | 0.08 | 0.03 | 0.13 | 0.0 | ascendente | 1.0 | 0.96 | 4.07 | 0.81 | 7.06 | 1.37 | 40.65 |
| TFT_v5_Helio_LST_foF2 | todas | masa_0_6h_ventana | 1500 | -0.01 | -0.05 | 0.04 | 0.78 | descendente | 1.0 | 1.0 | -0.17 | -2.5 | 3.33 | -0.12 | 40.65 |
| TFT_v5_Helio_LST_foF2 | todas | centro_masa_h_ventana | 1500 | -0.11 | -0.16 | -0.06 | 0.0 | descendente | 1.0 | 0.95 | 5.41 | 2.91 | 8.25 | 3.1 | 40.65 |
| TFT_v5_Helio_LST_foF2 | todas | masa_decoder_ventana | 1500 | 0.05 | 0.0 | 0.1 | 0.06 | ascendente | 1.0 | 0.98 | 2.21 | -0.85 | 5.37 | 0.99 | 40.65 |
| TFT_v5_Helio_LST_foF2 | EGLI | entropia_ventana | 300 | 0.12 | -0.01 | 0.23 | 0.05 | ascendente | 0.54 | 0.52 | 3.89 | -2.36 | 9.96 | -0.3 | 37.18 |
| TFT_v5_Helio_LST_foF2 | EGLI | masa_0_6h_ventana | 300 | -0.1 | -0.21 | 0.02 | 0.09 | descendente | 0.54 | 0.51 | 5.69 | 0.16 | 12.84 | 0.69 | 37.18 |
| TFT_v5_Helio_LST_foF2 | EGLI | centro_masa_h_ventana | 300 | -0.07 | -0.17 | 0.04 | 0.25 | descendente | 0.54 | 0.55 | -0.78 | -6.78 | 4.39 | 1.24 | 37.18 |
| TFT_v5_Helio_LST_foF2 | EGLI | masa_decoder_ventana | 300 | -0.02 | -0.15 | 0.1 | 0.68 | descendente | 0.54 | 0.55 | -1.21 | -7.94 | 4.03 | 0.04 | 37.18 |
| TFT_v5_Helio_LST_foF2 | GRAH | entropia_ventana | 300 | 0.14 | 0.02 | 0.26 | 0.02 | ascendente | 0.42 | 0.38 | 9.27 | 2.11 | 17.47 | 0.94 | 43.34 |
| TFT_v5_Helio_LST_foF2 | GRAH | masa_0_6h_ventana | 300 | -0.08 | -0.2 | 0.05 | 0.15 | descendente | 0.42 | 0.42 | -0.56 | -7.92 | 8.36 | 0.45 | 43.34 |
| TFT_v5_Helio_LST_foF2 | GRAH | centro_masa_h_ventana | 300 | -0.29 | -0.39 | -0.18 | 0.0 | descendente | 0.42 | 0.36 | 13.61 | 5.42 | 20.75 | 6.5 | 43.34 |
| TFT_v5_Helio_LST_foF2 | GRAH | masa_decoder_ventana | 300 | 0.19 | 0.07 | 0.3 | 0.0 | ascendente | 0.42 | 0.38 | 8.27 | 0.41 | 17.84 | 4.69 | 43.34 |
| TFT_v5_Helio_LST_foF2 | JICA | entropia_ventana | 300 | 0.17 | 0.05 | 0.28 | 0.0 | ascendente | 0.7 | 0.66 | 5.28 | -1.62 | 11.49 | 3.17 | 44.62 |
| TFT_v5_Helio_LST_foF2 | JICA | masa_0_6h_ventana | 300 | 0.16 | 0.06 | 0.27 | 0.0 | ascendente | 0.7 | 0.64 | 7.65 | 0.72 | 13.58 | 1.67 | 44.62 |
| TFT_v5_Helio_LST_foF2 | JICA | centro_masa_h_ventana | 300 | -0.11 | -0.22 | -0.01 | 0.06 | descendente | 0.7 | 0.67 | 3.61 | -3.2 | 10.17 | -0.22 | 44.62 |
| TFT_v5_Helio_LST_foF2 | JICA | masa_decoder_ventana | 300 | -0.03 | -0.15 | 0.08 | 0.6 | descendente | 0.7 | 0.67 | 3.77 | -3.99 | 10.5 | -3.0 | 44.62 |
| TFT_v5_Helio_LST_foF2 | MILL | entropia_ventana | 300 | -0.1 | -0.21 | 0.02 | 0.1 | descendente | 0.41 | 0.39 | 5.11 | -1.11 | 10.36 | 2.56 | 35.94 |
| TFT_v5_Helio_LST_foF2 | MILL | masa_0_6h_ventana | 300 | 0.02 | -0.1 | 0.13 | 0.76 | ascendente | 0.41 | 0.41 | -1.42 | -6.46 | 4.84 | 1.32 | 35.94 |
| TFT_v5_Helio_LST_foF2 | MILL | centro_masa_h_ventana | 300 | -0.0 | -0.12 | 0.12 | 1.0 | descendente | 0.41 | 0.42 | -2.86 | -7.46 | 3.72 | 1.58 | 35.94 |
| TFT_v5_Helio_LST_foF2 | MILL | masa_decoder_ventana | 300 | 0.11 | -0.0 | 0.23 | 0.05 | ascendente | 0.41 | 0.38 | 6.49 | 0.43 | 11.7 | 3.1 | 35.94 |
| TFT_v5_Helio_LST_foF2 | PRUH | entropia_ventana | 300 | 0.08 | -0.04 | 0.2 | 0.15 | ascendente | 0.47 | 0.45 | 5.98 | -0.6 | 13.04 | 2.13 | 41.07 |
| TFT_v5_Helio_LST_foF2 | PRUH | masa_0_6h_ventana | 300 | -0.1 | -0.21 | 0.03 | 0.1 | descendente | 0.47 | 0.46 | 2.23 | -4.35 | 7.75 | 1.42 | 41.07 |
| TFT_v5_Helio_LST_foF2 | PRUH | centro_masa_h_ventana | 300 | -0.23 | -0.34 | -0.12 | 0.0 | descendente | 0.47 | 0.42 | 12.12 | 5.6 | 17.98 | 5.04 | 41.07 |
| TFT_v5_Helio_LST_foF2 | PRUH | masa_decoder_ventana | 300 | -0.03 | -0.13 | 0.08 | 0.63 | descendente | 0.47 | 0.48 | -1.73 | -7.77 | 4.52 | 0.42 | 41.07 |
| TFT_v5_Helio_LST_hF2 | todas | entropia_ventana | 1500 | -0.17 | -0.22 | -0.12 | 0.0 | descendente | 1.0 | 0.88 | 11.94 | 8.27 | 15.0 | 6.88 | 42.56 |
| TFT_v5_Helio_LST_hF2 | todas | masa_0_6h_ventana | 1500 | 0.02 | -0.03 | 0.07 | 0.51 | ascendente | 1.0 | 1.02 | -2.34 | -5.84 | 0.77 | 0.35 | 42.56 |
| TFT_v5_Helio_LST_hF2 | todas | centro_masa_h_ventana | 1500 | -0.06 | -0.11 | -0.01 | 0.02 | descendente | 1.0 | 0.98 | 2.06 | -1.24 | 5.24 | 3.08 | 42.56 |
| TFT_v5_Helio_LST_hF2 | todas | masa_decoder_ventana | 1500 | 0.02 | -0.03 | 0.07 | 0.46 | ascendente | 1.0 | 0.99 | 0.58 | -3.25 | 3.83 | 0.94 | 42.56 |
| TFT_v5_Helio_LST_hF2 | EGLI | entropia_ventana | 300 | -0.07 | -0.18 | 0.06 | 0.25 | descendente | 20.94 | 18.82 | 10.11 | 3.05 | 16.86 | 6.51 | 37.16 |
| TFT_v5_Helio_LST_hF2 | EGLI | masa_0_6h_ventana | 300 | 0.01 | -0.1 | 0.14 | 0.8 | ascendente | 20.94 | 21.69 | -3.56 | -10.74 | 2.98 | -0.3 | 37.16 |
| TFT_v5_Helio_LST_hF2 | EGLI | centro_masa_h_ventana | 300 | -0.02 | -0.15 | 0.1 | 0.79 | descendente | 20.94 | 20.76 | 0.88 | -5.94 | 8.65 | 2.84 | 37.16 |
| TFT_v5_Helio_LST_hF2 | EGLI | masa_decoder_ventana | 300 | -0.06 | -0.17 | 0.06 | 0.29 | descendente | 20.94 | 20.95 | -0.06 | -6.82 | 6.82 | 3.73 | 37.16 |
| TFT_v5_Helio_LST_hF2 | GRAH | entropia_ventana | 300 | -0.27 | -0.38 | -0.16 | 0.0 | descendente | 20.16 | 17.3 | 14.2 | 8.69 | 21.07 | 11.45 | 38.47 |
| TFT_v5_Helio_LST_hF2 | GRAH | masa_0_6h_ventana | 300 | -0.07 | -0.18 | 0.05 | 0.21 | descendente | 20.16 | 19.1 | 5.27 | -2.03 | 11.27 | 2.44 | 38.47 |
| TFT_v5_Helio_LST_hF2 | GRAH | centro_masa_h_ventana | 300 | -0.01 | -0.13 | 0.1 | 0.82 | descendente | 20.16 | 20.3 | -0.66 | -6.76 | 7.05 | 3.4 | 38.47 |
| TFT_v5_Helio_LST_hF2 | GRAH | masa_decoder_ventana | 300 | -0.18 | -0.3 | -0.06 | 0.0 | descendente | 20.16 | 18.48 | 8.33 | 1.81 | 14.39 | 5.1 | 38.47 |
| TFT_v5_Helio_LST_hF2 | JICA | entropia_ventana | 300 | -0.04 | -0.17 | 0.08 | 0.44 | descendente | 26.2 | 24.83 | 5.22 | -2.54 | 11.75 | 2.56 | 46.23 |
| TFT_v5_Helio_LST_hF2 | JICA | masa_0_6h_ventana | 300 | 0.19 | 0.07 | 0.31 | 0.0 | ascendente | 26.2 | 23.8 | 9.16 | 0.74 | 16.01 | 3.89 | 46.23 |
| TFT_v5_Helio_LST_hF2 | JICA | centro_masa_h_ventana | 300 | -0.2 | -0.31 | -0.07 | 0.0 | descendente | 26.2 | 24.27 | 7.37 | 0.45 | 15.22 | 6.22 | 46.23 |
| TFT_v5_Helio_LST_hF2 | JICA | masa_decoder_ventana | 300 | 0.05 | -0.06 | 0.16 | 0.35 | ascendente | 26.2 | 25.35 | 3.25 | -4.44 | 11.62 | -1.91 | 46.23 |
| TFT_v5_Helio_LST_hF2 | MILL | entropia_ventana | 300 | -0.25 | -0.34 | -0.13 | 0.0 | descendente | 20.29 | 17.16 | 15.42 | 7.47 | 22.46 | 9.42 | 44.54 |
| TFT_v5_Helio_LST_hF2 | MILL | masa_0_6h_ventana | 300 | -0.01 | -0.14 | 0.1 | 0.87 | descendente | 20.29 | 19.73 | 2.74 | -4.98 | 10.76 | 0.41 | 44.54 |
| TFT_v5_Helio_LST_hF2 | MILL | centro_masa_h_ventana | 300 | -0.06 | -0.18 | 0.06 | 0.31 | descendente | 20.29 | 19.39 | 4.4 | -2.22 | 13.05 | 6.33 | 44.54 |
| TFT_v5_Helio_LST_hF2 | MILL | masa_decoder_ventana | 300 | 0.04 | -0.07 | 0.16 | 0.45 | ascendente | 20.29 | 19.83 | 2.24 | -6.26 | 10.07 | -1.13 | 44.54 |
| TFT_v5_Helio_LST_hF2 | PRUH | entropia_ventana | 300 | -0.25 | -0.37 | -0.14 | 0.0 | descendente | 23.04 | 19.46 | 15.53 | 7.49 | 23.43 | 11.4 | 45.43 |
| TFT_v5_Helio_LST_hF2 | PRUH | masa_0_6h_ventana | 300 | -0.08 | -0.19 | 0.05 | 0.17 | descendente | 23.04 | 21.29 | 7.6 | 0.04 | 16.6 | 4.77 | 45.43 |
| TFT_v5_Helio_LST_hF2 | PRUH | centro_masa_h_ventana | 300 | 0.06 | -0.06 | 0.18 | 0.3 | ascendente | 23.04 | 21.05 | 8.63 | 0.24 | 16.62 | 7.24 | 45.43 |
| TFT_v5_Helio_LST_hF2 | PRUH | masa_decoder_ventana | 300 | 0.14 | 0.02 | 0.25 | 0.02 | ascendente | 23.04 | 23.18 | -0.62 | -9.7 | 9.19 | 5.31 | 45.43 |
| TFT_v5_Helio_LST_hmF2 | todas | entropia_ventana | 1500 | 0.05 | -0.01 | 0.1 | 0.07 | ascendente | 1.0 | 0.99 | 1.27 | -1.38 | 3.83 | 0.18 | 33.74 |
| TFT_v5_Helio_LST_hmF2 | todas | masa_0_6h_ventana | 1500 | 0.08 | 0.03 | 0.14 | 0.0 | ascendente | 1.0 | 0.98 | 2.03 | -0.77 | 4.76 | 2.04 | 33.74 |
| TFT_v5_Helio_LST_hmF2 | todas | centro_masa_h_ventana | 1500 | -0.01 | -0.06 | 0.04 | 0.58 | descendente | 1.0 | 0.99 | 1.35 | -1.04 | 3.94 | 0.47 | 33.74 |
| TFT_v5_Helio_LST_hmF2 | todas | masa_decoder_ventana | 1500 | 0.06 | 0.01 | 0.11 | 0.04 | ascendente | 1.0 | 1.0 | -0.19 | -2.69 | 2.11 | 0.03 | 33.74 |
| TFT_v5_Helio_LST_hmF2 | EGLI | entropia_ventana | 300 | -0.13 | -0.25 | -0.02 | 0.02 | descendente | 17.47 | 16.67 | 4.6 | 0.28 | 9.45 | 1.92 | 33.68 |
| TFT_v5_Helio_LST_hmF2 | EGLI | masa_0_6h_ventana | 300 | 0.17 | 0.06 | 0.28 | 0.0 | ascendente | 17.47 | 16.15 | 7.58 | 1.58 | 11.58 | 2.26 | 33.68 |
| TFT_v5_Helio_LST_hmF2 | EGLI | centro_masa_h_ventana | 300 | -0.06 | -0.18 | 0.07 | 0.32 | descendente | 17.47 | 17.3 | 0.94 | -5.14 | 5.38 | 1.2 | 33.68 |
| TFT_v5_Helio_LST_hmF2 | EGLI | masa_decoder_ventana | 300 | 0.06 | -0.07 | 0.17 | 0.32 | ascendente | 17.47 | 17.52 | -0.29 | -5.95 | 4.29 | 2.71 | 33.68 |
| TFT_v5_Helio_LST_hmF2 | GRAH | entropia_ventana | 300 | 0.25 | 0.13 | 0.37 | 0.0 | ascendente | 14.5 | 13.63 | 5.98 | 0.48 | 12.3 | 2.48 | 33.38 |
| TFT_v5_Helio_LST_hmF2 | GRAH | masa_0_6h_ventana | 300 | 0.13 | 0.01 | 0.25 | 0.02 | ascendente | 14.5 | 14.02 | 3.31 | -2.7 | 9.5 | 2.78 | 33.38 |
| TFT_v5_Helio_LST_hmF2 | GRAH | centro_masa_h_ventana | 300 | -0.18 | -0.28 | -0.06 | 0.0 | descendente | 14.5 | 13.68 | 5.64 | -0.48 | 12.44 | 1.86 | 33.38 |
| TFT_v5_Helio_LST_hmF2 | GRAH | masa_decoder_ventana | 300 | 0.01 | -0.11 | 0.13 | 0.87 | ascendente | 14.5 | 15.32 | -5.62 | -11.04 | 0.15 | 0.65 | 33.38 |
| TFT_v5_Helio_LST_hmF2 | JICA | entropia_ventana | 300 | 0.16 | 0.05 | 0.27 | 0.0 | ascendente | 25.39 | 24.1 | 5.07 | -0.84 | 11.13 | 5.21 | 35.29 |
| TFT_v5_Helio_LST_hmF2 | JICA | masa_0_6h_ventana | 300 | -0.02 | -0.15 | 0.1 | 0.71 | descendente | 25.39 | 24.95 | 1.73 | -4.52 | 7.46 | -0.23 | 35.29 |
| TFT_v5_Helio_LST_hmF2 | JICA | centro_masa_h_ventana | 300 | 0.23 | 0.13 | 0.35 | 0.0 | ascendente | 25.39 | 22.33 | 12.04 | 6.09 | 16.79 | 4.45 | 35.29 |
| TFT_v5_Helio_LST_hmF2 | JICA | masa_decoder_ventana | 300 | 0.06 | -0.05 | 0.17 | 0.28 | ascendente | 25.39 | 24.98 | 1.62 | -3.63 | 7.57 | 0.22 | 35.29 |
| TFT_v5_Helio_LST_hmF2 | MILL | entropia_ventana | 300 | -0.07 | -0.17 | 0.04 | 0.26 | descendente | 16.27 | 16.07 | 1.21 | -5.29 | 8.39 | -1.41 | 33.55 |
| TFT_v5_Helio_LST_hmF2 | MILL | masa_0_6h_ventana | 300 | 0.12 | 0.01 | 0.24 | 0.03 | ascendente | 16.27 | 15.6 | 4.14 | -1.53 | 10.53 | 3.88 | 33.55 |
| TFT_v5_Helio_LST_hmF2 | MILL | centro_masa_h_ventana | 300 | -0.04 | -0.14 | 0.08 | 0.54 | descendente | 16.27 | 15.97 | 1.82 | -3.33 | 9.75 | 1.2 | 33.55 |
| TFT_v5_Helio_LST_hmF2 | MILL | masa_decoder_ventana | 300 | 0.07 | -0.06 | 0.18 | 0.25 | ascendente | 16.27 | 16.79 | -3.19 | -9.67 | 3.31 | -0.9 | 33.55 |
| TFT_v5_Helio_LST_hmF2 | PRUH | entropia_ventana | 300 | -0.02 | -0.15 | 0.1 | 0.69 | descendente | 15.78 | 15.14 | 4.03 | -1.18 | 9.55 | 0.73 | 32.57 |
| TFT_v5_Helio_LST_hmF2 | PRUH | masa_0_6h_ventana | 300 | 0.04 | -0.07 | 0.17 | 0.47 | ascendente | 15.78 | 16.05 | -1.76 | -6.1 | 4.16 | 2.38 | 32.57 |
| TFT_v5_Helio_LST_hmF2 | PRUH | centro_masa_h_ventana | 300 | -0.14 | -0.26 | -0.03 | 0.02 | descendente | 15.78 | 14.54 | 7.84 | 2.95 | 13.46 | 3.38 | 32.57 |
| TFT_v5_Helio_LST_hmF2 | PRUH | masa_decoder_ventana | 300 | 0.1 | -0.01 | 0.22 | 0.08 | ascendente | 15.78 | 15.5 | 1.73 | -3.85 | 6.85 | 3.92 | 32.57 |
| TFT_v5_Helio_SZA_foF2 | todas | entropia_ventana | 1500 | -0.09 | -0.15 | -0.04 | 0.0 | descendente | 1.0 | 0.96 | 3.8 | 1.24 | 7.17 | 2.28 | 41.18 |
| TFT_v5_Helio_SZA_foF2 | todas | masa_0_6h_ventana | 1500 | 0.03 | -0.03 | 0.08 | 0.29 | ascendente | 1.0 | 0.97 | 2.97 | -0.44 | 5.45 | -0.19 | 41.18 |
| TFT_v5_Helio_SZA_foF2 | todas | centro_masa_h_ventana | 1500 | 0.08 | 0.02 | 0.13 | 0.0 | ascendente | 1.0 | 0.96 | 4.35 | 0.84 | 7.23 | 2.35 | 41.18 |
| TFT_v5_Helio_SZA_foF2 | todas | masa_decoder_ventana | 1500 | -0.09 | -0.14 | -0.04 | 0.0 | descendente | 1.0 | 0.97 | 2.87 | -0.35 | 5.92 | 3.29 | 41.18 |
| TFT_v5_Helio_SZA_foF2 | EGLI | entropia_ventana | 300 | 0.1 | -0.01 | 0.22 | 0.08 | ascendente | 0.55 | 0.51 | 6.06 | 0.08 | 11.87 | 2.71 | 37.79 |
| TFT_v5_Helio_SZA_foF2 | EGLI | masa_0_6h_ventana | 300 | 0.01 | -0.1 | 0.13 | 0.82 | ascendente | 0.55 | 0.51 | 5.91 | -0.79 | 11.26 | -1.72 | 37.79 |
| TFT_v5_Helio_SZA_foF2 | EGLI | centro_masa_h_ventana | 300 | 0.18 | 0.07 | 0.3 | 0.0 | ascendente | 0.55 | 0.5 | 7.42 | 1.91 | 13.78 | 3.55 | 37.79 |
| TFT_v5_Helio_SZA_foF2 | EGLI | masa_decoder_ventana | 300 | 0.1 | -0.02 | 0.21 | 0.09 | ascendente | 0.55 | 0.51 | 6.51 | 0.79 | 11.94 | 1.29 | 37.79 |
| TFT_v5_Helio_SZA_foF2 | GRAH | entropia_ventana | 300 | -0.29 | -0.4 | -0.18 | 0.0 | descendente | 0.41 | 0.34 | 17.14 | 8.9 | 24.33 | 8.72 | 44.46 |
| TFT_v5_Helio_SZA_foF2 | GRAH | masa_0_6h_ventana | 300 | 0.04 | -0.08 | 0.15 | 0.5 | ascendente | 0.41 | 0.42 | -1.24 | -8.02 | 7.47 | -1.09 | 44.46 |
| TFT_v5_Helio_SZA_foF2 | GRAH | centro_masa_h_ventana | 300 | -0.15 | -0.26 | -0.04 | 0.01 | descendente | 0.41 | 0.37 | 9.93 | 2.55 | 17.81 | 4.12 | 44.46 |
| TFT_v5_Helio_SZA_foF2 | GRAH | masa_decoder_ventana | 300 | -0.17 | -0.27 | -0.06 | 0.0 | descendente | 0.41 | 0.37 | 10.64 | 3.75 | 18.37 | 3.52 | 44.46 |
| TFT_v5_Helio_SZA_foF2 | JICA | entropia_ventana | 300 | 0.18 | 0.08 | 0.28 | 0.0 | ascendente | 0.7 | 0.65 | 6.48 | -0.79 | 12.39 | 4.53 | 42.35 |
| TFT_v5_Helio_SZA_foF2 | JICA | masa_0_6h_ventana | 300 | 0.13 | 0.02 | 0.25 | 0.02 | ascendente | 0.7 | 0.66 | 5.24 | -1.85 | 12.08 | 3.59 | 42.35 |
| TFT_v5_Helio_SZA_foF2 | JICA | centro_masa_h_ventana | 300 | 0.07 | -0.05 | 0.2 | 0.23 | ascendente | 0.7 | 0.67 | 4.59 | -2.72 | 11.07 | -1.58 | 42.35 |
| TFT_v5_Helio_SZA_foF2 | JICA | masa_decoder_ventana | 300 | -0.11 | -0.23 | 0.02 | 0.08 | descendente | 0.7 | 0.64 | 7.62 | 0.99 | 14.34 | 7.45 | 42.35 |
| TFT_v5_Helio_SZA_foF2 | MILL | entropia_ventana | 300 | -0.27 | -0.38 | -0.16 | 0.0 | descendente | 0.43 | 0.38 | 9.83 | 5.26 | 16.99 | 6.52 | 37.63 |
| TFT_v5_Helio_SZA_foF2 | MILL | masa_0_6h_ventana | 300 | -0.11 | -0.23 | 0.0 | 0.06 | descendente | 0.43 | 0.41 | 2.6 | -3.64 | 7.9 | 3.08 | 37.63 |
| TFT_v5_Helio_SZA_foF2 | MILL | centro_masa_h_ventana | 300 | 0.13 | 0.03 | 0.25 | 0.03 | ascendente | 0.43 | 0.4 | 5.42 | -0.01 | 11.21 | 4.05 | 37.63 |
| TFT_v5_Helio_SZA_foF2 | MILL | masa_decoder_ventana | 300 | -0.28 | -0.39 | -0.16 | 0.0 | descendente | 0.43 | 0.39 | 9.19 | 2.84 | 14.56 | 5.92 | 37.63 |
| TFT_v5_Helio_SZA_foF2 | PRUH | entropia_ventana | 300 | -0.19 | -0.29 | -0.08 | 0.0 | descendente | 0.47 | 0.42 | 11.21 | 4.92 | 17.24 | 2.52 | 42.92 |
| TFT_v5_Helio_SZA_foF2 | PRUH | masa_0_6h_ventana | 300 | 0.05 | -0.06 | 0.17 | 0.39 | ascendente | 0.47 | 0.47 | 0.11 | -6.8 | 6.11 | -0.41 | 42.92 |
| TFT_v5_Helio_SZA_foF2 | PRUH | centro_masa_h_ventana | 300 | 0.13 | 0.0 | 0.26 | 0.03 | ascendente | 0.47 | 0.44 | 7.71 | 0.94 | 14.29 | 6.47 | 42.92 |
| TFT_v5_Helio_SZA_foF2 | PRUH | masa_decoder_ventana | 300 | 0.04 | -0.08 | 0.15 | 0.5 | ascendente | 0.47 | 0.47 | 1.57 | -4.62 | 8.99 | -0.8 | 42.92 |
| TFT_v5_Helio_SZA_hmF2 | todas | entropia_ventana | 1500 | -0.07 | -0.13 | -0.02 | 0.01 | descendente | 1.0 | 0.97 | 3.45 | 0.41 | 5.86 | 1.95 | 34.98 |
| TFT_v5_Helio_SZA_hmF2 | todas | masa_0_6h_ventana | 1500 | -0.01 | -0.06 | 0.04 | 0.62 | descendente | 1.0 | 0.98 | 1.71 | -1.17 | 4.46 | 1.47 | 34.98 |
| TFT_v5_Helio_SZA_hmF2 | todas | centro_masa_h_ventana | 1500 | -0.07 | -0.12 | -0.02 | 0.0 | descendente | 1.0 | 0.95 | 4.52 | 1.72 | 7.28 | 1.11 | 34.98 |
| TFT_v5_Helio_SZA_hmF2 | todas | masa_decoder_ventana | 1500 | 0.16 | 0.11 | 0.2 | 0.0 | ascendente | 1.0 | 0.95 | 5.02 | 2.41 | 7.64 | 3.31 | 34.98 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | entropia_ventana | 300 | -0.19 | -0.31 | -0.08 | 0.0 | descendente | 18.38 | 16.71 | 9.11 | 3.01 | 13.42 | 3.43 | 33.49 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | masa_0_6h_ventana | 300 | -0.01 | -0.14 | 0.11 | 0.81 | descendente | 18.38 | 17.86 | 2.83 | -3.4 | 7.93 | 1.92 | 33.49 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | centro_masa_h_ventana | 300 | -0.02 | -0.15 | 0.11 | 0.76 | descendente | 18.38 | 18.36 | 0.12 | -4.93 | 6.33 | -1.56 | 33.49 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | masa_decoder_ventana | 300 | 0.15 | 0.03 | 0.26 | 0.02 | ascendente | 18.38 | 17.06 | 7.21 | 2.08 | 12.59 | 4.43 | 33.49 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | entropia_ventana | 300 | 0.01 | -0.1 | 0.12 | 0.8 | ascendente | 14.39 | 14.86 | -3.23 | -9.15 | 2.7 | -2.12 | 33.05 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | masa_0_6h_ventana | 300 | 0.13 | 0.01 | 0.25 | 0.02 | ascendente | 14.39 | 13.87 | 3.64 | -2.91 | 9.16 | 5.46 | 33.05 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | centro_masa_h_ventana | 300 | -0.12 | -0.22 | -0.0 | 0.04 | descendente | 14.39 | 13.65 | 5.13 | -0.46 | 10.93 | 1.64 | 33.05 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | masa_decoder_ventana | 300 | 0.2 | 0.08 | 0.3 | 0.0 | ascendente | 14.39 | 13.82 | 4.0 | -2.75 | 9.71 | 4.51 | 33.05 |
| TFT_v5_Helio_SZA_hmF2 | JICA | entropia_ventana | 300 | -0.18 | -0.29 | -0.06 | 0.0 | descendente | 24.61 | 22.6 | 8.16 | 1.94 | 13.37 | 1.2 | 36.13 |
| TFT_v5_Helio_SZA_hmF2 | JICA | masa_0_6h_ventana | 300 | -0.21 | -0.31 | -0.1 | 0.0 | descendente | 24.61 | 22.21 | 9.74 | 3.48 | 14.82 | 5.36 | 36.13 |
| TFT_v5_Helio_SZA_hmF2 | JICA | centro_masa_h_ventana | 300 | 0.1 | -0.01 | 0.21 | 0.07 | ascendente | 24.61 | 24.17 | 1.78 | -3.66 | 7.7 | 1.6 | 36.13 |
| TFT_v5_Helio_SZA_hmF2 | JICA | masa_decoder_ventana | 300 | 0.2 | 0.07 | 0.31 | 0.0 | ascendente | 24.61 | 22.57 | 8.3 | 2.08 | 13.17 | 2.26 | 36.13 |
| TFT_v5_Helio_SZA_hmF2 | MILL | entropia_ventana | 300 | -0.31 | -0.4 | -0.2 | 0.0 | descendente | 16.3 | 14.97 | 8.19 | 1.2 | 14.98 | 6.35 | 34.51 |
| TFT_v5_Helio_SZA_hmF2 | MILL | masa_0_6h_ventana | 300 | -0.1 | -0.21 | 0.02 | 0.08 | descendente | 16.3 | 16.1 | 1.25 | -4.89 | 8.04 | 2.03 | 34.51 |
| TFT_v5_Helio_SZA_hmF2 | MILL | centro_masa_h_ventana | 300 | -0.07 | -0.19 | 0.05 | 0.21 | descendente | 16.3 | 15.78 | 3.22 | -3.6 | 9.63 | 0.53 | 34.51 |
| TFT_v5_Helio_SZA_hmF2 | MILL | masa_decoder_ventana | 300 | 0.2 | 0.08 | 0.32 | 0.0 | ascendente | 16.3 | 14.6 | 10.42 | 3.43 | 15.03 | 5.29 | 34.51 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | entropia_ventana | 300 | 0.19 | 0.08 | 0.31 | 0.0 | ascendente | 22.31 | 20.15 | 9.65 | 3.38 | 15.4 | 6.1 | 37.36 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | masa_0_6h_ventana | 300 | 0.13 | 0.01 | 0.24 | 0.02 | ascendente | 22.31 | 21.04 | 5.69 | -0.78 | 11.87 | 2.54 | 37.36 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | centro_masa_h_ventana | 300 | -0.28 | -0.4 | -0.17 | 0.0 | descendente | 22.31 | 19.54 | 12.39 | 6.67 | 18.49 | 7.57 | 37.36 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | masa_decoder_ventana | 300 | -0.04 | -0.16 | 0.09 | 0.52 | descendente | 22.31 | 21.84 | 2.08 | -3.68 | 9.25 | 1.83 | 37.36 |
| TFT_v5_Helio_foF2 | todas | entropia_ventana | 1500 | -0.1 | -0.15 | -0.05 | 0.0 | descendente | 1.0 | 0.95 | 5.09 | 2.07 | 8.12 | 1.34 | 42.63 |
| TFT_v5_Helio_foF2 | todas | masa_0_6h_ventana | 1500 | -0.03 | -0.08 | 0.03 | 0.3 | descendente | 1.0 | 0.99 | 0.55 | -2.52 | 4.01 | 0.64 | 42.63 |
| TFT_v5_Helio_foF2 | todas | centro_masa_h_ventana | 1500 | 0.01 | -0.04 | 0.06 | 0.72 | ascendente | 1.0 | 0.99 | 1.05 | -2.26 | 3.94 | 1.19 | 42.63 |
| TFT_v5_Helio_foF2 | todas | masa_decoder_ventana | 1500 | -0.07 | -0.12 | -0.02 | 0.0 | descendente | 1.0 | 0.97 | 3.16 | 0.09 | 6.13 | 2.77 | 42.63 |
| TFT_v5_Helio_foF2 | EGLI | entropia_ventana | 300 | -0.05 | -0.16 | 0.06 | 0.39 | descendente | 0.56 | 0.57 | -2.12 | -8.32 | 3.32 | 1.43 | 33.8 |
| TFT_v5_Helio_foF2 | EGLI | masa_0_6h_ventana | 300 | -0.11 | -0.22 | 0.01 | 0.07 | descendente | 0.56 | 0.54 | 3.96 | -2.16 | 9.67 | 0.6 | 33.8 |
| TFT_v5_Helio_foF2 | EGLI | centro_masa_h_ventana | 300 | 0.1 | -0.02 | 0.22 | 0.08 | ascendente | 0.56 | 0.54 | 3.62 | -1.78 | 9.38 | 1.14 | 33.8 |
| TFT_v5_Helio_foF2 | EGLI | masa_decoder_ventana | 300 | -0.01 | -0.12 | 0.11 | 0.89 | descendente | 0.56 | 0.56 | -0.69 | -6.28 | 5.7 | 0.68 | 33.8 |
| TFT_v5_Helio_foF2 | GRAH | entropia_ventana | 300 | -0.03 | -0.16 | 0.09 | 0.59 | descendente | 0.42 | 0.43 | -3.41 | -11.61 | 4.39 | -2.64 | 43.89 |
| TFT_v5_Helio_foF2 | GRAH | masa_0_6h_ventana | 300 | 0.05 | -0.07 | 0.16 | 0.44 | ascendente | 0.42 | 0.41 | 2.54 | -5.53 | 9.96 | 0.83 | 43.89 |
| TFT_v5_Helio_foF2 | GRAH | centro_masa_h_ventana | 300 | -0.03 | -0.15 | 0.08 | 0.61 | descendente | 0.42 | 0.42 | -1.71 | -8.35 | 7.05 | 4.03 | 43.89 |
| TFT_v5_Helio_foF2 | GRAH | masa_decoder_ventana | 300 | -0.02 | -0.13 | 0.09 | 0.78 | descendente | 0.42 | 0.44 | -4.79 | -10.82 | 4.54 | 1.66 | 43.89 |
| TFT_v5_Helio_foF2 | JICA | entropia_ventana | 300 | 0.01 | -0.11 | 0.12 | 0.88 | ascendente | 0.69 | 0.68 | 2.7 | -3.7 | 9.26 | -0.57 | 42.85 |
| TFT_v5_Helio_foF2 | JICA | masa_0_6h_ventana | 300 | 0.06 | -0.06 | 0.18 | 0.3 | ascendente | 0.69 | 0.7 | -0.57 | -6.89 | 6.22 | 1.5 | 42.85 |
| TFT_v5_Helio_foF2 | JICA | centro_masa_h_ventana | 300 | -0.07 | -0.18 | 0.04 | 0.25 | descendente | 0.69 | 0.67 | 3.4 | -3.71 | 9.33 | 1.02 | 42.85 |
| TFT_v5_Helio_foF2 | JICA | masa_decoder_ventana | 300 | -0.21 | -0.32 | -0.09 | 0.0 | descendente | 0.69 | 0.63 | 9.6 | 3.51 | 16.63 | 1.33 | 42.85 |
| TFT_v5_Helio_foF2 | MILL | entropia_ventana | 300 | -0.13 | -0.23 | -0.01 | 0.05 | descendente | 0.41 | 0.38 | 7.23 | 0.45 | 13.05 | 1.13 | 38.77 |
| TFT_v5_Helio_foF2 | MILL | masa_0_6h_ventana | 300 | -0.01 | -0.13 | 0.11 | 0.84 | descendente | 0.41 | 0.4 | 1.74 | -3.48 | 8.43 | 0.78 | 38.77 |
| TFT_v5_Helio_foF2 | MILL | centro_masa_h_ventana | 300 | -0.06 | -0.18 | 0.08 | 0.33 | descendente | 0.41 | 0.42 | -2.59 | -8.3 | 4.09 | 0.37 | 38.77 |
| TFT_v5_Helio_foF2 | MILL | masa_decoder_ventana | 300 | -0.17 | -0.27 | -0.05 | 0.01 | descendente | 0.41 | 0.39 | 5.35 | -0.13 | 12.16 | 4.51 | 38.77 |
| TFT_v5_Helio_foF2 | PRUH | entropia_ventana | 300 | -0.32 | -0.42 | -0.22 | 0.0 | descendente | 1.25 | 0.98 | 21.8 | 13.7 | 28.34 | 9.75 | 53.41 |
| TFT_v5_Helio_foF2 | PRUH | masa_0_6h_ventana | 300 | -0.14 | -0.25 | -0.01 | 0.02 | descendente | 1.25 | 1.22 | 2.14 | -6.15 | 10.25 | 4.49 | 53.41 |
| TFT_v5_Helio_foF2 | PRUH | centro_masa_h_ventana | 300 | 0.12 | 0.0 | 0.23 | 0.04 | ascendente | 1.25 | 1.21 | 3.07 | -5.7 | 11.5 | 7.11 | 53.41 |
| TFT_v5_Helio_foF2 | PRUH | masa_decoder_ventana | 300 | 0.01 | -0.11 | 0.12 | 0.93 | ascendente | 1.25 | 1.26 | -0.7 | -8.9 | 7.19 | -1.44 | 53.41 |
| TFT_v5_Helio_hF2 | todas | entropia_ventana | 1500 | -0.03 | -0.08 | 0.02 | 0.3 | descendente | 1.0 | 0.96 | 4.31 | 1.22 | 7.04 | 2.52 | 42.63 |
| TFT_v5_Helio_hF2 | todas | masa_0_6h_ventana | 1500 | 0.05 | -0.01 | 0.1 | 0.07 | ascendente | 1.0 | 0.99 | 1.48 | -2.0 | 4.7 | 2.89 | 42.63 |
| TFT_v5_Helio_hF2 | todas | centro_masa_h_ventana | 1500 | -0.08 | -0.13 | -0.03 | 0.0 | descendente | 1.0 | 0.97 | 3.38 | -0.01 | 6.38 | 2.35 | 42.63 |
| TFT_v5_Helio_hF2 | todas | masa_decoder_ventana | 1500 | -0.16 | -0.21 | -0.11 | 0.0 | descendente | 1.0 | 0.87 | 12.59 | 9.7 | 15.59 | 2.45 | 42.63 |
| TFT_v5_Helio_hF2 | EGLI | entropia_ventana | 300 | -0.02 | -0.14 | 0.1 | 0.67 | descendente | 21.21 | 20.3 | 4.31 | -2.37 | 11.44 | 4.97 | 36.56 |
| TFT_v5_Helio_hF2 | EGLI | masa_0_6h_ventana | 300 | -0.0 | -0.11 | 0.12 | 0.93 | descendente | 21.21 | 21.15 | 0.32 | -6.88 | 7.05 | 4.01 | 36.56 |
| TFT_v5_Helio_hF2 | EGLI | centro_masa_h_ventana | 300 | -0.04 | -0.15 | 0.08 | 0.5 | descendente | 21.21 | 21.44 | -1.06 | -7.57 | 7.96 | 0.24 | 36.56 |
| TFT_v5_Helio_hF2 | EGLI | masa_decoder_ventana | 300 | -0.21 | -0.31 | -0.09 | 0.0 | descendente | 21.21 | 18.73 | 11.71 | 4.85 | 18.2 | 0.72 | 36.56 |
| TFT_v5_Helio_hF2 | GRAH | entropia_ventana | 300 | -0.02 | -0.13 | 0.11 | 0.72 | descendente | 19.84 | 19.04 | 4.03 | -2.83 | 10.63 | 6.53 | 39.02 |
| TFT_v5_Helio_hF2 | GRAH | masa_0_6h_ventana | 300 | -0.07 | -0.19 | 0.05 | 0.24 | descendente | 19.84 | 18.99 | 4.3 | -2.96 | 11.21 | 4.83 | 39.02 |
| TFT_v5_Helio_hF2 | GRAH | centro_masa_h_ventana | 300 | -0.21 | -0.33 | -0.1 | 0.0 | descendente | 19.84 | 18.3 | 7.75 | 1.34 | 14.34 | 4.86 | 39.02 |
| TFT_v5_Helio_hF2 | GRAH | masa_decoder_ventana | 300 | -0.37 | -0.47 | -0.25 | 0.0 | descendente | 19.84 | 16.78 | 15.44 | 10.07 | 21.76 | 9.27 | 39.02 |
| TFT_v5_Helio_hF2 | JICA | entropia_ventana | 300 | 0.16 | 0.04 | 0.28 | 0.01 | ascendente | 23.89 | 21.41 | 10.36 | 1.12 | 16.73 | 4.24 | 46.94 |
| TFT_v5_Helio_hF2 | JICA | masa_0_6h_ventana | 300 | 0.04 | -0.07 | 0.16 | 0.44 | ascendente | 23.89 | 23.52 | 1.52 | -6.97 | 8.14 | 0.74 | 46.94 |
| TFT_v5_Helio_hF2 | JICA | centro_masa_h_ventana | 300 | 0.02 | -0.11 | 0.13 | 0.74 | ascendente | 23.89 | 23.0 | 3.73 | -4.22 | 10.28 | -0.85 | 46.94 |
| TFT_v5_Helio_hF2 | JICA | masa_decoder_ventana | 300 | 0.18 | 0.06 | 0.29 | 0.0 | ascendente | 23.89 | 21.05 | 11.86 | 3.33 | 19.24 | -1.55 | 46.94 |
| TFT_v5_Helio_hF2 | MILL | entropia_ventana | 300 | -0.1 | -0.21 | 0.01 | 0.09 | descendente | 20.59 | 18.95 | 7.95 | 0.58 | 15.39 | 7.97 | 44.75 |
| TFT_v5_Helio_hF2 | MILL | masa_0_6h_ventana | 300 | 0.09 | -0.02 | 0.21 | 0.1 | ascendente | 20.59 | 20.02 | 2.74 | -4.5 | 10.9 | 4.54 | 44.75 |
| TFT_v5_Helio_hF2 | MILL | centro_masa_h_ventana | 300 | -0.09 | -0.22 | 0.03 | 0.1 | descendente | 20.59 | 19.43 | 5.62 | -3.09 | 12.88 | 1.18 | 44.75 |
| TFT_v5_Helio_hF2 | MILL | masa_decoder_ventana | 300 | -0.23 | -0.33 | -0.12 | 0.0 | descendente | 20.59 | 17.46 | 15.17 | 6.9 | 22.15 | 5.64 | 44.75 |
| TFT_v5_Helio_hF2 | PRUH | entropia_ventana | 300 | -0.08 | -0.19 | 0.04 | 0.15 | descendente | 32.65 | 31.64 | 3.11 | -4.09 | 10.48 | 4.56 | 45.23 |
| TFT_v5_Helio_hF2 | PRUH | masa_0_6h_ventana | 300 | 0.16 | 0.05 | 0.28 | 0.01 | ascendente | 32.65 | 30.09 | 7.85 | 0.58 | 15.45 | 1.2 | 45.23 |
| TFT_v5_Helio_hF2 | PRUH | centro_masa_h_ventana | 300 | -0.11 | -0.23 | 0.01 | 0.07 | descendente | 32.65 | 31.1 | 4.76 | -2.33 | 11.58 | 6.68 | 45.23 |
| TFT_v5_Helio_hF2 | PRUH | masa_decoder_ventana | 300 | -0.31 | -0.41 | -0.2 | 0.0 | descendente | 32.65 | 27.92 | 14.49 | 8.86 | 22.14 | 9.92 | 45.23 |
| TFT_v5_Helio_hmF2 | todas | entropia_ventana | 1500 | 0.02 | -0.03 | 0.07 | 0.49 | ascendente | 1.0 | 1.02 | -1.53 | -4.3 | 1.03 | -0.08 | 35.48 |
| TFT_v5_Helio_hmF2 | todas | masa_0_6h_ventana | 1500 | 0.15 | 0.1 | 0.2 | 0.0 | ascendente | 1.0 | 0.96 | 3.67 | 1.4 | 6.27 | 2.86 | 35.48 |
| TFT_v5_Helio_hmF2 | todas | centro_masa_h_ventana | 1500 | -0.03 | -0.08 | 0.02 | 0.25 | descendente | 1.0 | 0.99 | 0.85 | -1.67 | 3.92 | 0.9 | 35.48 |
| TFT_v5_Helio_hmF2 | todas | masa_decoder_ventana | 1500 | -0.07 | -0.12 | -0.02 | 0.01 | descendente | 1.0 | 1.0 | 0.33 | -2.45 | 2.96 | 1.75 | 35.48 |
| TFT_v5_Helio_hmF2 | EGLI | entropia_ventana | 300 | 0.23 | 0.12 | 0.34 | 0.0 | ascendente | 19.8 | 18.17 | 8.24 | 1.71 | 13.3 | 5.44 | 33.86 |
| TFT_v5_Helio_hmF2 | EGLI | masa_0_6h_ventana | 300 | 0.14 | 0.02 | 0.26 | 0.02 | ascendente | 19.8 | 19.04 | 3.8 | -2.28 | 9.4 | 0.03 | 33.86 |
| TFT_v5_Helio_hmF2 | EGLI | centro_masa_h_ventana | 300 | 0.01 | -0.11 | 0.13 | 0.89 | ascendente | 19.8 | 19.85 | -0.26 | -5.44 | 5.31 | -1.35 | 33.86 |
| TFT_v5_Helio_hmF2 | EGLI | masa_decoder_ventana | 300 | -0.01 | -0.13 | 0.11 | 0.81 | descendente | 19.8 | 19.62 | 0.92 | -4.64 | 6.33 | 1.45 | 33.86 |
| TFT_v5_Helio_hmF2 | GRAH | entropia_ventana | 300 | -0.25 | -0.36 | -0.13 | 0.0 | descendente | 14.08 | 12.81 | 9.06 | 3.4 | 14.54 | 4.73 | 33.83 |
| TFT_v5_Helio_hmF2 | GRAH | masa_0_6h_ventana | 300 | 0.08 | -0.03 | 0.2 | 0.15 | ascendente | 14.08 | 13.73 | 2.48 | -3.44 | 7.79 | 2.4 | 33.83 |
| TFT_v5_Helio_hmF2 | GRAH | centro_masa_h_ventana | 300 | -0.19 | -0.31 | -0.08 | 0.0 | descendente | 14.08 | 13.21 | 6.2 | 0.86 | 12.09 | 3.81 | 33.83 |
| TFT_v5_Helio_hmF2 | GRAH | masa_decoder_ventana | 300 | -0.15 | -0.28 | -0.03 | 0.01 | descendente | 14.08 | 13.31 | 5.49 | -0.47 | 11.09 | 4.34 | 33.83 |
| TFT_v5_Helio_hmF2 | JICA | entropia_ventana | 300 | 0.08 | -0.02 | 0.2 | 0.16 | ascendente | 24.54 | 24.43 | 0.46 | -4.76 | 5.79 | 1.39 | 35.94 |
| TFT_v5_Helio_hmF2 | JICA | masa_0_6h_ventana | 300 | -0.06 | -0.18 | 0.06 | 0.29 | descendente | 24.54 | 23.11 | 5.83 | -0.27 | 11.12 | 0.86 | 35.94 |
| TFT_v5_Helio_hmF2 | JICA | centro_masa_h_ventana | 300 | 0.19 | 0.08 | 0.31 | 0.0 | ascendente | 24.54 | 22.64 | 7.75 | 1.66 | 13.01 | 5.16 | 35.94 |
| TFT_v5_Helio_hmF2 | JICA | masa_decoder_ventana | 300 | -0.25 | -0.36 | -0.14 | 0.0 | descendente | 24.54 | 22.34 | 8.97 | 3.34 | 14.24 | 7.97 | 35.94 |
| TFT_v5_Helio_hmF2 | MILL | entropia_ventana | 300 | -0.21 | -0.33 | -0.09 | 0.0 | descendente | 16.21 | 14.72 | 9.19 | 2.95 | 15.88 | 4.66 | 33.68 |
| TFT_v5_Helio_hmF2 | MILL | masa_0_6h_ventana | 300 | -0.02 | -0.15 | 0.1 | 0.77 | descendente | 16.21 | 15.85 | 2.24 | -6.76 | 7.79 | 0.09 | 33.68 |
| TFT_v5_Helio_hmF2 | MILL | centro_masa_h_ventana | 300 | 0.12 | 0.0 | 0.23 | 0.05 | ascendente | 16.21 | 14.99 | 7.52 | 0.54 | 13.75 | 1.99 | 33.68 |
| TFT_v5_Helio_hmF2 | MILL | masa_decoder_ventana | 300 | -0.12 | -0.23 | -0.01 | 0.03 | descendente | 16.21 | 16.07 | 0.85 | -6.37 | 7.51 | 0.54 | 33.68 |
| TFT_v5_Helio_hmF2 | PRUH | entropia_ventana | 300 | 0.15 | 0.02 | 0.26 | 0.01 | ascendente | 31.77 | 30.17 | 5.03 | -1.3 | 10.8 | 3.27 | 39.47 |
| TFT_v5_Helio_hmF2 | PRUH | masa_0_6h_ventana | 300 | 0.5 | 0.41 | 0.59 | 0.0 | ascendente | 31.77 | 25.88 | 18.54 | 13.13 | 24.62 | 4.96 | 39.47 |
| TFT_v5_Helio_hmF2 | PRUH | centro_masa_h_ventana | 300 | -0.22 | -0.32 | -0.1 | 0.0 | descendente | 31.77 | 28.04 | 11.73 | 5.19 | 17.13 | 6.22 | 39.47 |
| TFT_v5_Helio_hmF2 | PRUH | masa_decoder_ventana | 300 | 0.2 | 0.11 | 0.3 | 0.0 | ascendente | 31.77 | 27.68 | 12.87 | 5.7 | 17.4 | 2.38 | 39.47 |
