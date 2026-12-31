"""
fase0_pacf_ls.py — Fase 0, bloques 2 y 3: PACF de 504 rezagos limpia y Lomb-Scargle sobre muestras observadas.
Solo CPU. Son las dos justificaciones del contexto de 21 días; ambas pueden estar infladas por las rachas
constantes del forward-fill (elevan la autocorrelación en todos los rezagos menores que la racha) y por la no
estacionariedad (ciclo diurno, estacional y solar).

Serie horaria por estación y target, años de entrenamiento (<= 2022, como el nb14), con variantes:
  relleno  = la rejilla tal como la ve el modelo (incluye los pasos con is_missing = 1)
  obs      = solo pasos observados (is_missing = 0; la hora es NaN si todos sus pasos son relleno)
  cruda    = sin quitar nada
  anom_meshora   = menos la media por (mes, hora)            (la "anomalía" del nb14 y de causality v2)
  anom_completa  = menos la climatología de hora, día del año y F10.7P, ajustada por MCO en pasos observados
PACF: ACF agrupada por chunk (centrada por chunk, huecos a 0) y Durbin-Levinson, igual que el nb14.
  'relleno_cruda' y 'relleno_anom_meshora' replican el nb14; la principal es 'obs_anom_completa'.
Lomb-Scargle: periodograma por año calendario (años con >= 50 % de horas), rejilla uniforme en frecuencia
  con sobremuestreo 5 (periodos de 12 h a 64 días), promediado entre años (estilo Welch: la resolución de una
  serie de 23 años no se puede muestrear con una rejilla razonable). Potencia normalizada = fracción de
  varianza de una sinusoide. Se reporta la fracción de potencia por banda y los picos.

Uso:   python inference/scripts/fase0_pacf_ls.py [--targets ...] [--stations ...] [--skip_ls]
Salida: inference/results_v4/fase0/pacf_ls/  (pacf_resumen{_T}.csv, pacf_curvas{_T}.csv, ls_bandas{_T}.csv, ls_picos{_T}.csv,
        ls_espectros{_T}.csv, resumen{_T}.md; el sufijo _T aparece cuando se corre con un subconjunto de --targets)
"""
import os, sys, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--targets', nargs='*', default=L.TARGETS)
p.add_argument('--stations', nargs='*', default=L.ST5)
p.add_argument('--period', choices=['train', 'all'], default='train')
p.add_argument('--max_lag', type=int, default=504)
p.add_argument('--skip_ls', action='store_true')
p.add_argument('--skip_pacf', action='store_true')
p.add_argument('--ls_oversample', type=float, default=5.0)
p.add_argument('--ls_min_period_h', type=float, default=12.0)
p.add_argument('--ls_max_period_d', type=float, default=64.0)
p.add_argument('--mask_dir', default=None, help='TFT_Masks_v5: usa la máscara y los valores corregidos del target')
args = p.parse_args()

OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'pacf_ls')
os.makedirs(OUT, exist_ok=True)
# sufijo por target: varios jobs en paralelo (uno por target) no se pisan los archivos
SUF = '' if sorted(args.targets) == sorted(L.TARGETS) else '_' + '_'.join(args.targets)
if args.mask_dir:
    SUF += '_v5'
G = L.load_gfz()
BANDAS = [('12-20 h', 12, 20), ('diurna 20-28 h', 20, 28), ('1.2-3 d', 28.8, 72), ('3-7 d', 72, 168),
          ('7-14 d', 168, 336), ('14-21 d', 336, 504), ('21-64 d', 504, 64 * 24)]
t0 = time.time()


def variantes(Hf, Hm, tgt, fitmask_f, fitmask_m, f107p):
    """Devuelve {nombre: (serie_horaria, chunk)} para un target."""
    out = {}
    yf, ym = Hf[tgt].to_numpy(float), Hm[tgt].to_numpy(float)
    out['relleno_cruda'] = yf
    out['relleno_anom_meshora'] = L.anomaly_monthhour(yf, Hf.index, fitmask_f)
    out['obs_cruda'] = ym
    out['obs_anom_meshora'] = L.anomaly_monthhour(ym, Hm.index, fitmask_m)
    am, r2 = L.anomaly_full(ym, Hm.index, f107p, fitmask_m)
    out['obs_anom_completa'] = am
    # la misma climatología (ajustada en observados) aplicada a la rejilla rellenada
    X = L.climatology_design(Hm.index, f107p)
    ok = np.isfinite(ym) & np.isfinite(X).all(1) & fitmask_m
    beta, *_ = np.linalg.lstsq(X[ok], ym[ok], rcond=None)
    out['relleno_anom_completa'] = yf - X @ beta
    return out, r2


