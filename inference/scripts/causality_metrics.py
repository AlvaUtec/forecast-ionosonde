"""
Metricas de causalidad para comparar contra la importancia por atencion del TFT.

Calcula, para cada estacion y cada covariable candidata X -> target Y, tres medidas
COMPLEMENTARIAS, todas *condicionadas* al pasado del propio target y al pasado de
las demas covariables (esto es lo que evita los enlaces espurios que da la version
bivariada ingenua):

  1. GRANGER CONDICIONAL (lineal, parametrico)
     Test F entre el modelo completo y el modelo sin los lags de X. Es la referencia
     clasica; barato y con p-valor analitico. Limitacion conocida: solo ve relaciones
     lineales, y la ionosfera no es lineal.

  2. GRANGER PREDICTIVO NO LINEAL (model-free)
     Delta R^2 fuera de muestra al quitar los lags de X de un gradient boosting.
     Es la version moderna y agnostica al modelo de la misma idea ("¿X mejora la
     prediccion de Y mas alla del pasado de Y?"), en la linea de los trabajos de
     Granger causality neuronal (Tank et al. 2021) pero sin entrenar una red.

  3. TRANSFER ENTROPY CONDICIONAL (teoria de la informacion, copula gaussiana)
     TE(X->Y | pasado de Y, pasado del resto) estimada con el metodo de copula
     gaussiana (Ince et al. 2017): se transforma cada variable a normal-scores y se
     usa la formula cerrada de informacion mutua condicional gaussiana. Captura
     cualquier dependencia monotona, no solo lineal, y es mucho mas estable que un
     estimador k-NN con este numero de variables condicionantes.
     Significancia por surrogates de bloques (preserva la autocorrelacion).

Todo se calcula sobre datos HORARIOS. A 15 min, cualquier metrica de causalidad
queda dominada por la autocorrelacion del propio target y no dice nada util; ademas
las escalas fisicas de interes (Kp, F10.7) son horarias o diarias.

Uso:
    python causality_metrics.py --target hmF2 --period test
    python causality_metrics.py --target hF2  --period all --n_surrogates 200

Salida:
    inference/results/causality/{target}/causalidad.parquet
    inference/results/causality/{target}/_config.json
"""

import os

# IMPORTANTE: esto va ANTES de importar numpy/sklearn. En el login node, el
# limite de procesos por usuario (`ulimit -u`) hace que OpenMP falle con
#   libgomp: Thread creation failed: Resource temporarily unavailable
# en cuanto sklearn intenta abrir un pool grande de hilos. Limitarlos aqui
# arregla el crash y apenas afecta al tiempo total (el cuello de botella son
# los surrogates, que van en serie).
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "4")

import glob, json, argparse, warnings, time
import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")

# ── ARGS ───────────────────────────────────────────────────────────────────────
p = argparse.ArgumentParser()
p.add_argument('--target', type=str, default='hmF2', choices=['foF2', 'hF2', 'hmF2'])
p.add_argument('--period', type=str, default='test', choices=['test', 'all'])
p.add_argument('--lags', type=int, nargs='*', default=[1, 2, 3, 6, 12, 24],
               help="Lags en HORAS usados como pasado de cada variable")
p.add_argument('--n_surrogates', type=int, default=200)
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--base_dir', type=str,
               default='/home/alvamau/forecast/ionosonde_coverage')
p.add_argument('--seed', type=int, default=42)
p.add_argument('--mask_missing', action='store_true',
               help="Pone NaN en los pasos con is_missing=1 (forward-fill del preprocesamiento) antes de resamplear")
p.add_argument('--anomaly', action='store_true',
               help="Resta la climatologia mes x hora a las variables ionosfericas (quita el ciclo diurno y estacional)")
p.add_argument('--out_name', type=str, default='causality',
               help="Carpeta de salida dentro de inference/results/ (p.ej. causality_v2)")
args = p.parse_args()

BASE_DIR  = args.base_dir
DATA_DIR  = os.path.join(BASE_DIR, 'TFT_Chunks_Ready')
HELIO_DIR = os.path.join(BASE_DIR, 'TFT_Chunks_Helio')
OUT_DIR   = os.path.join(BASE_DIR, 'inference', 'results', args.out_name, args.target)
os.makedirs(OUT_DIR, exist_ok=True)

