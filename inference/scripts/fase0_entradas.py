"""
fase0_entradas.py — Fase 0, bloque 6: entradas exógenas nuevas. Solo CPU.

a) Inventario del archivo de GFZ (Helio/HelioParams_2000_now.txt): columnas, cobertura, bandera D
   (0 = Kp y SN preliminares, 1 = Kp definitivo y SN preliminar, 2 = ambos definitivos) por año.
b) F10.7A (media de 81 días; centrada = definición estándar, previa = causal) y F10.7P = (F10.7 + F10.7A)/2.
   Se guardan en Helio/indices_diarios_gfz_derivados.csv.
c) Dst horario de OMNI2 (SPDF, Kyoto): con --download se descarga omni2_YYYY.dat y se guarda
   Helio/omni_dst_horario.csv.gz (time, Dst, version). Versiones según OMNIWeb al 12-nov-2026:
   final hasta 2020-12-31, provisional 2021-01-01 a 2026-07-31, quick look después.
d) En el clúster (si existen TFT_Chunks_Helio y TFT_Chunks_Ready):
   - comprueba cómo está alineado el Kp de los gemelos Helio contra GFZ (desfase en horas), para
     alinear el Dst igual;
   - correlación diaria de foF2 y hmF2 (mediana de pasos observados de 10 a 14 h locales aprox.: se usa
     la mediana diaria) con F10.7obs, F10.7adj, F10.7A, F10.7P y SN, por estación (afirmación del review:
     F10.7P correlaciona mejor que F10.7 crudo), y del Dst diario mínimo con la anomalía diaria.

Uso:  python inference/scripts/fase0_entradas.py [--download]
Salida: Helio/*.csv (datos) e inference/results_v4/fase0/entradas/ (resumen.md, csv)
"""
import os, sys, argparse, io, urllib.request
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--download', action='store_true')
p.add_argument('--first_year', type=int, default=2000)
p.add_argument('--last_year', type=int, default=pd.Timestamp.now().year)
p.add_argument('--stations', nargs='*', default=L.ST5)
args = p.parse_args()

REPO = L.BASE_DIR
HELIO_TXT = os.path.join(REPO, 'Helio', 'HelioParams_2000_now.txt')
OUT = os.path.join(REPO, 'inference', 'results_v4', 'fase0', 'entradas')
os.makedirs(OUT, exist_ok=True)
md = ['# Fase 0, bloque 6: entradas exógenas\n']

# a) inventario
g = L.load_gfz(HELIO_TXT)
md.append('## a) Archivo de GFZ\n')
md.append(f'Cobertura {g.index.min().date()} a {g.index.max().date()} ({len(g)} días). Columnas: '
          'Kp1–Kp8 (3 h), ap1–ap8 (3 h), Ap (diario), SN (manchas solares, diario), F10.7obs y F10.7adj (diario, '
          'medición a mediodía local de Penticton), D (bandera de definitivo). **Hoy se usan solo Kp y F10.7obs.**\n')
falt = {c: int(g[c].isna().sum()) for c in ['Kp1', 'Ap', 'SN', 'F10.7obs', 'F10.7adj']}
md.append(f'Faltantes: {falt}\n')
D = g.groupby(g.index.year)['D'].value_counts().unstack(fill_value=0)
D.columns = [f'D={c}' for c in D.columns]
md.append('Bandera D por año (últimos 4):\n')
md.append(L.tabla_md(D.tail(4).reset_index().rename(columns={'index': 'año'})) + '\n')

# b) derivados de F10.7
cols = ['F10.7obs', 'F10.7_pico', 'F10.7obs_limpio', 'F10.7adj', 'F10.7A_c81', 'F10.7A_t81', 'F10.7P_c', 'F10.7P_t', 'SN', 'Ap', 'D']
der = g[cols].copy()
der.index.name = 'date'
der.round(3).to_csv(os.path.join(REPO, 'Helio', 'indices_diarios_gfz_derivados.csv'))
md.append('## b) F10.7A y F10.7P\n')
md.append('`Helio/indices_diarios_gfz_derivados.csv`. `_c81` = media centrada de 81 días (definición estándar, '
          'usa 40 días futuros: solo para descripción y climatologías); `_t81` = 81 días previos sin el día actual '
          '(causal: es la versión que puede entrar al modelo). F10.7P = (F10.7obs_limpio + F10.7A)/2.\n')
md.append(f'F10.7obs tiene picos por fulguraciones durante la medición de mediodía (máximo {g["F10.7obs"].max():.1f} sfu el '
          f'{g["F10.7obs"].idxmax().date()}). Se marcan {int(g["F10.7_pico"].sum())} días con F10.7obs > 1.5 × mediana centrada de 27 días '
          '(columna `F10.7_pico`) y se interpolan en `F10.7obs_limpio`; F10.7A y F10.7P se calculan sobre la serie limpia. '
          'El modelo actual (Helio v4) usa F10.7obs **sin limpiar**.\n')
md.append(L.tabla_md(der[['F10.7obs', 'F10.7obs_limpio', 'F10.7A_c81', 'F10.7A_t81', 'F10.7P_c', 'F10.7P_t']].describe().T.round(1).reset_index()) + '\n')

