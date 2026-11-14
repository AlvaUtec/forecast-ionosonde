# Datos v5 para la Fase 2: preprocesamiento, control de calidad y diccionario

Última actualización: 2026-11-13 (cierre del QC). Script: `inference/scripts/preprocess_v5.py`.
Resultados: `inference/results_v5/preprocess/` y `inference/results_v5/qc/`.
Cifras y discusión: `claude/experimentos.md`, E14 a E17, en el proyecto MIT.

---

## 1. Por qué se regeneraron los chunks

La reconstrucción del preprocesamiento v4 desde los `.txt` crudos coincide al 100 % con `is_missing` en las 21 estaciones (E14). Eso permitió aislar sus defectos.

| Defecto en v4 | Consecuencia | Corrección en v5 |
|---|---|---|
| `H5_converter.ipynb` descarta la **fila entera** si una de las 5 variables vale `---` o `0` | Se pierden 21–29 mil foF2/h'F2 válidos por estación de entrenamiento | Máscara **por variable** desde el `.txt` |
| `resample('15min').asfreq()` solo conserva las marcas exactas :00/:15/:30/:45 | Se pierden 28–46 mil mediciones reales por estación; en BOA_, CACH, CHIL y FORT, la mayor parte de la serie | Medición más cercana a cada instante dentro de ±7.5 min |
| `interpolate('cubicspline', limit=12)` rellena los primeros 12 pasos de **todo** hueco, sin bandera, usando el valor posterior al hueco | 13–21 % de los pasos "válidos" eran interpolados; en 14–21 % de las ventanas el último paso de contexto era spline (fuga, E15) | Sin spline: **forward-fill marcado** en todo hueco (causal por construcción) |
| `is_missing` global (cualquiera de las 5 variables) | Marca como relleno pasos donde el target sí es real | Código `fill_{v}` por variable; `is_missing` solo se conserva por compatibilidad |
| Kp del intervalo de 3 h que **contiene** al instante; F10.7 del día (se mide a las 20 UT) | Hasta 2 h 45 min (Kp) y casi un día (F10.7) de información futura | `Kp_prev`, `Dst_prev`, `SN_prev`, `F107P_prev` (sección 4) |
| Límites sin fuente (foF2 1–18 MHz, alturas 50–800 km) con Savitzky-Golay | Quitaba foF2 reales de la anomalía ecuatorial y dejaba pasar errores de autoescalado | Control de calidad con fuente (sección 2) |
| Puntaje de confianza de ARTIST (columna tras la fecha) **nunca usado** | Entre 4 y 19 % de los foF2 por estación con autoescalado no fiable | Filtro de CS (sección 2) |
| Partición por fecha en `train_tft_v4.py` | Los chunks de 2023 se perdían en un `except`; JICA quedaba con 0 ventanas de validación | Striping de 81 días (`fase0_striping.py`); va en `train_tft_v5.py` |

## 2. Control de calidad (`inference/scripts/qc_v5.py`; en este orden, lo que no pasa queda como faltante)

| Paso | Regla | Fuente |
|---|---|---|
| 1. Puntaje de confianza (CS) | Se conserva CS ≥ 50 salvo 55, más CS = 999 (perfil escalado a mano: "code 999 observations indicating manually scaled profiles", Alford-Lago et al. 2025, Sec. 2). Se aplica a la fila: todas las variables salen del mismo ionograma | Themens, Reid y Elvidge (2022), *URSI Radio Sci. Lett.* 4, doi:10.46620/22-0001: con CS ≥ 50 salvo 55, el foF2 autoescalado es fiable. LIFT (Alford-Lago et al. 2025, arXiv:2502.15093) usa el mismo filtro y no declara límites físicos |
| 2. Borde del barrido | Letra descriptiva URSI D o E (medición limitada por el borde superior o inferior del barrido: es una cota, no un valor) → faltante. Para foF2, además, valores < 1 MHz, donde empieza el barrido. **Sin techo físico para foF2**: por debajo del borde se confía en el CS y en el filtro de picos, como LIFT | Letras URSI (UKSSDC). Barridos de los Digisonde de GIRO desde 1 MHz (Pezzopane et al. 2011, JGR, doi:10.1029/2011JA016593) |
| 3. Bajo la región E | h'F2 y hmF2 < 105 km → faltante. La altura virtual nunca es menor que la real, y la traza F2 se refleja por encima del pico E, observado entre 105 y 120 km. yF2 y scaleF2 ≤ 0 → faltante | Emmons et al. (2026), *Ann. Geophys.* 44, 17–34, doi:10.5194/angeo-44-17-2026, citando a Titheridge (2000) |
| 4. Filtro estadístico causal | Un valor es fiable si está a no más de 5 σ de la media de la misma hora UT en los 15 días previos. Con 5 datos o menos, o con σ menor que un piso, se usa el piso: 0.5 MHz en foF2 (del artículo); 25 km en alturas, 10 km en yF2 y 5 km en scaleF2 (≈ 10 % de la mediana, criterio). Sin datos previos no se evalúa | Pignalberi et al. (2018), *Earth Planets Space* 70:180, doi:10.1186/s40623-018-0952-z |

