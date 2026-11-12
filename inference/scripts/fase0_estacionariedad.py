"""
fase0_estacionariedad.py — Fase 0, bloque 4a: ADF y KPSS por estación y target, sobre la serie cruda y la
anomalía. Solo CPU.

Serie horaria con solo pasos observados. Se parte en segmentos contiguos (dentro de un chunk, cortando en
huecos de más de 3 h; los <= 3 h se interpolan linealmente solo para el test), de 30 a 90 días (los largos se
trocean en piezas de 90 días para que todos los tests tengan el mismo tamaño). En cada segmento:
  ADF  (H0: raíz unitaria; rechazar = evidencia de estacionariedad), regresión 'c', rezagos por AIC hasta 48 h.
  KPSS (H0: estacionaria en nivel; rechazar = evidencia de NO estacionariedad), 'c', rezagos 'auto'.
Clasificación por segmento: estacionaria (ADF rechaza y KPSS no), raíz unitaria (ADF no y KPSS sí),
ambos rechazan (estacionaria con memoria larga, cambios de nivel o tendencia), ninguno (no concluyente).
Variantes: cruda, anom_meshora (la de causality v2) y anom_completa (hora, día del año, F10.7P).
Periodos: entrenamiento (<= 2022) y prueba (2024–2025, el periodo de la causalidad).
También para los forzantes: Kp, F10.7obs y F10.7obs - F10.7A previa de 81 d (el F10.7 sin tendencia).

Uso:   python inference/scripts/fase0_estacionariedad.py [--targets ...] [--stations ...]
Salida: inference/results_v4/fase0/estacionariedad/  (segmentos.csv, resumen.csv, resumen.md)
"""
import os, sys, argparse, time, warnings
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L
from statsmodels.tsa.stattools import adfuller, kpss
warnings.filterwarnings('ignore')

p = argparse.ArgumentParser()
p.add_argument('--targets', nargs='*', default=L.TARGETS)
p.add_argument('--stations', nargs='*', default=L.ST5)
p.add_argument('--seg_min_d', type=float, default=30)
p.add_argument('--seg_max_d', type=float, default=90)
p.add_argument('--max_gap_h', type=int, default=3)
args = p.parse_args()

OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'estacionariedad')
os.makedirs(OUT, exist_ok=True)
G = L.load_gfz()
SMIN, SMAX = int(args.seg_min_d * 24), int(args.seg_max_d * 24)
t0 = time.time()


def segmentos(y, chunk):
    """Índices [a, b) de segmentos válidos (sin huecos > max_gap_h, dentro de un chunk)."""
    y = np.asarray(y, float); ch = np.asarray(chunk)
    out = []
    n = len(y)
    i = 0
    while i < n:
        if not np.isfinite(y[i]) or pd.isna(ch[i]):
            i += 1; continue
        j, gap = i, 0
        while j + 1 < n and ch[j + 1] == ch[i]:
            if np.isfinite(y[j + 1]):
                gap = 0
            else:
                gap += 1
                if gap > args.max_gap_h:
                    break
            j += 1
        b = j + 1 - gap
        while b - i >= SMIN:
            e = min(b, i + SMAX)
            if e - i >= SMIN:
                out.append((i, e))
            i = e
        i = max(i, j + 1)
    return out


def test_segmento(x):
    x = pd.Series(x).interpolate(limit=args.max_gap_h, limit_direction='both').to_numpy()
    if np.isnan(x).any() or np.nanstd(x) == 0:
        return None
    try:
        adf = adfuller(x, maxlag=48, autolag='AIC', regression='c')
        kp = kpss(x, regression='c', nlags='auto')
    except Exception:
        return None
    return dict(adf_stat=adf[0], adf_p=adf[1], kpss_stat=kp[0], kpss_p=kp[1])


def clasif(r):
    a, k = r['adf_p'] < 0.05, r['kpss_p'] < 0.05
    return 'estacionaria' if (a and not k) else 'raiz_unitaria' if (k and not a) else 'ambos_rechazan' if (a and k) else 'no_concluyente'


