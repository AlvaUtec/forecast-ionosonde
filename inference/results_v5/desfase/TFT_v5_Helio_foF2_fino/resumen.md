# Desfase artificial del reloj: TFT_v5_Helio_foF2 (last-epoch=1.ckpt)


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
| Zero-shot | -8 | 800 | 1.91 | 99.46 | 87.88 | 111.94 | 0.87 | 2.49 |
| Zero-shot | -7.75 | 800 | 1.89 | 97.34 | 86.36 | 108.89 | 0.87 | 2.46 |
| Zero-shot | -7.5 | 800 | 1.87 | 95.04 | 84.61 | 106.78 | 0.86 | 2.42 |
| Zero-shot | -7.25 | 800 | 1.84 | 92.6 | 82.22 | 103.83 | 0.85 | 2.38 |
| Zero-shot | -7 | 800 | 1.82 | 89.97 | 80.63 | 99.8 | 0.84 | 2.34 |
| Zero-shot | -6.75 | 800 | 1.79 | 86.95 | 77.55 | 98.16 | 0.83 | 2.29 |
| Zero-shot | -6.5 | 800 | 1.76 | 83.88 | 74.21 | 94.53 | 0.83 | 2.24 |
| Zero-shot | -6.25 | 800 | 1.73 | 80.71 | 72.18 | 90.07 | 0.82 | 2.19 |
| Zero-shot | -6 | 800 | 1.7 | 77.52 | 69.26 | 87.09 | 0.82 | 2.14 |
| Zero-shot | -5.75 | 800 | 1.66 | 73.72 | 65.49 | 83.31 | 0.81 | 2.1 |
| Zero-shot | -5.5 | 800 | 1.63 | 70.03 | 61.29 | 78.55 | 0.81 | 2.05 |
| Zero-shot | -5.25 | 800 | 1.59 | 66.34 | 58.65 | 74.99 | 0.8 | 2.01 |
| Zero-shot | -5 | 800 | 1.56 | 62.63 | 54.91 | 70.24 | 0.79 | 1.96 |
| Zero-shot | -4.75 | 800 | 1.52 | 58.53 | 51.37 | 66.03 | 0.77 | 1.92 |
| Zero-shot | -4.5 | 800 | 1.48 | 54.45 | 47.11 | 60.98 | 0.76 | 1.88 |
| Zero-shot | -4.25 | 800 | 1.44 | 50.39 | 44.32 | 58.07 | 0.74 | 1.84 |
| Zero-shot | -4 | 800 | 1.4 | 46.26 | 40.25 | 53.13 | 0.72 | 1.8 |
| Zero-shot | -3.75 | 800 | 1.36 | 42 | 36.14 | 47.71 | 0.7 | 1.76 |
| Zero-shot | -3.5 | 800 | 1.32 | 37.72 | 31.87 | 44.08 | 0.69 | 1.72 |
| Zero-shot | -3.25 | 800 | 1.28 | 33.35 | 28.07 | 38.75 | 0.66 | 1.67 |
| Zero-shot | -3 | 800 | 1.23 | 28.85 | 23.94 | 34.12 | 0.63 | 1.61 |
| Zero-shot | -2.75 | 800 | 1.19 | 24.66 | 20.3 | 29.3 | 0.62 | 1.56 |
| Zero-shot | -2.5 | 800 | 1.15 | 20.49 | 16.6 | 24.62 | 0.6 | 1.51 |
| Zero-shot | -2.25 | 800 | 1.12 | 16.5 | 12.7 | 20.06 | 0.58 | 1.46 |
| Zero-shot | -2 | 800 | 1.08 | 12.71 | 9.66 | 16.16 | 0.55 | 1.41 |
| Zero-shot | -1.75 | 800 | 1.05 | 9.32 | 6.44 | 12.14 | 0.54 | 1.37 |
| Zero-shot | -1.5 | 800 | 1.02 | 6.24 | 3.49 | 8.6 | 0.53 | 1.34 |
| Zero-shot | -1.25 | 800 | 0.99 | 3.51 | 1.44 | 5.65 | 0.51 | 1.31 |
| Zero-shot | -1 | 800 | 0.97 | 1.31 | -0.4 | 2.9 | 0.49 | 1.29 |
| Zero-shot | -0.75 | 800 | 0.95 | -0.33 | -1.6 | 1.09 | 0.49 | 1.27 |
| Zero-shot | -0.5 | 800 | 0.95 | -0.97 | -1.92 | -0.13 | 0.48 | 1.26 |
| Zero-shot | -0.25 | 800 | 0.95 | -0.82 | -1.31 | -0.32 | 0.48 | 1.26 |
| Zero-shot | 0 | 800 | 0.96 | 0 | 0 | 0 | 0.49 | 1.26 |
| Zero-shot | 0.25 | 800 | 0.97 | 0.83 | 0.36 | 1.31 | 0.49 | 1.27 |
| Zero-shot | 0.5 | 800 | 0.97 | 1.79 | 0.94 | 2.75 | 0.49 | 1.27 |
| Zero-shot | 0.75 | 800 | 0.99 | 3.02 | 1.58 | 4.41 | 0.5 | 1.28 |
| Zero-shot | 1 | 800 | 1 | 4.53 | 2.62 | 6.4 | 0.5 | 1.29 |
| Zero-shot | 1.25 | 800 | 1.02 | 6.11 | 3.88 | 8.67 | 0.51 | 1.3 |
| Zero-shot | 1.5 | 800 | 1.03 | 7.66 | 4.74 | 10.55 | 0.51 | 1.32 |
| Zero-shot | 1.75 | 800 | 1.05 | 9.32 | 6.06 | 12.67 | 0.52 | 1.35 |
| Zero-shot | 2 | 800 | 1.06 | 10.81 | 7.4 | 14.6 | 0.52 | 1.38 |
| Zero-shot | 2.25 | 800 | 1.07 | 12.24 | 7.86 | 16.55 | 0.53 | 1.39 |
| Zero-shot | 2.5 | 800 | 1.09 | 13.51 | 8.89 | 18.65 | 0.53 | 1.41 |
| Zero-shot | 2.75 | 800 | 1.1 | 14.62 | 9.72 | 20.05 | 0.54 | 1.42 |
| Zero-shot | 3 | 800 | 1.1 | 15.44 | 9.73 | 21.94 | 0.54 | 1.43 |
| Zero-shot | 3.25 | 800 | 1.11 | 16.18 | 10.11 | 22.64 | 0.54 | 1.42 |
| Zero-shot | 3.5 | 800 | 1.12 | 16.78 | 10.28 | 24.35 | 0.55 | 1.42 |
| Zero-shot | 3.75 | 800 | 1.12 | 17.28 | 10.29 | 25.24 | 0.55 | 1.42 |
| Zero-shot | 4 | 800 | 1.13 | 17.82 | 9.35 | 25.44 | 0.55 | 1.42 |
| Zero-shot | 4.25 | 800 | 1.13 | 18.36 | 10.66 | 26.6 | 0.55 | 1.42 |
| Zero-shot | 4.5 | 800 | 1.14 | 18.97 | 10.73 | 28.38 | 0.56 | 1.43 |
| Zero-shot | 4.75 | 800 | 1.15 | 19.83 | 10.46 | 29.66 | 0.56 | 1.44 |
| Zero-shot | 5 | 800 | 1.16 | 21.15 | 11.56 | 31.52 | 0.56 | 1.45 |
| Zero-shot | 5.25 | 800 | 1.17 | 22.57 | 12.76 | 32.23 | 0.57 | 1.47 |
| Zero-shot | 5.5 | 800 | 1.19 | 24.22 | 14.02 | 34.74 | 0.58 | 1.49 |
| Zero-shot | 5.75 | 800 | 1.21 | 26.29 | 15.98 | 36.93 | 0.59 | 1.52 |
| Zero-shot | 6 | 800 | 1.24 | 29.11 | 18.02 | 39.63 | 0.61 | 1.56 |
| Zero-shot | 6.25 | 800 | 1.27 | 32.38 | 20.49 | 45.19 | 0.63 | 1.62 |
| Zero-shot | 6.5 | 800 | 1.3 | 35.91 | 23.24 | 47.94 | 0.64 | 1.67 |
| Zero-shot | 6.75 | 800 | 1.34 | 39.64 | 28.75 | 51.09 | 0.66 | 1.73 |
| Zero-shot | 7 | 800 | 1.37 | 43.59 | 32.47 | 55.69 | 0.68 | 1.79 |
| Zero-shot | 7.25 | 800 | 1.42 | 47.86 | 36.18 | 60.68 | 0.69 | 1.85 |
| Zero-shot | 7.5 | 800 | 1.46 | 52.32 | 41.34 | 64.56 | 0.7 | 1.92 |
| Zero-shot | 7.75 | 800 | 1.5 | 56.89 | 46.38 | 69.52 | 0.72 | 1.97 |
| Zero-shot | 8 | 800 | 1.55 | 61.45 | 50.35 | 74.06 | 0.74 | 2.03 |

