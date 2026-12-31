"""
reeval_v4.py — re-evaluación de las predicciones v4 que ya existen. Solo CPU, no reentrena ni predice.

Lee las predicciones rolling de predict_test.py (MILL, JICA, GRAH, 2024-2025) y predict_unseen.py
(PRUH, EGLI, todos los años) de los modelos Base y Helio, y las cruza por (estación, instante) con:
  - is_missing del chunk (TFT_Chunks_Ready): 1 = paso de un hueco de 3 h a 1 semana rellenado con
    forward-fill. Ahí la "verdad" es una línea plana, no la ionosfera.
  - Kp (TFT_Chunks_Helio): régimen de tormenta (Kp >= --kp_storm) frente a calma.
  - líneas base de baseline_iri.py (IRI diario, IRI 81 d, climatología de entrenamiento,
    persistencia diurna) y la persistencia simple (último valor del contexto), calculada aquí.

Todas las comparaciones usan EXACTAMENTE las mismas filas: la intersección de las claves
(estación, instante, horizonte) de Base y Helio. Cada método se evalúa donde tiene valor
(IRI no da h'F2) y las comparaciones por pares solo donde ambos tienen valor.

IC 95 % por bootstrap de bloques de 1 día (bloque = estación-día al agrupar estaciones).
mejora_% = (MAE_ref - MAE_metodo) / MAE_ref * 100  →  positivo = el método tiene menos error que la referencia.
Para Helio frente a Base, la referencia es Base: positivo = Kp y F10.7 ayudan.

Limitación: los huecos de <= 3 h se rellenaron con spline cúbico y NO están marcados en is_missing,
así que "observados" incluye esos pasos interpolados.

Uso:   python inference/scripts/reeval_v4.py [--res results_v4] [--targets foF2 hmF2 hF2]
Salida: inference/{res}/{out_name}/  (CSV + resumen.md)
"""
import os, glob, argparse
import numpy as np
import pandas as pd

p = argparse.ArgumentParser()
p.add_argument('--base', default=os.environ.get('IONO_BASE_DIR', '/home/alvamau/forecast/ionosonde_coverage'))
p.add_argument('--res', default='results_v4')
p.add_argument('--baselines_res', default='results_v3', help='carpeta con baselines/{EST}_baselines.parquet')
p.add_argument('--data_dir', default='TFT_Chunks_Ready')
p.add_argument('--helio_dir', default='TFT_Chunks_Helio')
p.add_argument('--targets', nargs='*', default=['foF2', 'hmF2', 'hF2'])
p.add_argument('--ckpt', default='bestval')
p.add_argument('--period_start', default='2024-01-01')
p.add_argument('--period_end', default='2025-12-31 23:59:59')
p.add_argument('--kp_storm', type=float, default=5.0)
p.add_argument('--storm_window_h', type=float, default=0.0,
               help='0 = Kp en el instante pronosticado; W > 0 = Kp máximo en las W h previas')
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--seed', type=int, default=0)
p.add_argument('--out_name', default='reeval')
args = p.parse_args()

BASE = args.base
RES = os.path.join(BASE, 'inference', args.res)
BL_DIR = os.path.join(BASE, 'inference', args.baselines_res, 'baselines')
DATA_DIR = os.path.join(BASE, args.data_dir)
HELIO_DIR = os.path.join(BASE, args.helio_dir)
OUT = os.path.join(RES, args.out_name)
os.makedirs(OUT, exist_ok=True)

ST_TRAIN, ST_UNSEEN = ['MILL', 'JICA', 'GRAH'], ['PRUH', 'EGLI']
GROUPS = {'Entrenamiento': ST_TRAIN, 'Zero-shot': ST_UNSEEN}
P0, P1 = pd.Timestamp(args.period_start), pd.Timestamp(args.period_end)
STEP = pd.Timedelta(minutes=15)
UNIT = {'foF2': 'MHz', 'hmF2': 'km', 'hF2': 'km'}
NAME = {'foF2': 'foF2', 'hmF2': 'hmF2', 'hF2': "h'F2"}
MODELS = {'Base': ('test', 'unseen'), 'Helio': ('test_helio', 'unseen_helio')}
BASELINES = {'IRI': 'iri', 'IRI81': 'iri81', 'Clim': 'clim', 'PersDiurna': 'dpers'}
METHODS = ['Base', 'Helio', 'IRI', 'IRI81', 'Clim', 'PersDiurna', 'Pers']
COMPARISONS = [('Helio', 'Base'), ('Base', 'IRI'), ('Helio', 'IRI'), ('Base', 'PersDiurna'),
               ('Helio', 'PersDiurna'), ('Base', 'Pers'), ('Base', 'Clim')]
