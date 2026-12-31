"""
atencion_vs_rezago_v5.py — atención del TFT contra la dependencia temporal de los DATOS, rezago por rezago (CPU).
La atención opera sobre posiciones del contexto (todas las variables mezcladas), así que la contraparte natural en los
datos es: ¿cuánto dice sobre el horizonte lo que pasó a ese rezago? Para una posición del contexto con rezago λ
(λ = 1 es el origen; en horas, λ/4) y un paso del horizonte h = 1..H, la distancia es d = h + λ − 1 pasos. Perfiles
de datos (anomalía mes × hora, solo pasos observados, por estación, todo 2000–2025):
  acf  : media sobre h de |ACF(d)| del target (relevancia bruta);
  pacf : media sobre h de |PACF(d)| (relevancia directa, sin lo que ya explican los rezagos más cortos);
  xc_<forzante>: media sobre h de |corr(target(t+h), forzante(t−λ+1))| para Kp_prev, Dst_prev, F107P_prev.
Se comparan con el perfil de atención de atencion_v5.py (media de cabezas y cada cabeza, ventanas "bloques") con
Spearman sobre las 72 posiciones horarias, y un p por permutación de bloques de 6 h (la autocorrelación de los perfiles
infla la significancia de un p paramétrico).
Salida: inference/results_v5/atencion_rezago/ (perfiles.csv: todo por rezago para graficar; correlaciones.csv; resumen.md)
"""
import os, sys, glob, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV
import fase0_lib as L0

p = argparse.ArgumentParser()
p.add_argument('--modelos', nargs='*', default=['TFT_v5_Base_hmF2', 'TFT_v5_Helio_hmF2', 'TFT_v5_Helio_SZA_hmF2', 'TFT_v5_Base_hF2',
                                                 'TFT_v5_Helio_hF2', 'TFT_v5_Base_foF2', 'TFT_v5_Helio_foF2'])
p.add_argument('--stations', nargs='*', default=['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'])
p.add_argument('--context', type=int, default=288)
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--n_perm', type=int, default=2000)
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--helio_dir', default='TFT_Chunks_v5_Helio')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
OUT = os.path.join('inference', 'results_v5', 'atencion_rezago'); os.makedirs(OUT, exist_ok=True)
Lc, H = args.context, args.horizon
DMAX = Lc + H
FORZ = ['Kp_prev', 'Dst_prev', 'F107P_prev']
rng = np.random.default_rng(5); t0 = time.time()


def cargar(st):
    fs = sorted(glob.glob(os.path.join(args.data_dir, st, '*.parquet')))
    out = []
    for k, f in enumerate(fs):
        d = pd.read_parquet(f); h = pd.read_parquet(os.path.join(args.helio_dir, st, os.path.basename(f)), columns=FORZ)
        d.index = pd.DatetimeIndex(d.index).astype('datetime64[ns]'); h.index = d.index
        x = d[[*DV.IONO, *[f'fill_{v}' for v in DV.IONO]]].join(h); x['_chunk'] = k
        out.append(x)
    return pd.concat(out)


def xcorr_pooled(x, y, ch, dmax):
    """|corr(x(t+d), y(t))| para d = 0..dmax, agrupada por chunk (centrado por chunk, NaN → 0, FFT)."""
    num = np.zeros(dmax + 1); sx = sy = 0.0
    for c in pd.unique(ch):
        m = ch == c
        a, b = x[m], y[m]
        oka, okb = np.isfinite(a), np.isfinite(b)
        if oka.sum() < dmax + 10 or okb.sum() < dmax + 10:
            continue
        a = np.where(oka, a - a[oka].mean(), 0.0); b = np.where(okb, b - b[okb].mean(), 0.0)
        n = len(a); nf = 2 ** int(np.ceil(np.log2(2 * n)))
        cc = np.fft.irfft(np.fft.rfft(a, nf) * np.conj(np.fft.rfft(b, nf)), nf)   # cc[d] = Σ a(t+d) b(t)
        num += cc[:dmax + 1]; sx += (a ** 2).sum(); sy += (b ** 2).sum()
    return np.abs(num / np.sqrt(sx * sy)) if sx > 0 and sy > 0 else np.full(dmax + 1, np.nan)