rows_p, curves, rows_b, rows_k, spectra = [], [], [], [], []
for st in args.stations:
    D = L.load_station(st, cols=args.targets + ['is_missing'])
    if D is None:
        print(f'[SKIP] {st}'); continue
    if args.period == 'train':
        D = D[D.index <= L.TRAIN_END]
    D.attrs['station'] = st
    for tgt in args.targets:
        if tgt not in D:
            continue
        Dt = L.aplicar_mascara_v5(D, tgt, args.mask_dir) if args.mask_dir else D
        if Dt is None:
            print(f'[SKIP] {st} {tgt}: sin máscara v5'); continue
        Hf = L.hourly(Dt, [tgt], mask_missing=False)
        Hm = L.hourly(Dt, [tgt], mask_missing=True)
        f107p = L.daily_to_index(G['F10.7P_c'], Hm.index)
        in_chunk = Hf['_chunk'].notna().to_numpy()
        V, r2 = variantes(Hf, Hm, tgt, in_chunk, in_chunk & np.isfinite(Hm[tgt].to_numpy(float)), f107p)
        chunk = Hf['_chunk'].to_numpy()
        # ── PACF ──
        if not args.skip_pacf:
            for name, y in V.items():
                r, nobs = L.pooled_acf(y, chunk, args.max_lag)
                pc = L.pacf_from_acf(r)
                band = 1.96 / np.sqrt(max(nobs, 1))
                lags = np.arange(1, args.max_lag + 1); a = np.abs(pc[1:])
                sig, big = a > band, a > 0.05
                rows_p.append(dict(station=st, target=tgt, variante=name, n_horas=nobs, banda=round(band, 4),
                                   r2_climatologia=round(r2, 3) if 'completa' in name else np.nan,
                                   lag1=pc[1], lag24=pc[24], lag48=pc[48], lag168=pc[min(168, args.max_lag)],
                                   lag336=pc[min(336, args.max_lag)], lag504=pc[args.max_lag],
                                   sig_mas_72h=int(sig[lags > 72].sum()), sig_mas_168h=int(sig[lags > 168].sum()),
                                   sig_mas_336h=int(sig[lags > 336].sum()),
                                   azar_mas_168h=round(0.05 * (args.max_lag - 168)),
                                   gt005_mas_72h=int(big[lags > 72].sum()), gt005_mas_168h=int(big[lags > 168].sum()),
                                   ultimo_gt005_h=int(lags[big].max()) if big.any() else 0,
                                   suma_abs_mas_168h=round(float(a[lags > 168].sum()), 3)))
                curves.append(pd.DataFrame(dict(station=st, target=tgt, variante=name, lag_h=lags, pacf=pc[1:])))
        # ── Lomb-Scargle por año ──
        if not args.skip_ls:
            fmin, fmax = 1 / (args.ls_max_period_d * 24), 1 / args.ls_min_period_h
            T_year = 8766.0
            freqs = np.arange(fmin, fmax, 1 / (args.ls_oversample * T_year))
            per_h = 1 / freqs
            th = (Hm.index - pd.Timestamp('2000-01-01')) / pd.Timedelta(hours=1)
            years = Hm.index.year.to_numpy()
            for name in ('relleno_cruda', 'obs_cruda', 'obs_anom_completa', 'relleno_anom_completa'):
                y = V[name]
                acc, nyr = np.zeros(len(freqs)), 0
                for yr in np.unique(years):
                    k = (years == yr) & np.isfinite(y)
                    if k.sum() < 0.5 * T_year:
                        continue
                    acc += L.lomb_scargle(th.to_numpy()[k], y[k], freqs)
                    nyr += 1
                if nyr == 0:
                    continue
                P = acc / nyr
                tot = P.sum()
                for bn, lo, hi in BANDAS:
                    kk = (per_h >= lo) & (per_h < hi)
                    rows_b.append(dict(station=st, target=tgt, variante=name, banda=bn, anios=nyr,
                                       frac_potencia=round(float(P[kk].sum() / tot), 4),
                                       potencia_media=float(P[kk].mean())))
                # picos: máximos locales más altos, separados al menos 2 % en periodo
                loc = np.where((P[1:-1] > P[:-2]) & (P[1:-1] > P[2:]))[0] + 1
                loc = loc[np.argsort(P[loc])[::-1]]
                elegidos = []
                for j in loc:
                    if all(abs(np.log(per_h[j] / per_h[e])) > 0.02 for e in elegidos):
                        elegidos.append(j)
                    if len(elegidos) == 10:
                        break
                for rank, j in enumerate(elegidos, 1):
                    rows_k.append(dict(station=st, target=tgt, variante=name, rango=rank,
                                       periodo_h=round(per_h[j], 2), periodo_d=round(per_h[j] / 24, 2), potencia=round(P[j], 5)))
                sel = np.unique(np.geomspace(1, len(freqs), 800).astype(int) - 1)
                spectra.append(pd.DataFrame(dict(station=st, target=tgt, variante=name, periodo_h=per_h[sel], potencia=P[sel])))
        print(f'{st} {tgt}: listo ({time.time() - t0:.0f}s)', flush=True)

