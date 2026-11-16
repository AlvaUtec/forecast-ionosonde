# Atención contra dependencia temporal de los datos, por rezago

Spearman sobre 72 rezagos horarios entre el perfil de atención (ventanas "bloques") y el perfil de los datos; p por permutación de bloques de 6 h. acf = relevancia bruta del pasado propio; pacf = relevancia directa; xc_* = correlación cruzada con cada forzante.

## Media de cabezas: Spearman

| modelo | station | acf | pacf | xc_Dst_prev | xc_F107P_prev | xc_Kp_prev |
|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | EGLI | 0.86 | 0.57 | -0.06 | -0.03 | -0.2 |
| TFT_v5_Base_foF2 | GRAH | 0.69 | 0.53 | 0.07 | 0.09 | 0.2 |
| TFT_v5_Base_foF2 | JICA | 0.84 | 0.71 | 0.11 | 0.01 | 0.06 |
| TFT_v5_Base_foF2 | MILL | 0.8 | 0.69 | -0.04 | -0.03 | -0.02 |
| TFT_v5_Base_foF2 | PRUH | 0.86 | 0.55 | -0.11 | -0.1 | -0.16 |
| TFT_v5_Base_hF2 | EGLI | 0.84 | 0.87 | 0.03 | -0.1 | 0.04 |
| TFT_v5_Base_hF2 | GRAH | 0.88 | 0.83 | 0.14 | 0.1 | 0.14 |
| TFT_v5_Base_hF2 | JICA | 0.71 | 0.84 | 0.26 | 0.06 | 0.23 |
| TFT_v5_Base_hF2 | MILL | 0.85 | 0.71 | -0.1 | 0.01 | -0.09 |
| TFT_v5_Base_hF2 | PRUH | 0.86 | 0.89 | -0.05 | -0.26 | -0.05 |
| TFT_v5_Base_hmF2 | EGLI | 0.84 | 0.56 | -0.33 | 0.04 | -0.02 |
| TFT_v5_Base_hmF2 | GRAH | 0.82 | 0.85 | -0.45 | 0.13 | 0.01 |
| TFT_v5_Base_hmF2 | JICA | 0.71 | 0.48 | 0.19 | 0.1 | 0.07 |
| TFT_v5_Base_hmF2 | MILL | 0.8 | 0.59 | -0.15 | -0.06 | -0.03 |
| TFT_v5_Base_hmF2 | PRUH | 0.53 | 0.55 | -0.07 | -0.08 | -0.25 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | 0.8 | 0.6 | -0.38 | -0.14 | -0.16 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | 0.78 | 0.79 | -0.37 | -0 | -0.04 |
| TFT_v5_Helio_SZA_hmF2 | JICA | 0.7 | 0.69 | 0.18 | 0.08 | 0.16 |
| TFT_v5_Helio_SZA_hmF2 | MILL | 0.74 | 0.58 | -0.23 | -0.17 | -0.16 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | 0.57 | 0.59 | -0.15 | -0.08 | -0.21 |
| TFT_v5_Helio_foF2 | EGLI | 0.78 | 0.65 | 0.15 | 0.18 | 0.03 |
| TFT_v5_Helio_foF2 | GRAH | 0.73 | 0.38 | -0.03 | -0 | 0.05 |
| TFT_v5_Helio_foF2 | JICA | 0.72 | 0.66 | 0.02 | -0.06 | 0.01 |
| TFT_v5_Helio_foF2 | MILL | 0.81 | 0.63 | 0.14 | 0.14 | 0.11 |
| TFT_v5_Helio_foF2 | PRUH | 0.83 | 0.62 | 0.04 | 0.05 | -0.03 |
| TFT_v5_Helio_hF2 | EGLI | 0.83 | 0.84 | -0.06 | -0.17 | -0.06 |
| TFT_v5_Helio_hF2 | GRAH | 0.86 | 0.65 | -0.19 | -0.23 | -0.19 |
| TFT_v5_Helio_hF2 | JICA | 0.64 | 0.77 | 0.13 | -0.15 | 0.04 |
| TFT_v5_Helio_hF2 | MILL | 0.84 | 0.71 | -0.15 | -0.04 | -0.15 |
| TFT_v5_Helio_hF2 | PRUH | 0.87 | 0.85 | -0.11 | -0.28 | -0.11 |
| TFT_v5_Helio_hmF2 | EGLI | 0.84 | 0.62 | -0.35 | -0.07 | -0.12 |
| TFT_v5_Helio_hmF2 | GRAH | 0.85 | 0.83 | -0.35 | -0.07 | -0.04 |
| TFT_v5_Helio_hmF2 | JICA | 0.65 | 0.58 | 0.26 | -0.09 | 0.02 |
| TFT_v5_Helio_hmF2 | MILL | 0.82 | 0.64 | -0.18 | -0.08 | -0.07 |
| TFT_v5_Helio_hmF2 | PRUH | 0.67 | 0.68 | -0.04 | -0.05 | -0.23 |