rng = np.random.default_rng(args.seed)
md = [f'# Re-evaluación v4 ({args.res})\n',
      f'Periodo de prueba {P0.date()} a {P1.date()}. Tormenta: Kp >= {args.kp_storm:g}'
      + (f' (máximo en las {args.storm_window_h:g} h previas)' if args.storm_window_h > 0 else ' en el instante pronosticado')
      + '. IC 95 % por bootstrap de bloques de 1 día. mejora_% positivo = menos error que la referencia.\n',
      '"observados" = is_missing = 0 en el instante pronosticado (incluye huecos <= 3 h interpolados con spline, que no están marcados).\n']


def tabla(df):
    try:
        return df.to_markdown(index=False)
    except Exception:
        return '```\n' + df.to_string(index=False) + '\n```'


def to_ns(x):
    return pd.DatetimeIndex(pd.to_datetime(x)).astype('datetime64[ns]')


def read_all(directory, station, cols):
    frames = []
    for f in sorted(glob.glob(os.path.join(directory, station, '*.parquet'))):
        df = pd.read_parquet(f)
        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)
        frames.append(df[[c for c in cols if c in df.columns]])
    if not frames:
        return None
    d = pd.concat(frames)
    d.index = to_ns(d.index)
    d = d.sort_index()
    return d[~d.index.duplicated(keep='first')]


def pred_path(sub, target, st, test):
    d = os.path.join(RES, sub, args.ckpt) if test else os.path.join(RES, sub)
    cands = [os.path.join(d, target, f'{st}_predictions.parquet')]
    if target == 'foF2':   # foF2 se guarda sin subcarpeta de target
        cands.append(os.path.join(d, f'{st}_predictions.parquet'))
    return next((c for c in cands if os.path.exists(c)), None)


def load_preds(model, target, st):
    test = st in ST_TRAIN
    f = pred_path(MODELS[model][0 if test else 1], target, st, test)
    if f is None:
        return None, None
    d = pd.read_parquet(f)
    yt, yp = f'{target}_true', f'{target}_q50'
    if yt not in d or yp not in d:
        print(f'  [WARN] {f} no tiene {yt}/{yp} (columnas: {list(d.columns)}) — se omite')
        return None, f
    d = d[['time', 'horizon_step', yt, yp]].rename(columns={yt: 'y_true', yp: 'y_pred'})
    d['time'] = to_ns(d['time'])
    d = d.drop_duplicates(['time', 'horizon_step'])
    return d.set_index(['time', 'horizon_step']), f


# ── bootstrap por bloques ─────────────────────────────────────────────────────
def _blocks(blocks):
    codes, uniq = pd.factorize(blocks)
    return codes, len(uniq)


def boot_mae(ae, blocks):
    ok = np.isfinite(ae)
    ae, blocks = ae[ok], blocks[ok]
    if len(ae) == 0:
        return np.nan, np.nan, np.nan, 0, 0
    codes, B = _blocks(blocks)
    s, c = np.bincount(codes, weights=ae, minlength=B), np.bincount(codes, minlength=B)
    if B < 3:
        return ae.mean(), np.nan, np.nan, len(ae), B
    idx = rng.integers(0, B, (args.n_boot, B))
    m = s[idx].sum(1) / c[idx].sum(1)
    return ae.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5), len(ae), B


def boot_skill(ae_m, ae_r, blocks):
    """mejora % del método frente a la referencia, sobre las filas donde ambos tienen valor."""
    ok = np.isfinite(ae_m) & np.isfinite(ae_r)
    ae_m, ae_r, blocks = ae_m[ok], ae_r[ok], blocks[ok]
    if len(ae_m) == 0 or ae_r.sum() == 0:
        return np.nan, np.nan, np.nan, 0, 0
    codes, B = _blocks(blocks)
    sm, sr = np.bincount(codes, weights=ae_m, minlength=B), np.bincount(codes, weights=ae_r, minlength=B)
    point = (1 - ae_m.sum() / ae_r.sum()) * 100
    if B < 3:
        return point, np.nan, np.nan, len(ae_m), B
    idx = rng.integers(0, B, (args.n_boot, B))
    with np.errstate(divide='ignore', invalid='ignore'):
        sk = (1 - sm[idx].sum(1) / sr[idx].sum(1)) * 100
    sk = sk[np.isfinite(sk)]
    return point, np.percentile(sk, 2.5), np.percentile(sk, 97.5), len(ae_m), B


