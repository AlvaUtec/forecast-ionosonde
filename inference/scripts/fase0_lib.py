"""
fase0_lib.py — utilidades compartidas de la Fase 0 del rediseño (nov-2026). Solo CPU.

- Carga de chunks (TFT_Chunks_Ready) y de sus gemelos Helio, con la bandera is_missing.
- Índices diarios de GFZ (Helio/HelioParams_2000_now.txt): Kp, ap, Ap, SN, F10.7obs, F10.7adj,
  y derivados F10.7A (media de 81 días) y F10.7P = (F10.7 + F10.7A) / 2.
- Climatología "completa" para anomalías: hora del día, día del año y nivel de actividad solar
  (F10.7P), ajustada por mínimos cuadrados sobre los pasos OBSERVADOS de cada estación.
- Serie horaria con los pasos rellenados (is_missing = 1) excluidos.
- ACF agrupada por chunks y PACF por Durbin-Levinson.

Todas las rutas aceptan IONO_BASE_DIR para pruebas fuera del clúster.
"""
import os, glob
import numpy as np
import pandas as pd

BASE_DIR = os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
STEP = pd.Timedelta(minutes=15)
TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')
VAL_END = pd.Timestamp('2023-12-31 23:59:59')
ST5 = ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI']
ST_TRAIN = ['MILL', 'JICA', 'GRAH']
IONO = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
TARGETS = ['foF2', 'hmF2', 'hF2']
NAME = {'foF2': 'foF2', 'hmF2': 'hmF2', 'hF2': "h'F2"}


def periodo(idx):
    idx = pd.DatetimeIndex(idx)
    return np.where(idx <= TRAIN_END, 'train', np.where(idx <= VAL_END, 'val', 'test'))


def list_stations(data_dir):
    return sorted(d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d)))


def load_station(st, data_dir=None, helio_dir=None, cols=None):
    """Concatena los chunks de una estación a 15 min. Columna _chunk = número de chunk.
    Si helio_dir, agrega Kp y F10.7obs del gemelo (mismo índice)."""
    data_dir = data_dir or os.path.join(BASE_DIR, 'TFT_Chunks_Ready')
    frames = []
    for k, f in enumerate(sorted(glob.glob(os.path.join(data_dir, st, '*.parquet')))):
        d = pd.read_parquet(f)
        if not isinstance(d.index, pd.DatetimeIndex):
            d.index = pd.to_datetime(d.index)
        keep = [c for c in (cols or list(d.columns)) if c in d.columns]
        if 'is_missing' in d.columns and 'is_missing' not in keep:
            keep.append('is_missing')
        d = d[keep].copy()
        if helio_dir:
            hp = os.path.join(helio_dir, st, os.path.basename(f))
            if os.path.exists(hp):
                h = pd.read_parquet(hp)
                if not isinstance(h.index, pd.DatetimeIndex):
                    h.index = pd.to_datetime(h.index)
                h = h.reindex(d.index).interpolate('linear').ffill().bfill()
                for c in ('Kp', 'F10.7obs'):
                    if c in h:
                        d[c] = h[c].values
        d['_chunk'] = k
        frames.append(d)
    if not frames:
        return None
    D = pd.concat(frames).sort_index()
    D.index = pd.DatetimeIndex(D.index).astype('datetime64[ns]')
    D = D[~D.index.duplicated(keep='first')]
    D.attrs['station'] = st
    return D


# ── índices de GFZ ────────────────────────────────────────────────────────────
GFZ_COLS = (['YYYY', 'MM', 'DD', 'days', 'days_m', 'Bsr', 'dB']
            + [f'Kp{i}' for i in range(1, 9)] + [f'ap{i}' for i in range(1, 9)]
            + ['Ap', 'SN', 'F10.7obs', 'F10.7adj', 'D'])


