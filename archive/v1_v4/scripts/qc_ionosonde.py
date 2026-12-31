"""
qc_ionosonde.py — diagnóstico de solo lectura de la calidad de los datos crudos (outputs/{EST}_data.txt). Solo CPU.

Objetivo: fijar los filtros de preprocess_v5 con fundamento y no a dedo. Hoy se usan los límites del notebook v4
(foF2 1–18 MHz, h'F2/hmF2 50–800 km, yF2 5–400, scaleF2 1–200), que no tienen fuente.

Fundamento que se contrasta con los datos:
  1. Instrumento: el Digisonde barre de ~1 MHz hasta 20 MHz en sondeo vertical estándar (hasta 30–40 MHz según el
     programa); foF2 fuera del barrido no se puede medir (letra descriptiva URSI D/E = "límite del rango de
     frecuencias registrado").
  2. Autoescalado: la columna que sigue a la fecha en DIDBase es el puntaje de confianza de ARTIST (CS, 0–100).
     Themens, Reid y Elvidge (2022, URSI Radio Sci. Lett. 4, doi:10.46620/22-0001) muestran que CS >= 50 salvo 55 da
     foF2 fiable; LIFT (Alford-Lago et al. 2025) usa ese mismo filtro para foF2 y hmF2.
  3. Física: f_p [Hz] = 8.98 sqrt(N_e [m^-3]); foF2 = 18 MHz equivale a NmF2 = 4.0e12 m^-3 y 20 MHz a 5.0e12.
     Valores altos son posibles en la cresta de la anomalía ecuatorial con máximo solar y de día; un valor alto de
     noche, aislado de sus vecinos o con CS bajo es un error de escalado.

Este script NO filtra nada: mide, por estación y variable,
  - el formato real (primeras líneas, valores de CS y de las letras QD);
  - la distribución de CS y cuánto quitaría el filtro de Themens/LIFT;
  - cuántos valores caen fuera de los límites v4 y de límites instrumentales, y con qué CS, hora local y actividad;
  - picos aislados: desviación respecto de la mediana móvil centrada de ±1 h de la misma estación (z robusto);
  - para foF2 > 15 MHz: si son de día, con F10.7 alto, con CS alto y continuos con sus vecinos (físicos) o no;
  - coherencia entre parámetros del mismo ionograma: base de la capa (hmF2 − yF2) sobre la región E, hmF2 − h'F2,
    yF2/scaleF2, y hmF2 y h'F2 fuera de 150–600 km (de noche, sobre todo).
Salida: inference/results_v5/qc/ (formato.txt, cs.csv, qd.csv, rangos.csv, extremos_foF2.csv, picos.csv, resumen.md)
Uso:   python inference/scripts/qc_ionosonde.py [--stations ...]
"""
import os, sys, argparse, time, warnings
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L
warnings.filterwarnings('ignore')

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None)
args = p.parse_args()
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v5', 'qc'); os.makedirs(OUT, exist_ok=True)
META = {'MILL': (42.6, -71.5), 'GRAH': (-33.3, 26.5), 'PRUH': (50.0, 14.6), 'JICA': (-12.0, -76.8), 'HERM': (-34.4, 19.2),
        'CHIL': (51.5, -0.6), 'JEJU': (33.4, 126.3), 'FORT': (-3.9, -38.4), 'EGLI': (30.5, -86.5), 'LOUI': (-28.5, 21.2),
        'PORT': (-51.6, -57.9), 'MADI': (-22.4, 30.9), 'GUAM': (13.6, 144.9), 'ASCE': (-8.0, -14.4), 'CACH': (-22.7, -45.0),
        'LEAR': (-21.8, 114.1), 'NICO': (35.0, 33.2), 'BOA_': (2.8, -60.7), 'LUAL': (21.4, -158.1), 'KWAJ': (9.0, 167.2),
        'MOSC': (55.5, 37.3)}
STS = args.stations or list(META)
V4 = {'foF2': (1.0, 18.0), 'hF2': (50.0, 800.0), 'hmF2': (50.0, 800.0), 'yF2': (5.0, 400.0), 'scaleF2': (1.0, 200.0)}
QD = {'foF2': 'NN', 'hF2': 'NN2', 'hmF2': 'NN4', 'yF2': 'NN5', 'scaleF2': 'NN7'}
G = L.load_gfz()
t0 = time.time()
fmt, R_cs, R_qd, R_rg, R_ext, R_pk, R_con = [], [], [], [], [], [], []


def cs_ok(cs):
    return (cs >= 50) & (cs != 55)


