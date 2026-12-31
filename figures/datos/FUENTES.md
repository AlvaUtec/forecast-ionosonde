# Origen de cada CSV de figuras/datos/

- `particion_bloques.csv`: inference/results_v4/fase0/striping/asignacion_B81.csv (la que usa datos_v5.py)
- `f107p_diario.csv`: Helio/indices_diarios_gfz_derivados.csv, columna F10.7P_c (la del striping)
- `mill_tramos.csv`: inference/results_v5/preprocess/chunks.csv (MILL)
- `estaciones21.csv`: inference/scripts/datos_v5.py COORD + results_v5/preprocess/estaciones.csv (anios)
- `ecuador_magnetico.csv`: IGRF (ppigrf), inclinación nula a 300 km, época 2015
- `pronostico_mill.csv`: results_v5/eval/TFT_v5_Helio_hmF2/predicciones.parquet, una ventana de MILL
- `picp_horizonte.csv`: results_v5/tablas/por_horizonte.csv, TFT_v5_Helio_hmF2, Entrenamiento