def a_contexto(r):
    """r[d] (d = 0..DMAX) → perfil por posición del contexto: media sobre h de r[h + λ − 1], λ = 1..Lc."""
    lam = np.arange(1, Lc + 1)
    return np.array([np.nanmean(np.abs(r[l:l + H])) for l in lam])    # h + λ − 1 con h = 1..H → índices λ..λ+H−1


perfiles, corr = [], []
datos = {}
for st in args.stations:
    datos[st] = cargar(st); print(f'{st}: {len(datos[st]):,} pasos ({time.time() - t0:.0f}s)', flush=True)
for T in ('hmF2', 'hF2', 'foF2'):
    for st in args.stations:
        D = datos[st]
        y = D[T].where(D[f'fill_{T}'] == 0).to_numpy(float)
        a = L0.anomaly_monthhour(y, D.index)
        ch = D['_chunk'].to_numpy()
        acf, _ = L0.pooled_acf(a, ch, DMAX)
        pacf = L0.pacf_from_acf(acf)
        prof = {'acf': a_contexto(acf), 'pacf': a_contexto(pacf)}
        for f in FORZ:
            prof[f'xc_{f}'] = a_contexto(xcorr_pooled(a, D[f].to_numpy(float), ch, DMAX))
        rez = np.arange(1, Lc + 1) / 4.0
        Pd = pd.DataFrame({'target': T, 'station': st, 'rezago_h': rez, **prof})
        for m in [x for x in args.modelos if x.endswith('_' + T)]:
            fpa = os.path.join('inference', 'results_v5', 'atencion', m, 'perfiles.parquet')
            if not os.path.exists(fpa):
                continue
            A = pd.read_parquet(fpa); A = A[(A.station == st) & (A.fuente == 'bloques')]
            W = A.pivot_table(index='rezago_h', columns='cabeza', values='peso')
            X = Pd.merge(W.add_prefix('att_').reset_index(), on='rezago_h'); X['modelo'] = m
            perfiles.append(X)
            Xh = X.assign(hora=np.ceil(X.rezago_h).astype(int)).groupby('hora').mean(numeric_only=True)   # 72 bins horarios
            for ca in [c for c in Xh.columns if c.startswith('att_')]:
                for dp in [c for c in prof]:
                    u, v = Xh[ca].rank().to_numpy(), Xh[dp].rank().to_numpy()
                    rho = np.corrcoef(u, v)[0, 1]
                    blq = u.reshape(-1, 6)                                      # bloques de 6 h
                    null = [np.corrcoef(blq[rng.permutation(len(blq))].ravel(), v)[0, 1] for _ in range(args.n_perm)]
                    corr.append(dict(modelo=m, target=T, station=st, cabeza=ca[4:], perfil_datos=dp, spearman=rho,
                                     p_bloques=(1 + np.sum(np.abs(null) >= abs(rho))) / (1 + args.n_perm)))
    print(f'{T}: listo ({time.time() - t0:.0f}s)', flush=True)
P = pd.concat(perfiles); P.to_csv(os.path.join(OUT, 'perfiles.csv'), index=False)
C = pd.DataFrame(corr); C.to_csv(os.path.join(OUT, 'correlaciones.csv'), index=False)
md = ['# Atención contra dependencia temporal de los datos, por rezago\n',
      'Spearman sobre 72 rezagos horarios entre el perfil de atención (ventanas "bloques") y el perfil de los datos; '
      'p por permutación de bloques de 6 h. acf = relevancia bruta del pasado propio; pacf = relevancia directa; '
      'xc_* = correlación cruzada con cada forzante.\n']
x = C[C.cabeza == 'media'].pivot_table(index=['modelo', 'station'], columns='perfil_datos', values='spearman').reset_index()
md += ['## Media de cabezas: Spearman\n', DV.tabla_md(x, 2) + '\n']
x = C[C.cabeza == 'media'].pivot_table(index=['modelo', 'station'], columns='perfil_datos', values='p_bloques').reset_index()
md += ['## p por permutación de bloques\n', DV.tabla_md(x, 3) + '\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
