# Desfase artificial del reloj: TFT_v5_Helio_hmF2 (last-epoch=2.ckpt)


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
| Zero-shot | -8 | 800 | 39.12 | 55.51 | 49.72 | 61.58 | 29.49 | 41.39 |
| Zero-shot | -7.75 | 800 | 38.72 | 53.92 | 47.9 | 59.02 | 29.05 | 40.79 |
| Zero-shot | -7.5 | 800 | 38.31 | 52.28 | 46.27 | 57.48 | 28.7 | 40.15 |
| Zero-shot | -7.25 | 800 | 37.88 | 50.55 | 45.26 | 56.07 | 28.34 | 39.54 |
| Zero-shot | -7 | 800 | 37.41 | 48.72 | 43.07 | 53.74 | 28.04 | 38.9 |
| Zero-shot | -6.75 | 800 | 36.95 | 46.88 | 41.84 | 52.24 | 27.68 | 38.34 |
| Zero-shot | -6.5 | 800 | 36.45 | 44.87 | 40.15 | 49.86 | 27.33 | 37.77 |
| Zero-shot | -6.25 | 800 | 35.92 | 42.79 | 38.13 | 47.68 | 27.06 | 37.2 |
| Zero-shot | -6 | 800 | 35.35 | 40.5 | 35.96 | 45.4 | 26.78 | 36.55 |
| Zero-shot | -5.75 | 800 | 34.79 | 38.27 | 34.03 | 43.38 | 26.49 | 35.95 |
| Zero-shot | -5.5 | 800 | 34.19 | 35.92 | 31.72 | 40.49 | 26.14 | 35.42 |
| Zero-shot | -5.25 | 800 | 33.63 | 33.68 | 29.68 | 37.67 | 25.87 | 35.02 |
| Zero-shot | -5 | 800 | 33.04 | 31.31 | 27.48 | 34.76 | 25.53 | 34.62 |
| Zero-shot | -4.75 | 800 | 32.52 | 29.27 | 25.65 | 33.51 | 25.26 | 34.29 |
| Zero-shot | -4.5 | 800 | 32.03 | 27.32 | 23.92 | 30.74 | 24.98 | 33.95 |
| Zero-shot | -4.25 | 800 | 31.53 | 25.33 | 21.82 | 28.5 | 24.67 | 33.62 |
| Zero-shot | -4 | 800 | 31.04 | 23.37 | 20.22 | 26.44 | 24.33 | 33.34 |
| Zero-shot | -3.75 | 800 | 30.59 | 21.61 | 18.8 | 24.47 | 24.06 | 33.06 |
| Zero-shot | -3.5 | 800 | 30.11 | 19.67 | 16.97 | 22.43 | 23.83 | 32.7 |
| Zero-shot | -3.25 | 800 | 29.59 | 17.6 | 15.08 | 20.27 | 23.54 | 32.28 |
| Zero-shot | -3 | 800 | 29.08 | 15.61 | 13.34 | 18.01 | 23.21 | 31.93 |
| Zero-shot | -2.75 | 800 | 28.61 | 13.71 | 11.31 | 16.11 | 23.01 | 31.58 |
| Zero-shot | -2.5 | 800 | 28.13 | 11.82 | 9.51 | 13.94 | 22.8 | 31.35 |
| Zero-shot | -2.25 | 800 | 27.62 | 9.81 | 7.75 | 12.01 | 22.49 | 30.98 |
| Zero-shot | -2 | 800 | 27.11 | 7.77 | 5.87 | 9.78 | 22.17 | 30.51 |
| Zero-shot | -1.75 | 800 | 26.67 | 5.99 | 4.17 | 7.55 | 22 | 29.99 |
| Zero-shot | -1.5 | 800 | 26.27 | 4.41 | 2.85 | 5.83 | 21.85 | 29.53 |
| Zero-shot | -1.25 | 800 | 25.91 | 3.01 | 1.53 | 4.28 | 21.67 | 29.1 |
| Zero-shot | -1 | 800 | 25.61 | 1.81 | 0.61 | 2.94 | 21.4 | 28.74 |
| Zero-shot | -0.75 | 800 | 25.43 | 1.07 | 0.14 | 2.02 | 21.27 | 28.48 |
| Zero-shot | -0.5 | 800 | 25.3 | 0.58 | -0.1 | 1.3 | 21.28 | 28.35 |
| Zero-shot | -0.25 | 800 | 25.22 | 0.25 | -0.15 | 0.59 | 21.31 | 28.24 |
| Zero-shot | 0 | 800 | 25.16 | 0 | 0 | 0 | 21.36 | 28.1 |
| Zero-shot | 0.25 | 800 | 25.12 | -0.16 | -0.46 | 0.2 | 21.3 | 28 |
| Zero-shot | 0.5 | 800 | 25.08 | -0.32 | -0.98 | 0.46 | 21.27 | 27.92 |
| Zero-shot | 0.75 | 800 | 25.04 | -0.47 | -1.37 | 0.49 | 21.2 | 27.92 |
| Zero-shot | 1 | 800 | 24.97 | -0.73 | -2.18 | 0.84 | 21.21 | 27.86 |
| Zero-shot | 1.25 | 800 | 24.95 | -0.83 | -2.52 | 0.83 | 21.19 | 27.85 |
| Zero-shot | 1.5 | 800 | 24.91 | -0.98 | -2.84 | 1.18 | 21.22 | 27.84 |
| Zero-shot | 1.75 | 800 | 24.91 | -0.99 | -3.28 | 1.36 | 21.27 | 27.86 |
| Zero-shot | 2 | 800 | 24.92 | -0.96 | -3.38 | 2.06 | 21.46 | 27.87 |
| Zero-shot | 2.25 | 800 | 24.97 | -0.73 | -3.76 | 2.14 | 21.58 | 27.9 |
| Zero-shot | 2.5 | 800 | 25.01 | -0.58 | -3.89 | 2.5 | 21.55 | 28.06 |
| Zero-shot | 2.75 | 800 | 25.12 | -0.15 | -3.37 | 3.55 | 21.58 | 28.31 |
| Zero-shot | 3 | 800 | 25.25 | 0.37 | -3.05 | 4.56 | 21.62 | 28.59 |
| Zero-shot | 3.25 | 800 | 25.41 | 1.01 | -2.82 | 4.83 | 21.76 | 28.91 |
| Zero-shot | 3.5 | 800 | 25.6 | 1.74 | -1.88 | 6.05 | 21.83 | 29.2 |
| Zero-shot | 3.75 | 800 | 25.81 | 2.59 | -1.72 | 7.08 | 22.02 | 29.44 |
| Zero-shot | 4 | 800 | 26.03 | 3.46 | -1.57 | 8.46 | 22.15 | 29.64 |
| Zero-shot | 4.25 | 800 | 26.22 | 4.22 | -0.88 | 9.58 | 22.23 | 29.72 |
| Zero-shot | 4.5 | 800 | 26.46 | 5.18 | 0.6 | 10.68 | 22.31 | 29.81 |
| Zero-shot | 4.75 | 800 | 26.76 | 6.37 | 0.9 | 11.93 | 22.38 | 29.96 |
| Zero-shot | 5 | 800 | 27.13 | 7.86 | 2.16 | 13.67 | 22.59 | 30.14 |
| Zero-shot | 5.25 | 800 | 27.51 | 9.35 | 3.27 | 15.24 | 22.86 | 30.28 |
| Zero-shot | 5.5 | 800 | 27.92 | 10.98 | 5.28 | 17.5 | 23.08 | 30.48 |
| Zero-shot | 5.75 | 800 | 28.44 | 13.03 | 7.5 | 18.92 | 23.39 | 30.85 |
| Zero-shot | 6 | 800 | 29.1 | 15.67 | 9.62 | 22.69 | 23.91 | 31.46 |
| Zero-shot | 6.25 | 800 | 29.79 | 18.39 | 11.56 | 25.12 | 24.3 | 32.36 |
| Zero-shot | 6.5 | 800 | 30.51 | 21.29 | 15.18 | 27.37 | 24.58 | 33.4 |
| Zero-shot | 6.75 | 800 | 31.27 | 24.29 | 18.13 | 30.73 | 24.84 | 34.45 |
| Zero-shot | 7 | 800 | 32.04 | 27.35 | 20.57 | 33.87 | 25.14 | 35.42 |
| Zero-shot | 7.25 | 800 | 32.74 | 30.14 | 23 | 36.87 | 25.34 | 36.28 |
| Zero-shot | 7.5 | 800 | 33.39 | 32.73 | 25.92 | 39.59 | 25.52 | 36.97 |
| Zero-shot | 7.75 | 800 | 34.02 | 35.23 | 28.4 | 42.09 | 25.7 | 37.56 |
| Zero-shot | 8 | 800 | 34.65 | 37.72 | 31.01 | 44.61 | 26.01 | 38.06 |

