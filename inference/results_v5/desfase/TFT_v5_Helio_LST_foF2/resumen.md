# Desfase artificial del reloj: TFT_v5_Helio_LST_foF2 (resumen rehecho)


desfase_v5.py (A4, 20-nov): desfase artificial del reloj. Solo inferencia.

Pregunta: ¿el fallo del zero-shot con hora UT es un fallo de FASE que depende de la diferencia de hora local? La prueba causal
directa: en las estaciones de entrenamiento (donde el modelo funciona) se desplaza el índice temporal de cada ventana k horas
(k = −6 … +6) y se mide el MAE contra k. Al desplazar el índice, los codificadores cíclicos de Darts (hora UT, día del año)
ven una hora distinta mientras los datos (target, covariables pasadas y futuras, estáticas) quedan iguales: es exactamente lo
que le pasa al modelo con hora UT cuando lo llevan a una longitud nueva. En el modelo con hora solar local (LST) no hay
codificador de hora, así que el mismo desplazamiento no debería cambiar nada (control): la hora local es una columna de datos.
En el modelo con SZA el codificador de hora UT se desplaza pero el cosSZA sigue correcto (control intermedio).

Luego se compara la curva MAE(k) con el MAE real en zero-shot de las 18 estaciones contra su desfase en horas respecto de la
estación entrenada más cercana en longitud (tablas/zeroshot_distancia.csv, columna desfase_horas).

Uso: python inference/scripts/desfase_v5.py --name TFT_v5_Helio_hmF2 [--k_max 6] [--paso_h 1]
Salida: inference/results_v5/desfase/{NAME}/ (ventanas.parquet con el MAE por ventana y k, resumen.csv, resumen.md)
        y results_v5/tablas/desfase_artificial.csv (se acumula una fila por modelo, estación, fuente y k).

## MAE(k) y degradación respecto de k = 0 (fuente ambas)

| ambito | k_h | n | MAE | degradacion_pct | degradacion_lo | degradacion_hi | MAE_0_1h | MAE_5_6h |
|---|---|---|---|---|---|---|---|---|
| Entrenamiento | -6 | 1200 | 0.54 | 0.01 | -0.04 | 0.05 | 0.37 | 0.62 |
| Zero-shot | -6 | 800 | 0.53 | 0.01 | -0.03 | 0.06 | 0.39 | 0.58 |
| Entrenamiento | -5 | 1200 | 0.54 | -0 | -0.04 | 0.04 | 0.37 | 0.62 |
| Zero-shot | -5 | 800 | 0.53 | 0.01 | -0.04 | 0.05 | 0.39 | 0.58 |
| Entrenamiento | -4 | 1200 | 0.54 | 0 | -0.03 | 0.04 | 0.37 | 0.62 |
| Zero-shot | -4 | 800 | 0.53 | 0 | -0.04 | 0.04 | 0.39 | 0.58 |
| Entrenamiento | -3 | 1200 | 0.54 | -0 | -0.03 | 0.02 | 0.37 | 0.62 |
| Zero-shot | -3 | 800 | 0.53 | -0 | -0.03 | 0.03 | 0.39 | 0.58 |
| Entrenamiento | -2 | 1200 | 0.54 | -0 | -0.02 | 0.01 | 0.37 | 0.62 |
| Zero-shot | -2 | 800 | 0.53 | -0.01 | -0.03 | 0.02 | 0.39 | 0.58 |
| Entrenamiento | -1 | 1200 | 0.54 | -0 | -0.01 | 0.01 | 0.37 | 0.62 |
| Zero-shot | -1 | 800 | 0.53 | 0 | -0.01 | 0.01 | 0.39 | 0.58 |
| Entrenamiento | 0 | 1200 | 0.54 | 0 | 0 | 0 | 0.37 | 0.62 |
| Zero-shot | 0 | 800 | 0.53 | 0 | 0 | 0 | 0.39 | 0.58 |
| Entrenamiento | 1 | 1200 | 0.54 | -0 | -0.01 | 0.01 | 0.37 | 0.62 |
| Zero-shot | 1 | 800 | 0.53 | -0 | -0.01 | 0 | 0.39 | 0.58 |
| Entrenamiento | 2 | 1200 | 0.54 | -0.01 | -0.02 | 0.01 | 0.37 | 0.62 |
| Zero-shot | 2 | 800 | 0.53 | -0.01 | -0.03 | 0 | 0.39 | 0.58 |
| Entrenamiento | 3 | 1200 | 0.54 | -0.01 | -0.03 | 0 | 0.37 | 0.62 |
| Zero-shot | 3 | 800 | 0.53 | -0.03 | -0.05 | -0 | 0.39 | 0.58 |
| Entrenamiento | 4 | 1200 | 0.54 | -0.02 | -0.04 | 0 | 0.37 | 0.62 |
| Zero-shot | 4 | 800 | 0.53 | -0.03 | -0.06 | -0 | 0.39 | 0.58 |
| Entrenamiento | 5 | 1200 | 0.54 | -0.02 | -0.04 | 0 | 0.37 | 0.62 |
| Zero-shot | 5 | 800 | 0.53 | -0.04 | -0.07 | -0 | 0.39 | 0.58 |
| Entrenamiento | 6 | 1200 | 0.54 | -0.02 | -0.05 | 0.01 | 0.37 | 0.62 |
| Zero-shot | 6 | 800 | 0.53 | -0.04 | -0.08 | 0 | 0.39 | 0.58 |

