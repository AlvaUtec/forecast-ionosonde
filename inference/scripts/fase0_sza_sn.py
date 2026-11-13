"""
fase0_sza_sn.py — cierre de la Fase 0, puntos 3 y 4. Solo CPU.

3. Ángulo cenital solar (SZA, fórmulas NOAA, validado en equinoccio y solsticios con error <= 0.1°).
   - Validación incluida en la salida (mínimo diario frente a |lat - declinación|).
   - Correlación horaria (pasos observados) de cada target con cos(SZA) dentro de cada estación.
   - Información comparada, con regresión lineal ajustada en MILL+JICA+GRAH (<= 2022) y evaluada
     dentro de muestra (2024–2025, mismas estaciones) y FUERA de estación (PRUH, EGLI, 2024–2025):
       A: estáticas (Lat, Lon, QD_Lat) + armónicos de hora UTC y día del año + F10.7P   (lo que ve hoy el modelo)
       B: cos(SZA), max(cos SZA, 0), sus productos con F10.7P + armónicos de día del año   (sin coordenadas)
       C: A + B
   - Envolvente: para cada día del año, ¿cae el SZA de mediodía de PRUH/EGLI dentro del rango de las
     estaciones de entrenamiento? (la latitud de PRUH, 50.0°, está fuera del rango 42.6° a −33.3°).
4. SN frente a F10.7P (mediana diaria observada): correlación simple, correlación parcial con SN dado F10.7P previa
   y la estacionalidad (armónicos del día del año), correlación SN–F10.7P y VIF, y una prueba PREDICTIVA: regresión
   diaria ajustada hasta 2022 y evaluada en 2024–2025 con [F10.7P + estacionalidad] frente a [+ SN].
   Regla de decisión fijada de antemano: SN entra a la Fase 2 si añadirlo baja el MAE diario fuera de muestra al
   menos un 1 % en 3 o más de las 5 estaciones para algún target; si no, se descarta (colinealidad con F10.7P).
   (La correlación parcial sin controlar la estacionalidad sale espuria en datos sintéticos sin efecto de SN.)

Uso:   python inference/scripts/fase0_sza_sn.py [--mask_dir TFT_Masks_v5]
Salida: inference/results_v4/fase0/sza_sn/  (validacion.csv, corr_sza.csv, regresion.csv, envolvente.csv, sn.csv, resumen.md)
"""
import os, sys, argparse
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--mask_dir', default=None)
args = p.parse_args()
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'sza_sn')
os.makedirs(OUT, exist_ok=True)
G = L.load_gfz()
COORD = {}

# validación
rows = []
DATA_DIR = os.path.join(L.BASE_DIR, 'TFT_Chunks_Ready')
for st in L.ST5:
    f0 = sorted(__import__('glob').glob(os.path.join(DATA_DIR, st, '*.parquet')))[0]
    d0 = pd.read_parquet(f0, columns=['Latitude', 'Longitude', 'QD_Lat'])
    COORD[st] = tuple(float(d0[c].iloc[0]) for c in ['Latitude', 'Longitude', 'QD_Lat'])
    for day, dec in (('2024-03-20', 0.0), ('2024-06-20', 23.44), ('2024-12-21', -23.44)):
        t = pd.date_range(day, periods=1440, freq='1min')
        z = L.solar_zenith(t, COORD[st][0], COORD[st][1])
        rows.append(dict(station=st, dia=day, sza_min=round(z.min(), 2), esperado=round(abs(COORD[st][0] - dec), 2),
                         error=round(z.min() - abs(COORD[st][0] - dec), 2), hora_mediodia_utc=t[np.argmin(z)].strftime('%H:%M')))
V = pd.DataFrame(rows)

# datos horarios observados por estación y target
H = {}
for st in L.ST5:
    D = L.load_station(st, cols=L.TARGETS + ['is_missing'])
    for tgt in L.TARGETS:
        Dt = L.aplicar_mascara_v5(D, tgt, args.mask_dir) if args.mask_dir else D
        if Dt is None:
            Dt = D
        h = L.hourly(Dt, [tgt], mask_missing=True)[[tgt]].dropna()
        h['station'] = st
        H[(st, tgt)] = h


