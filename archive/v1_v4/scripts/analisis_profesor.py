"""
analisis_profesor.py — dos análisis pedidos por el profesor Cristian López (octubre 2026). Solo CPU.

A) IMPACTO DE is_missing
   En el preprocesamiento, is_missing = 1 marca pasos de un hueco de menos de 1 semana que se
   rellenaron con forward-fill. Durante esos pasos el "valor real" es una línea plana (el último
   valor observado), así que el error del modelo sobre ellos no mide la ionosfera.
   Sobre las mismas 300 ventanas por estación de la ablación se calcula:
     - cuántas ventanas tienen huecos en el contexto (21 d) y en el horizonte (6 h);
     - el MAE de la referencia (pipe_median en v4) en pasos observados frente a pasos rellenados;
     - el cambio de MAE al barajar is_missing (abl:is_missing), en todos los pasos y solo en los
       observados, con IC 95 % por bootstrap de ventanas;
     - el MAE en pasos observados para ventanas con y sin huecos en el contexto.
   Si barajar is_missing sube el error sobre todo en los pasos rellenados, el modelo la usa para
   reproducir el relleno (artefacto); si lo sube en los observados, aporta a la predicción real.

B) AUTOCORRELACIÓN PARCIAL CON 20 REZAGOS
   PACF de hmF2 y h'F2 por estación, con 20 rezagos a dos resoluciones: 15 min (5 h) y 1 h (20 h),
   serie cruda y anomalía (menos la climatología de entrenamiento por mes y hora), años <= 2022.
   Dos versiones: "todo" (como el notebook 14, con el relleno) y "observado" (pasos con
   is_missing = 1 como NaN). PACF por regresión con los rezagos observados dentro de cada chunk. Banda: ±1.96/sqrt(N).

Uso: python inference/scripts/analisis_profesor.py [--res results_v4] [--data_dir TFT_Chunks_Ready]
Salida: inference/{res}/analisis_profesor/  (CSV, PNG y resumen.md)
"""
import os, glob, argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p = argparse.ArgumentParser()
p.add_argument('--res', default='results_v4')
p.add_argument('--data_dir', default='TFT_Chunks_Ready')
p.add_argument('--targets', nargs='*', default=['hmF2', 'hF2'])
p.add_argument('--ref', default=None, help='variante de referencia (por defecto pipe_median si existe)')
p.add_argument('--n_lags', type=int, default=20)
p.add_argument('--n_boot', type=int, default=2000)
p.add_argument('--skip_pacf', action='store_true')
p.add_argument('--skip_missing', action='store_true')
p.add_argument('--base', default='/home/alvamau/forecast/ionosonde_coverage')
args = p.parse_args()

BASE = args.base
RES = os.path.join(BASE, 'inference', args.res)
DATA_DIR = os.path.join(BASE, args.data_dir)
OUT = os.path.join(RES, 'analisis_profesor')
os.makedirs(OUT, exist_ok=True)
ST = ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI']
INPUT_CHUNK, H = 21 * 96, 24
TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')
rng = np.random.default_rng(0)
md = [f'# Análisis para el profesor ({args.res})\n']


def tabla(df):
    try:
        return df.to_markdown(index=False)
    except Exception:   # sin tabulate
        return '```\n' + df.to_string(index=False) + '\n```'


def boot_ci(x, n=args.n_boot):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 3:
        return np.nan, np.nan
    m = np.array([rng.choice(x, len(x)).mean() for _ in range(n)])
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


_cache = {}
def chunk_missing(st, name):
    k = (st, name)
    if k not in _cache:
        f = os.path.join(DATA_DIR, st, name)
        _cache[k] = pd.read_parquet(f, columns=['is_missing'])['is_missing'].to_numpy(float) if os.path.exists(f) else None
    return _cache[k]


