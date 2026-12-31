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

CAMBIOS DE LA FASE 0 (12-nov-2026), sin alterar lo que reproducen v1 y v2:
  --anomaly_mode full   anomalia respecto de una climatologia de hora, dia del ano y F10.7P ajustada por MCO
                        sobre TODO el registro observado de la estacion (no solo el periodo pedido), y el
                        driver F10.7obs pasa a F10.7obs - media de los 81 dias previos (sin tendencia solar).
                        (--anomaly sigue siendo la de v2: media mes x hora en el periodo pedido.)
  Granger con surrogates: ademas del p-valor parametrico del F-test (que supone residuos iid y con series
                        autocorrelacionadas rechaza de mas), p-valor empirico con el mismo nulo de la transfer
                        entropy: desplazamientos circulares del driver en multiplos de 24 h.
  p empiricos = (1 + #nulos >= observado) / (1 + N): nunca 0.
  Benjamini-Hochberg: q-valores de cada metrica sobre todas las pruebas de la corrida (estaciones x drivers).
  --toda_yamamoto       control parametrico en niveles: regresion con rezagos 1..p+d de todo, Wald (F) sobre los
                        rezagos 1..p del driver (valido con series integradas de orden <= d). Solo con anomaly_mode none.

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

import glob, json, argparse, warnings, time, sys
import numpy as np
import pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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
               default=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
p.add_argument('--seed', type=int, default=42)
p.add_argument('--mask_missing', action='store_true',
               help="Pone NaN en los pasos con is_missing=1 (forward-fill del preprocesamiento) antes de resamplear")
p.add_argument('--anomaly', action='store_true',
               help="Resta la climatologia mes x hora a las variables ionosfericas (quita el ciclo diurno y estacional)")
p.add_argument('--out_name', type=str, default='causality',
               help="Carpeta de salida dentro de inference/results/ (p.ej. causality_v2)")
p.add_argument('--anomaly_mode', type=str, default=None, choices=['none', 'monthhour', 'full'],
               help="none = cruda; monthhour = la de v2 (igual que --anomaly); full = hora, dia del ano y F10.7P sobre todo el registro")
p.add_argument('--granger_surrogates', type=int, default=None,
               help="Surrogates para el p-valor empirico de Granger (por defecto = --n_surrogates; 0 = solo parametrico)")
p.add_argument('--toda_yamamoto', action='store_true')
p.add_argument('--data_v5', action='store_true',
               help="Datos v5 (TFT_Chunks_v5, solo pasos observados por variable) y los mismos drivers que el modelo v5: "
                    "otros parametros ionosfericos + Kp_prev, F107P_prev, Dst_prev, SN_prev")
p.add_argument('--ty_p', type=int, default=24, help="Rezagos (h) que se prueban en Toda-Yamamoto")
p.add_argument('--ty_dmax', type=int, default=1, help="Orden maximo de integracion (rezagos extra no probados)")
args = p.parse_args()
if args.anomaly_mode is None:
    args.anomaly_mode = 'monthhour' if args.anomaly else 'none'
args.anomaly = args.anomaly_mode == 'monthhour'
if args.granger_surrogates is None:
    args.granger_surrogates = args.n_surrogates
if args.toda_yamamoto and args.anomaly_mode != 'none':
    p.error("--toda_yamamoto es un test en niveles: usar con --anomaly_mode none")
if args.anomaly_mode == 'full':
    os.environ.setdefault('IONO_BASE_DIR', args.base_dir)
    import fase0_lib as F0
    GFZ = F0.load_gfz(os.path.join(args.base_dir, 'Helio', 'HelioParams_2000_now.txt'))

BASE_DIR  = args.base_dir
DATA_DIR  = os.path.join(BASE_DIR, 'TFT_Chunks_v5' if args.data_v5 else 'TFT_Chunks_Ready')
HELIO_DIR = os.path.join(BASE_DIR, 'TFT_Chunks_v5_Helio' if args.data_v5 else 'TFT_Chunks_Helio')
OUT_DIR   = os.path.join(BASE_DIR, 'inference', 'results', args.out_name, args.target)
os.makedirs(OUT_DIR, exist_ok=True)

STATIONS = args.stations or ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI']
TARGET   = args.target
LAGS     = sorted(args.lags)
TEST_START = pd.Timestamp('2024-01-01')

IONO = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
DRIVERS = [c for c in IONO if c != TARGET] + ['Kp', 'F10.7obs']
if args.data_v5:
    import datos_v5 as DV5
    DRIVERS = [c for c in DV5.columnas(TARGET, 'helio')['past'] if not c.startswith('m_')]
    if args.anomaly_mode != 'full':
        p.error('--data_v5 se usa con --anomaly_mode full')

rng = np.random.default_rng(args.seed)
rng_g = np.random.default_rng(args.seed + 7)   # aparte: no altera la secuencia de la TE de v1/v2

print("=" * 70)
print(f"CAUSALIDAD — target {TARGET} | periodo {args.period} | lags(h) {LAGS} | mask_missing={args.mask_missing} | anomaly_mode={args.anomaly_mode} | granger_surrogates={args.granger_surrogates} | TY={args.toda_yamamoto}")
print(f"Drivers candidatos: {DRIVERS}")
print(f"Salida: {OUT_DIR}")
print("=" * 70, flush=True)


# ── CARGA ──────────────────────────────────────────────────────────────────────
def load_station(station):
    """Une todos los chunks de una estacion (con Kp/F10.7) y resamplea a 1 h."""
    if args.data_v5:
        return load_station_v5(station)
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
    if args.anomaly_mode == 'full':
        # climatologia ajustada sobre TODO el registro observado; despues se recorta el periodo
        num = full.drop(columns=['_chunk']).resample('1h').mean()
        chk = full['_chunk'].resample('1h').first()
        f107p = F0.daily_to_index(GFZ['F10.7P_c'], num.index)
        enchunk = chk.notna().to_numpy()
        for c in [c for c in num.columns if c in IONO]:
            y = num[c].to_numpy(float)
            num[c] = F0.anomaly_full(y, num.index, f107p, enchunk & np.isfinite(y))[0]
        if 'F10.7obs' in num:
            num['F10.7obs'] = num['F10.7obs'].to_numpy(float) - F0.daily_to_index(GFZ['F10.7A_t81'], num.index)
        num['_chunk'] = chk
        if args.period == 'test':
            num = num[num.index >= TEST_START]
        return num if num[TARGET].notna().sum() >= 500 else None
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


def load_station_v5(station):
    """Chunks v5: cada variable ionosferica solo donde esta observada (fill == 0); drivers = entradas del modelo v5
    (forzantes _prev, causales). Anomalia completa como en v3; F107P_prev y SN_prev sin tendencia (menos su media de
    los 81 dias previos, alineada al dia anterior como el propio driver)."""
    dfs = []
    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, '*.parquet'))):
        df = pd.read_parquet(archivo); df.index = pd.DatetimeIndex(df.index)
        dh = pd.read_parquet(os.path.join(HELIO_DIR, station, os.path.basename(archivo))); dh.index = pd.DatetimeIndex(dh.index)
        sub = pd.DataFrame(index=df.index)
        for c in [TARGET] + DRIVERS:
            if c in IONO:
                sub[c] = df[c].where(df[f'fill_{c}'] == 0)
            elif c in dh:
                sub[c] = dh[c].to_numpy()
        sub['_chunk'] = os.path.basename(archivo)
        dfs.append(sub)
    if not dfs:
        return None
    full = pd.concat(dfs).sort_index(); full = full[~full.index.duplicated(keep='first')]
    num = full.drop(columns=['_chunk']).resample('1h').mean()
    chk = full['_chunk'].resample('1h').first()
    f107p = F0.daily_to_index(GFZ['F10.7P_c'], num.index)
    enchunk = chk.notna().to_numpy()
    for c in [c for c in num.columns if c in IONO]:
        y = num[c].to_numpy(float)
        num[c] = F0.anomaly_full(y, num.index, f107p, enchunk & np.isfinite(y))[0]
    if 'F107P_prev' in num:
        num['F107P_prev'] = num['F107P_prev'].to_numpy(float) - F0.daily_to_index(GFZ['F10.7A_t81'].shift(1, freq='1D'), num.index)
    if 'SN_prev' in num:
        sn81 = GFZ['SN'].shift(1).rolling(81, min_periods=41).mean().shift(1, freq='1D')
        num['SN_prev'] = num['SN_prev'].to_numpy(float) - F0.daily_to_index(sn81, num.index)
    num['_chunk'] = chk
    if args.period == 'test':
        num = num[num.index >= TEST_START]
    return num if num[TARGET].notna().sum() >= 500 else None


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