STATIONS = args.stations or ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI']
TARGET   = args.target
LAGS     = sorted(args.lags)
TEST_START = pd.Timestamp('2024-01-01')

IONO = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
DRIVERS = [c for c in IONO if c != TARGET] + ['Kp', 'F10.7obs']

rng = np.random.default_rng(args.seed)

print("=" * 70)
print(f"CAUSALIDAD — target {TARGET} | periodo {args.period} | lags(h) {LAGS} | mask_missing={args.mask_missing} | anomaly={args.anomaly}")
print(f"Drivers candidatos: {DRIVERS}")
print(f"Salida: {OUT_DIR}")
print("=" * 70, flush=True)


# ── CARGA ──────────────────────────────────────────────────────────────────────
def load_station(station):
    """Une todos los chunks de una estacion (con Kp/F10.7) y resamplea a 1 h."""
    dfs = []
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, '*.parquet'))):
        df = pd.read_parquet(archivo)
        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)
        helio_path = os.path.join(HELIO_DIR, station, os.path.basename(archivo))
        if os.path.exists(helio_path):
            dh = pd.read_parquet(helio_path)
            if not isinstance(dh.index, pd.DatetimeIndex):
                dh.index = pd.to_datetime(dh.index)
            dh = dh.reindex(df.index).interpolate('linear').ffill().bfill()
            for c in ('Kp', 'F10.7obs'):
                if c in dh:
                    df[c] = dh[c].values
        cols = [c for c in [TARGET] + DRIVERS if c in df.columns]
        sub = df[cols].copy()
        if args.mask_missing and 'is_missing' in df.columns:
            iono_cols = [c for c in cols if c in IONO]
            sub.loc[df['is_missing'].values == 1, iono_cols] = np.nan
        sub['_chunk'] = os.path.basename(archivo)
        dfs.append(sub)
    if not dfs:
        return None
    full = pd.concat(dfs).sort_index()
    full = full[~full.index.duplicated(keep='first')]
    if args.period == 'test':
        full = full[full.index >= TEST_START]
    if len(full) < 500:
        return None
    # resample horario; el chunk se usa despues para no cruzar gaps
    num = full.drop(columns=['_chunk']).resample('1h').mean()
    chk = full['_chunk'].resample('1h').first()
    if args.anomaly:
        for c in [c for c in num.columns if c in IONO]:
            clim = num[c].groupby([num.index.month, num.index.hour]).transform('mean')
            num[c] = num[c] - clim
    num['_chunk'] = chk
    return num


def build_design(df, drivers, lags):
    """Devuelve (y, Xlags dict driver->matriz, Ylags) alineados y sin NaN.
    Solo conserva filas cuyo bloque de lags cae entero dentro del mismo chunk."""
    cols = {}
    maxlag = max(lags)
    ok = pd.Series(True, index=df.index)
    # el chunk debe ser el mismo en t y en t-maxlag (evita cruzar gaps de semanas)
    same_chunk = df['_chunk'] == df['_chunk'].shift(maxlag)
    ok &= same_chunk.fillna(False)
    # continuidad temporal real
    dt_ok = (df.index.to_series().diff(maxlag) == pd.Timedelta(hours=maxlag))
    ok &= dt_ok.fillna(False)

    y = df[TARGET]
    Ylag = pd.concat({f'{TARGET}_l{l}': y.shift(l) for l in lags}, axis=1)
    for d in drivers:
        if d not in df.columns:
            continue
        cols[d] = pd.concat({f'{d}_l{l}': df[d].shift(l) for l in lags}, axis=1)

    allm = pd.concat([y.rename('_y'), Ylag] + list(cols.values()), axis=1)
    mask = ok & allm.notna().all(axis=1)
    if mask.sum() < 400:
        return None
    idx = allm.index[mask]
    return (allm.loc[idx, '_y'].values,
            {d: cols[d].loc[idx].values for d in cols},
            Ylag.loc[idx].values, idx)