# ── Kp global ─────────────────────────────────────────────────────────────────
kp_parts = []
for st in sorted(os.listdir(HELIO_DIR)) if os.path.isdir(HELIO_DIR) else []:
    h = read_all(HELIO_DIR, st, ['Kp'])
    if h is not None and 'Kp' in h:
        kp_parts.append(h['Kp'])
if not kp_parts:
    raise SystemExit(f'Sin Kp en {HELIO_DIR}')
KP = pd.concat(kp_parts, axis=1).mean(axis=1).sort_index()
if args.storm_window_h > 0:
    KP_REG = KP.rolling(f'{args.storm_window_h:g}h').max()
else:
    KP_REG = KP
print(f'Kp: {KP.index.min()} a {KP.index.max()}, {len(KP):,} puntos, max {KP.max():.2f}', flush=True)

# ── construir la tabla ancha por target ───────────────────────────────────────
WIDE, CHECKS = {}, []
OBS_CACHE = {}
for st in ST_TRAIN + ST_UNSEEN:
    OBS_CACHE[st] = read_all(DATA_DIR, st, ['foF2', 'hmF2', 'hF2', 'is_missing'])
BL_CACHE = {}
for st in ST_TRAIN + ST_UNSEEN:
    f = os.path.join(BL_DIR, f'{st}_baselines.parquet')
    if os.path.exists(f):
        b = pd.read_parquet(f)
        b.index = to_ns(b['time'])
        BL_CACHE[st] = b[~b.index.duplicated(keep='first')]
    else:
        print(f'  [WARN] sin líneas base para {st} ({f})')

for tgt in args.targets:
    parts = []
    for st in ST_TRAIN + ST_UNSEEN:
        b, fb = load_preds('Base', tgt, st)
        hl, fh = load_preds('Helio', tgt, st)
        obs = OBS_CACHE.get(st)
        if b is None or hl is None or obs is None or tgt not in obs:
            print(f'[{tgt} {st}] falta algo: Base={fb} Helio={fh} chunks={obs is not None} — se omite')
            continue
        keys = b.index.intersection(hl.index)
        w = pd.DataFrame(index=keys)
        w['y_true'] = b.loc[keys, 'y_true'].to_numpy()
        w['Base'] = b.loc[keys, 'y_pred'].to_numpy()
        w['Helio'] = hl.loc[keys, 'y_pred'].to_numpy()
        dtrue = np.nanmax(np.abs(w['y_true'].to_numpy() - hl.loc[keys, 'y_true'].to_numpy())) if len(keys) else np.nan
        w = w.reset_index()
        t = pd.DatetimeIndex(w['time'])
        h = w['horizon_step'].to_numpy()
        o = obs.reindex(t)
        w['obs_chunk'] = o[tgt].to_numpy()
        w['is_missing'] = o['is_missing'].to_numpy()
        w['Pers'] = obs[tgt].reindex(t - h * STEP).to_numpy()   # último valor del contexto
        bl = BL_CACHE.get(st)
        for name, pre in BASELINES.items():
            c = f'{pre}_{tgt}'
            w[name] = bl[c].reindex(t).to_numpy() if (bl is not None and c in bl) else np.nan
        w['Kp'] = KP.reindex(t, method='nearest', tolerance=pd.Timedelta('3h')).to_numpy()
        kreg = KP_REG.reindex(t, method='nearest', tolerance=pd.Timedelta('3h')).to_numpy()
        w['regimen'] = np.where(np.isnan(kreg), 'sin_Kp', np.where(kreg >= args.kp_storm, 'tormenta', 'calma'))
        w['station'] = st
        w['day'] = t.floor('D')
        w['in_period'] = (t >= P0) & (t <= P1)
        dchunk = np.abs(w['y_true'] - w['obs_chunk'])
        inper = w['in_period']
        CHECKS.append({
            'target': tgt, 'station': st, 'n_base': len(b), 'n_helio': len(hl), 'n_comun': len(w),
            'n_periodo': int(inper.sum()),
            'desde': t.min(), 'hasta': t.max(),
            'max_dif_verdad_base_helio': dtrue,
            'max_dif_verdad_chunk': float(np.nanmax(dchunk)) if dchunk.notna().any() else np.nan,
            'pct_sin_chunk': float(w['obs_chunk'].isna().mean() * 100),
            'pct_rellenado_periodo': float((w.loc[inper, 'is_missing'] == 1).mean() * 100) if inper.any() else np.nan,
            'pasos_tormenta_periodo': int(((w['regimen'] == 'tormenta') & inper).sum()),
            'dias_tormenta_periodo': int(w.loc[(w['regimen'] == 'tormenta') & inper, 'day'].nunique()),
            'pct_sin_Kp': float((w['regimen'] == 'sin_Kp').mean() * 100),
            'pct_IRI': float(w['IRI'].notna().mean() * 100), 'pct_PersDiurna': float(w['PersDiurna'].notna().mean() * 100),
        })
        print(f'[{tgt} {st}] {len(w):,} filas comunes ({int(inper.sum()):,} en el periodo); '
              f'max |verdad - chunk| = {CHECKS[-1]["max_dif_verdad_chunk"]:.4g}', flush=True)
        parts.append(w)
    if parts:
        WIDE[tgt] = pd.concat(parts, ignore_index=True)