# ───────────────────────────── A) is_missing ─────────────────────────────
if not args.skip_missing:
    md.append('## A) Impacto de is_missing\n')
    filas = []
    for tgt in args.targets:
        for modelo, sub in (('Base', 'ablation'), ('Helio', 'ablation_helio')):
            d = os.path.join(RES, sub, tgt)
            fs = sorted(glob.glob(os.path.join(d, '*_abl_summary.parquet')))
            if not fs:
                continue
            S = pd.concat([pd.read_parquet(f) for f in fs], ignore_index=True)
            T = pd.concat([pd.read_parquet(f.replace('_abl_summary', '_abl_steps')) for f in fs], ignore_index=True)
            ref = args.ref or ('pipe_median' if 'pipe_median' in set(S['variant']) else 'win_median')
            if 'abl:is_missing' not in set(S['variant']):
                print(f'[{tgt} {modelo}] sin abl:is_missing, se omite'); continue
            W = S[S['variant'] == ref][['station', 'window_id', 'chunk', 'offset']].copy()
            # is_missing del contexto y del horizonte de cada ventana
            ctx, hor, hmask = [], [], {}
            for r in W.itertuples():
                m = chunk_missing(r.station, r.chunk)
                if m is None or r.offset + INPUT_CHUNK + H > len(m):
                    ctx.append(np.nan); hor.append(np.nan); continue
                c = m[r.offset:r.offset + INPUT_CHUNK]; h = m[r.offset + INPUT_CHUNK:r.offset + INPUT_CHUNK + H]
                ctx.append(c.mean()); hor.append(h.mean()); hmask[(r.station, r.window_id)] = h
            W['frac_ctx'] = ctx; W['frac_hor'] = hor
            # marcar cada paso del horizonte como observado o rellenado
            T = T[T['variant'].isin([ref, 'abl:is_missing'])].copy()
            T['step'] = np.rint(T['horizon_h'] * 4).astype(int) - 1
            T['rellenado'] = [hmask.get((s, w), np.full(H, np.nan))[k] if 0 <= k < H else np.nan
                              for s, w, k in zip(T['station'], T['window_id'], T['step'])]
            T['ae'] = (T['y_pred'] - T['y_true']).abs()
            for st in ST:
                Ws = W[W['station'] == st]
                if Ws.empty:
                    continue
                Ts = T[T['station'] == st]
                g = Ts.pivot_table(index=['window_id', 'step'], columns='variant', values='ae')
                rell = Ts[Ts['variant'] == ref].set_index(['window_id', 'step'])['rellenado'].reindex(g.index)
                obs = g[rell == 0]; imp = g[rell == 1]
                d_all = g['abl:is_missing'] - g[ref]
                d_obs_w = (obs['abl:is_missing'] - obs[ref]).groupby(level=0).mean()
                d_all_w = d_all.groupby(level=0).mean()
                lo, hi = boot_ci(d_all_w); lo_o, hi_o = boot_ci(d_obs_w)
                obs_w = obs[ref].groupby(level=0).mean()
                con = Ws.set_index('window_id')['frac_ctx'] > 0
                filas.append(dict(
                    target=tgt, modelo=modelo, estacion=st, ventanas=len(Ws),
                    pct_vent_hueco_ctx=100 * (Ws['frac_ctx'] > 0).mean(),
                    pct_vent_hueco_hor=100 * (Ws['frac_hor'] > 0).mean(),
                    pct_pasos_rellenados_hor=100 * np.nanmean(rell.values),
                    mae_ref=g[ref].mean(), mae_obs=obs[ref].mean(),
                    mae_rellenados=imp[ref].mean() if len(imp) else np.nan,
                    d_abl_todos=d_all_w.mean(), d_abl_todos_lo=lo, d_abl_todos_hi=hi,
                    d_abl_todos_pct=100 * d_all_w.mean() / g[ref].mean(),
                    d_abl_obs=d_obs_w.mean(), d_abl_obs_lo=lo_o, d_abl_obs_hi=hi_o,
                    d_abl_obs_pct=100 * d_obs_w.mean() / obs[ref].mean(),
                    d_abl_rellenados=(imp['abl:is_missing'] - imp[ref]).mean() if len(imp) else np.nan,
                    mae_obs_ctx_sin_huecos=obs_w[obs_w.index.isin(con[~con].index)].mean(),
                    mae_obs_ctx_con_huecos=obs_w[obs_w.index.isin(con[con].index)].mean(),
                    ref=ref))
            print(f'[A] {tgt} {modelo}: listo', flush=True)
    A = pd.DataFrame(filas)
    A.to_csv(os.path.join(OUT, 'is_missing_por_estacion.csv'), index=False)
    if len(A):
        cols = ['target', 'modelo', 'estacion', 'pct_vent_hueco_ctx', 'pct_vent_hueco_hor', 'pct_pasos_rellenados_hor',
                'mae_obs', 'mae_rellenados', 'd_abl_obs', 'd_abl_obs_lo', 'd_abl_obs_hi', 'd_abl_obs_pct',
                'd_abl_rellenados', 'mae_obs_ctx_sin_huecos', 'mae_obs_ctx_con_huecos']
        md.append('Δ = MAE(barajando is_missing) − MAE(referencia). Positivo: is_missing ayuda. '
                  '"obs" = solo pasos del horizonte con dato real; "rellenados" = pasos con forward-fill.\n')
        md.append(tabla(A[cols].round(2)))
        print(A[cols].round(2).to_string(index=False))