## Por estación (fuente ambas)

| ambito | -6.0 | -5.0 | -4.0 | -3.0 | -2.0 | -1.0 | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 |
| GRAH | -0 | -0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| JICA | 0 | -0 | -0 | -0 | -0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 |
| MILL | 0 | 0 | 0 | 0 | -0 | -0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 |
| PRUH | -0 | -0 | -0 | -0 | -0 | -0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 |

## Referencia: zero-shot real (zs18, periodo de prueba) contra el desfase natural en horas

| ambito | entrenada | lat | lon | dist_lon_min | desfase_horas | MAE | hab_IRI |
|---|---|---|---|---|---|---|---|
| MILL | True | 42.6 | -71.5 | 0 | 0 | 0.42 | 41.34 |
| JICA | True | -12 | -76.8 | 0 | 0 | 0.71 | 28.52 |
| GRAH | True | -33.3 | 26.5 | 0 | 0 | 0.39 | 36.38 |
| MADI | False | -22.4 | 30.9 | 4.4 | 0.29 | 0.54 | 10.9 |
| LOUI | False | -28.5 | 21.2 | 5.3 | 0.35 | 0.46 | 35.05 |
| NICO | False | 35 | 33.2 | 6.7 | 0.45 | 0.65 | 22.08 |
| HERM | False | -34.4 | 19.2 | 7.3 | 0.49 | 0.38 | 32.15 |
| EGLI | False | 30.5 | -86.5 | 9.7 | 0.65 | 0.55 | 27.64 |
| BOA_ | False | 2.8 | -60.7 | 10.8 | 0.72 | 1.41 | -20.88 |
| MOSC | False | 55.5 | 37.3 | 10.8 | 0.72 | 0.53 | 10.31 |
| PRUH | False | 50 | 14.6 | 11.9 | 0.79 | 0.46 | 23.7 |
| PORT | False | -51.6 | -57.9 | 13.6 | 0.91 | 1.21 | -22.44 |
| CACH | False | -22.7 | -45 | 26.5 | 1.77 | 1.22 | -7.53 |
| CHIL | False | 51.5 | -0.6 | 27.1 | 1.81 | 0.49 | 23.83 |
| FORT | False | -3.9 | -38.4 | 33.1 | 2.21 | 1.15 | 11.45 |
| ASCE | False | -8 | -14.4 | 40.9 | 2.73 | 1.32 | -4.79 |
| LUAL | False | 21.4 | -158.1 | 81.3 | 5.42 | 1.1 | -2.08 |
| LEAR | False | -21.8 | 114.1 | 87.6 | 5.84 | 0.62 | 31.5 |
| JEJU | False | 33.4 | 126.3 | 99.8 | 6.65 | 0.75 | 28.26 |
| KWAJ | False | 9 | 167.2 | 116 | 7.73 | 1.05 | 16.13 |
| GUAM | False | 13.6 | 144.9 | 118.4 | 7.89 | 1.2 | -10.98 |

Lectura: si el fallo es de fase, la degradación artificial a k horas en las estaciones entrenadas debería parecerse a la degradación natural de las estaciones no vistas con ese desfase (misma latitud).