def features(h, st, conj):
    idx = h.index
    lat, lon, qd = COORD[st]
    hr = 2 * np.pi * (idx.hour + 0.5) / 24.0
    dy = 2 * np.pi * (idx.dayofyear - 1) / 365.25
    P = (L.daily_to_index(G['F10.7P_t'], idx) - 150) / 100
    cz = np.cos(np.deg2rad(L.solar_zenith(idx + pd.Timedelta(minutes=30), lat, lon)))
    czp = np.maximum(cz, 0)
    Dy = [np.sin(dy), np.cos(dy), np.sin(2 * dy), np.cos(2 * dy)]
    A = [np.full(len(idx), lat), np.full(len(idx), lon), np.full(len(idx), qd)] + \
        [f(k * hr) for k in (1, 2, 3) for f in (np.sin, np.cos)] + Dy + [P]
    B = [cz, czp, czp ** 0.5, cz * P, czp * P] + Dy + [P]
    cols = {'A': A, 'B': B, 'C': A + B[:5]}[conj]
    return np.column_stack([np.ones(len(idx))] + cols)


rows_c, rows_r = [], []
for tgt in L.TARGETS:
    for st in L.ST5:
        h = H[(st, tgt)]
        cz = np.cos(np.deg2rad(L.solar_zenith(h.index + pd.Timedelta(minutes=30), COORD[st][0], COORD[st][1])))
        ok = np.isfinite(h[tgt].to_numpy())
        rows_c.append(dict(target=tgt, station=st, n=int(ok.sum()),
                           r_cosSZA=round(float(np.corrcoef(h[tgt].to_numpy()[ok], cz[ok])[0, 1]), 3),
                           r_cosSZA_pos=round(float(np.corrcoef(h[tgt].to_numpy()[ok], np.maximum(cz, 0)[ok])[0, 1]), 3)))
    # correlación agrupada con latitud (las estáticas son constantes dentro de cada estación)
    pool = pd.concat([H[(st, tgt)].assign(lat=COORD[st][0], qd=COORD[st][2],
                                          cz=np.cos(np.deg2rad(L.solar_zenith(H[(st, tgt)].index + pd.Timedelta(minutes=30), COORD[st][0], COORD[st][1]))))
                      for st in L.ST_TRAIN])
    rows_c.append(dict(target=tgt, station='agrupado entrenamiento', n=len(pool),
                       r_cosSZA=round(float(np.corrcoef(pool[tgt], pool['cz'])[0, 1]), 3),
                       r_Latitude=round(float(np.corrcoef(pool[tgt], pool['lat'])[0, 1]), 3),
                       r_QD_Lat=round(float(np.corrcoef(pool[tgt], pool['qd'])[0, 1]), 3)))
    # regresiones
    for conj in ('A', 'B', 'C'):
        Xtr, ytr = [], []
        for st in L.ST_TRAIN:
            h = H[(st, tgt)]; h = h[h.index <= L.TRAIN_END]
            Xtr.append(features(h, st, conj)); ytr.append(h[tgt].to_numpy())
        Xtr, ytr = np.vstack(Xtr), np.concatenate(ytr)
        ok = np.isfinite(Xtr).all(1) & np.isfinite(ytr)
        beta, *_ = np.linalg.lstsq(Xtr[ok], ytr[ok], rcond=None)
        for st in L.ST5:
            h = H[(st, tgt)]; h = h[h.index >= '2024-01-01']
            if len(h) < 100:
                continue
            X = features(h, st, conj); y = h[tgt].to_numpy()
            k = np.isfinite(X).all(1) & np.isfinite(y)
            e = y[k] - X[k] @ beta
            rows_r.append(dict(target=tgt, conjunto=conj, station=st, tipo='entrenamiento' if st in L.ST_TRAIN else 'fuera de estación',
                               r2_2024_2025=round(1 - e.var() / y[k].var(), 3), mae=round(float(np.abs(e).mean()), 3)))

# envolvente del SZA de mediodía por día del año
days = pd.date_range('2023-01-01', '2023-12-31', freq='1D')
noon = {}
for st in L.ST5:
    zz = []
    for d in days:
        t = pd.date_range(d, periods=96, freq='15min')
        zz.append(L.solar_zenith(t, COORD[st][0], COORD[st][1]).min())
    noon[st] = np.array(zz)
lo = np.min([noon[s] for s in L.ST_TRAIN], axis=0); hi = np.max([noon[s] for s in L.ST_TRAIN], axis=0)
lats_tr = [COORD[s][0] for s in L.ST_TRAIN]
E = pd.DataFrame([dict(station=st, pct_dias_sza_mediodia_dentro=round(100 * ((noon[st] >= lo) & (noon[st] <= hi)).mean(), 1),
                       latitud=COORD[st][0], latitud_dentro_de_rango=bool(min(lats_tr) <= COORD[st][0] <= max(lats_tr)),
                       qd_dentro_de_rango=bool(min(COORD[s][2] for s in L.ST_TRAIN) <= COORD[st][2] <= max(COORD[s][2] for s in L.ST_TRAIN)))
                  for st in L.ST5])