## p por permutación de bloques

| modelo | station | acf | pacf | xc_Dst_prev | xc_F107P_prev | xc_Kp_prev |
|---|---|---|---|---|---|---|
| TFT_v5_Base_foF2 | EGLI | 0 | 0.024 | 0.842 | 0.923 | 0.445 |
| TFT_v5_Base_foF2 | GRAH | 0.001 | 0.039 | 0.795 | 0.736 | 0.461 |
| TFT_v5_Base_foF2 | JICA | 0 | 0 | 0.693 | 0.975 | 0.813 |
| TFT_v5_Base_foF2 | MILL | 0 | 0.003 | 0.897 | 0.921 | 0.942 |
| TFT_v5_Base_foF2 | PRUH | 0 | 0.041 | 0.704 | 0.74 | 0.549 |
| TFT_v5_Base_hF2 | EGLI | 0 | 0 | 0.917 | 0.728 | 0.904 |
| TFT_v5_Base_hF2 | GRAH | 0 | 0 | 0.616 | 0.716 | 0.602 |
| TFT_v5_Base_hF2 | JICA | 0.001 | 0 | 0.305 | 0.824 | 0.372 |
| TFT_v5_Base_hF2 | MILL | 0 | 0.001 | 0.738 | 0.979 | 0.727 |
| TFT_v5_Base_hF2 | PRUH | 0 | 0 | 0.865 | 0.344 | 0.874 |
| TFT_v5_Base_hmF2 | EGLI | 0 | 0.012 | 0.194 | 0.891 | 0.932 |
| TFT_v5_Base_hmF2 | GRAH | 0 | 0 | 0.086 | 0.629 | 0.982 |
| TFT_v5_Base_hmF2 | JICA | 0 | 0.035 | 0.46 | 0.715 | 0.778 |
| TFT_v5_Base_hmF2 | MILL | 0 | 0.005 | 0.567 | 0.834 | 0.934 |
| TFT_v5_Base_hmF2 | PRUH | 0.027 | 0.017 | 0.813 | 0.785 | 0.364 |
| TFT_v5_Helio_SZA_hmF2 | EGLI | 0.001 | 0.01 | 0.156 | 0.599 | 0.547 |
| TFT_v5_Helio_SZA_hmF2 | GRAH | 0 | 0 | 0.169 | 0.994 | 0.879 |
| TFT_v5_Helio_SZA_hmF2 | JICA | 0 | 0 | 0.435 | 0.746 | 0.508 |
| TFT_v5_Helio_SZA_hmF2 | MILL | 0.001 | 0.016 | 0.421 | 0.56 | 0.591 |
| TFT_v5_Helio_SZA_hmF2 | PRUH | 0.017 | 0.009 | 0.58 | 0.776 | 0.451 |
| TFT_v5_Helio_foF2 | EGLI | 0 | 0.008 | 0.623 | 0.529 | 0.916 |
| TFT_v5_Helio_foF2 | GRAH | 0 | 0.157 | 0.916 | 1 | 0.868 |
| TFT_v5_Helio_foF2 | JICA | 0 | 0.001 | 0.94 | 0.829 | 0.976 |
| TFT_v5_Helio_foF2 | MILL | 0 | 0.013 | 0.607 | 0.625 | 0.705 |
| TFT_v5_Helio_foF2 | PRUH | 0 | 0.014 | 0.895 | 0.872 | 0.925 |
| TFT_v5_Helio_hF2 | EGLI | 0 | 0 | 0.842 | 0.544 | 0.815 |
| TFT_v5_Helio_hF2 | GRAH | 0 | 0.003 | 0.524 | 0.416 | 0.519 |
| TFT_v5_Helio_hF2 | JICA | 0.002 | 0.001 | 0.622 | 0.587 | 0.881 |
| TFT_v5_Helio_hF2 | MILL | 0 | 0.001 | 0.597 | 0.899 | 0.617 |
| TFT_v5_Helio_hF2 | PRUH | 0 | 0 | 0.721 | 0.31 | 0.7 |
| TFT_v5_Helio_hmF2 | EGLI | 0 | 0.006 | 0.196 | 0.811 | 0.651 |
| TFT_v5_Helio_hmF2 | GRAH | 0 | 0 | 0.197 | 0.818 | 0.892 |
| TFT_v5_Helio_hmF2 | JICA | 0.003 | 0.014 | 0.336 | 0.75 | 0.962 |
| TFT_v5_Helio_hmF2 | MILL | 0 | 0.005 | 0.501 | 0.796 | 0.806 |
| TFT_v5_Helio_hmF2 | PRUH | 0.003 | 0.002 | 0.886 | 0.849 | 0.398 |
