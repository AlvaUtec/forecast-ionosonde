# Validación completa contra subconjunto — TFT_v5_Helio_hmF2_s43

Mejor época: subconjunto 1, validación completa 1; en el entrenamiento (val_loss de Darts) 1. Una diferencia con IC que cruza 0 es indistinguible de la mejor.

| universo | n_ventanas | epoca | pinball | MAE | dif_vs_mejor | dif_lo | dif_hi | mejor |
|---|---|---|---|---|---|---|---|---|
| subconjunto | 27000 | 0 | 6.12634 | 18.9566 | 0.02335 | -0.00339 | 0.05125 | False |
| subconjunto | 27000 | 1 | 6.10299 | 18.7897 | 0 | 0 | 0 | True |
| subconjunto | 27000 | 2 | 6.19213 | 18.9624 | 0.08914 | 0.05971 | 0.12073 | False |
| subconjunto | 27000 | 3 | 6.14315 | 18.9155 | 0.04017 | 0.01529 | 0.0681 | False |
| subconjunto | 27000 | 4 | 6.22462 | 19.0162 | 0.12163 | 0.09448 | 0.14819 | False |
| completa | 134463 | 0 | 5.95327 | 18.3947 | 0.04116 | 0.02004 | 0.06044 | False |
| completa | 134463 | 1 | 5.9121 | 18.183 | 0 | 0 | 0 | True |
| completa | 134463 | 2 | 5.985 | 18.3215 | 0.0729 | 0.05048 | 0.09563 | False |
| completa | 134463 | 3 | 5.93533 | 18.2659 | 0.02323 | 0.00373 | 0.04407 | False |
| completa | 134463 | 4 | 5.9942 | 18.3343 | 0.08209 | 0.06069 | 0.10557 | False |