# c) Dst
dst_csv = os.path.join(REPO, 'Helio', 'omni_dst_horario.csv.gz')
if args.download:
    parts = []
    for y in range(args.first_year, args.last_year + 1):
        url = f'https://spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/omni2_{y}.dat'
        raw = urllib.request.urlopen(url, timeout=120).read().decode()
        a = np.loadtxt(io.StringIO(raw), usecols=(0, 1, 2, 40))
        parts.append(a)
        print(f'OMNI2 {y}: {len(a)} horas', flush=True)
    A = np.vstack(parts)
    t = (pd.to_datetime(A[:, 0].astype(int).astype(str), format='%Y')
         + pd.to_timedelta(A[:, 1] - 1, unit='D') + pd.to_timedelta(A[:, 2], unit='h'))
    dst = pd.DataFrame({'time': t, 'Dst': np.where(A[:, 3] == 99999, np.nan, A[:, 3])})
    dst['version'] = np.where(dst.time < '2021-01-01', 'final',
                              np.where(dst.time < '2026-08-01', 'provisional', 'quicklook'))
    dst = dst[dst.time <= dst.loc[dst.Dst.notna(), 'time'].max()]
    dst.to_csv(dst_csv, index=False)
if os.path.exists(dst_csv):
    dst = L.load_dst(dst_csv)
    md.append('## c) Dst (OMNI2 horario, Kyoto)\n')
    md.append(f'`Helio/omni_dst_horario.csv.gz`: {dst.index.min()} a {dst.index.max()}, {len(dst):,} horas, '
              f'{int(dst.Dst.isna().sum())} faltantes. Mínimo {dst.Dst.min():.0f} nT ({dst.Dst.idxmin()}). '
              'El valor de la hora HR cubre [HR, HR+1). **Todo el periodo de prueba 2024–2025 es Dst provisional** '
              '(final solo hasta 2020).\n')
    v = dst.groupby('version').Dst.agg(['count', 'min', 'mean']).round(1).reset_index()
    md.append(L.tabla_md(v) + '\n')
else:
    dst = None
    md.append('## c) Dst\nNo existe Helio/omni_dst_horario.csv.gz: correr con --download.\n')

# d) chequeos en el clúster
HELIO_DIR = os.path.join(REPO, 'TFT_Chunks_Helio')
DATA_DIR = os.path.join(REPO, 'TFT_Chunks_Ready')
if os.path.isdir(HELIO_DIR) and os.path.isdir(DATA_DIR):
    md.append('## d) Chequeos sobre los datos del modelo\n')
    rows = []
    for st in args.stations:
        D5 = L.load_station(st, DATA_DIR, HELIO_DIR, cols=['foF2', 'hmF2', 'is_missing'])
        if D5 is None or 'Kp' not in D5:
            continue
        idx = D5.index
        kp_ref = L.kp_to_index(g, idx)
        best = None
        for sh in range(-6, 7):
            k2 = L.kp_to_index(g, idx - pd.Timedelta(hours=sh))
            ok = np.isfinite(k2) & np.isfinite(D5['Kp'].to_numpy())
            e = float(np.mean(np.abs(k2[ok] - D5['Kp'].to_numpy()[ok])))
            if best is None or e < best[1]:
                best = (sh, e)
        f_ref = L.daily_to_index(g['F10.7obs'], idx)
        ok = np.isfinite(f_ref)
        ef = float(np.nanmean(np.abs(f_ref[ok] - D5['F10.7obs'].to_numpy()[ok])))
        rows.append(dict(station=st, kp_desfase_h=best[0], kp_err_medio=round(best[1], 4),
                         kp_err_sin_desfase=round(float(np.nanmean(np.abs(kp_ref - D5['Kp'].to_numpy()))), 4),
                         f107_err_medio=round(ef, 3)))
        # correlaciones diarias con pasos observados
        obs = D5[D5['is_missing'] == 0]
        day = obs[['foF2', 'hmF2']].resample('1D').median()
        day = day[obs['foF2'].resample('1D').count() >= 48]
        X = g.reindex(day.index)
        for tgt in ('foF2', 'hmF2'):
            r = {'station': st, 'target': tgt, 'n_dias': int(day[tgt].notna().sum())}
            for c in ['F10.7obs', 'F10.7obs_limpio', 'F10.7adj', 'F10.7A_c81', 'F10.7A_t81', 'F10.7P_c', 'F10.7P_t', 'SN']:
                ok = day[tgt].notna() & X[c].notna()
                r[c] = round(float(np.corrcoef(day[tgt][ok], X[c][ok])[0, 1]), 3)
            if dst is not None:
                dmin = dst['Dst'].resample('1D').min().reindex(day.index)
                an = day[tgt] - day[tgt].rolling(27, center=True, min_periods=10).median()
                ok = an.notna() & dmin.notna()
                r['Dst_min_vs_anom27'] = round(float(np.corrcoef(an[ok], dmin[ok])[0, 1]), 3)
            rows_c = r
            rows.append(rows_c)
    K = pd.DataFrame([r for r in rows if 'kp_desfase_h' in r])
    C = pd.DataFrame([r for r in rows if 'target' in r])
    K.to_csv(os.path.join(OUT, 'alineacion_kp.csv'), index=False)
    C.to_csv(os.path.join(OUT, 'correlaciones_diarias.csv'), index=False)
    md.append('Alineación del Kp de TFT_Chunks_Helio frente a GFZ (desfase en horas que minimiza el error; '
              '0 = el Kp de cada instante es el de su intervalo de 3 h). El Dst se alinea con la misma convención.\n')
    md.append(L.tabla_md(K) + '\n')
    md.append('Correlación de la mediana diaria (días con ≥ 48 pasos observados) con los índices solares. '
              'La última columna es la correlación del Dst mínimo diario con la anomalía diaria '
              '(mediana diaria menos su mediana móvil de 27 días): negativa = el parámetro baja en días de tormenta.\n')
    md.append(L.tabla_md(C) + '\n')
else:
    md.append('## d) Chequeos sobre los datos\nNo hay TFT_Chunks_* aquí (correr en el clúster).\n')

open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('\n'.join(md))
print(f'[DONE] {OUT}')