chk = pd.DataFrame(CHECKS)
chk.to_csv(os.path.join(OUT, 'chequeos.csv'), index=False)
md.append('## Chequeos\n')
md.append('La verdad de las predicciones debe coincidir con el chunk (columna max_dif_verdad_chunk ≈ 0); '
          'si no, la evaluación compara contra otra serie.\n')
md.append(tabla(chk[['target', 'station', 'n_comun', 'n_periodo', 'max_dif_verdad_base_helio', 'max_dif_verdad_chunk',
                     'pct_rellenado_periodo', 'pasos_tormenta_periodo', 'dias_tormenta_periodo', 'pct_IRI']].round(4)) + '\n')
bad = chk[chk['max_dif_verdad_chunk'] > 1e-3]
if len(bad):
    msg = f'!!! La verdad no coincide con el chunk en: {list(zip(bad.target, bad.station))}'
    print(msg); md.append(f'**{msg}**\n')


# ── métricas ──────────────────────────────────────────────────────────────────
def subsets(w):
    yield 'todos', np.ones(len(w), bool)
    yield 'observados', (w['is_missing'] == 0).to_numpy()
    yield 'rellenados', (w['is_missing'] == 1).to_numpy()


def regimes(w):
    yield 'todos', np.ones(len(w), bool)
    yield 'calma', (w['regimen'] == 'calma').to_numpy()
    yield 'tormenta', (w['regimen'] == 'tormenta').to_numpy()


def scopes(W):
    """(nombre, máscara, periodo): estaciones sueltas, grupos y zero-shot con todos los años."""
    for st in ST_TRAIN + ST_UNSEEN:
        yield st, (W['station'] == st).to_numpy() & W['in_period'].to_numpy(), '2024-2025'
    for g, sts in GROUPS.items():
        yield g, W['station'].isin(sts).to_numpy() & W['in_period'].to_numpy(), '2024-2025'
    for st in ST_UNSEEN:
        yield st, (W['station'] == st).to_numpy(), 'todos_los_años'