for st in STS:
    path = os.path.join(L.BASE_DIR, 'outputs', f'{st}_data.txt')
    if not os.path.exists(path):
        print(f'[SKIP] {st}'); continue
    with open(path) as fh:
        head = [next(fh, '').rstrip() for _ in range(3)]
    fmt.append(f'{st}:\n  ' + '\n  '.join(head))
    raw = pd.read_csv(path, sep=r'\s+', header=None, names=L.RAW_COLS, dtype=str)
    t = pd.to_datetime(raw['DATE'], errors='coerce').dt.tz_localize(None)
    cs = pd.to_numeric(raw['Unknown'], errors='coerce')
    lat, lon = META[st]
    lt = ((t.dt.hour + t.dt.minute / 60 + lon / 15) % 24).to_numpy()
    dia = (lt >= 9) & (lt <= 17)
    f107 = G['F10.7obs_limpio'].reindex(t.dt.normalize()).to_numpy()
    vc = cs.value_counts(dropna=False)
    R_cs.append(dict(station=st, filas=len(raw), cs_min=cs.min(), cs_max=cs.max(), cs_nan=int(cs.isna().sum()),
                     **{f'pct_cs_{a}_{b}': round(100 * ((cs >= a) & (cs < b)).mean(), 2)
                        for a, b in ((0, 1), (1, 50), (50, 55), (55, 56), (56, 70), (70, 100), (100, 101), (101, 10**6))},
                     valores_distintos=int(cs.nunique()), top=';'.join(f'{k}:{v}' for k, v in vc.head(8).items())))
    for v, q in QD.items():
        x = pd.to_numeric(raw[v].where(~raw[v].isin(['---', '0'])), errors='coerce')
        qq = raw[q].astype(str)
        for letra, n in qq[x.notna()].value_counts().head(12).items():
            R_qd.append(dict(station=st, variable=v, qd=letra, n=int(n), pct=round(100 * n / max(x.notna().sum(), 1), 3)))
        ok = x.notna().to_numpy()
        xv = x.to_numpy(float)
        lo, hi = V4[v]
        okcs = cs_ok(cs.to_numpy())
        qs = np.nanpercentile(xv[ok], [0.01, 0.1, 1, 50, 99, 99.9, 99.99]) if ok.any() else [np.nan] * 7
        # mediana móvil centrada de ±1 h (misma variable, misma estación) y MAD
        s = pd.Series(xv, index=t).where(ok)
        s = s[~s.index.duplicated()].dropna().sort_index()
        med = s.rolling('2h', center=True, min_periods=3).median()
        mad = (s - med).abs().rolling('2h', center=True, min_periods=3).median()
        z = ((s - med).abs() / (1.4826 * mad + (0.1 if v == 'foF2' else 5.0))).reindex(t.drop_duplicates()).reindex(t).to_numpy()
        medr = med.reindex(t.drop_duplicates()).reindex(t).to_numpy()
        R_rg.append(dict(station=st, variable=v, n=int(ok.sum()), p0_01=qs[0], p0_1=qs[1], p1=qs[2], p50=qs[3], p99=qs[4],
                         p99_9=qs[5], p99_99=qs[6], min=np.nanmin(xv[ok]) if ok.any() else np.nan,
                         max=np.nanmax(xv[ok]) if ok.any() else np.nan,
                         bajo_v4=int((ok & (xv < lo)).sum()), sobre_v4=int((ok & (xv > hi)).sum()),
                         sobre_v4_cs_ok=int((ok & (xv > hi) & okcs).sum()), sobre_v4_dia=int((ok & (xv > hi) & dia).sum()),
                         sobre_v4_pico=int((ok & (xv > hi) & (z > 5)).sum()),
                         pct_cs_malo=round(100 * (ok & ~okcs).sum() / max(ok.sum(), 1), 2),
                         **({'foF2_lt_1': int((ok & (xv < 1)).sum()), 'foF2_gt_15': int((ok & (xv > 15)).sum()),
                             'foF2_gt_18': int((ok & (xv > 18)).sum()), 'foF2_gt_20': int((ok & (xv > 20)).sum()),
                             'foF2_gt_30': int((ok & (xv > 30)).sum())} if v == 'foF2' else {})))
        R_pk.append(dict(station=st, variable=v, n=int(ok.sum()),
                         pct_pico_z5=round(100 * np.nanmean(np.where(ok, z > 5, np.nan)), 3),
                         pct_pico_z5_cs_malo=round(100 * np.nansum(ok & (z > 5) & ~okcs) / max(np.nansum(ok & (z > 5)), 1), 1),
                         pct_cs_malo_global=round(100 * (ok & ~okcs).sum() / max(ok.sum(), 1), 1)))
        if v == 'foF2':
            sel = ok & (xv > 15)
            for i in np.where(sel)[0]:
                R_ext.append(dict(station=st, time=t.iloc[i], LT=round(lt[i], 2), foF2=xv[i], CS=cs.iloc[i], QD=qq.iloc[i],
                                  mediana_2h=medr[i], z=z[i], F107=f107[i],
                                  hmF2=pd.to_numeric(raw['hmF2'].iloc[i], errors='coerce')))
    # coherencia física entre parámetros del mismo ionograma (perfil QP de ARTIST/NHPC):
    #   base de la capa F2 = hmF2 − yF2 debe quedar sobre la región E (~90–100 km);
    #   hmF2 − h'F2 (altura real del pico menos altura virtual mínima de la traza F2), distribución;
    #   razón yF2 / scaleF2, distribución (la semiespesura del perfil frente a la escala del tope).
    num = {v: pd.to_numeric(raw[v].where(~raw[v].isin(['---', '0'])), errors='coerce').to_numpy(float) for v in L.IONO}
    okcs = cs_ok(cs.to_numpy())
    base = num['hmF2'] - num['yF2']
    dh = num['hmF2'] - num['hF2']
    rat = num['yF2'] / num['scaleF2']
    def pc(a, m=None):
        a = a[np.isfinite(a) & (m if m is not None else True)]
        return np.nanpercentile(a, [0.1, 1, 50, 99, 99.9]).round(1).tolist() if len(a) else [np.nan] * 5
    fin = np.isfinite(base)
    R_con.append(dict(station=st, n=int(fin.sum()),
                      base_lt_0=int((base < 0).sum()), base_lt_90=int((base < 90).sum()),
                      base_lt_90_cs_ok=int(((base < 90) & okcs).sum()),
                      base_p=pc(base), hmF2_menos_hF2_p=pc(dh), yF2_sobre_scaleF2_p=pc(rat),
                      hmF2_lt_150=int((num['hmF2'] < 150).sum()), hmF2_gt_600=int((num['hmF2'] > 600).sum()),
                      hmF2_gt_600_noche=int(((num['hmF2'] > 600) & ~dia).sum()),
                      hF2_lt_150=int((num['hF2'] < 150).sum()), hF2_gt_600=int((num['hF2'] > 600).sum()),
                      pct_cs_malo_si_base_lt_90=round(100 * ((base < 90) & ~okcs).sum() / max((base < 90).sum(), 1), 1)))
    print(f'{st}: listo ({time.time() - t0:.0f}s)', flush=True)