rows = []
for st in args.stations:
    D = L.load_station(st, cols=args.targets + ['is_missing'], helio_dir=os.path.join(L.BASE_DIR, 'TFT_Chunks_Helio'))
    if D is None:
        continue
    cols = args.targets + [c for c in ('Kp', 'F10.7obs') if c in D]
    Hm = L.hourly(D, cols, mask_missing=True)
    chunk = Hm['_chunk'].to_numpy()
    per = L.periodo(Hm.index)
    f107p = L.daily_to_index(G['F10.7P_c'], Hm.index)
    fit = Hm['_chunk'].notna().to_numpy()
    series = {}
    for tgt in args.targets:
        if tgt not in Hm:
            continue
        y = Hm[tgt].to_numpy(float)
        series[(tgt, 'cruda')] = y
        series[(tgt, 'anom_meshora')] = L.anomaly_monthhour(y, Hm.index, fit & np.isfinite(y))
        series[(tgt, 'anom_completa')] = L.anomaly_full(y, Hm.index, f107p, fit & np.isfinite(y))[0]
    if st == args.stations[0]:   # forzantes globales: una sola vez
        if 'Kp' in Hm:
            series[('Kp', 'cruda')] = Hm['Kp'].to_numpy(float)
        if 'F10.7obs' in Hm:
            series[('F10.7obs', 'cruda')] = Hm['F10.7obs'].to_numpy(float)
            series[('F10.7obs', 'sin_tendencia_81d')] = (Hm['F10.7obs'].to_numpy(float)
                                                         - L.daily_to_index(G['F10.7A_t81'], Hm.index))
    for (var, ver), y in series.items():
        for a, b in segmentos(y, chunk):
            pp = per[a]
            if pp == 'val':
                continue
            r = test_segmento(y[a:b])
            if r is None:
                continue
            r.update(station=st if var in L.IONO else 'global', variable=var, version=ver, periodo=pp,
                     inicio=Hm.index[a], horas=b - a)
            r['clase'] = clasif(r)
            rows.append(r)
    print(f'{st}: {len(rows)} tests acumulados ({time.time() - t0:.0f}s)', flush=True)

S = pd.DataFrame(rows)
S.to_csv(os.path.join(OUT, 'segmentos.csv'), index=False)
g = S.groupby(['variable', 'version', 'periodo', 'station'])
R = g.agg(n_segmentos=('adf_p', 'size'), adf_rechaza=('adf_p', lambda x: round(100 * (x < 0.05).mean(), 1)),
          kpss_rechaza=('kpss_p', lambda x: round(100 * (x < 0.05).mean(), 1)),
          adf_p_mediana=('adf_p', 'median'), kpss_p_mediana=('kpss_p', 'median')).reset_index()
C = S.groupby(['variable', 'version', 'periodo', 'station'])['clase'].value_counts(normalize=True).unstack(fill_value=0).mul(100).round(1).reset_index()
R = R.merge(C, on=['variable', 'version', 'periodo', 'station'], how='left')
R.to_csv(os.path.join(OUT, 'resumen.csv'), index=False)
agg = (S.groupby(['variable', 'version', 'periodo'])['clase'].value_counts(normalize=True)
       .unstack(fill_value=0).mul(100).round(1).reset_index())
md = ['# Fase 0, bloque 4a: estacionariedad (ADF y KPSS)\n',
      f'Segmentos horarios de {args.seg_min_d:g}–{args.seg_max_d:g} días con solo pasos observados (huecos <= {args.max_gap_h} h '
      'interpolados para el test). Porcentaje de segmentos en cada clase. ADF rechaza = no hay raíz unitaria; KPSS rechaza = '
      'no es estacionaria en nivel. Con 720–2160 horas por segmento el KPSS tiene mucha potencia: "ambos rechazan" indica en '
      'general una serie sin raíz unitaria pero con memoria larga o cambios de nivel.\n',
      '## Agregado sobre estaciones\n', L.tabla_md(agg) + '\n',
      '## Por estación\n', L.tabla_md(R.round(3)) + '\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