def load_gfz(path=None):
    """Tabla diaria de GFZ con faltantes como NaN y derivados de F10.7.
    F10.7A_c81: media centrada de 81 días (definición estándar, usa días futuros: solo descriptiva).
    F10.7A_t81: media de los 81 días PREVIOS, sin el día actual (causal, apta como entrada del modelo).
    F10.7P_c / F10.7P_t = (F10.7obs_limpio + F10.7A_*) / 2. Todo sobre F10.7obs_limpio (sin picos de fulguración)."""
    path = path or os.path.join(BASE_DIR, 'Helio', 'HelioParams_2000_now.txt')
    g = pd.read_csv(path, comment='#', sep=r'\s+', header=None, names=GFZ_COLS)
    g.index = pd.to_datetime(dict(year=g.YYYY, month=g.MM, day=g.DD))
    for c in [f'Kp{i}' for i in range(1, 9)] + ['F10.7obs', 'F10.7adj']:
        g[c] = g[c].where(g[c] >= 0)
    for c in [f'ap{i}' for i in range(1, 9)] + ['Ap', 'SN']:
        g[c] = g[c].where(g[c] >= 0)
    f = g['F10.7obs'].interpolate('time', limit=5)
    # picos por fulguraciones durante la medición de mediodía (p.ej. 938.6 sfu el 7-mar-2011):
    # se marcan los días que superan 1.5 veces la mediana centrada de 27 días y se interpolan.
    med27 = f.rolling(27, center=True, min_periods=10).median()
    g['F10.7_pico'] = (f / med27 > 1.5).astype(int)
    f = f.mask(g['F10.7_pico'] == 1).interpolate('time', limit=5)
    g['F10.7obs_limpio'] = f
    g['F10.7A_c81'] = f.rolling(81, center=True, min_periods=41).mean()
    g['F10.7A_t81'] = f.shift(1).rolling(81, min_periods=41).mean()
    g['F10.7P_c'] = (f + g['F10.7A_c81']) / 2
    g['F10.7P_t'] = (f + g['F10.7A_t81']) / 2
    return g


def daily_to_index(daily, idx):
    """Valor del día UT de cada instante (escalonado)."""
    idx = pd.DatetimeIndex(idx)
    return daily.reindex(idx.normalize()).to_numpy()