# ── 1. GRANGER CONDICIONAL LINEAL ──────────────────────────────────────────────
def ols_rss(X, y):
    X = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ beta
    return float(r @ r), X.shape[1]


def granger_conditional(y, Xd, Ylag, driver):
    """F-test entre el modelo completo (Ylag + todos los drivers) y el mismo sin
    los lags de `driver`. Condicionar al resto es lo que evita enlaces espurios."""
    full_parts = [Ylag] + [Xd[d] for d in Xd]
    rest_parts = [Ylag] + [Xd[d] for d in Xd if d != driver]
    rss_f, k_f = ols_rss(np.column_stack(full_parts), y)
    rss_r, k_r = ols_rss(np.column_stack(rest_parts), y)
    n = len(y)
    q = k_f - k_r
    if q <= 0 or rss_f <= 0:
        return np.nan, np.nan
    F = ((rss_r - rss_f) / q) / (rss_f / (n - k_f))
    pval = float(1 - stats.f.cdf(F, q, n - k_f))
    return float(F), pval


# ── 2. GRANGER PREDICTIVO NO LINEAL ────────────────────────────────────────────
def granger_predictive(y, Xd, Ylag, driver, n_splits=3):
    """Delta R^2 fuera de muestra al quitar los lags de `driver`.
    Split temporal (nunca aleatorio: seria fuga de informacion del futuro)."""
    try:
        from sklearn.ensemble import HistGradientBoostingRegressor
    except Exception:
        return np.nan
    full = np.column_stack([Ylag] + [Xd[d] for d in Xd])
    rest = np.column_stack([Ylag] + [Xd[d] for d in Xd if d != driver])
    n = len(y)
    bordes = [int(n * f) for f in np.linspace(.5, 1.0, n_splits + 1)]
    deltas = []
    for i in range(n_splits):
        tr, te = slice(0, bordes[i]), slice(bordes[i], bordes[i + 1])
        if (te.stop - te.start) < 50:
            continue
        r2 = {}
        for nombre, M in (('full', full), ('rest', rest)):
            m = HistGradientBoostingRegressor(max_iter=200, learning_rate=.08,
                                              max_depth=6, random_state=0)
            m.fit(M[tr], y[tr])
            pred = m.predict(M[te])
            ss_res = float(((y[te] - pred) ** 2).sum())
            ss_tot = float(((y[te] - y[tr].mean()) ** 2).sum())
            r2[nombre] = 1 - ss_res / ss_tot if ss_tot > 0 else np.nan
        if np.isfinite(r2['full']) and np.isfinite(r2['rest']):
            deltas.append(r2['full'] - r2['rest'])
    return float(np.mean(deltas)) if deltas else np.nan


# ── 3. TRANSFER ENTROPY CONDICIONAL (copula gaussiana) ─────────────────────────
def normal_scores(M):
    """Transformada de copula: cada columna -> normal-scores (rangos -> Phi^-1)."""
    M = np.asarray(M, dtype=float)
    out = np.empty_like(M)
    n = M.shape[0]
    for j in range(M.shape[1]):
        r = stats.rankdata(M[:, j], method='average')
        out[:, j] = stats.norm.ppf(r / (n + 1.0))
    return out


def _logdet(S):
    sign, ld = np.linalg.slogdet(S + 1e-9 * np.eye(S.shape[0]))
    return ld if sign > 0 else np.nan


def cmi_gaussian(A, B, C):
    """I(A;B|C) en nats, asumiendo conjunta gaussiana (valida tras copula)."""
    cov = lambda M: np.atleast_2d(np.cov(M, rowvar=False, ddof=1))
    if C is None or C.shape[1] == 0:
        return .5 * (_logdet(cov(A)) + _logdet(cov(B)) -
                     _logdet(cov(np.column_stack([A, B]))))
    AC = np.column_stack([A, C]); BC = np.column_stack([B, C]); ABC = np.column_stack([A, B, C])
    return .5 * (_logdet(cov(AC)) + _logdet(cov(BC)) -
                 _logdet(cov(C))  - _logdet(cov(ABC)))


