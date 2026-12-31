"""
baselines_ml_v5.py — líneas base de aprendizaje automático sobre las MISMAS ventanas que el TFT (CPU): regresión lineal
regularizada (Ridge) y gradient boosting (LightGBM; si no está instalado, HistGradientBoosting de scikit-learn).
Estrategia directa: un modelo por paso del horizonte (h = 1..H). Atributos en el origen t, todos causales y con la
misma información que el TFT Helio (o Base con --variant base):
  * target: los últimos 24 pasos (6 h) y medias horarias de 7 a 72 h atrás; además el valor de 24 h antes del
    instante pronosticado (lo que usa la persistencia diurna);
  * otros parámetros ionosféricos: último valor y media de las últimas 6 h;
  * relleno: bandera del origen y fracción rellenada del target en 6 h y en 72 h;
  * forzantes (_prev) en el origen, máximo de Kp_prev y mínimo de Dst_prev en 24 h (solo Helio);
  * estáticas (Latitude, Longitude, QD_Lat); hora UT y día del año del instante pronosticado (seno y coseno), igual que
    los codificadores del TFT.
Entrenamiento en las estaciones y bloques de entrenamiento (orígenes cada --stride_train pasos), solo instantes
observados. Ajuste ligero sobre la validación, declarado y simétrico con el TFT (que se ajustó con 3 variantes):
  Ridge: alpha en {0.1, 1, 10, 100}; LightGBM: num_leaves en {31, 127} × learning_rate en {0.05, 0.1}, con parada
  temprana sobre la validación; se elige por MAE medio en h = 1, H/3 y H. Intervalo [q0.10, q0.90]: LightGBM con
  objetivo de cuantiles; Ridge con los cuantiles empíricos del residuo de validación por h.
Prueba: exactamente los orígenes de predict_v5.py (cada H pasos en los tramos test y test_futuro) y se cruza con las
predicciones del TFT por (estación, origen, instante): comparación sobre las mismas filas.
Salida: inference/results_v5/baselines_ml/{T}_{variant}/ (predicciones.parquet, metricas.csv, ajuste.csv, resumen.md)
"""
import os, sys, time, json, argparse
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--target', required=True, choices=['foF2', 'hF2', 'hmF2'])
p.add_argument('--variant', default='helio', choices=['base', 'helio'])
p.add_argument('--context', type=int, default=288)
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--stride_train', type=int, default=8)
p.add_argument('--stride_val', type=int, default=24)
p.add_argument('--n_jobs', type=int, default=8)
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--helio_dir', default='TFT_Chunks_v5_Helio')
p.add_argument('--tft', default=None, help='modelo TFT contra el que se compara (por defecto el de la variante)')
p.add_argument('--hora_local', action='store_true',
               help='hora solar local (UT + longitud/15) en vez de hora UT como atributo de calendario, como el TFT LST')
p.add_argument('--zero_shot_all', action='store_true', help='evalúa en las 21 estaciones (18 zero-shot)')
p.add_argument('--out_tag', default='', help='sufijo de la carpeta de salida (p. ej. _lst21)')
p.add_argument('--sin', nargs='*', default=[], choices=['forzantes', 'estaticas', 'calendario', 'y24', 'otros_iono', 'rezagos_6h', 'medias_72h', 'banderas'],
               help='E1: grupos de atributos que se quitan ANTES de entrenar (descomposición por reentrenamiento)')
p.add_argument('--solo', default=None, choices=['historia', 'climatologia'],
               help='E1: entrenar solo con la historia del target (rezagos, medias, 24 h antes, relleno) o solo con estáticas y calendario')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
T, L, H = args.target, args.context, args.horizon
TFT = args.tft or DV.nombre_modelo(T, args.variant, horizon=H)
OUT = os.path.join('inference', 'results_v5', 'baselines_ml', f'{T}_{args.variant}{args.out_tag}'); os.makedirs(OUT, exist_ok=True)
t0 = time.time()
G = DV.grilla(args.asignacion, B=81, context=L, horizon=H)
cols = DV.columnas(T, args.variant)
OTROS = [c for c in cols['past'] if c in DV.IONO]
FORZ = [c for c in cols['past'] if c in DV.HELIO_CAUSAL]
try:
    import lightgbm as lgb
    GBM = 'LightGBM'