md = ['# Fase 0, bloques 2 y 3: PACF de 504 rezagos y Lomb-Scargle\n',
      f'Años {"<= 2022 (entrenamiento, como el nb14)" if args.period == "train" else "todos"}. Serie horaria. '
      '`relleno_*` = rejilla con forward-fill (lo que ve el modelo y lo que usó el nb14); `obs_*` = solo pasos observados. '
      '`anom_meshora` = menos media (mes, hora) (nb14, causality v2); `anom_completa` = menos climatología de hora, día del año y F10.7P.\n']
if rows_p:
    PR = pd.DataFrame(rows_p)
    PR.to_csv(os.path.join(OUT, f'pacf_resumen{SUF}.csv'), index=False)
    pd.concat(curves).to_csv(os.path.join(OUT, f'pacf_curvas{SUF}.csv'), index=False)
    md.append('## PACF de 504 rezagos horarios\n')
    md.append('`sig_mas_168h` = rezagos > 7 días fuera de ±1.96/√N (el azar esperado es `azar_mas_168h`); con N ~ 10⁵ la banda es '
              '±0.006, así que también se da `gt005_*` (|PACF| > 0.05, criterio de magnitud del análisis de 20 rezagos) y la '
              'suma de |PACF| más allá de 7 días.\n')
    cols = ['station', 'target', 'variante', 'n_horas', 'lag1', 'lag24', 'lag168', 'lag504', 'sig_mas_168h', 'azar_mas_168h',
            'sig_mas_336h', 'gt005_mas_72h', 'gt005_mas_168h', 'ultimo_gt005_h', 'suma_abs_mas_168h', 'r2_climatologia']
    md.append(L.tabla_md(PR[cols].round(3)) + '\n')
    agg = PR.groupby('variante')[['sig_mas_168h', 'sig_mas_336h', 'gt005_mas_168h', 'suma_abs_mas_168h']].mean().round(2)
    md.append('Media sobre estaciones y targets:\n')
    md.append(L.tabla_md(agg.reset_index()) + '\n')
if rows_b:
    B = pd.DataFrame(rows_b); K = pd.DataFrame(rows_k)
    B.to_csv(os.path.join(OUT, f'ls_bandas{SUF}.csv'), index=False); K.to_csv(os.path.join(OUT, f'ls_picos{SUF}.csv'), index=False)
    pd.concat(spectra).to_csv(os.path.join(OUT, f'ls_espectros{SUF}.csv'), index=False)
    md.append('## Lomb-Scargle (promedio de periodogramas anuales)\n')
    md.append('Fracción de la potencia (periodos de 12 h a 64 d) en cada banda, media sobre estaciones, por target y variante:\n')
    piv = B.groupby(['target', 'variante', 'banda'])['frac_potencia'].mean().unstack('banda')[[b[0] for b in BANDAS]].round(3)
    md.append(L.tabla_md(piv.reset_index()) + '\n')
    md.append('Tres picos principales por estación y variante (periodo en días):\n')
    top = K[K.rango <= 3].groupby(['station', 'target', 'variante'])['periodo_d'].apply(lambda s: ', '.join(f'{v:g}' for v in s)).reset_index()
    md.append(L.tabla_md(top) + '\n')
open(os.path.join(OUT, f'resumen{SUF}.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