## Por estación (fuente ambas)

| ambito | -8.0 | -7.75 | -7.5 | -7.25 | -7.0 | -6.75 | -6.5 | -6.25 | -6.0 | -5.75 | -5.5 | -5.25 | -5.0 | -4.75 | -4.5 | -4.25 | -4.0 | -3.75 | -3.5 | -3.25 | -3.0 | -2.75 | -2.5 | -2.25 | -2.0 | -1.75 | -1.5 | -1.25 | -1.0 | -0.75 | -0.5 | -0.25 | 0.0 | 0.25 | 0.5 | 0.75 | 1.0 | 1.25 | 1.5 | 1.75 | 2.0 | 2.25 | 2.5 | 2.75 | 3.0 | 3.25 | 3.5 | 3.75 | 4.0 | 4.25 | 4.5 | 4.75 | 5.0 | 5.25 | 5.5 | 5.75 | 6.0 | 6.25 | 6.5 | 6.75 | 7.0 | 7.25 | 7.5 | 7.75 | 8.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | 198.3 | 192.1 | 185.7 | 179.3 | 172.7 | 166.4 | 160.1 | 153.7 | 147.4 | 140.7 | 133.9 | 127 | 119.9 | 112.3 | 104.6 | 96.8 | 88.9 | 81.1 | 72.9 | 64.2 | 55.1 | 46.4 | 37.7 | 29.1 | 20.7 | 13.2 | 6.3 | -0.1 | -5.3 | -7.9 | -7.5 | -4.8 | 0 | 6.1 | 12.9 | 20.8 | 29.5 | 39.2 | 49.2 | 60 | 70.4 | 81 | 91.7 | 102.4 | 112.7 | 122.6 | 132.4 | 142.4 | 152.7 | 161.7 | 170.6 | 180.3 | 190.5 | 198.5 | 205.8 | 212.9 | 220.1 | 225.8 | 230.7 | 235.2 | 239.1 | 243.9 | 248.7 | 253.4 | 257.5 |
| PRUH | 54 | 53.7 | 53.3 | 52.7 | 51.9 | 50.4 | 48.8 | 47.1 | 45.4 | 42.9 | 40.6 | 38.4 | 36.3 | 33.8 | 31.3 | 29 | 26.6 | 24 | 21.5 | 19.1 | 16.8 | 14.6 | 12.6 | 10.7 | 9 | 7.5 | 6.2 | 5.2 | 4.4 | 3.1 | 2 | 1 | 0 | -1.6 | -3.3 | -5.2 | -7 | -9.1 | -11.5 | -14 | -16.6 | -19.4 | -22.5 | -25.8 | -29.4 | -32.8 | -36.4 | -40.3 | -44.3 | -47.6 | -50.9 | -54.1 | -56.8 | -58.5 | -59.4 | -59.7 | -58.8 | -56.7 | -53.8 | -50.4 | -46.5 | -42.4 | -38.1 | -33.6 | -28.8 |