CS, QDd, RG, EX, PK, CON = map(pd.DataFrame, (R_cs, R_qd, R_rg, R_ext, R_pk, R_con))
open(os.path.join(OUT, 'formato.txt'), 'w').write('\n'.join(fmt) + '\n')
for n, d in (('cs', CS), ('qd', QDd), ('rangos', RG), ('extremos_foF2', EX), ('picos', PK), ('coherencia', CON)):
    d.to_csv(os.path.join(OUT, f'{n}.csv'), index=False)
md = ['# QC de los datos crudos (solo diagnóstico)\n', 'Formato (primeras líneas de cada archivo) en `formato.txt`.\n',
      '## Puntaje de confianza (columna tras la fecha)\n', L.tabla_md(CS) + '\n',
      '## Rangos por variable (percentiles y conteos fuera de los límites v4)\n',
      L.tabla_md(RG.round(3)) + '\n',
      '## Coherencia entre parámetros (percentiles 0.1/1/50/99/99.9)\n', L.tabla_md(CON) + '\n',
      '## Picos aislados (|x − mediana ±1 h| > 5 MAD robustos)\n', L.tabla_md(PK) + '\n']
if len(EX):
    e = EX.copy()
    e['fisico'] = (e.LT.between(8, 20)) & (e.z < 5) & (e.CS >= 50) & (e.CS != 55)
    g = e.groupby('station').agg(n=('foF2', 'size'), n_gt18=('foF2', lambda s: int((s > 18).sum())),
                                 pct_dia=('LT', lambda s: round(100 * s.between(8, 20).mean(), 1)),
                                 pct_pico=('z', lambda s: round(100 * (s > 5).mean(), 1)),
                                 pct_cs_ok=('CS', lambda s: round(100 * ((s >= 50) & (s != 55)).mean(), 1)),
                                 F107_med=('F107', 'median'), max=('foF2', 'max'),
                                 pct_fisico=('fisico', lambda s: round(100 * s.mean(), 1))).reset_index()
    md += ['## foF2 > 15 MHz: ¿física o error?\n',
           '`fisico` = de día (8–20 LT), continuo con sus vecinos (z < 5) y CS aceptable.\n', L.tabla_md(g) + '\n',
           '### foF2 > 18 MHz con CS aceptable y sin pico (muestra)\n',
           L.tabla_md(e[(e.foF2 > 18) & e.fisico].head(40).round(2)) + '\n',
           '### foF2 > 18 MHz que parecen error (muestra)\n',
           L.tabla_md(e[(e.foF2 > 18) & ~e.fisico].head(40).round(2)) + '\n']
md.append(f'Tiempo: {time.time() - t0:.0f} s.\n')
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT}')
