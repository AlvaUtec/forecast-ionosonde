# Desfase artificial del reloj: TFT_v5_Helio_foF2 (resumen rehecho)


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
| Entrenamiento | -6 | 1200 | 1.87 | 245.9 | 229.51 | 259.93 | 0.94 | 2.29 |
| Zero-shot | -6 | 800 | 1.72 | 85.11 | 74.27 | 96.85 | 0.82 | 2.21 |
| Entrenamiento | -5 | 1200 | 1.7 | 215.94 | 201.68 | 231.86 | 0.9 | 2.03 |
| Zero-shot | -5 | 800 | 1.6 | 71.75 | 62.17 | 82 | 0.8 | 2.03 |
| Entrenamiento | -4 | 1200 | 1.49 | 176.24 | 162.19 | 189.75 | 0.83 | 1.74 |
| Zero-shot | -4 | 800 | 1.45 | 56.2 | 49.51 | 64.5 | 0.75 | 1.82 |
| Entrenamiento | -3 | 1200 | 1.24 | 129.68 | 118.38 | 139.69 | 0.71 | 1.45 |
| Zero-shot | -3 | 800 | 1.28 | 37.17 | 31.51 | 43.57 | 0.68 | 1.58 |
| Entrenamiento | -2 | 1200 | 0.97 | 79.55 | 72.24 | 86.14 | 0.57 | 1.13 |
| Zero-shot | -2 | 800 | 1.1 | 17.64 | 13.79 | 21.69 | 0.6 | 1.36 |
| Entrenamiento | -1 | 1200 | 0.71 | 31.06 | 27.47 | 34.88 | 0.46 | 0.81 |
| Zero-shot | -1 | 800 | 0.96 | 2.59 | 0.96 | 4.3 | 0.52 | 1.23 |
| Entrenamiento | 0 | 1200 | 0.54 | 0 | 0 | 0 | 0.39 | 0.61 |
| Zero-shot | 0 | 800 | 0.93 | 0 | 0 | 0 | 0.5 | 1.21 |
| Entrenamiento | 1 | 1200 | 0.72 | 34.05 | 30.7 | 37.5 | 0.46 | 0.84 |
| Zero-shot | 1 | 800 | 0.99 | 5.86 | 3.93 | 8.12 | 0.5 | 1.27 |
| Entrenamiento | 2 | 1200 | 0.99 | 82.95 | 76.59 | 89.92 | 0.57 | 1.19 |
| Zero-shot | 2 | 800 | 1.05 | 12.9 | 8.8 | 17.12 | 0.52 | 1.36 |
| Entrenamiento | 3 | 1200 | 1.25 | 131.89 | 122.39 | 141.55 | 0.68 | 1.52 |
| Zero-shot | 3 | 800 | 1.09 | 17.17 | 11.11 | 23.8 | 0.54 | 1.43 |
| Entrenamiento | 4 | 1200 | 1.51 | 180.06 | 168.69 | 193.18 | 0.82 | 1.82 |
| Zero-shot | 4 | 800 | 1.12 | 20.06 | 12.27 | 28.01 | 0.55 | 1.44 |
| Entrenamiento | 5 | 1200 | 1.74 | 223.46 | 210.52 | 238.24 | 0.95 | 2.11 |
| Zero-shot | 5 | 800 | 1.16 | 24.33 | 13.92 | 36.11 | 0.57 | 1.48 |
| Entrenamiento | 6 | 1200 | 1.94 | 259.53 | 243.75 | 277.51 | 1.04 | 2.36 |
| Zero-shot | 6 | 800 | 1.22 | 31.42 | 19.94 | 44.09 | 0.61 | 1.56 |

## Por estación (fuente ambas)

| ambito | -6.0 | -5.0 | -4.0 | -3.0 | -2.0 | -1.0 | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EGLI | 151.5 | 125.8 | 95.9 | 60.5 | 22.9 | -6.7 | 0 | 34 | 75.8 | 115.1 | 153.4 | 190.7 | 216.1 |
| GRAH | 323.1 | 269.5 | 205.4 | 143.4 | 87.7 | 35.9 | 0 | 42.7 | 101.8 | 165.2 | 232.8 | 294.7 | 341.5 |
| JICA | 182.6 | 169.1 | 148.1 | 117.3 | 75.4 | 31.5 | 0 | 29.3 | 69.7 | 105.2 | 135.8 | 161 | 185.6 |
| MILL | 277.1 | 242.4 | 195 | 137.2 | 78.7 | 25.6 | 0 | 33.5 | 86.9 | 144.3 | 203.1 | 259.1 | 304 |
| PRUH | 53.2 | 45.7 | 37.1 | 25.9 | 15.1 | 7.1 | 0 | -7.7 | -17.3 | -30 | -44.1 | -55.7 | -57.4 |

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