rows_mae, rows_sk, rows_h, rows_kp = [], [], [], []
for tgt, W in WIDE.items():
    blocks_all = (W['station'] + '_' + W['day'].dt.strftime('%Y%m%d')).to_numpy()
    yt = W['y_true'].to_numpy()
    AE = {m: np.abs(W[m].to_numpy(dtype=float) - yt) for m in METHODS}
    for scope, ms, period in scopes(W):
        if not ms.any():
            continue
        meths = ['Base', 'Helio'] if period == 'todos_los_años' else METHODS
        for sub, mss in subsets(W):
            for reg, mr in regimes(W):
                if sub == 'rellenados' and reg != 'todos':
                    continue
                m = ms & mss & mr
                if not m.any():
                    continue
                for meth in meths:
                    mae, lo, hi, n, nd = boot_mae(AE[meth][m], blocks_all[m])
                    if n:
                        rows_mae.append(dict(target=tgt, scope=scope, period=period, subset=sub, regime=reg,
                                             method=meth, MAE=mae, lo=lo, hi=hi, n=n, n_days=nd))
                if sub == 'rellenados':
                    continue
                for a, r in COMPARISONS:
                    if a not in meths or r not in meths:
                        continue
                    sk, lo, hi, n, nd = boot_skill(AE[a][m], AE[r][m], blocks_all[m])
                    if n:
                        rows_sk.append(dict(target=tgt, scope=scope, period=period, subset=sub, regime=reg,
                                            method=a, ref=r, mejora_pct=sk, lo=lo, hi=hi, n=n, n_days=nd,
                                            sig=bool(np.isfinite(lo) and (lo > 0 or hi < 0))))
    # por horizonte (sin IC), solo periodo de prueba
    P = W[W['in_period']].copy()
    for meth in METHODS:
        P[f'ae_{meth}'] = np.abs(P[meth] - P['y_true'])
    for sub in ('todos', 'observados'):
        Q = P if sub == 'todos' else P[P['is_missing'] == 0]
        for reg in ('todos', 'calma', 'tormenta'):
            R = Q if reg == 'todos' else Q[Q['regimen'] == reg]
            for scope, sel in [(s, R['station'] == s) for s in ST_TRAIN + ST_UNSEEN] + \
                              [(g, R['station'].isin(s)) for g, s in GROUPS.items()]:
                S = R[sel]
                if S.empty:
                    continue
                g = S.groupby('horizon_step')
                for meth in METHODS:
                    agg = g[f'ae_{meth}'].agg(['mean', 'count'])
                    for hstep, rr in agg.iterrows():
                        if rr['count']:
                            rows_h.append(dict(target=tgt, scope=scope, subset=sub, regime=reg, method=meth,
                                               horizon_h=hstep * 0.25, MAE=rr['mean'], n=int(rr['count'])))
    # por banda de Kp (observados, periodo de prueba)
    Q = P[P['is_missing'] == 0].copy()
    Q['kp_band'] = pd.cut(Q['Kp'], [-0.1, 2.99, 4.99, 5.99, 9.1], labels=['0-3', '3-5', '5-6', '>=6'])
    for scope, sts in [(s, [s]) for s in ST_TRAIN + ST_UNSEEN] + list(GROUPS.items()):
        S = Q[Q['station'].isin(sts)]
        for band, B_ in S.groupby('kp_band', observed=True):
            bl = (B_['station'] + '_' + B_['day'].dt.strftime('%Y%m%d')).to_numpy()
            for meth in METHODS:
                mae, lo, hi, n, nd = boot_mae(B_[f'ae_{meth}'].to_numpy(), bl)
                if n:
                    rows_kp.append(dict(target=tgt, scope=scope, kp_band=str(band), method=meth,
                                        MAE=mae, lo=lo, hi=hi, n=n, n_days=nd))
    print(f'[{tgt}] métricas listas', flush=True)

MAE = pd.DataFrame(rows_mae); SK = pd.DataFrame(rows_sk); HZ = pd.DataFrame(rows_h); KPB = pd.DataFrame(rows_kp)
MAE.to_csv(os.path.join(OUT, 'mae.csv'), index=False)
SK.to_csv(os.path.join(OUT, 'mejora.csv'), index=False)
HZ.to_csv(os.path.join(OUT, 'por_horizonte.csv'), index=False)
KPB.to_csv(os.path.join(OUT, 'por_banda_kp.csv'), index=False)


# ── resumen.md ────────────────────────────────────────────────────────────────
def fmt(r, d=2):
    if not np.isfinite(r['lo']):
        return f"{r['MAE']:.{d}f}"
    return f"{r['MAE']:.{d}f} [{r['lo']:.{d}f}, {r['hi']:.{d}f}]"


def fmt_sk(r):
    s = f"{r['mejora_pct']:+.1f} [{r['lo']:+.1f}, {r['hi']:+.1f}]" if np.isfinite(r['lo']) else f"{r['mejora_pct']:+.1f}"
    return s + (' *' if r['sig'] else '')


