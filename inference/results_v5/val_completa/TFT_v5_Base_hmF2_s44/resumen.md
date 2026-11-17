# Validación completa contra subconjunto — TFT_v5_Base_hmF2_s44

Mejor época: subconjunto 2, validación completa 2; en el entrenamiento (val_loss de Darts) 2. Una diferencia con IC que cruza 0 es indistinguible de la mejor.

| universo | n_ventanas | epoca | pinball | MAE | dif_vs_mejor | dif_lo | dif_hi | mejor |
|---|---|---|---|---|---|---|---|---|
| subconjunto | 27000 | 0 | 6.27939 | 19.4596 | 0.12539 | 0.09624 | 0.1561 | False |
| subconjunto | 27000 | 1 | 6.22123 | 19.1835 | 0.06722 | 0.03995 | 0.09581 | False |
| subconjunto | 27000 | 2 | 6.154 | 19.0214 | 0 | 0 | 0 | True |
| subconjunto | 27000 | 3 | 6.16296 | 19.1064 | 0.00896 | -0.02205 | 0.04125 | False |
| subconjunto | 27000 | 4 | 6.19049 | 19.1399 | 0.03648 | 0.00954 | 0.06553 | False |
| subconjunto | 27000 | 5 | 6.26129 | 19.1883 | 0.10729 | 0.07619 | 0.13765 | False |
| completa | 134463 | 0 | 6.089 | 18.8217 | 0.13519 | 0.11316 | 0.15663 | False |
| completa | 134463 | 1 | 6.02354 | 18.559 | 0.06973 | 0.05062 | 0.08949 | False |
| completa | 134463 | 2 | 5.95381 | 18.3697 | 0 | 0 | 0 | True |
| completa | 134463 | 3 | 5.96898 | 18.4928 | 0.01518 | -0.00621 | 0.03769 | False |
| completa | 134463 | 4 | 5.99151 | 18.5103 | 0.0377 | 0.01525 | 0.05907 | False |
| completa | 134463 | 5 | 6.03917 | 18.5138 | 0.08536 | 0.06459 | 0.10893 | False |
