# Validación completa contra subconjunto — TFT_v5_Base_hmF2_s43

Mejor época: subconjunto 1, validación completa 1; en el entrenamiento (val_loss de Darts) 1. Una diferencia con IC que cruza 0 es indistinguible de la mejor.

| universo | n_ventanas | epoca | pinball | MAE | dif_vs_mejor | dif_lo | dif_hi | mejor |
|---|---|---|---|---|---|---|---|---|
| subconjunto | 27000 | 0 | 6.33318 | 19.6105 | 0.13197 | 0.09832 | 0.16695 | False |
| subconjunto | 27000 | 1 | 6.2012 | 19.2271 | 0 | 0 | 0 | True |
| subconjunto | 27000 | 2 | 6.28777 | 19.3813 | 0.08657 | 0.04688 | 0.12683 | False |
| subconjunto | 27000 | 3 | 6.35247 | 19.6714 | 0.15126 | 0.11143 | 0.19035 | False |
| subconjunto | 27000 | 4 | 6.3323 | 19.4551 | 0.1311 | 0.09542 | 0.16647 | False |
| completa | 134463 | 0 | 6.13419 | 18.9512 | 0.12361 | 0.09568 | 0.15195 | False |
| completa | 134463 | 1 | 6.01058 | 18.6188 | 0 | 0 | 0 | True |
| completa | 134463 | 2 | 6.06559 | 18.6912 | 0.05501 | 0.02517 | 0.08604 | False |
| completa | 134463 | 3 | 6.13179 | 18.9926 | 0.12121 | 0.08896 | 0.15209 | False |
| completa | 134463 | 4 | 6.08778 | 18.7202 | 0.0772 | 0.04977 | 0.10474 | False |