Lo que quita cada paso, sumando las 21 estaciones (`filtros.csv`):

| Variable | Crudo | CS | Borde del barrido | Bajo la región E | Pignalberi | Final |
|---|---|---|---|---|---|---|
| foF2 | 13 739 783 | 1 141 799 (8.3 %) | 81 | — | 25 646 (0.19 %) | 12 572 257 |
| h'F2 | 13 739 547 | 1 141 389 (8.3 %) | 0 | 8 594 (0.06 %) | 53 536 (0.39 %) | 12 536 028 |
| hmF2 | 13 152 487 | 596 526 (4.5 %) | 1 | 9 | 26 126 (0.20 %) | 12 529 825 |
| yF2 | 13 149 343 | 595 416 | 1 | 18 | 29 437 | 12 524 471 |
| scaleF2 | 12 760 703 | 594 290 | 0 | 0 | 31 629 | 12 134 784 |

Por estación, el CS quita entre 4 y 19 % de los foF2 (JEJU 18.6 %; MILL, BOA_ y LUAL ~12 %; GRAH 4.6 %; MOSC 0.2 %). El borde del barrido quita 81 foF2: 65 en JICA, 15 en MILL (los < 1 MHz) y 1 en PRUH. El límite de la región E quita casi solo h'F2, entre 15 (MOSC) y 1 422 (KWAJ) por estación.