ORDER = ST_TRAIN + ['Entrenamiento'] + ST_UNSEEN + ['Zero-shot']
for tgt in WIDE:
    d = 3 if tgt == 'foF2' else 2
    md.append(f'\n## {NAME[tgt]} ({UNIT[tgt]})\n')
    M = MAE[(MAE.target == tgt) & (MAE.period == '2024-2025')]
    S = SK[(SK.target == tgt) & (SK.period == '2024-2025')]

    md.append('### 1. MAE: todos los pasos frente a solo pasos observados (2024-2025)\n')
    rows = []
    for sc in ORDER:
        r = {'estación': sc}
        for meth, sub in [('Base', 'todos'), ('Base', 'observados'), ('Helio', 'todos'), ('Helio', 'observados'),
                          ('IRI', 'observados'), ('PersDiurna', 'observados'), ('Pers', 'observados'), ('Clim', 'observados')]:
            x = M[(M.scope == sc) & (M.method == meth) & (M.subset == sub) & (M.regime == 'todos')]
            r[f'{meth} {sub[:3]}'] = fmt(x.iloc[0], d) if len(x) else '—'
        x = M[(M.scope == sc) & (M.method == 'Base') & (M.subset == 'rellenados') & (M.regime == 'todos')]
        r['Base rellenados'] = fmt(x.iloc[0], d) if len(x) else '—'
        rows.append(r)
    md.append(tabla(pd.DataFrame(rows)) + '\n')

    md.append('### 2. Mejora % en pasos observados (positivo = el primero tiene menos error; * = IC excluye 0)\n')
    rows = []
    for sc in ORDER:
        r = {'estación': sc}
        for a, ref in COMPARISONS:
            x = S[(S.scope == sc) & (S.method == a) & (S.ref == ref) & (S.subset == 'observados') & (S.regime == 'todos')]
            r[f'{a} vs {ref}'] = fmt_sk(x.iloc[0]) if len(x) else '—'
        rows.append(r)
    md.append(tabla(pd.DataFrame(rows)) + '\n')

    md.append(f'### 3. Tormenta frente a calma (pasos observados)\n')
    rows = []
    for sc in ORDER:
        for reg in ('calma', 'tormenta'):
            r = {'estación': sc, 'régimen': reg}
            for meth in ('Base', 'Helio', 'IRI', 'PersDiurna'):
                x = M[(M.scope == sc) & (M.method == meth) & (M.subset == 'observados') & (M.regime == reg)]
                r[meth] = fmt(x.iloc[0], d) if len(x) else '—'
                if meth == 'Base' and len(x):
                    r['n pasos'] = int(x.iloc[0]['n']); r['días'] = int(x.iloc[0]['n_days'])
            for a, ref in [('Helio', 'Base'), ('Base', 'IRI')]:
                x = S[(S.scope == sc) & (S.method == a) & (S.ref == ref) & (S.subset == 'observados') & (S.regime == reg)]
                r[f'{a} vs {ref} %'] = fmt_sk(x.iloc[0]) if len(x) else '—'
            rows.append(r)
    md.append(tabla(pd.DataFrame(rows)) + '\n')
    md.append('Pocas jornadas de tormenta → IC anchos; con menos de ~10 días no conviene afirmar diferencias por estación.\n')

    md.append('### 4. Zero-shot: todos los años frente a 2024-2025\n')
    rows = []
    for st in ST_UNSEEN:
        for per in ('todos_los_años', '2024-2025'):
            r = {'estación': st, 'periodo': per}
            for meth in ('Base', 'Helio'):
                for sub in ('todos', 'observados'):
                    x = MAE[(MAE.target == tgt) & (MAE.scope == st) & (MAE.period == per) & (MAE.method == meth)
                            & (MAE.subset == sub) & (MAE.regime == 'todos')]
                    r[f'{meth} {sub[:3]}'] = fmt(x.iloc[0], d) if len(x) else '—'
                    if meth == 'Base' and sub == 'todos' and len(x):
                        r['n'] = int(x.iloc[0]['n'])
            x = SK[(SK.target == tgt) & (SK.scope == st) & (SK.period == per) & (SK.method == 'Helio')
                   & (SK.ref == 'Base') & (SK.subset == 'observados') & (SK.regime == 'todos')]
            r['Helio vs Base %'] = fmt_sk(x.iloc[0]) if len(x) else '—'
            rows.append(r)
    md.append(tabla(pd.DataFrame(rows)) + '\n')

    md.append('### 5. MAE por horizonte (pasos observados, todos los regímenes)\n')
    H_ = HZ[(HZ.target == tgt) & (HZ.subset == 'observados') & (HZ.regime == 'todos')
            & (HZ.horizon_h.isin([0.25, 1.0, 3.0, 6.0]))]
    rows = []
    for sc in ['Entrenamiento', 'Zero-shot']:
        for meth in METHODS:
            x = H_[(H_.scope == sc) & (H_.method == meth)].set_index('horizon_h')['MAE']
            if len(x):
                rows.append({'grupo': sc, 'método': meth, **{f'{k:g} h': round(v, d) for k, v in x.items()}})
    md.append(tabla(pd.DataFrame(rows)) + '\n')

with open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(md))
print(f'\n[DONE] {OUT}', flush=True)
