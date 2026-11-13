# Cierre de Fase 0, punto 1: striping con purga, embargo y prueba de fuga

Bloques de calendario globales 2000-01-01 a 2023-12-31; 2024–2025 aparte como test_futuro. Proporciones train/val/test [0.7, 0.15, 0.15]. Embargo E = contexto + horizonte + margen (pasos). Horizonte válido = máscara corregida de foF2.

Terciles de actividad (F10.7P de los bloques, para el último B evaluado): 80 y 122 sfu.

## Ventanas utilizables, estaciones de entrenamiento (paso 1)

```
 contexto   B  n_train  n_val  n_test  n_test_futuro  train_actual  val_actual  test_actual  train_vs_actual_pct  val_vs_actual_x
      288  27   993055 284559  267397         148563       2031984       69314       149139                 48.9              4.1
      288  50  1240452 307831  289725         148563       2031984       69314       149139                 61.0              4.4
      288  81  1347295 298746  295831         148563       2031984       69314       149139                 66.3              4.3
      288 120  1393762 327476  296443         148563       2031984       69314       149139                 68.6              4.7
```

## Composición de bloques por conjunto y actividad

```
 contexto   B split  bloques_baja  bloques_moderada  bloques_alta  f107p_media
      288  27  test            15                15            17        110.0
      288  27 train            77                76            75        108.1
      288  27   val            16                17            17        109.3
      288  50  test             8                 8             9        111.1
      288  50 train            42                40            41        108.4
      288  50   val             9                10             9        107.7
      288  81  test             5                 5             6        112.2
      288  81 train            26                25            25        107.4
      288  81   val             5                 6             6        112.0
      288 120  test             3                 3             4        116.0
      288 120 train            18                17            17        108.5
      288 120   val             4                 4             4        105.8
```

## Prueba de fuga (ventanas de val y test, paso 24)

**Violaciones totales: 0** (una violación = una ventana con algún paso fuera de su conjunto o a menos de E pasos de un paso de entrenamiento utilizable).

```
 contexto   B    conjunto  ventanas_revisadas  violaciones  distancia_min_a_train_pasos
      288  27        test               16683            0                        864.0
      288  27 test_futuro               11707            0                        864.0
      288  27         val               17797            0                        864.0
      288  50        test               17780            0                        864.0
      288  50 test_futuro               11707            0                       7200.0
      288  50         val               19234            0                        864.0
      288  81        test               18016            0                        864.0
      288  81 test_futuro               11707            0                       2592.0
      288  81         val               18943            0                        864.0
      288 120        test               17865            0                        864.0
      288 120 test_futuro               11707            0                      12960.0
      288 120         val               21106            0                        864.0
```

## Por estación

```
 contexto  margen_d  embargo_pasos   B station  n_train  n_val  n_test  n_test_futuro  pct_hor_valido_train  pct_hor_valido_val  pct_hor_valido_test  pct_hor_valido_test_futuro
      288       5.0            864  27    MILL   349299 100217   90952          65390                  37.0                39.1                 36.4                        36.7
      288       5.0            864  27    JICA   323963  83233   79851          17596                   9.0                 7.2                  7.7                        30.7
      288       5.0            864  27    GRAH   319793 101109   96594          65577                  34.2                37.2                 36.2                        29.4
      288       5.0            864  27    PRUH   281763  80513   81550          69793                  39.9                45.1                 44.3                        75.0
      288       5.0            864  27    EGLI   217020  60658   49972          62458                  24.4                30.8                 19.2                        55.0
      288       5.0            864  50    MILL   437559 105012   97006          65390                  38.4                38.9                 35.3                        36.7
      288       5.0            864  50    JICA   375652 100903   89881          17596                   7.8                 8.2                 10.4                        30.7
      288       5.0            864  50    GRAH   427241 101916  102838          65577                  36.4                37.7                 34.3                        29.4
      288       5.0            864  50    PRUH   361106  88578   79845          69793                  40.7                41.4                 40.9                        75.0
      288       5.0            864  50    EGLI   263125  63930   55882          62458                  26.7                16.9                 20.6                        55.0
      288       5.0            864  81    MILL   473354 112010   95847          65390                  40.5                28.7                 33.3                        36.7
      288       5.0            864  81    JICA   426440  86550   87744          17596                   7.5                11.1                  8.4                        30.7
      288       5.0            864  81    GRAH   447501 100186  112240          65577                  38.7                28.9                 31.1                        29.4
      288       5.0            864  81    PRUH   391204  92050   77041          69793                  44.6                33.7                 37.5                        75.0
      288       5.0            864  81    EGLI   286401  62806   58474          62458                  26.5                17.4                 17.5                        55.0
      288       5.0            864 120    MILL   493889 115631   97269          65390                  37.3                34.5                 41.6                        36.7
      288       5.0            864 120    JICA   436581  90239   97269          17596                   8.7                 9.4                  6.4                        30.7
      288       5.0            864 120    GRAH   463292 121606  101905          65577                  40.0                25.0                 33.2                        29.4
      288       5.0            864 120    PRUH   409037 101431   75759          69793                  43.8                36.1                 37.4                        75.0
      288       5.0            864 120    EGLI   292465  76706   55855          62458                  27.9                26.2                  2.8                        55.0
```

Regla fijada de antemano (máximo de ventanas de entrenamiento con >= 5 bloques de cada clase en val y en test): contexto 288: B = 81 días