# SN
rows_s = []
gd = G[['SN', 'F10.7P_t', 'F10.7obs']].dropna()
r_sf = float(np.corrcoef(gd['SN'], gd['F10.7P_t'])[0, 1])


def parcial(y, x, z):
    A = np.column_stack([np.ones(len(y)), z])
    ry = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    rx = x - A @ np.linalg.lstsq(A, x, rcond=None)[0]
    return float(np.corrcoef(ry, rx)[0, 1])


for tgt in ('foF2', 'hmF2', 'hF2'):
    for st in L.ST5:
        h = H[(st, tgt)]
        dd = h[tgt].resample('1D').median()
        cnt = h[tgt].resample('1D').count()
        dd = dd[cnt >= 12]
        X = G.reindex(dd.index)[['SN', 'F10.7P_t']]
        k = dd.notna() & X.notna().all(1)
        y, sn, fp = dd[k].to_numpy(), X['SN'][k].to_numpy(), X['F10.7P_t'][k].to_numpy()
        dy = 2 * np.pi * (dd.index[k].dayofyear.to_numpy() - 1) / 365.25
        seas = np.column_stack([np.sin(dy), np.cos(dy), np.sin(2 * dy), np.cos(2 * dy)])
        tr = dd.index[k] <= L.TRAIN_END; te = dd.index[k] >= '2024-01-01'
        def oos(Xm):
            A = np.column_stack([np.ones(len(y)), Xm])
            b = np.linalg.lstsq(A[tr], y[tr], rcond=None)[0]
            return float(np.abs(y[te] - A[te] @ b).mean()) if te.sum() > 30 else np.nan
        m0 = oos(np.column_stack([fp, seas])); m1 = oos(np.column_stack([fp, seas, sn]))
        rows_s.append(dict(target=tgt, station=st, n_dias=int(k.sum()), r_SN=round(float(np.corrcoef(y, sn)[0, 1]), 3),
                           r_F107P=round(float(np.corrcoef(y, fp)[0, 1]), 3),
                           r_parcial_SN_dado_F107P_y_estacion=round(parcial(y, sn, np.column_stack([fp, seas])), 3),
                           r_parcial_F107P_dado_SN_y_estacion=round(parcial(y, fp, np.column_stack([sn, seas])), 3),
                           mae_oos_F107P=round(m0, 4), mae_oos_F107P_SN=round(m1, 4),
                           mejora_pct_con_SN=round(100 * (m0 - m1) / m0, 2) if np.isfinite(m0) else np.nan))
S = pd.DataFrame(rows_s)
pasa = S[S['mejora_pct_con_SN'] >= 1.0].groupby('target').size()
entra_sn = bool((pasa >= 3).any())

C = pd.DataFrame(rows_c); Rr = pd.DataFrame(rows_r)
for n, df in (('validacion', V), ('corr_sza', C), ('regresion', Rr), ('envolvente', E), ('sn', S)):
    df.to_csv(os.path.join(OUT, f'{n}.csv'), index=False)
piv = Rr.pivot_table(index=['target', 'station', 'tipo'], columns='conjunto', values='r2_2024_2025').reset_index()
md = ['# Cierre de Fase 0, puntos 3 y 4: SZA y SN\n',
      f'Máscara: {"corregida (TFT_Masks_v5)" if args.mask_dir else "is_missing actual"}.\n',
      '## Validación del SZA (mínimo diario frente a |lat − declinación|)\n', L.tabla_md(V) + '\n',
      '## Correlación horaria con cos(SZA) (pasos observados, todos los años)\n', L.tabla_md(C) + '\n',
      '## R² de regresión lineal ajustada en MILL+JICA+GRAH (<= 2022), evaluada en 2024–2025\n',
      'A = estáticas + armónicos de hora UTC y día del año + F10.7P (lo que ve hoy el modelo); '
      'B = cos(SZA) y derivados con F10.7P + día del año, sin coordenadas; C = A + B.\n',
      L.tabla_md(piv) + '\n',
      '## Envolvente del SZA de mediodía\n', L.tabla_md(E) + '\n',
      '## SN frente a F10.7P (mediana diaria)\n', f'Correlación diaria SN–F10.7P previa (2000–2026): {r_sf:.3f}; VIF = {1 / (1 - r_sf ** 2):.1f}.\n',
      L.tabla_md(S) + '\n',
      f'Regla fijada de antemano: SN entra si baja el MAE diario fuera de muestra >= 1 % en >= 3 de 5 estaciones para algún target. '
      f'Resultado: **{"SN ENTRA" if entra_sn else "SN SE DESCARTA"}** (estaciones que pasan por target: {pasa.to_dict()}).\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('\n'.join(md[-3:]))
print(f'[DONE] {OUT}')