except ImportError:
    lgb = None
    from sklearn.ensemble import HistGradientBoostingRegressor
    GBM = 'HistGradientBoosting'
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler


def atributos(df, a0):
    """Atributos en los orígenes a0 (índice del último paso del contexto dentro de df) y objetivos y(t+h)."""
    y = df[T].to_numpy(float); fl = (df[f'fill_{T}'].to_numpy() > 0).astype(float)
    cs = np.concatenate([[0], np.cumsum(y)]); cf = np.concatenate([[0], np.cumsum(fl)])
    F = {f'y_l{k}': y[a0 - k] for k in range(24)}                                     # 6 h a 15 min
    for hh in range(7, 73):                                                           # medias horarias 7..72 h
        e = a0 - 4 * (hh - 1) + 1; s = e - 4
        F[f'y_h{hh}'] = (cs[e] - cs[s]) / 4
    for v in OTROS:
        x = df[v].to_numpy(float); cx = np.concatenate([[0], np.cumsum(x)])
        F[f'{v}_l0'] = x[a0]; F[f'{v}_m6h'] = (cx[a0 + 1] - cx[a0 + 1 - 24]) / 24
    F['fill_origen'] = fl[a0]; F['frac_fill_6h'] = (cf[a0 + 1] - cf[a0 + 1 - 24]) / 24; F['frac_fill_72h'] = (cf[a0 + 1] - cf[a0 + 1 - L]) / L
    for v in FORZ:
        F[v] = df[v].to_numpy(float)[a0]
    if 'Kp_prev' in FORZ:
        kp = pd.Series(df['Kp_prev'].to_numpy(float)).rolling(96, min_periods=1).max().to_numpy(); F['Kp_prev_max24h'] = kp[a0]
    if 'Dst_prev' in FORZ:
        ds = pd.Series(df['Dst_prev'].to_numpy(float)).rolling(96, min_periods=1).min().to_numpy(); F['Dst_prev_min24h'] = ds[a0]
    for c in cols['static']:
        F[c] = np.full(len(a0), float(df[c].iloc[0]))
    X = pd.DataFrame(F)
    Y = np.stack([y[a0 + h] for h in range(1, H + 1)], 1)
    O = np.stack([fl[a0 + h] == 0 for h in range(1, H + 1)], 1)
    P24 = np.stack([y[a0 + h - 96] for h in range(1, H + 1)], 1)                      # y 24 h antes de t+h (en el contexto)
    tt = df.index.to_numpy()
    TI = np.stack([tt[a0 + h] for h in range(1, H + 1)], 1)
    return X, Y, O, P24, TI, tt[a0]


def construir(stations, splits, stride):
    bloques = []
    for st in stations:
        for s in DV.segmentos_estacion(st, T, G, args.data_dir, args.helio_dir):
            if s['split'] not in splits:
                continue
            n = len(s['df']) - L - H + 1
            if n <= 0:
                continue
            a0 = np.arange(0, n, stride) + L - 1
            X, Y, O, P24, TI, org = atributos(s['df'], a0)
            bloques.append(dict(X=X, Y=Y, O=O, P24=P24, TI=TI, org=org, st=st, split=s['split']))
    X = pd.concat([b['X'] for b in bloques], ignore_index=True)
    cat = lambda k: np.concatenate([b[k] for b in bloques])
    meta = pd.DataFrame({'station': np.concatenate([[b['st']] * len(b['org']) for b in bloques]),
                         'set': np.concatenate([[b['split']] * len(b['org']) for b in bloques]), 'origin': cat('org')})
    return X, cat('Y'), cat('O'), cat('P24'), cat('TI'), meta