def transfer_entropy(y, Xd, Ylag, driver, n_surrogates=200, block=24):
    """TE(driver -> target | pasado del target, pasado del resto de drivers).
    Significancia por surrogates de bloques circulares del driver (rompe el
    acoplamiento pero preserva la autocorrelacion del driver)."""
    A = y.reshape(-1, 1)
    B = Xd[driver]
    Crest = [Ylag] + [Xd[d] for d in Xd if d != driver]
    C = np.column_stack(Crest)
    # limitamos la dimension condicionante para que la estimacion sea estable
    n = len(y)
    if C.shape[1] > max(6, n // 60):
        # nos quedamos con las columnas mas correlacionadas con el target
        cors = np.abs([np.corrcoef(C[:, j], y)[0, 1] for j in range(C.shape[1])])
        keep = np.argsort(cors)[::-1][:max(6, n // 60)]
        C = C[:, keep]
    Z = normal_scores(np.column_stack([A, B, C]))
    a, b, c = Z[:, :1], Z[:, 1:1 + B.shape[1]], Z[:, 1 + B.shape[1]:]
    te = cmi_gaussian(a, b, c)

    if n_surrogates <= 0:
        return float(te), np.nan, np.nan
    nulos = np.empty(n_surrogates)
    nblk = max(1, n // block)
    for i in range(n_surrogates):
        shift = int(rng.integers(1, nblk)) * block
        bs = np.roll(b, shift, axis=0)
        nulos[i] = cmi_gaussian(a, bs, c)
    nulos = nulos[np.isfinite(nulos)]
    if len(nulos) < 10:
        return float(te), np.nan, np.nan
    pval = float((nulos >= te).mean())
    z = float((te - nulos.mean()) / (nulos.std() + 1e-12))
    return float(te), pval, z


# ── LOOP ───────────────────────────────────────────────────────────────────────
filas = []
for st in STATIONS:
    t0 = time.time()
    print(f"\n{'='*55}\nEstacion {st}", flush=True)
    df = load_station(st)
    if df is None:
        print("  [SKIP] sin datos suficientes en el periodo pedido", flush=True)
        continue
    drivers = [d for d in DRIVERS if d in df.columns and df[d].notna().sum() > 500]
    built = build_design(df, drivers, LAGS)
    if built is None:
        print("  [SKIP] no hay suficientes filas completas tras construir los lags", flush=True)
        continue
    y, Xd, Ylag, idx = built
    print(f"  n={len(y):,} horas | drivers: {list(Xd.keys())} | "
          f"{idx.min().date()} → {idx.max().date()}", flush=True)

    for d in Xd:
        F, p_g = granger_conditional(y, Xd, Ylag, d)
        dr2 = granger_predictive(y, Xd, Ylag, d)
        te, p_te, z_te = transfer_entropy(y, Xd, Ylag, d, args.n_surrogates)
        filas.append(dict(station=st, target=TARGET, driver=d, n=len(y),
                          granger_F=F, granger_p=p_g,
                          granger_neglog10p=-np.log10(max(p_g, 1e-300)) if np.isfinite(p_g) else np.nan,
                          delta_r2=dr2,
                          te_nats=te, te_p=p_te, te_z=z_te))
        print(f"    {d:10s} Granger F={F:9.2f} (p={p_g:.2e}) | "
              f"ΔR²={dr2:+.4f} | TE={te:.4f} nats (p={p_te:.3f}, z={z_te:+.1f})", flush=True)
    print(f"  [{time.time()-t0:.0f}s]", flush=True)

R = pd.DataFrame(filas)
if len(R):
    R.to_parquet(os.path.join(OUT_DIR, 'causalidad.parquet'), index=False)
    json.dump(dict(target=TARGET, period=args.period, lags=LAGS,
                   n_surrogates=args.n_surrogates, drivers=DRIVERS,
                   mask_missing=args.mask_missing, anomaly=args.anomaly,
                   generado=str(pd.Timestamp.now())),
              open(os.path.join(OUT_DIR, '_config.json'), 'w'), indent=2)
    print(f"\n[DONE] {len(R)} filas → {OUT_DIR}/causalidad.parquet")
else:
    print("\n[DONE] sin resultados.")