# ───────────────────────────── B) PACF 20 rezagos ─────────────────────────────
def pacf_ols(chunks, L):
    """PACF por regresión (como statsmodels method='ols'): para cada k, coeficiente del rezago k
    en la regresión de x_t sobre x_{t-1..t-k}. Usa solo filas con los L rezagos observados y
    dentro del mismo chunk, así que no cruza huecos ni pasos rellenados (NaN)."""
    filas = []
    for c in chunks:
        c = np.asarray(c, float)
        if len(c) <= L + 1:
            continue
        M = np.lib.stride_tricks.sliding_window_view(c, L + 1)[:, ::-1]   # col 0 = x_t, col k = x_{t-k}
        filas.append(M[np.isfinite(M).all(axis=1)])
    M = np.concatenate(filas) if filas else np.empty((0, L + 1))
    out = np.full(L + 1, np.nan); out[0] = 1.0
    if len(M) < 10 * (L + 1):
        return out, len(M)
    M = M - M.mean(axis=0)
    for k in range(1, L + 1):
        coef, *_ = np.linalg.lstsq(M[:, 1:k + 1], M[:, 0], rcond=None)
        out[k] = coef[-1]
    return out, len(M)


if not args.skip_pacf:
    md.append(f'\n## B) PACF con {args.n_lags} rezagos (años <= 2022)\n')
    L = args.n_lags; filas = []; curvas = {}
    for st in ST:
        fs = sorted(glob.glob(os.path.join(DATA_DIR, st, '*.parquet')))
        partes = []
        for k, f in enumerate(fs):
            d = pd.read_parquet(f)
            if not isinstance(d.index, pd.DatetimeIndex):
                d.index = pd.to_datetime(d.index)
            d = d[d.index <= TRAIN_END]
            if len(d) == 0:
                continue
            d = d[[c for c in args.targets + ['is_missing'] if c in d.columns]].astype(float); d['chunk'] = k
            partes.append(d)
        if not partes:
            continue
        D = pd.concat(partes)
        for tgt in args.targets:
            if tgt not in D:
                continue
            for version in ('todo', 'observado'):
                y = D[tgt].where(D['is_missing'] == 0) if version == 'observado' else D[tgt]
                for res_name, rule in (('15min', None), ('1h', '1h')):
                    if rule:
                        yy = pd.concat([g.resample(rule).mean() for _, g in y.groupby(D['chunk'])])
                        ch = pd.concat([pd.Series(k, index=g.resample(rule).mean().index) for k, g in y.groupby(D['chunk'])])
                    else:
                        yy, ch = y, D['chunk']
                    clim = yy.groupby([yy.index.month, yy.index.hour]).mean()
                    an = yy - clim.reindex(pd.MultiIndex.from_arrays([yy.index.month, yy.index.hour])).values
                    for serie, s in (('cruda', yy), ('anomalia', an)):
                        chunks = [g.to_numpy(float) for _, g in s.groupby(ch.values)]
                        pa, n = pacf_ols(chunks, L); ci = 1.96 / np.sqrt(max(n, 1))
                        sig = [k for k in range(1, L + 1) if abs(pa[k]) > ci]
                        corte = next((k for k in range(1, L + 1) if abs(pa[k]) <= ci), L + 1) - 1
                        curvas[(tgt, version, res_name, serie, st)] = (pa, ci)
                        fila = dict(target=tgt, version=version, resolucion=res_name, serie=serie, estacion=st, n=n,
                                    banda=ci, rezagos_significativos=len(sig), ultimo_consecutivo=corte,
                                    lista_significativos=' '.join(map(str, sig)))
                        fila.update({f'pacf_{k}': pa[k] for k in range(1, L + 1)})
                        filas.append(fila)
        print(f'[B] {st}: listo', flush=True)
    B = pd.DataFrame(filas)
    B.to_csv(os.path.join(OUT, f'pacf_{L}_rezagos.csv'), index=False)
    if len(B):
        resumen = B[['target', 'version', 'resolucion', 'serie', 'estacion', 'rezagos_significativos', 'ultimo_consecutivo',
                     'pacf_1', 'pacf_2', 'pacf_4', 'lista_significativos']]
        md.append('"ultimo_consecutivo" = rezagos seguidos desde 1 fuera de la banda (orden sugerido de un AR). '
                  'En 15 min, 4 rezagos = 1 h.\n')
        md.append(tabla(resumen.round(3)))
        for tgt in args.targets:
            fig, axes = plt.subplots(2, 2, figsize=(12, 7), sharey=True)
            for i, res_name in enumerate(('15min', '1h')):
                for j, serie in enumerate(('cruda', 'anomalia')):
                    ax = axes[j, i]; x = np.arange(1, L + 1)
                    for k, st in enumerate(ST):
                        for version, ls in (('observado', '-'), ('todo', ':')):
                            key = (tgt, version, res_name, serie, st)
                            if key in curvas:
                                ax.plot(x, curvas[key][0][1:], ls=ls, marker='o' if ls == '-' else None, ms=3,
                                        color=f'C{k}', label=st if version == 'observado' else None)
                    ci = max(v[1] for kk, v in curvas.items() if kk[0] == tgt and kk[2] == res_name)
                    ax.axhspan(-ci, ci, color='grey', alpha=0.25); ax.axhline(0, color='k', lw=0.5)
                    unidad = '15 min' if res_name == '15min' else '1 h'
                    ax.set_title(f'{tgt}, serie {serie}, rezagos de {unidad}'); ax.set_xticks(x)
                    ax.grid(alpha=0.3)
            axes[0, 0].legend(ncol=5, fontsize=8); axes[1, 0].set_xlabel('rezago'); axes[1, 1].set_xlabel('rezago')
            fig.suptitle('PACF, 20 rezagos. Línea continua: solo observados; punteada: con relleno. Banda gris: ±1.96/√N')
            plt.tight_layout(); fig.savefig(os.path.join(OUT, f'pacf_{L}_{tgt}.png'), dpi=130); plt.close(fig)

open(os.path.join(OUT, 'resumen.md'), 'w').write('\n\n'.join(md) + '\n')
print(f'[DONE] {OUT}')