def granger_surrogate_p(y, Xd, Ylag, driver, F_obs, n_surr, block=24):
    """p-valor empirico del F de Granger: el driver se desplaza circularmente un multiplo aleatorio de
    `block` horas (mismo nulo que la transfer entropy). Preserva la autocorrelacion de cada serie y rompe
    el acoplamiento temporal entre ellas."""
    if n_surr <= 0 or not np.isfinite(F_obs):
        return np.nan
    rest = np.column_stack([Ylag] + [Xd[d] for d in Xd if d != driver])
    rss_r, k_r = ols_rss(rest, y)
    B = Xd[driver]
    n = len(y); q = B.shape[1]; k_f = k_r + q
    nblk = max(2, n // block)
    nulos = np.empty(n_surr)
    for i in range(n_surr):
        Bs = np.roll(B, int(rng_g.integers(1, nblk)) * block, axis=0)
        rss_f, _ = ols_rss(np.column_stack([rest, Bs]), y)
        nulos[i] = ((rss_r - rss_f) / q) / (rss_f / (n - k_f)) if rss_f > 0 else np.nan
    nulos = nulos[np.isfinite(nulos)]
    return float((1 + (nulos >= F_obs).sum()) / (1 + len(nulos))) if len(nulos) >= 10 else np.nan


def toda_yamamoto(df, drivers, p_lags, dmax):
    """Wald (forma F) sobre los rezagos 1..p del driver en una regresion en niveles con rezagos 1..p+dmax
    de todas las variables. Devuelve {driver: (F, p)}."""
    built = build_design(df, drivers, list(range(1, p_lags + dmax + 1)))
    if built is None:
        return {}
    y, Xd, Ylag, _ = built
    out = {}
    for d in Xd:
        full = np.column_stack([Ylag] + [Xd[k] for k in Xd])
        rest = np.column_stack([Ylag] + [Xd[k] for k in Xd if k != d] + [Xd[d][:, p_lags:]])
        rss_f, k_f = ols_rss(full, y)
        rss_r, k_r = ols_rss(rest, y)
        q = k_f - k_r; n = len(y)
        F = ((rss_r - rss_f) / q) / (rss_f / (n - k_f))
        out[d] = (float(F), float(1 - stats.f.cdf(F, q, n - k_f)))
    return out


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
    pval = float((1 + (nulos >= te).sum()) / (1 + len(nulos)))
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

    ty = toda_yamamoto(df, drivers, args.ty_p, args.ty_dmax) if args.toda_yamamoto else {}
    for d in Xd:
        F, p_g = granger_conditional(y, Xd, Ylag, d)
        p_gs = granger_surrogate_p(y, Xd, Ylag, d, F, args.granger_surrogates)
        dr2 = granger_predictive(y, Xd, Ylag, d)
        te, p_te, z_te = transfer_entropy(y, Xd, Ylag, d, args.n_surrogates)
        fila = dict(station=st, target=TARGET, driver=d, n=len(y),
                    granger_F=F, granger_p=p_g,
                    granger_neglog10p=-np.log10(max(p_g, 1e-300)) if np.isfinite(p_g) else np.nan,
                    granger_p_surr=p_gs,
                    delta_r2=dr2,
                    te_nats=te, te_p=p_te, te_z=z_te)
        if args.toda_yamamoto:
            fila['ty_F'], fila['ty_p'] = ty.get(d, (np.nan, np.nan))
        filas.append(fila)
        print(f"    {d:10s} Granger F={F:9.2f} (p={p_g:.2e}, p_surr={p_gs:.3f}) | "
              f"ΔR²={dr2:+.4f} | TE={te:.4f} nats (p={p_te:.3f}, z={z_te:+.1f})"
              + (f" | TY F={fila['ty_F']:.2f} (p={fila['ty_p']:.2e})" if args.toda_yamamoto else ''), flush=True)
    print(f"  [{time.time()-t0:.0f}s]", flush=True)

R = pd.DataFrame(filas)
if len(R):
    # Benjamini-Hochberg sobre todas las pruebas de la corrida (estaciones x drivers), por metrica
    def _bh(pv):
        pv = np.asarray(pv, float); q = np.full_like(pv, np.nan); ok = np.isfinite(pv); m = ok.sum()
        if m:
            o = np.argsort(pv[ok]); r = pv[ok][o] * m / np.arange(1, m + 1)
            r = np.minimum.accumulate(r[::-1])[::-1]; qq = np.empty(m); qq[o] = np.minimum(r, 1); q[ok] = qq
        return q
    for c, cq in (('granger_p', 'granger_q'), ('granger_p_surr', 'granger_q_surr'), ('te_p', 'te_q'), ('ty_p', 'ty_q')):
        if c in R:
            R[cq] = _bh(R[c])
    R.to_parquet(os.path.join(OUT_DIR, 'causalidad.parquet'), index=False)
    json.dump(dict(target=TARGET, period=args.period, lags=LAGS, data_v5=args.data_v5,
                   n_surrogates=args.n_surrogates, drivers=DRIVERS,
                   mask_missing=args.mask_missing, anomaly=args.anomaly, anomaly_mode=args.anomaly_mode,
                   granger_surrogates=args.granger_surrogates, toda_yamamoto=args.toda_yamamoto,
                   ty_p=args.ty_p, ty_dmax=args.ty_dmax,
                   f107_driver=('F10.7obs - media 81 d previa' if args.anomaly_mode == 'full' else 'F10.7obs'),
                   generado=str(pd.Timestamp.now())),
              open(os.path.join(OUT_DIR, '_config.json'), 'w'), indent=2)
    print(f"\n[DONE] {len(R)} filas → {OUT_DIR}/causalidad.parquet")
else:
    print("\n[DONE] sin resultados.")
