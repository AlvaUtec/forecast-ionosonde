# Validación completa contra subconjunto — TFT_v5_Helio_hmF2_s44

Mejor época: subconjunto 1, validación completa 1; en el entrenamiento (val_loss de Darts) 1. Una diferencia con IC que cruza 0 es indistinguible de la mejor.

| universo | n_ventanas | epoca | pinball | MAE | dif_vs_mejor | dif_lo | dif_hi | mejor |
|---|---|---|---|---|---|---|---|---|
| subconjunto | 27000 | 0 | 6.18084 | 19.1299 | 0.01813 | -0.00622 | 0.04258 | False |
| subconjunto | 27000 | 1 | 6.16272 | 19.1171 | 0 | 0 | 0 | True |
| subconjunto | 27000 | 2 | 6.23985 | 19.1002 | 0.07713 | 0.04814 | 0.10866 | False |
| subconjunto | 27000 | 3 | 6.31067 | 19.2284 | 0.14795 | 0.11031 | 0.18575 | False |
| subconjunto | 27000 | 4 | 6.35025 | 19.2883 | 0.18753 | 0.14401 | 0.23562 | False |
| completa | 134463 | 0 | 6.00566 | 18.5531 | 0.03386 | 0.01588 | 0.05336 | False |
| completa | 134463 | 1 | 5.9718 | 18.5052 | 0 | 0 | 0 | True |
| completa | 134463 | 2 | 6.01044 | 18.4211 | 0.03863 | 0.0168 | 0.06207 | False |
| completa | 134463 | 3 | 6.07307 | 18.514 | 0.10127 | 0.07516 | 0.12886 | False |
| completa | 134463 | 4 | 6.10542 | 18.5626 | 0.13362 | 0.10491 | 0.1659 | False |