def grupo_de(c):
    """Grupo de atributos al que pertenece la columna c (para --sin y --solo)."""
    if c in cols['static']: return 'estaticas'
    if c in ('hora_sin', 'hora_cos', 'doy_sin', 'doy_cos'): return 'calendario'
    if c == 'y_24h_antes': return 'y24'
    if c.startswith('y_l'): return 'rezagos_6h'
    if c.startswith('y_h'): return 'medias_72h'
    if c in ('fill_origen', 'frac_fill_6h', 'frac_fill_72h'): return 'banderas'
    if c in FORZ or c in ('Kp_prev_max24h', 'Dst_prev_min24h'): return 'forzantes'
    return 'otros_iono'


SOLO = {'historia': {'rezagos_6h', 'medias_72h', 'y24', 'banderas'}, 'climatologia': {'estaticas', 'calendario'}}


def filtrar(Z):
    """Quita los grupos de --sin, o deja solo los de --solo. Se aplica después de con_tiempo (la hora local usa Longitude)."""
    if args.solo:
        return Z[[c for c in Z.columns if grupo_de(c) in SOLO[args.solo]]]
    if args.sin:
        return Z[[c for c in Z.columns if grupo_de(c) not in set(args.sin)]]
    return Z


def con_tiempo(X, TI, P24, h):
    t = pd.DatetimeIndex(TI[:, h - 1])
    Z = X.copy()
    hh = t.hour + t.minute / 60.0
    if args.hora_local:
        hh = (hh + X['Longitude'].to_numpy() / 15.0) % 24.0
    Z['hora_sin'] = np.sin(2 * np.pi * hh / 24); Z['hora_cos'] = np.cos(2 * np.pi * hh / 24)
    Z['doy_sin'] = np.sin(2 * np.pi * t.dayofyear / 365.25); Z['doy_cos'] = np.cos(2 * np.pi * t.dayofyear / 365.25)
    Z['y_24h_antes'] = P24[:, h - 1]
    return filtrar(Z)


est = DV.leer_config(TFT).get('train_stations', DV.ST_TRAIN)
Xtr, Ytr, Otr, Ptr, TItr, _ = construir(est, ('train',), args.stride_train)
Xva, Yva, Ova, Pva, TIva, _ = construir(est, ('val',), args.stride_val)
todas = sorted(d for d in os.listdir(args.data_dir) if os.path.isdir(os.path.join(args.data_dir, d)))
evals = list(est) + [s for s in (todas if args.zero_shot_all else DV.ST_EVAL) if s not in est]
Xte, Yte, Ote, Pte, TIte, Mte = construir(evals, ('test', 'test_futuro'), H)
NAT = con_tiempo(Xtr.iloc[:2], TItr[:2], Ptr[:2], 1).shape[1]
print(f'{T} {args.variant}: train {len(Xtr):,} orígenes, val {len(Xva):,}, prueba {len(Xte):,}; {NAT} atributos'
      + (f' (sin {args.sin})' if args.sin else '') + (f' (solo {args.solo})' if args.solo else '') + f'; {GBM} ({time.time() - t0:.0f}s)', flush=True)
if args.sin or args.solo:
    cfg = dict(sin=args.sin, solo=args.solo, atributos=list(con_tiempo(Xtr.iloc[:2], TItr[:2], Ptr[:2], 1).columns))
    import json; json.dump(cfg, open(os.path.join(OUT, 'config_e1.json'), 'w'), indent=1)


def ridge_fit(Z, y, alpha):
    sc = StandardScaler().fit(Z.fillna(0)); m = Ridge(alpha=alpha).fit(sc.transform(Z.fillna(0)), y)
    return lambda W: m.predict(sc.transform(W.fillna(0)))