## Por estación (fuente ambas)

| ambito | -8.0 | -7.75 | -7.5 | -7.25 | -7.0 | -6.75 | -6.5 | -6.25 | -6.0 | -5.75 | -5.5 | -5.25 | -5.0 | -4.75 | -4.5 | -4.25 | -4.0 | -3.75 | -3.5 | -3.25 | -3.0 | -2.75 | -2.5 | -2.25 | -2.0 | -1.75 | -1.5 | -1.25 | -1.0 | -0.75 | -0.5 | -0.25 | 0.0 | 0.25 | 0.5 | 0.75 | 1.0 | 1.25 | 1.5 | 1.75 | 2.0 | 2.25 | 2.5 | 2.75 | 3.0 | 3.25 | 3.5 | 3.75 | 4.0 | 4.25 | 4.5 | 4.75 | 5.0 | 5.25 | 5.5 | 5.75 | 6.0 | 6.25 | 6.5 | 6.75 | 7.0 | 7.25 | 7.5 | 7.75 | 8.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | 85.7 | 84.1 | 82.1 | 79.6 | 77 | 74.3 | 71.1 | 67.7 | 63.7 | 59.6 | 55.4 | 50.8 | 45.8 | 41.2 | 36.4 | 31.3 | 26.2 | 21.5 | 16.8 | 12.1 | 7.6 | 3.4 | -0.3 | -3.7 | -6.7 | -9 | -10.6 | -11.2 | -10.9 | -9.5 | -7.1 | -3.8 | 0 | 3.8 | 7.6 | 11.7 | 15.9 | 20.1 | 24.4 | 29.1 | 33.8 | 38.4 | 42.8 | 47.8 | 52.9 | 57.9 | 63 | 68.2 | 73.4 | 78.2 | 83 | 88.3 | 93.7 | 98.3 | 102 | 105.7 | 109.5 | 112.8 | 115.7 | 118.4 | 121 | 122.7 | 124 | 124.7 | 125 |
| PRUH | 36.5 | 34.9 | 33.5 | 32.2 | 30.9 | 29.6 | 28.3 | 27.1 | 25.9 | 24.8 | 23.6 | 22.9 | 22.1 | 21.8 | 21.6 | 21.6 | 21.6 | 21.7 | 21.5 | 21.1 | 20.7 | 20.2 | 19.5 | 18.3 | 16.9 | 15.5 | 13.9 | 12 | 9.8 | 7.7 | 5.4 | 2.8 | 0 | -2.7 | -5.3 | -8.1 | -11.2 | -14 | -17 | -20 | -22.9 | -25.4 | -27.9 | -30.4 | -32.8 | -34.9 | -36.9 | -38.8 | -40.6 | -42.4 | -43.9 | -45.3 | -46.3 | -46.7 | -46.4 | -45.4 | -43.5 | -41.1 | -38.3 | -35.1 | -31.7 | -28.3 | -24.8 | -21.2 | -17.4 |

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
