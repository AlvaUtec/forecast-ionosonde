# Desfase artificial del reloj: TFT_v5_Helio_LST_hmF2 (resumen rehecho)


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
| Entrenamiento | -6 | 1200 | 18.95 | 0.02 | -0.02 | 0.06 | 16.81 | 19.87 |
| Zero-shot | -6 | 800 | 17.21 | -0.01 | -0.03 | 0.02 | 15.76 | 17.69 |
| Entrenamiento | -5 | 1200 | 18.95 | 0.02 | -0.01 | 0.06 | 16.82 | 19.86 |
| Zero-shot | -5 | 800 | 17.21 | -0.01 | -0.04 | 0.01 | 15.76 | 17.69 |
| Entrenamiento | -4 | 1200 | 18.95 | 0.02 | -0.01 | 0.05 | 16.82 | 19.86 |
| Zero-shot | -4 | 800 | 17.21 | -0.01 | -0.03 | 0 | 15.76 | 17.69 |
| Entrenamiento | -3 | 1200 | 18.95 | 0.01 | -0.01 | 0.04 | 16.82 | 19.85 |
| Zero-shot | -3 | 800 | 17.21 | -0 | -0.02 | 0.01 | 15.76 | 17.69 |
| Entrenamiento | -2 | 1200 | 18.95 | 0.01 | -0 | 0.03 | 16.83 | 19.85 |
| Zero-shot | -2 | 800 | 17.21 | -0 | -0.01 | 0 | 15.76 | 17.69 |
| Entrenamiento | -1 | 1200 | 18.95 | 0 | -0 | 0.01 | 16.83 | 19.85 |
| Zero-shot | -1 | 800 | 17.21 | -0 | -0.01 | 0 | 15.76 | 17.69 |
| Entrenamiento | 0 | 1200 | 18.95 | 0 | 0 | 0 | 16.83 | 19.85 |
| Zero-shot | 0 | 800 | 17.21 | 0 | 0 | 0 | 15.76 | 17.7 |
| Entrenamiento | 1 | 1200 | 18.95 | -0.01 | -0.01 | 0 | 16.83 | 19.85 |
| Zero-shot | 1 | 800 | 17.21 | 0 | 0 | 0.01 | 15.76 | 17.7 |
| Entrenamiento | 2 | 1200 | 18.95 | -0.01 | -0.02 | 0.01 | 16.83 | 19.85 |
| Zero-shot | 2 | 800 | 17.21 | 0 | -0 | 0.01 | 15.76 | 17.69 |
| Entrenamiento | 3 | 1200 | 18.95 | -0.01 | -0.03 | 0.01 | 16.83 | 19.85 |
| Zero-shot | 3 | 800 | 17.21 | -0 | -0.01 | 0.01 | 15.76 | 17.69 |
| Entrenamiento | 4 | 1200 | 18.95 | -0.01 | -0.03 | 0.01 | 16.83 | 19.85 |
| Zero-shot | 4 | 800 | 17.21 | -0 | -0.02 | 0 | 15.76 | 17.69 |
| Entrenamiento | 5 | 1200 | 18.94 | -0.01 | -0.04 | 0.01 | 16.83 | 19.85 |
| Zero-shot | 5 | 800 | 17.21 | -0 | -0.02 | 0.01 | 15.76 | 17.69 |
| Entrenamiento | 6 | 1200 | 18.94 | -0.01 | -0.04 | 0.01 | 16.83 | 19.85 |
| Zero-shot | 6 | 800 | 17.21 | 0 | -0.01 | 0.01 | 15.76 | 17.69 |

## Por estación (fuente ambas)

| ambito | -6.0 | -5.0 | -4.0 | -3.0 | -2.0 | -1.0 | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | -0 | -0 | -0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GRAH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 | 0 |
| JICA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 |
| MILL | 0 | 0 | 0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 |
| PRUH | -0 | -0 | -0 | -0 | -0 | 0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 |

## Referencia: zero-shot real (zs18, periodo de prueba) contra el desfase natural en horas

| ambito | entrenada | lat | lon | dist_lon_min | desfase_horas | MAE | hab_IRI |
|---|---|---|---|---|---|---|---|
| MILL | True | 42.6 | -71.5 | 0 | 0 | 15.88 | 36.19 |
| JICA | True | -12 | -76.8 | 0 | 0 | 25.44 | 40.11 |
| GRAH | True | -33.3 | 26.5 | 0 | 0 | 14.73 | 42.32 |
| MADI | False | -22.4 | 30.9 | 4.4 | 0.29 | 17.85 | 40.54 |
| LOUI | False | -28.5 | 21.2 | 5.3 | 0.35 | 14.49 | 47.27 |
| NICO | False | 35 | 33.2 | 6.7 | 0.45 | 18.11 | 30.47 |
| HERM | False | -34.4 | 19.2 | 7.3 | 0.49 | 14.25 | 43.63 |
| EGLI | False | 30.5 | -86.5 | 9.7 | 0.65 | 17.45 | 26.32 |
| BOA_ | False | 2.8 | -60.7 | 10.8 | 0.72 | 41.63 | -14.59 |
| MOSC | False | 55.5 | 37.3 | 10.8 | 0.72 | 14.44 | 44.08 |
| PRUH | False | 50 | 14.6 | 11.9 | 0.79 | 15.49 | 27.15 |
| PORT | False | -51.6 | -57.9 | 13.6 | 0.91 | 30.43 | -16.65 |
| CACH | False | -22.7 | -45 | 26.5 | 1.77 | 31.98 | -3.71 |
| CHIL | False | 51.5 | -0.6 | 27.1 | 1.81 | 18.03 | 29.25 |
| FORT | False | -3.9 | -38.4 | 33.1 | 2.21 | 33.93 | -1.21 |
| ASCE | False | -8 | -14.4 | 40.9 | 2.73 | 30.28 | -16.85 |
| LUAL | False | 21.4 | -158.1 | 81.3 | 5.42 | 29.25 | 6.99 |
| LEAR | False | -21.8 | 114.1 | 87.6 | 5.84 | 20.2 | 18.5 |
| JEJU | False | 33.4 | 126.3 | 99.8 | 6.65 | 18.32 | 18.99 |
| KWAJ | False | 9 | 167.2 | 116 | 7.73 | 41.1 | -24.52 |
| GUAM | False | 13.6 | 144.9 | 118.4 | 7.89 | 36.87 | -4.1 |

Lectura: si el fallo es de fase, la degradación artificial a k horas en las estaciones entrenadas debería parecerse a la degradación natural de las estaciones no vistas con ese desfase (misma latitud).
