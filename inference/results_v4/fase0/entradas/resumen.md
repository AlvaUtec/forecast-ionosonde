# Fase 0, bloque 6: entradas exógenas

## a) Archivo de GFZ

Cobertura 2000-01-01 a 2026-04-27 (9614 días). Columnas: Kp1–Kp8 (3 h), ap1–ap8 (3 h), Ap (diario), SN (manchas solares, diario), F10.7obs y F10.7adj (diario, medición a mediodía local de Penticton), D (bandera de definitivo). **Hoy se usan solo Kp y F10.7obs.**

Faltantes: {'Kp1': 0, 'Ap': 0, 'SN': 1, 'F10.7obs': 18, 'F10.7adj': 18}

Bandera D por año (últimos 4):

```
 año  D=0  D=1  D=2
2023    0    0  365
2024    0    0  366
2025    0    0  365
2026   27   90    0
```

## b) F10.7A y F10.7P

`Helio/indices_diarios_gfz_derivados.csv`. `_c81` = media centrada de 81 días (definición estándar, usa 40 días futuros: solo para descripción y climatologías); `_t81` = 81 días previos sin el día actual (causal: es la versión que puede entrar al modelo). F10.7P = (F10.7obs_limpio + F10.7A)/2.

F10.7obs tiene picos por fulguraciones durante la medición de mediodía (máximo 938.6 sfu el 2011-03-07). Se marcan 54 días con F10.7obs > 1.5 × mediana centrada de 27 días (columna `F10.7_pico`) y se interpolan en `F10.7obs_limpio`; F10.7A y F10.7P se calculan sobre la serie limpia. El modelo actual (Helio v4) usa F10.7obs **sin limpiar**.

```
          index  count  mean  std  min  25%   50%   75%   max
       F10.7obs 9596.0 114.3 47.5 64.0 74.6 101.4 142.7 938.6
F10.7obs_limpio 9614.0 113.7 44.7 64.0 74.6 101.3 142.5 336.0
     F10.7A_c81 9614.0 113.7 41.1 65.8 76.3 106.5 145.6 227.1
     F10.7A_t81 9573.0 113.6 41.2 65.8 76.3 106.3 145.9 227.1
       F10.7P_c 9614.0 113.7 42.1 65.2 75.6 105.6 144.1 277.5
       F10.7P_t 9573.0 113.6 41.8 65.6 76.0 105.1 143.5 265.4
```

## c) Dst (OMNI2 horario, Kyoto)

`Helio/omni_dst_horario.csv.gz`: 2000-01-01 00:00:00 a 2026-10-30 14:00:00, 235,191 horas, 0 faltantes. Mínimo -422 nT (2003-11-20 20:00:00). El valor de la hora HR cubre [HR, HR+1). **Todo el periodo de prueba 2024–2025 es Dst provisional** (final solo hasta 2020).

```
    version  count    min  mean
      final 184104 -422.0 -12.4
provisional  48912 -406.0 -11.2
  quicklook   2175  -95.0 -10.1
```

## d) Chequeos sobre los datos del modelo

Alineación del Kp de TFT_Chunks_Helio frente a GFZ (desfase en horas que minimiza el error; 0 = el Kp de cada instante es el de su intervalo de 3 h). El Dst se alinea con la misma convención.

```
station  kp_desfase_h  kp_err_medio  kp_err_sin_desfase  f107_err_medio
   MILL             0           0.0                 0.0             0.0
   JICA             0           0.0                 0.0             0.0
   GRAH             0           0.0                 0.0             0.0
   PRUH             0           0.0                 0.0             0.0
   EGLI             0           0.0                 0.0             0.0
```

Correlación de la mediana diaria (días con ≥ 48 pasos observados) con los índices solares. La última columna es la correlación del Dst mínimo diario con la anomalía diaria (mediana diaria menos su mediana móvil de 27 días): negativa = el parámetro baja en días de tormenta.

```
station target  n_dias  F10.7obs  F10.7obs_limpio  F10.7adj  F10.7A_c81  F10.7A_t81  F10.7P_c  F10.7P_t    SN  Dst_min_vs_anom27
   MILL   foF2    8353     0.693            0.736     0.706       0.769       0.768     0.766     0.770 0.716              0.295
   MILL   hmF2    8353     0.688            0.728     0.697       0.732       0.731     0.743     0.748 0.728             -0.240
   JICA   foF2    6606     0.646            0.700     0.628       0.733       0.729     0.730     0.733 0.649             -0.129
   JICA   hmF2    6606     0.667            0.724     0.646       0.740       0.734     0.746     0.748 0.658             -0.194
   GRAH   foF2    8181     0.598            0.633     0.569       0.657       0.640     0.656     0.652 0.553              0.220
   GRAH   hmF2    8181     0.749            0.792     0.724       0.810       0.798     0.815     0.815 0.712             -0.202
   PRUH   foF2    7054     0.543            0.581     0.575       0.608       0.618     0.605     0.613 0.601              0.310
   PRUH   hmF2    7054     0.734            0.785     0.742       0.805       0.802     0.809     0.812 0.770             -0.346
   EGLI   foF2    5261     0.702            0.735     0.718       0.764       0.778     0.763     0.776 0.724              0.147
   EGLI   hmF2    5261     0.715            0.748     0.736       0.763       0.766     0.770     0.777 0.763             -0.199
```