def kp_to_index(g, idx):
    """Kp de GFZ en el intervalo de 3 h que contiene a cada instante."""
    idx = pd.DatetimeIndex(idx)
    K = g[[f'Kp{i}' for i in range(1, 9)]].reindex(idx.normalize()).to_numpy()
    j = (idx.hour // 3).to_numpy()
    return K[np.arange(len(idx)), j]


# ── climatologías y anomalías ─────────────────────────────────────────────────
def climatology_design(idx, f107p, n_hour=3, n_doy=2, n_inter=1, n_p_hour=2, n_p_doy=1):
    """Diseño de la climatología completa: armónicos de la hora (3) y del día del año (2),
    sus productos de primer orden, F10.7P (lineal y cuadrático) y su interacción con la hora
    (2 armónicos) y con el día del año (1 armónico)."""
    idx = pd.DatetimeIndex(idx)
    h = 2 * np.pi * (idx.hour + idx.minute / 60.0).to_numpy() / 24.0
    d = 2 * np.pi * (idx.dayofyear - 1 + (idx.hour + idx.minute / 60.0) / 24.0).to_numpy() / 365.25
    P = (np.asarray(f107p, float) - 150.0) / 100.0
    cols = [np.ones(len(idx))]
    H = [f(k * h) for k in range(1, n_hour + 1) for f in (np.sin, np.cos)]
    Dd = [f(k * d) for k in range(1, n_doy + 1) for f in (np.sin, np.cos)]
    cols += H + Dd
    cols += [a * b for a in H[:2 * n_inter] for b in Dd[:2 * n_inter]]
    cols += [P, P ** 2]
    cols += [P * a for a in H[:2 * n_p_hour]] + [P * b for b in Dd[:2 * n_p_doy]]
    return np.column_stack(cols)


def anomaly_full(y, idx, f107p, fit_mask=None, **design):
    """y - climatología(hora, día del año, F10.7P) ajustada por MCO en las filas fit_mask y finitas.
    Devuelve (anomalía, R² del ajuste)."""
    y = np.asarray(y, float)
    X = climatology_design(idx, f107p, **design)
    ok = np.isfinite(y) & np.isfinite(X).all(axis=1)
    if fit_mask is not None:
        ok &= np.asarray(fit_mask, bool)
    if ok.sum() < X.shape[1] * 10:
        return np.full_like(y, np.nan), np.nan
    beta, *_ = np.linalg.lstsq(X[ok], y[ok], rcond=None)
    fit = X @ beta
    r2 = 1 - np.nanvar(y[ok] - fit[ok]) / np.nanvar(y[ok])
    out = y - fit
    out[~np.isfinite(X).all(axis=1)] = np.nan
    return out, float(r2)


def anomaly_monthhour(y, idx, fit_mask=None):
    """y - media por (mes, hora) en las filas fit_mask (la de nb14 y causality v2)."""
    s = pd.Series(np.asarray(y, float), index=pd.DatetimeIndex(idx))
    fit = s if fit_mask is None else s[np.asarray(fit_mask, bool)]
    clim = fit.groupby([fit.index.month, fit.index.hour]).mean()
    key = pd.MultiIndex.from_arrays([s.index.month, s.index.hour])
    return (s.to_numpy() - clim.reindex(key).to_numpy())


def hourly(D, cols, mask_missing=True):
    """Media horaria. Con mask_missing, los pasos con is_missing = 1 no entran (hora NaN si
    todos sus pasos están rellenados). Conserva _chunk y n_obs (pasos observados en la hora)."""
    X = D[cols].astype(float).copy()
    if mask_missing and 'is_missing' in D:
        X.loc[D['is_missing'].to_numpy() == 1, [c for c in cols if c in IONO]] = np.nan
    H = X.resample('1h').mean()
    H['_chunk'] = D['_chunk'].resample('1h').first()
    obs = (D['is_missing'] == 0) if 'is_missing' in D else pd.Series(True, index=D.index)
    H['n_obs'] = obs.resample('1h').sum()
    return H


def pooled_acf(series, chunk, max_lag):
    """ACF agrupada por chunk: cada chunk se centra con su media observada, los NaN se ponen a 0
    (estimador sesgado, garantiza una secuencia definida positiva y Durbin-Levinson estable) y se
    suman las autocovarianzas. Devuelve (acf, n_observados)."""
    x = np.asarray(series, float)
    ch = np.asarray(chunk)
    num = np.zeros(max_lag + 1)
    nobs = 0
    for c in pd.unique(ch[~pd.isna(ch)]):
        v = x[ch == c]
        ok = np.isfinite(v)
        if ok.sum() < max_lag + 10:
            continue
        v = np.where(ok, v - v[ok].mean(), 0.0)
        n = len(v)
        f = np.fft.rfft(v, 2 ** int(np.ceil(np.log2(2 * n))))
        num += np.fft.irfft(f * np.conj(f))[:max_lag + 1]
        nobs += int(ok.sum())
    if num[0] <= 0:
        return np.full(max_lag + 1, np.nan), nobs
    return num / num[0], nobs


def pacf_from_acf(r):
    """Durbin-Levinson (igual que nb14)."""
    p = len(r) - 1
    out = np.zeros(p + 1); out[0] = 1.0
    phi = np.zeros(p + 1); v = 1.0
    for k in range(1, p + 1):
        a = (r[k] - np.dot(phi[1:k], r[k - 1:0:-1])) / v
        new = phi.copy(); new[k] = a
        new[1:k] = phi[1:k] - a * phi[k - 1:0:-1]
        phi = new; v *= (1 - a ** 2); out[k] = a
    return out


def bh_qvalues(p):
    """Benjamini-Hochberg: q-valores (NaN se conservan)."""
    p = np.asarray(p, float)
    q = np.full_like(p, np.nan)
    ok = np.isfinite(p)
    m = ok.sum()
    if m == 0:
        return q
    pv = p[ok]
    order = np.argsort(pv)
    ranked = pv[order] * m / np.arange(1, m + 1)
    ranked = np.minimum.accumulate(ranked[::-1])[::-1]
    qq = np.empty(m); qq[order] = np.minimum(ranked, 1.0)
    q[ok] = qq
    return q


def tabla_md(df):
    try:
        return df.to_markdown(index=False)
    except Exception:
        return '```\n' + df.to_string(index=False) + '\n```'


# ── Dst (OMNI2, horario) ──────────────────────────────────────────────────────
def load_dst(path=None):
    """Dst horario (nT) de Helio/omni_dst_horario.csv.gz. El valor de la hora HR corresponde al
    intervalo [HR, HR+1) (convención OMNI: las palabras de tiempo son el inicio de la hora)."""
    path = path or os.path.join(BASE_DIR, 'Helio', 'omni_dst_horario.csv.gz')
    d = pd.read_csv(path, parse_dates=['time']).set_index('time')
    return d


def dst_to_index(dst, idx):
    """Dst de la hora UT que contiene a cada instante (escalonado, igual que Kp en su intervalo de 3 h)."""
    idx = pd.DatetimeIndex(idx)
    return dst['Dst'].reindex(idx.floor('1h')).to_numpy()


def lomb_scargle(t, y, freqs, block=64):
    """Periodograma de Lomb-Scargle clásico (Scargle 1982) para muestreo irregular, por bloques de
    frecuencias (memoria acotada). t en las mismas unidades que 1/freqs (frecuencias en ciclos).
    Devuelve la potencia normalizada 2P/(N var(y)) en [0, 1]: fracción de varianza explicada por una
    sinusoide de esa frecuencia."""
    t = np.asarray(t, float); y = np.asarray(y, float)
    ok = np.isfinite(t) & np.isfinite(y)
    t, y = t[ok], y[ok] - y[ok].mean()
    n, var = len(y), float(y.var())
    out = np.empty(len(freqs))
    for i in range(0, len(freqs), block):
        w = 2 * np.pi * np.asarray(freqs[i:i + block], float)[:, None]
        wt = w * t[None, :]
        tau = np.arctan2(np.sin(2 * wt).sum(1), np.cos(2 * wt).sum(1)) / (2 * w[:, 0])
        arg = wt - (w[:, 0] * tau)[:, None]
        c, s = np.cos(arg), np.sin(arg)
        yc, ys = c @ y, s @ y
        out[i:i + block] = (yc ** 2 / (c ** 2).sum(1) + ys ** 2 / (s ** 2).sum(1)) / (n * var)
    return out


# ── datos crudos (outputs/{EST}_data.txt de fetch_coverage.py) ─────────────────
RAW_COLS = ['DATE', 'Unknown', 'foF2', 'NN', 'hF2', 'NN2', 'hF', 'NN3',
            'hmF2', 'NN4', 'yF2', 'NN5', 'yF1', 'NN6', 'scaleF2', 'NN7']


def load_raw_txt(st, outputs_dir=None):
    """Lee outputs/{EST}_data.txt igual que H5_converter.ipynb pero SIN descartar filas:
    cada variable es NaN donde vale '---' o '0' (la regla de limpieza del conversor), por separado.
    Devuelve DataFrame indexado por fecha (sin zona, sin duplicados: se conserva el primero, como
    Preprocesamiento) con las 5 variables y 'fila_completa' (la fila que el conversor sí conservaba)."""
    outputs_dir = outputs_dir or os.path.join(BASE_DIR, 'outputs')
    path = os.path.join(outputs_dir, f'{st}_data.txt')
    if not os.path.exists(path):
        return None
    raw = pd.read_csv(path, sep=r'\s+', header=None, names=RAW_COLS, dtype=str)
    out = pd.DataFrame(index=pd.to_datetime(raw['DATE']).dt.tz_localize(None))
    for c in IONO:
        v = raw[c].to_numpy()
        bad = (v == '---') | (v == '0') | pd.isna(v)
        x = pd.to_numeric(pd.Series(v), errors='coerce').to_numpy(dtype=float)
        x[bad] = np.nan
        out[c] = x.astype(np.float32)
    out['fila_completa'] = out[IONO].notna().all(axis=1).to_numpy()
    out.index = pd.DatetimeIndex(out.index).astype('datetime64[ns]')
    out = out[~out.index.duplicated(keep='first')]
    return out.sort_index()


def gap_lengths(isnan):
    """Para cada posición NaN, la longitud total de su hueco (0 donde no es NaN)."""
    isnan = np.asarray(isnan, bool)
    d = np.diff(np.concatenate([[0], isnan.astype(np.int8), [0]]))
    s = np.where(d == 1)[0]; e = np.where(d == -1)[0]
    out = np.zeros(len(isnan), dtype=np.int64)
    for a, b in zip(s, e):
        out[a:b] = b - a
    return out


def aplicar_mascara_v5(D, tgt, mask_dir):
    """Devuelve una copia de D donde el target usa la máscara corregida (TFT_Masks_v5): valor observado alineado
    donde obs_{tgt}, forward-fill dentro de cada chunk en el resto (como entraría al modelo), y
    is_missing = 1 donde no hay observación. Si no hay archivo de máscara, devuelve None."""
    f = os.path.join(mask_dir, f"{D.attrs.get('station', '')}.parquet")
    if not os.path.exists(f):
        return None
    M = pd.read_parquet(f, columns=[f'obs_{tgt}', f'val_{tgt}']).reindex(D.index)
    obs = M[f'obs_{tgt}'].fillna(False).to_numpy(bool)
    out = D.copy()
    v = pd.Series(np.where(obs, M[f'val_{tgt}'].to_numpy(float), np.nan), index=D.index)
    out[tgt] = v.groupby(D['_chunk']).ffill().to_numpy()
    out['is_missing'] = (~obs).astype(int)
    return out


def solar_zenith(idx, lat, lon):
    """Ángulo cenital solar (grados) para instantes UTC, latitud y longitud (este positiva), con las fórmulas de la
    NOAA (Spencer 1971 para la declinación y la ecuación del tiempo; error típico < 0.5°)."""
    idx = pd.DatetimeIndex(idx)
    hour = (idx.hour + idx.minute / 60.0 + idx.second / 3600.0).to_numpy()
    g = 2 * np.pi / 365.0 * (idx.dayofyear.to_numpy() - 1 + (hour - 12) / 24.0)
    eqt = 229.18 * (0.000075 + 0.001868 * np.cos(g) - 0.032077 * np.sin(g)
                    - 0.014615 * np.cos(2 * g) - 0.040849 * np.sin(2 * g))
    dec = (0.006918 - 0.399912 * np.cos(g) + 0.070257 * np.sin(g) - 0.006758 * np.cos(2 * g)
           + 0.000907 * np.sin(2 * g) - 0.002697 * np.cos(3 * g) + 0.00148 * np.sin(3 * g))
    tst = hour * 60.0 + eqt + 4.0 * lon                    # tiempo solar verdadero (min)
    ha = np.deg2rad(tst / 4.0 - 180.0)
    phi = np.deg2rad(lat)
    cz = np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.cos(ha)
    return np.rad2deg(np.arccos(np.clip(cz, -1, 1)))


def reconstruir_preproc_v4(raw):
    """Preprocesamiento de TFT_Chunks_Ready reconstruido desde load_raw_txt (fidelidad 100 % en E14):
    filas completas, rejilla exacta con asfreq, spline limit=12, bandera global, corte en rachas >= 672.
    Devuelve (índice de la rejilla, nan0 = NaN antes de interpolar [igual para las 5 variables],
    is_missing reconstruido, corte)."""
    comp = raw.loc[raw['fila_completa'], IONO]
    grid = comp.resample('15min').asfreq()
    nan0 = grid[IONO[0]].isna().to_numpy()
    for c in IONO:
        if grid[c].notna().sum() >= 4:
            try:
                grid[c] = grid[c].interpolate(method='cubicspline', limit=12)
            except Exception:
                grid[c] = grid[c].interpolate(method='linear', limit=12)
    es_nan = grid.isna().any(axis=1).to_numpy()
    corte = es_nan & (gap_lengths(es_nan) >= 672)
    return grid.index, nan0, es_nan & ~corte, corte


def pasos_hasta_siguiente(mask):
    """Para cada posición, pasos hasta la siguiente posición con mask True (0 si ella misma lo es;
    un número grande si no hay ninguna después)."""
    mask = np.asarray(mask, bool)
    n = len(mask)
    nxt = np.full(n, n * 10, dtype=np.int64)
    pos = np.where(mask)[0]
    if len(pos):
        j = np.searchsorted(pos, np.arange(n))
        ok = j < len(pos)
        nxt[ok] = pos[j[ok]] - np.arange(n)[ok]
    return nxt