def gbm_fit(Z, y, Zv, yv, q, leaves, lr):
    if lgb is not None:
        m = lgb.LGBMRegressor(objective='quantile', alpha=q, num_leaves=leaves, learning_rate=lr, n_estimators=2000,
                              n_jobs=args.n_jobs, verbose=-1)
        m.fit(Z, y, eval_set=[(Zv, yv)], callbacks=[lgb.early_stopping(50, verbose=False)])
        return m.predict, int(m.best_iteration_ or 2000)
    m = HistGradientBoostingRegressor(loss='quantile', quantile=q, max_leaf_nodes=leaves, learning_rate=lr, max_iter=2000,
                                      early_stopping=True, validation_fraction=0.1, n_iter_no_change=50)
    m.fit(Z, y)
    return m.predict, int(m.n_iter_)


# ── ajuste ligero sobre la validación ────────────────────────────────────────
HS = sorted({1, max(1, H // 3), H})
aj = []
for h in HS:
    Z, Zv = con_tiempo(Xtr, TItr, Ptr, h), con_tiempo(Xva, TIva, Pva, h)
    ok, okv = Otr[:, h - 1] & np.isfinite(Ytr[:, h - 1]), Ova[:, h - 1]
    for a in (0.1, 1, 10, 100):
        f = ridge_fit(Z[ok], Ytr[ok, h - 1], a)
        aj.append(dict(modelo='Ridge', h=h, config=f'alpha={a}', MAE_val=np.mean(np.abs(f(Zv[okv]) - Yva[okv, h - 1]))))
    for lv in (31, 127):
        for lr in (0.05, 0.1):
            f, it = gbm_fit(Z[ok], Ytr[ok, h - 1], Zv[okv], Yva[okv, h - 1], 0.5, lv, lr)
            aj.append(dict(modelo=GBM, h=h, config=f'num_leaves={lv},lr={lr}', iteraciones=it,
                           MAE_val=np.mean(np.abs(f(Zv[okv]) - Yva[okv, h - 1]))))
    print(f'  ajuste h={h} listo ({time.time() - t0:.0f}s)', flush=True)
AJ = pd.DataFrame(aj); AJ.to_csv(os.path.join(OUT, 'ajuste.csv'), index=False)
mej = AJ.groupby(['modelo', 'config']).MAE_val.mean().reset_index().sort_values('MAE_val').groupby('modelo').first()
ALPHA = float(mej.loc['Ridge', 'config'].split('=')[1])
LV, LR = [float(x.split('=')[1]) for x in mej.loc[GBM, 'config'].split(',')]
print(f'elegidos: Ridge alpha={ALPHA}; {GBM} num_leaves={int(LV)}, lr={LR}', flush=True)

# ── ajuste final por paso del horizonte y predicción de la prueba ────────────
PR = {k: np.full(Yte.shape, np.nan) for k in ('ridge_q50', 'ridge_q10', 'ridge_q90', 'gbm_q50', 'gbm_q10', 'gbm_q90')}
for h in range(1, H + 1):
    Z, Zv, Zt = con_tiempo(Xtr, TItr, Ptr, h), con_tiempo(Xva, TIva, Pva, h), con_tiempo(Xte, TIte, Pte, h)
    ok, okv = Otr[:, h - 1] & np.isfinite(Ytr[:, h - 1]), Ova[:, h - 1]
    f = ridge_fit(Z[ok], Ytr[ok, h - 1], ALPHA)
    r = Yva[okv, h - 1] - f(Zv[okv]); pt = f(Zt)
    PR['ridge_q50'][:, h - 1] = pt
    PR['ridge_q10'][:, h - 1] = pt + np.quantile(r, 0.1); PR['ridge_q90'][:, h - 1] = pt + np.quantile(r, 0.9)
    for q, k in [(0.5, 'gbm_q50'), (0.1, 'gbm_q10'), (0.9, 'gbm_q90')]:
        g, _ = gbm_fit(Z[ok], Ytr[ok, h - 1], Zv[okv], Yva[okv, h - 1], q, int(LV), LR)
        PR[k][:, h - 1] = g(Zt)
    if h % 6 == 0:
        print(f'  h={h} listo ({time.time() - t0:.0f}s)', flush=True)

n, Hh = Yte.shape
D = pd.DataFrame({'station': np.repeat(Mte.station.to_numpy(), Hh), 'set': np.repeat(Mte.set.to_numpy(), Hh),
                  'origin': np.repeat(Mte.origin.to_numpy(), Hh), 'time': TIte.ravel(), 'h': np.tile(np.arange(1, Hh + 1), n),
                  'y': Yte.ravel(), 'obs': Ote.ravel(), **{k: v.ravel() for k, v in PR.items()}})
D['origin'] = pd.DatetimeIndex(D.origin).astype('datetime64[ns]'); D['time'] = pd.DatetimeIndex(D.time).astype('datetime64[ns]')
ftft = os.path.join('inference', 'results_v5', 'eval', TFT, 'predicciones.parquet')
TF = pd.read_parquet(ftft)
D = D.merge(TF[['station', 'origin', 'time', 'q10', 'q50', 'q90', 'PersDiurna', 'grupo', 'regimen', 'dia'] + (['IRI'] if 'IRI' in TF else [])],
            on=['station', 'origin', 'time'], how='inner')
D.to_parquet(os.path.join(OUT, 'predicciones.parquet'), index=False)
E = D[D.obs].dropna(subset=['PersDiurna'] + (['IRI'] if 'IRI' in D else []))
rng = np.random.default_rng(0)
filas = []
MET = {'TFT': ('q10', 'q50', 'q90'), 'Ridge': ('ridge_q10', 'ridge_q50', 'ridge_q90'), GBM: ('gbm_q10', 'gbm_q50', 'gbm_q90'),
       'PersDiurna': (None, 'PersDiurna', None)} | ({'IRI': (None, 'IRI', None)} if 'IRI' in E else {})
for (s, g), x in list(E.groupby(['set', 'grupo'])) + [((s, st), v) for (s, st), v in E.groupby(['set', 'station'])]:
    dias = x.dia.to_numpy(); ud, inv = np.unique(dias, return_inverse=True)
    eref = np.bincount(inv, np.abs(x.y - x.q50)); I = rng.integers(0, len(ud), (500, len(ud)))
    for mtd, (lo, me, hi) in MET.items():
        e = np.abs(x.y - x[me]); ed = np.bincount(inv, e)
        row = dict(set=s, ambito=g, metodo=mtd, n=len(x), MAE=e.mean(), RMSE=np.sqrt(((x.y - x[me]) ** 2).mean()),
                   TFT_mejora_vs_metodo_pct=100 * (1 - eref.sum() / ed.sum()),
                   TFT_mejora_lo=np.percentile(100 * (1 - eref[I].sum(1) / ed[I].sum(1)), 2.5),
                   TFT_mejora_hi=np.percentile(100 * (1 - eref[I].sum(1) / ed[I].sum(1)), 97.5))
        if lo:
            row['PICP80'] = 100 * ((x.y >= x[lo]) & (x.y <= x[hi])).mean(); row['ancho'] = (x[hi] - x[lo]).mean()
        filas.append(row)
M = pd.DataFrame(filas); M.to_csv(os.path.join(OUT, 'metricas.csv'), index=False)
md = [f'# Líneas base de aprendizaje automático, {T} ({args.variant}), contra {TFT}\n',
      f'Mismas filas que el TFT (solo observados). Ajuste ligero en validación: Ridge alpha={ALPHA}; {GBM} num_leaves={int(LV)}, '
      f'learning_rate={LR}, parada temprana. TFT_mejora_vs_metodo = 100·(1 − MAE_TFT/MAE_método), IC por bootstrap de días.\n',
      DV.tabla_md(M[M.ambito.isin(['Entrenamiento', 'Zero-shot'])], 3) + '\n', '## Por estación\n',
      DV.tabla_md(M[~M.ambito.isin(['Entrenamiento', 'Zero-shot'])], 3) + '\n', f'Tiempo: {time.time() - t0:.0f} s.\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
