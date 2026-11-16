# Error según el relleno del contexto (v5)

Ventanas de predict_v5 (bloques y 2024–2025), MAE en pasos observados del horizonte. `habilidad_vs_PersDiurna` controla la dificultad: si cae al subir el relleno, los valores rellenados estorban al TFT.

## TFT_v5_Base_foF2

| grupo | nivel | n_ventanas | MAE_TFT | MAE_PersDiurna | habilidad_vs_PersDiurna |
|---|---|---|---|---|---|
| Entrenamiento | 0 | 895 | 0.447 | 0.609 | 26.653 |
| Entrenamiento | 0-5 % | 2781 | 0.491 | 0.684 | 28.218 |
| Entrenamiento | 5-15 % | 4479 | 0.501 | 0.724 | 30.877 |
| Entrenamiento | 15-30 % | 3858 | 0.573 | 0.804 | 28.736 |
| Entrenamiento | > 30 % | 3930 | 0.535 | 0.733 | 27.12 |
| Zero-shot | 0 | 847 | 1.585 | 0.738 | -114.589 |
| Zero-shot | 0-5 % | 2959 | 1.243 | 0.663 | -87.474 |
| Zero-shot | 5-15 % | 4291 | 0.947 | 0.634 | -49.312 |
| Zero-shot | 15-30 % | 2176 | 0.753 | 0.668 | -12.735 |
| Zero-shot | > 30 % | 559 | 0.708 | 0.578 | -22.415 |

## TFT_v5_Base_hF2

| grupo | nivel | n_ventanas | MAE_TFT | MAE_PersDiurna | habilidad_vs_PersDiurna |
|---|---|---|---|---|---|
| Entrenamiento | 0 | 883 | 19.962 | 25.351 | 21.259 |
| Entrenamiento | 0-5 % | 2665 | 19.34 | 25.94 | 25.444 |
| Entrenamiento | 5-15 % | 4484 | 21.704 | 29.519 | 26.476 |
| Entrenamiento | 15-30 % | 3924 | 21.685 | 29.532 | 26.569 |
| Entrenamiento | > 30 % | 3924 | 21.379 | 28.991 | 26.256 |
| Zero-shot | 0 | 807 | 35.465 | 26.492 | -33.87 |
| Zero-shot | 0-5 % | 2871 | 33.878 | 30.279 | -11.886 |
| Zero-shot | 5-15 % | 4396 | 26.412 | 26.517 | 0.395 |
| Zero-shot | 15-30 % | 2181 | 25.659 | 29.007 | 11.54 |
| Zero-shot | > 30 % | 559 | 34.312 | 40.688 | 15.671 |

## TFT_v5_Base_hmF2

| grupo | nivel | n_ventanas | MAE_TFT | MAE_PersDiurna | habilidad_vs_PersDiurna |
|---|---|---|---|---|---|
| Entrenamiento | 0 | 884 | 15.433 | 19.721 | 21.743 |
| Entrenamiento | 0-5 % | 2786 | 17.055 | 22.229 | 23.275 |
| Entrenamiento | 5-15 % | 4343 | 18.489 | 24.201 | 23.605 |
| Entrenamiento | 15-30 % | 3989 | 19.619 | 25.575 | 23.289 |
| Entrenamiento | > 30 % | 3982 | 17.709 | 22.528 | 21.39 |
| Zero-shot | 0 | 846 | 30.967 | 21.462 | -44.286 |
| Zero-shot | 0-5 % | 2897 | 30.42 | 22.269 | -36.603 |
| Zero-shot | 5-15 % | 4391 | 25.249 | 20.231 | -24.802 |
| Zero-shot | 15-30 % | 2164 | 21.98 | 21.035 | -4.493 |
| Zero-shot | > 30 % | 579 | 26.071 | 23.259 | -12.087 |

## TFT_v5_Helio_foF2

| grupo | nivel | n_ventanas | MAE_TFT | MAE_PersDiurna | habilidad_vs_PersDiurna |
|---|---|---|---|---|---|
| Entrenamiento | 0 | 895 | 0.433 | 0.609 | 28.95 |
| Entrenamiento | 0-5 % | 2781 | 0.489 | 0.684 | 28.545 |
| Entrenamiento | 5-15 % | 4479 | 0.487 | 0.724 | 32.711 |
| Entrenamiento | 15-30 % | 3858 | 0.561 | 0.804 | 30.142 |
| Entrenamiento | > 30 % | 3930 | 0.512 | 0.733 | 30.215 |
| Zero-shot | 0 | 847 | 1.453 | 0.738 | -96.757 |
| Zero-shot | 0-5 % | 2959 | 1.176 | 0.663 | -77.366 |
| Zero-shot | 5-15 % | 4291 | 0.923 | 0.634 | -45.514 |
| Zero-shot | 15-30 % | 2176 | 0.796 | 0.668 | -19.026 |
| Zero-shot | > 30 % | 559 | 0.744 | 0.578 | -28.772 |

## TFT_v5_Helio_hF2

| grupo | nivel | n_ventanas | MAE_TFT | MAE_PersDiurna | habilidad_vs_PersDiurna |
|---|---|---|---|---|---|
| Entrenamiento | 0 | 883 | 19.738 | 25.351 | 22.141 |
| Entrenamiento | 0-5 % | 2665 | 19.286 | 25.94 | 25.653 |
| Entrenamiento | 5-15 % | 4484 | 21.596 | 29.519 | 26.84 |
| Entrenamiento | 15-30 % | 3924 | 21.588 | 29.532 | 26.898 |
| Entrenamiento | > 30 % | 3924 | 20.996 | 28.991 | 27.575 |
| Zero-shot | 0 | 807 | 32.034 | 26.492 | -20.921 |
| Zero-shot | 0-5 % | 2871 | 31.695 | 30.279 | -4.674 |
| Zero-shot | 5-15 % | 4396 | 25.058 | 26.517 | 5.502 |
| Zero-shot | 15-30 % | 2181 | 24.841 | 29.007 | 14.36 |
| Zero-shot | > 30 % | 559 | 33.103 | 40.688 | 18.643 |

## TFT_v5_Helio_hmF2

| grupo | nivel | n_ventanas | MAE_TFT | MAE_PersDiurna | habilidad_vs_PersDiurna |
|---|---|---|---|---|---|
| Entrenamiento | 0 | 884 | 14.972 | 19.721 | 24.082 |
| Entrenamiento | 0-5 % | 2786 | 16.709 | 22.229 | 24.833 |
| Entrenamiento | 5-15 % | 4343 | 17.957 | 24.201 | 25.801 |
| Entrenamiento | 15-30 % | 3989 | 18.937 | 25.575 | 25.954 |
| Entrenamiento | > 30 % | 3982 | 16.944 | 22.528 | 24.788 |
| Zero-shot | 0 | 846 | 32.353 | 21.462 | -50.745 |
| Zero-shot | 0-5 % | 2897 | 29.595 | 22.269 | -32.895 |
| Zero-shot | 5-15 % | 4391 | 23.679 | 20.231 | -17.046 |
| Zero-shot | 15-30 % | 2164 | 21.464 | 21.035 | -2.042 |
| Zero-shot | > 30 % | 579 | 25 | 23.259 | -7.483 |