**Sensibilidad de los pisos de criterio** (`results_v5/qc/sensibilidad_pisos.csv`). Con los pisos a la mitad o al doble, las observaciones que sobreviven todo el QC cambian:
- como máximo 0.27 % por variable en el total de la red (h'F2 −0.25 % / +0.27 %; hmF2 −0.18 % / +0.17 %);
- como máximo 0.49 % en un target de una estación (h'F2 de MADI con la mitad del piso);
- como máximo 0.66 % en una covariable de una estación (scaleF2 de PORT).

Escalar también el piso de foF2, que sí tiene fuente, la cambia ±0.17 %. Lo que quita el propio filtro de Pignalberi varía mucho en términos relativos (hmF2: 4.6 mil con el doble, 26 mil con el base, 48 mil con la mitad), pero sobre ~12.5 M observaciones el efecto es menor que 0.3 %. **Los pisos son de criterio, pero el resultado es insensible a ellos.**

**foF2 > 18 MHz es física** (`results_v5/qc/extremos_foF2.csv`). De los 1 029 valores de ASCE (cresta sur de la anomalía) con CS aceptable:
- 1 015 son continuos con sus vecinos;
- los 1 029 tienen F10.7 ≥ 122;
- 997 cumplen las tres cosas: continuos, con F10.7 alto y entre 18 y 24 LT;
- solo 3 son de día (8–18 LT); se concentran en marzo y abril de 2000–2002 (equinoccio con máximo solar).

En BOA_ y CACH el patrón es el mismo; en LUAL son de día (17 LT), en octubre y noviembre de 2025. Tras el QC quedan en ASCE 1 024 valores sobre 18 MHz, 183 de ellos sobre 20 MHz (máximo 24.4 MHz); los de 28–29 MHz tenían CS de 0 a 33 y salieron. En BOA_, LUAL y CACH el máximo queda justo bajo 20.0 MHz: probable techo del barrido de 1–20 MHz. No se encontró una fuente verificada para el máximo vespertino en la cresta; la conclusión se apoya en los datos.

## 3. Alineación, relleno y cortes

- **Rejilla de 15 min.** Cada instante toma la medición más cercana dentro de ±7.5 min (estrictamente menos); una medición nunca se asigna a dos instantes.
- **Corte.** La serie se parte donde **ningún** target (foF2, hmF2, h'F2) mide durante más de 24 pasos (6 h), que es la política de E13. Los bordes sin targets se recortan.
- **Chunks.** Mínimo de 312 pasos (contexto 288 + horizonte 24). `apto_24h` marca los de 384 pasos o más (horizonte 96).
- **Relleno.** Forward-fill dentro del chunk con un código por variable. Sin dato previo en el chunk (código 4) se usa la mediana de la estación en ≤ 2022. Se comprueba que todo relleno de código 1 a 3 es el último valor observado.
- **Cortes por target.** `seg_{T}` numera los tramos continuos de cada target y vale −1 en sus huecos de más de 6 h. El entrenamiento corta por target sin regenerar.

## 4. Diccionario de columnas

`TFT_Chunks_v5/{EST}/{EST}_chunk_NNN.parquet`, con índice `DATE` (UTC, 15 min):

| Columna | Tipo | Contenido |
|---|---|---|
| `foF2`, `hF2`, `hmF2`, `yF2`, `scaleF2` | float32 | Valor observado o relleno causal (MHz; km). `hF2` es h'F2 |
| `fill_{v}` | int8 | 0 observado; 1 hueco ≤ 3 h; 2 hueco de 3 a 6 h; 3 hueco > 6 h con otro target midiendo; 4 sin dato previo en el chunk |
| `seg_{T}` (foF2, hmF2, hF2) | int32 | Tramo continuo del target; −1 en sus huecos de más de 6 h |
| `is_missing` | int8 | 1 si alguna de las 5 variables está rellenada (solo por compatibilidad con v4) |
| `hour`, `dayofyear` | int | Calendario UTC |
| `Latitude`, `Longitude`, `QD_Lat` | float | Estáticas, las mismas de v4 |
| `cosSZA` | float32 | Coseno del ángulo cenital solar (NOAA; error ≤ 0.09°). Covariable futura conocida |
| `time_idx`, `Station_ID`, `Chunk_ID` | | Identificadores |

`TFT_Chunks_v5_Helio/{EST}/{EST}_chunk_NNN.parquet` (mismo índice):

| Columna | Contenido | ¿Causal? |
|---|---|---|
| `Kp`, `F10.7obs` | Igual que los gemelos v4 (intervalo que contiene al instante; día) | **No**: solo para reproducir v4 |
| `Kp_prev` | Kp del último intervalo de 3 h completo (el que contiene t − 3 h) | Sí |
| `Dst_prev` | Dst (OMNI2; provisional desde 2021) de la última hora completa | Sí |
| `SN_prev` | Número de manchas del día anterior (GFZ) | Sí |
| `F107P_prev` | F10.7P del día anterior: (F10.7 + media de los 81 días previos)/2 (Liu et al. 2006, doi:10.1029/2006JA011598), con fulguraciones limpiadas usando la mediana de los 27 días **previos** | Sí |

Los forzantes salen de una serie maestra continua 2000–2025 con relleno causal. Faltantes antes del relleno: 18 días de F10.7obs, 2 días al inicio de F10.7P y algunos pasos aislados de Kp, Dst y SN.

## 5. Resultado (13-nov; E17 en el commit ee37fcc, versión final con el cierre del QC en b7d3370)

- 2 971 chunks (mediana 1 471 pasos), 293 años-estación, 8.37 M observaciones de hmF2 dentro de los chunks (v4: 7.41 M).
- La red de zero-shot gana mucho: MOSC pasa de 0.2 a 12.7 años; LEAR +57 %, ASCE +53 %, PORT +50 %, CACH +45 %, CHIL +32 %, EGLI +31 %.
- Las estaciones de entrenamiento pierden por el filtro de CS: MILL −6.0 %, GRAH −3.9 %, JICA −7.5 % de observaciones frente a la máscara de E14.
- Estaciones con cadencia de 30 min (PORT, MADI, LOUI): uno de cada dos pasos es relleno de código 1.
- **Subconjunto de 24 h representativo:** el 99.3 % de los pasos está en chunks aptos. Por actividad 99.0–99.6 %, por temporada 98.9–99.5 %, por estación 97.1–99.9 %; el peor caso es JICA en actividad baja, con 96.3 % (`subconjunto_24h.csv`).
- Verificación contra la máscara de E14: no aparece ninguna observación que E14 no tuviera, y todas las que faltan las explican los filtros (`comparacion_mascara_v5.csv`).

Cambio del cierre del QC respecto de E17 (`delta_vs_anterior.csv`): los mismos 2 971 chunks y los mismos pasos. Hay +732 observaciones de h'F2 y +17 de hmF2 (el límite baja de 110 a 105 km), +343 ventanas de hmF2 en EGLI y +48 de h'F2 en MILL. foF2 no cambia: el tope de 30 MHz que se quitó no afectaba a ningún valor.

## 6. Pendientes y advertencias

- 183 valores de foF2 entre 20 y 24.4 MHz en ASCE pasaron todos los filtros. Son plausibles pero extremos; ASCE solo se usa en zero-shot.
- Los pisos del filtro de Pignalberi fuera de foF2 son de criterio; el efecto está medido arriba (< 0.3 % en la red).
- El servicio `lgdc.uml.edu/common/DIDBGetValues` que usa `fetch_coverage.py` responde 404 desde el 13-nov.
- Dst es provisional en todo el periodo de prueba (definitivo hasta 2020).
- **El preprocesamiento queda congelado** a partir de este punto (commit b7d3370). Cambiarlo obligaría a reentrenar.
