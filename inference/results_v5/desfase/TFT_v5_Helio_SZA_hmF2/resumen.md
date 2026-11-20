# Desfase artificial del reloj: TFT_v5_Helio_SZA_hmF2 (resumen rehecho)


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
| Entrenamiento | -6 | 1200 | 27.55 | 47.77 | 43.56 | 52.17 | 20.69 | 31.6 |
| Zero-shot | -6 | 800 | 29.52 | 42.8 | 38.11 | 47.87 | 20.32 | 35.47 |
| Entrenamiento | -5 | 1200 | 25.36 | 36 | 32.23 | 39.84 | 19.48 | 28.96 |
| Zero-shot | -5 | 800 | 27.87 | 34.84 | 31.04 | 39.21 | 19.69 | 33.07 |
| Entrenamiento | -4 | 1200 | 23.04 | 23.61 | 20.62 | 26.72 | 18.51 | 25.57 |
| Zero-shot | -4 | 800 | 26.07 | 26.14 | 22.9 | 29.7 | 19.09 | 30.52 |
| Entrenamiento | -3 | 1200 | 21.08 | 13.09 | 10.6 | 15.37 | 17.6 | 22.95 |
| Zero-shot | -3 | 800 | 24.24 | 17.29 | 14.21 | 20.52 | 18.51 | 28.03 |
| Entrenamiento | -2 | 1200 | 19.81 | 6.26 | 4.42 | 7.99 | 16.92 | 21.02 |
| Zero-shot | -2 | 800 | 22.64 | 9.52 | 7.44 | 11.87 | 17.86 | 25.72 |
| Entrenamiento | -1 | 1200 | 18.91 | 1.45 | 0.53 | 2.31 | 16.38 | 20.05 |
| Zero-shot | -1 | 800 | 21.39 | 3.46 | 2.26 | 4.76 | 17.27 | 24.2 |
| Entrenamiento | 0 | 1200 | 18.64 | 0 | 0 | 0 | 16.13 | 19.83 |
| Zero-shot | 0 | 800 | 20.67 | 0 | 0 | 0 | 16.85 | 23.42 |
| Entrenamiento | 1 | 1200 | 19.12 | 2.57 | 1.66 | 3.43 | 16.21 | 20.35 |
| Zero-shot | 1 | 800 | 20.52 | -0.7 | -1.86 | 0.59 | 16.79 | 22.95 |
| Entrenamiento | 2 | 1200 | 20.25 | 8.63 | 6.99 | 10.25 | 16.65 | 21.71 |
| Zero-shot | 2 | 800 | 20.78 | 0.53 | -1.41 | 2.58 | 17.16 | 22.93 |
| Entrenamiento | 3 | 1200 | 21.86 | 17.27 | 14.9 | 19.69 | 17.43 | 23.64 |
| Zero-shot | 3 | 800 | 21.23 | 2.7 | -0.61 | 6.1 | 17.71 | 23.11 |
| Entrenamiento | 4 | 1200 | 23.91 | 28.25 | 25.02 | 31.32 | 18.55 | 26.2 |
| Zero-shot | 4 | 800 | 21.8 | 5.45 | 1.54 | 9.88 | 18.26 | 23.65 |
| Entrenamiento | 5 | 1200 | 26.23 | 40.67 | 37.06 | 43.94 | 19.78 | 29.27 |
| Zero-shot | 5 | 800 | 22.9 | 10.79 | 5.52 | 15.51 | 18.84 | 24.86 |
| Entrenamiento | 6 | 1200 | 28.77 | 54.3 | 50.02 | 58.74 | 20.86 | 32.49 |
| Zero-shot | 6 | 800 | 24.71 | 19.56 | 14.36 | 25.39 | 19.57 | 27.17 |

## Por estación (fuente ambas)

| ambito | -6.0 | -5.0 | -4.0 | -3.0 | -2.0 | -1.0 | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | 24.9 | 14 | 5.2 | -1.7 | -5.5 | -4.9 | 0 | 9 | 20 | 31.7 | 43.1 | 56 | 70.1 |
| GRAH | 34.8 | 25.8 | 16.1 | 8.9 | 4.3 | 1.3 | 0 | 1.4 | 5.6 | 11.4 | 20.8 | 31.6 | 42.5 |
| JICA | 49.6 | 37.8 | 23.9 | 11.7 | 5.8 | 1.7 | 0 | 0.1 | 3.1 | 10.3 | 20.2 | 30.8 | 41.7 |
| MILL | 56.9 | 42.5 | 30.1 | 19 | 8.8 | 1.2 | 0 | 7.4 | 19.6 | 33 | 46.9 | 63.5 | 83.6 |
| PRUH | 57.2 | 51.7 | 43.1 | 32.6 | 21.6 | 10.2 | 0 | -8.6 | -15.2 | -20.7 | -25 | -25.7 | -21.3 |

## Referencia: zero-shot real (zs18, periodo de prueba) contra el desfase natural en horas

| ambito | entrenada | lat | lon | dist_lon_min | desfase_horas | MAE | hab_IRI |
|---|---|---|---|---|---|---|---|
| MILL | True | 42.6 | -71.5 | 0 | 0 | 15.86 | 36.25 |
| JICA | True | -12 | -76.8 | 0 | 0 | 25.54 | 39.86 |
| GRAH | True | -33.3 | 26.5 | 0 | 0 | 14.72 | 42.36 |
| MADI | False | -22.4 | 30.9 | 4.4 | 0.29 | 17.71 | 41.01 |
| LOUI | False | -28.5 | 21.2 | 5.3 | 0.35 | 14.63 | 46.76 |
| NICO | False | 35 | 33.2 | 6.7 | 0.45 | 27.98 | -7.39 |
| HERM | False | -34.4 | 19.2 | 7.3 | 0.49 | 14.61 | 42.2 |
| EGLI | False | 30.5 | -86.5 | 9.7 | 0.65 | 18.03 | 23.87 |
| BOA_ | False | 2.8 | -60.7 | 10.8 | 0.72 | 40.55 | -11.63 |
| MOSC | False | 55.5 | 37.3 | 10.8 | 0.72 | 23.46 | 9.16 |
| PRUH | False | 50 | 14.6 | 11.9 | 0.79 | 21.16 | 0.49 |
| PORT | False | -51.6 | -57.9 | 13.6 | 0.91 | 35.62 | -36.53 |
| CACH | False | -22.7 | -45 | 26.5 | 1.77 | 32.16 | -4.28 |
| CHIL | False | 51.5 | -0.6 | 27.1 | 1.81 | 21.05 | 17.4 |
| FORT | False | -3.9 | -38.4 | 33.1 | 2.21 | 34.72 | -3.57 |
| ASCE | False | -8 | -14.4 | 40.9 | 2.73 | 23.46 | 9.46 |
| LUAL | False | 21.4 | -158.1 | 81.3 | 5.42 | 26.57 | 15.51 |
| LEAR | False | -21.8 | 114.1 | 87.6 | 5.84 | 28.49 | -14.97 |
| JEJU | False | 33.4 | 126.3 | 99.8 | 6.65 | 35.41 | -56.61 |
| KWAJ | False | 9 | 167.2 | 116 | 7.73 | 34.04 | -3.15 |
| GUAM | False | 13.6 | 144.9 | 118.4 | 7.89 | 36.98 | -4.39 |

Lectura: si el fallo es de fase, la degradación artificial a k horas en las estaciones entrenadas debería parecerse a la degradación natural de las estaciones no vistas con ese desfase (misma latitud).
