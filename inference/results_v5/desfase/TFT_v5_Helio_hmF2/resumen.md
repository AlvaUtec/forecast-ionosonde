# Desfase artificial del reloj: TFT_v5_Helio_hmF2 (resumen rehecho)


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
| Entrenamiento | -6 | 1200 | 37.06 | 100.04 | 93.1 | 107.14 | 30.87 | 37.66 |
| Zero-shot | -6 | 800 | 34.5 | 33.28 | 28.61 | 38.23 | 26.58 | 36.42 |
| Entrenamiento | -5 | 1200 | 33.99 | 83.43 | 77.3 | 89.54 | 29.08 | 35.22 |
| Zero-shot | -5 | 800 | 32.35 | 24.96 | 21.14 | 28.52 | 25.11 | 34.81 |
| Entrenamiento | -4 | 1200 | 30.82 | 66.37 | 61.5 | 71.37 | 26.7 | 32.53 |
| Zero-shot | -4 | 800 | 30.6 | 18.19 | 15.2 | 21.24 | 23.72 | 33.78 |
| Entrenamiento | -3 | 1200 | 27.53 | 48.6 | 44.95 | 52.64 | 24.6 | 28.62 |
| Zero-shot | -3 | 800 | 29.02 | 12.1 | 9.59 | 14.81 | 22.87 | 31.77 |
| Entrenamiento | -2 | 1200 | 24.15 | 30.37 | 27.29 | 33.51 | 21.76 | 25.42 |
| Zero-shot | -2 | 800 | 27.5 | 6.21 | 4.45 | 8.17 | 22.2 | 30.05 |
| Entrenamiento | -1 | 1200 | 20.66 | 11.52 | 9.9 | 13.19 | 18.69 | 21.93 |
| Zero-shot | -1 | 800 | 26.07 | 0.69 | -0.48 | 1.81 | 21.11 | 28.71 |
| Entrenamiento | 0 | 1200 | 18.53 | 0 | 0 | 0 | 16.42 | 19.48 |
| Zero-shot | 0 | 800 | 25.89 | 0 | 0 | 0 | 21.03 | 28.53 |
| Entrenamiento | 1 | 1200 | 20.74 | 11.93 | 10.46 | 13.4 | 17.24 | 22.34 |
| Zero-shot | 1 | 800 | 25.81 | -0.32 | -1.56 | 1.33 | 20.99 | 28.13 |
| Entrenamiento | 2 | 1200 | 24.53 | 32.38 | 29.38 | 35.18 | 19.41 | 26.7 |
| Zero-shot | 2 | 800 | 25.83 | -0.24 | -2.72 | 2.62 | 21.32 | 27.74 |
| Entrenamiento | 3 | 1200 | 28.21 | 52.25 | 48.12 | 56.33 | 21.96 | 30.31 |
| Zero-shot | 3 | 800 | 26.29 | 1.53 | -2.86 | 5.29 | 21.83 | 28.02 |
| Entrenamiento | 4 | 1200 | 31.92 | 72.26 | 67.2 | 76.83 | 24.18 | 34.29 |
| Zero-shot | 4 | 800 | 27.16 | 4.9 | 0.26 | 9.6 | 22.89 | 28.48 |
| Entrenamiento | 5 | 1200 | 35.38 | 90.95 | 85.23 | 96.65 | 26.4 | 37.99 |
| Zero-shot | 5 | 800 | 28.18 | 8.85 | 2.4 | 15.15 | 23.79 | 28.91 |
| Entrenamiento | 6 | 1200 | 38.31 | 106.75 | 100.57 | 113.31 | 28.67 | 40.37 |
| Zero-shot | 6 | 800 | 29.9 | 15.51 | 8.38 | 22.15 | 25.26 | 30.59 |

## Por estación (fuente ambas)

| ambito | -6.0 | -5.0 | -4.0 | -3.0 | -2.0 | -1.0 | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | 54.1 | 38.1 | 22 | 5.8 | -6.8 | -11.9 | 0 | 18 | 37 | 57.8 | 79.2 | 99 | 111.6 |
| GRAH | 97.2 | 83.6 | 68.6 | 51.9 | 34 | 12.5 | 0 | 16.4 | 36.7 | 55.3 | 71.8 | 86.8 | 99.7 |
| JICA | 98.7 | 82.8 | 67.2 | 50.1 | 31.2 | 12.8 | 0 | 8.5 | 27.8 | 45.8 | 63.6 | 77.2 | 87.5 |
| MILL | 104.5 | 84.3 | 63.1 | 43.5 | 26 | 8.8 | 0 | 13 | 35.2 | 59 | 85.4 | 114.9 | 141.4 |
| PRUH | 20.3 | 16.7 | 15.8 | 16 | 14.3 | 8.5 | 0 | -11.7 | -23.5 | -33.6 | -41.5 | -47.4 | -44.5 |

## Referencia: zero-shot real (zs18, periodo de prueba) contra el desfase natural en horas

| ambito | entrenada | lat | lon | dist_lon_min | desfase_horas | MAE | hab_IRI |
|---|---|---|---|---|---|---|---|
| MILL | True | 42.6 | -71.5 | 0 | 0 | 15.93 | 36 |
| JICA | True | -12 | -76.8 | 0 | 0 | 24.98 | 41.19 |
| GRAH | True | -33.3 | 26.5 | 0 | 0 | 14.7 | 42.46 |
| MADI | False | -22.4 | 30.9 | 4.4 | 0.29 | 17.38 | 42.11 |
| LOUI | False | -28.5 | 21.2 | 5.3 | 0.35 | 15.15 | 44.85 |
| NICO | False | 35 | 33.2 | 6.7 | 0.45 | 34.73 | -33.3 |
| HERM | False | -34.4 | 19.2 | 7.3 | 0.49 | 15.25 | 39.67 |
| EGLI | False | 30.5 | -86.5 | 9.7 | 0.65 | 19.43 | 17.96 |
| BOA_ | False | 2.8 | -60.7 | 10.8 | 0.72 | 37.41 | -2.99 |
| MOSC | False | 55.5 | 37.3 | 10.8 | 0.72 | 32.03 | -23.99 |
| PRUH | False | 50 | 14.6 | 11.9 | 0.79 | 30.11 | -41.57 |
| PORT | False | -51.6 | -57.9 | 13.6 | 0.91 | 38.01 | -45.68 |
| CACH | False | -22.7 | -45 | 26.5 | 1.77 | 36.52 | -18.42 |
| CHIL | False | 51.5 | -0.6 | 27.1 | 1.81 | 29.94 | -17.5 |
| FORT | False | -3.9 | -38.4 | 33.1 | 2.21 | 43.92 | -31.01 |
| ASCE | False | -8 | -14.4 | 40.9 | 2.73 | 33.37 | -28.78 |
| LUAL | False | 21.4 | -158.1 | 81.3 | 5.42 | 32.23 | -2.46 |
| LEAR | False | -21.8 | 114.1 | 87.6 | 5.84 | 33.09 | -33.52 |
| JEJU | False | 33.4 | 126.3 | 99.8 | 6.65 | 42.04 | -85.93 |
| KWAJ | False | 9 | 167.2 | 116 | 7.73 | 32.81 | 0.58 |
| GUAM | False | 13.6 | 144.9 | 118.4 | 7.89 | 28.2 | 20.39 |

Lectura: si el fallo es de fase, la degradación artificial a k horas en las estaciones entrenadas debería parecerse a la degradación natural de las estaciones no vistas con ese desfase (misma latitud).