## Referencia: zero-shot real (zs18, periodo de prueba) contra el desfase natural en horas

| ambito | entrenada | lat | lon | dist_lon_min | desfase_horas | MAE | hab_IRI |
|---|---|---|---|---|---|---|---|
| MILL | True | 42.6 | -71.5 | 0 | 0 | 0.42 | 41.59 |
| JICA | True | -12 | -76.8 | 0 | 0 | 0.71 | 28.44 |
| GRAH | True | -33.3 | 26.5 | 0 | 0 | 0.4 | 34.64 |
| MADI | False | -22.4 | 30.9 | 4.4 | 0.29 | 0.53 | 11.6 |
| LOUI | False | -28.5 | 21.2 | 5.3 | 0.35 | 0.55 | 23.08 |
| NICO | False | 35 | 33.2 | 6.7 | 0.45 | 0.88 | -6.34 |
| HERM | False | -34.4 | 19.2 | 7.3 | 0.49 | 0.42 | 24.47 |
| EGLI | False | 30.5 | -86.5 | 9.7 | 0.65 | 0.59 | 22.07 |
| BOA_ | False | 2.8 | -60.7 | 10.8 | 0.72 | 1.81 | -55.17 |
| MOSC | False | 55.5 | 37.3 | 10.8 | 0.72 | 0.88 | -48.51 |
| PRUH | False | 50 | 14.6 | 11.9 | 0.79 | 1.21 | -99.37 |
| PORT | False | -51.6 | -57.9 | 13.6 | 0.91 | 1.39 | -40.47 |
| CACH | False | -22.7 | -45 | 26.5 | 1.77 | 1.26 | -10.89 |
| CHIL | False | 51.5 | -0.6 | 27.1 | 1.81 | 1.46 | -126.12 |
| FORT | False | -3.9 | -38.4 | 33.1 | 2.21 | 1.55 | -18.64 |
| ASCE | False | -8 | -14.4 | 40.9 | 2.73 | 1.93 | -53.14 |
| LUAL | False | 21.4 | -158.1 | 81.3 | 5.42 | 2.01 | -86.4 |
| LEAR | False | -21.8 | 114.1 | 87.6 | 5.84 | 1.37 | -51.34 |
| JEJU | False | 33.4 | 126.3 | 99.8 | 6.65 | 2.17 | -106.96 |
| KWAJ | False | 9 | 167.2 | 116 | 7.73 | 2.52 | -102.37 |
| GUAM | False | 13.6 | 144.9 | 118.4 | 7.89 | 2.78 | -156.74 |

Lectura: si el fallo es de fase, la degradación artificial a k horas en las estaciones entrenadas debería parecerse a la degradación natural de las estaciones no vistas con ese desfase (misma latitud).
