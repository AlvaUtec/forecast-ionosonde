"""
preprocess_v5.py — regeneración de los chunks para la Fase 2 (E14). Solo CPU. No toca TFT_Chunks_Ready ni TFT_Chunks_Helio.

Parte de outputs/{EST}_data.txt (no de los h5, que descartan la fila entera si falta una variable) y corrige los tres
defectos del preprocesamiento v4:
  1. Máscara POR VARIABLE: cada variable es válida o no por separado ('---' y '0' → NaN, igual que el conversor).
  2. Rescate de las mediciones fuera de la rejilla exacta: cada instante de la rejilla de 15 min toma la medición
     más cercana dentro de ±7.5 min (estrictamente menos), así una medición nunca se asigna a dos instantes.
  3. Sin spline: todo hueco se rellena con forward-fill (relleno causal: solo usa el pasado) y queda marcado.
     Decisión de Orquestación del 13-nov: sin fuga por construcción.
Además:
  - Control de calidad con fundamento (E17, `qc_ionosonde.py`), en este orden; lo que no pasa queda como faltante:
      1. Puntaje de confianza de ARTIST (columna tras la fecha): se conserva CS >= 50 salvo 55 (Themens, Reid y
         Elvidge 2022, URSI Radio Sci. Lett. 4, doi:10.46620/22-0001; mismo filtro que LIFT, Alford-Lago et al. 2025)
         y CS = 999 (escalado editado a mano). Se aplica a la fila: todas las variables salen del mismo ionograma.
      2. Letra descriptiva URSI D/E (valor limitado por el borde superior/inferior del barrido): no es medición.
      3. Límites del instrumento y de la física: foF2 dentro del barrido del Digisonde, 1–30 MHz (barrido estándar
         desde 1 MHz; Pezzopane et al. 2011, doi:10.1029/2011JA016593; INPE: 1–30 MHz). SIN techo de 18 MHz: en la
         cresta de la anomalía ecuatorial con máximo solar la mediana mensual de foF2 llega a ~17.5 MHz (Chuo 2014,
         doi:10.1155/2014/397402, Fig. 2c) y en ASCE los > 18 MHz son de 18–23 LT, 2000–2002, continuos y con CS bueno.
         Alturas (h'F2, hmF2) >= 110 km: por debajo es región E (IRI fija hmE en 110 km). yF2 y scaleF2 > 0.
      4. Filtro estadístico causal de Pignalberi et al. (2018, Earth Planets Space 70:180, doi:10.1186/s40623-018-0952-z):
         un valor es fiable si está a menos de 5 desviaciones de la media de la misma hora UT en los 15 días previos;
         si hay <= 5 datos o la desviación es menor que un piso, se usa el piso (0.5 MHz para foF2, como en el
         artículo; por analogía, ~10 % de la mediana para las demás: 25 km alturas, 10 km yF2, 5 km scaleF2).
         Sin datos previos no se puede evaluar y se conserva.
      El conteo de lo que quita cada paso va a filtros.csv.
  - Corte: la serie se parte donde NINGUNO de los tres targets (foF2, hmF2, h'F2) tiene medición durante más de
    --cut_steps pasos (24 = 6 h, política de E13). Dentro de un chunk, un target puede tener huecos más largos
    mientras los otros miden: la columna seg_{T} da el tramo continuo de cada target (−1 en sus huecos > 6 h), para
    que el entrenamiento corte por target sin regenerar.
  - Códigos de relleno fill_{v} (int8): 0 observado, 1 hueco <= 12 pasos (3 h), 2 hueco de 13 a cut_steps,
    3 hueco > cut_steps (variable sin medir mientras otra sí), 4 sin medición previa en el chunk (mediana de la
    estación en <= 2022; sin pasado del que copiar). Todo relleno es forward-fill salvo el 4.
    is_missing (legado, compatible con train_tft_v4.py) = 1 si alguna de las 5 variables está rellenada.
  - Chunks de al menos --min_chunk pasos (312 = contexto 288 + horizonte 24). apto_24h marca los de >= 384 pasos
    (+ horizonte 96); subconjunto_24h.csv compara su composición por estación, tercil de F10.7P y estación del año.
  - Estáticas Latitude, Longitude, QD_Lat (las del notebook v4), hour, dayofyear, time_idx, Station_ID, Chunk_ID,
    y cosSZA (coseno del ángulo cenital solar, NOAA; covariable futura conocida).

Gemelo Helio (mismo índice y nombre de archivo, en --helio_out):
  - Kp y F10.7obs exactamente como los gemelos v4 (Kp del intervalo de 3 h que CONTIENE al instante; F10.7obs del día).
    Ojo: ambos contienen información posterior al instante (hasta 2 h 45 min en Kp; hasta casi un día en F10.7,
    que se mide a las 20 UT). Se guardan solo para reproducir v4.
  - Entradas causales para la Fase 2 (solo información disponible en el instante):
      Kp_prev     Kp del último intervalo de 3 h COMPLETO (el que contiene t − 3 h)
      Dst_prev    Dst de la última hora completa (la que contiene t − 1 h); OMNI, provisional desde 2021
      SN_prev     número de manchas del día anterior
      F107P_prev  F10.7P del día anterior, con F10.7P = (F10.7 + media de los 81 días previos) / 2 sobre F10.7obs
                  limpio de fulguraciones con una mediana de los 27 días PREVIOS (la limpieza de fase0_lib usa una
                  mediana centrada, que mira al futuro)
Salida:
  {--out}/{EST}/{EST}_chunk_NNN.parquet, {--helio_out}/{EST}/{EST}_chunk_NNN.parquet
  inference/results_v5/preprocess/ (chunks.csv, estaciones.csv, comparacion_mascara_v5.csv, resumen.md)
Chequeos: el relleno es causal (cada valor rellenado es igual al último observado del chunk), sin NaN, índices de
gemelos idénticos, y concordancia de lo observado con TFT_Masks_v5 (E14) en el índice de los chunks viejos.

Uso:   python inference/scripts/preprocess_v5.py [--stations MILL JICA] [--no_write]
"""
import os, sys, argparse, time, shutil, warnings
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L
warnings.filterwarnings('ignore')

META = {  # (Latitude, Longitude, QD_Lat), copiado de Preprocesamiento.ipynb
    'MILL': (42.6, -71.5, 50.6), 'GRAH': (-33.3, 26.5, -41.5), 'PRUH': (50.0, 14.6, 45.5), 'JICA': (-12.0, -76.8, -0.5),
    'HERM': (-34.4, 19.2, -42.3), 'CHIL': (51.5, -0.6, 47.5), 'JEJU': (33.4, 126.3, 27.3), 'FORT': (-3.9, -38.4, -8.7),
    'EGLI': (30.5, -86.5, 40.4), 'LOUI': (-28.5, 21.2, -38.0), 'PORT': (-51.6, -57.9, -39.7), 'MADI': (-22.4, 30.9, -32.3),
    'GUAM': (13.6, 144.9, 6.0), 'ASCE': (-8.0, -14.4, -19.6), 'CACH': (-22.7, -45.0, -20.6), 'LEAR': (-21.8, 114.1, -31.7),
    'NICO': (35.0, 33.2, 29.6), 'BOA_': (2.8, -60.7, 8.9), 'LUAL': (21.4, -158.1, 21.1), 'KWAJ': (9.0, 167.2, 3.7),
    'MOSC': (55.5, 37.3, 51.8)}
LIM = {'foF2': (1.0, 30.0), 'hF2': (110.0, np.inf), 'hmF2': (110.0, np.inf), 'yF2': (0.0, np.inf), 'scaleF2': (0.0, np.inf)}
PISO = {'foF2': 0.5, 'hF2': 25.0, 'hmF2': 25.0, 'yF2': 10.0, 'scaleF2': 5.0}
QDCOL = {'foF2': 'NN', 'hF2': 'NN2', 'hmF2': 'NN4', 'yF2': 'NN5', 'scaleF2': 'NN7'}

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--out', default='TFT_Chunks_v5')
p.add_argument('--helio_out', default='TFT_Chunks_v5_Helio')
p.add_argument('--res_out', default=os.path.join('inference', 'results_v5', 'preprocess'))
p.add_argument('--mask_dir', default='TFT_Masks_v5', help='máscaras de E14 para el chequeo de concordancia')
p.add_argument('--tol_min', type=float, default=7.5)
p.add_argument('--short_steps', type=int, default=12)
p.add_argument('--cut_steps', type=int, default=24)
p.add_argument('--min_chunk', type=int, default=312)
p.add_argument('--min_chunk_24h', type=int, default=384)
p.add_argument('--start', default='2000-01-01')
p.add_argument('--end', default='2025-12-31 23:45', help='GFZ llega a abr-2026; el test termina en 2025')
p.add_argument('--no_write', action='store_true')
args = p.parse_args()

J = lambda d: d if os.path.isabs(d) else os.path.join(L.BASE_DIR, d)
OUT, HOUT, ROUT, MDIR = J(args.out), J(args.helio_out), J(args.res_out), J(args.mask_dir)
os.makedirs(ROUT, exist_ok=True)
TOL = pd.Timedelta(minutes=args.tol_min) - pd.Timedelta(seconds=1)
T0, T1 = pd.Timestamp(args.start), pd.Timestamp(args.end)
STS = args.stations or list(META)
t0 = time.time()

# ── forzantes causales (una vez) ──────────────────────────────────────────────
G = L.load_gfz()
f = G['F10.7obs'].ffill()                                             # faltantes: último valor (causal)
med27p = f.shift(1).rolling(27, min_periods=10).median()
f_c = f.mask(f / med27p > 1.5).ffill()                                # limpieza causal: día con fulguración → día previo
f107p_causal = (f_c + f_c.shift(1).rolling(81, min_periods=1).mean()) / 2
DAILY_PREV = pd.DataFrame({'SN_prev': G['SN'], 'F107P_prev': f107p_causal}).shift(1, freq='1D')  # valor del día D-1 en D
DST = L.load_dst()['Dst']
print(f'GFZ {G.index.min().date()}–{G.index.max().date()}; Dst {DST.index.min()}–{DST.index.max()}; '
      f'días F10.7 marcados como fulguración (causal): {int((f / med27p > 1.5).sum())}', flush=True)


def helio_twin(idx):
    idx = pd.DatetimeIndex(idx)
    h = pd.DataFrame(index=idx)
    h['Kp'] = L.kp_to_index(G, idx)                                   # como v4 (intervalo que contiene t)
    h['F10.7obs'] = L.daily_to_index(G['F10.7obs'], idx)              # como v4 (día de t, sin limpiar)
    h['Kp_prev'] = L.kp_to_index(G, idx - pd.Timedelta(hours=3))
    h['Dst_prev'] = DST.reindex((idx - pd.Timedelta(hours=1)).floor('1h')).to_numpy()
    for c in DAILY_PREV:
        h[c] = DAILY_PREV[c].reindex(idx.normalize()).to_numpy()
    n_nan = h.isna().sum().to_dict()
    h = h.ffill().bfill()   # sobre la serie maestra continua: ffill es causal; bfill solo toca las primeras horas de 2000
    return h.astype(np.float32), n_nan


# serie maestra continua (un chunk puede caer entero en un faltante de GFZ: ffill por chunk no bastaba)
H_MASTER, HELIO_NAN = helio_twin(pd.date_range(T0, T1, freq='15min'))
print(f'Helio maestro: faltantes antes de rellenar {HELIO_NAN}', flush=True)


def alinear(raw_v, gidx):
    s = raw_v.dropna()
    g = pd.DataFrame({'t': gidx})
    m = pd.merge_asof(g, pd.DataFrame({'t': s.index, 'val': s.to_numpy()}), on='t', direction='nearest', tolerance=TOL)
    return m['val'].to_numpy(np.float64)


def runs(mask):
    """(inicio, fin) de las rachas True."""
    d = np.diff(np.concatenate([[0], np.asarray(mask, np.int8), [0]]))
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def cargar_crudo(st):
    """outputs/{EST}_data.txt con CS y letras QD. Igual que fase0_lib.load_raw_txt ('---' y '0' → NaN, por variable,
    duplicados: el primero) más 'CS' y el carácter descriptivo de la letra QD de cada variable."""
    path = os.path.join(L.BASE_DIR, 'outputs', f'{st}_data.txt')
    if not os.path.exists(path):
        return None
    r = pd.read_csv(path, sep=r'\s+', header=None, names=L.RAW_COLS, dtype=str)
    out = pd.DataFrame(index=pd.DatetimeIndex(pd.to_datetime(r['DATE']).dt.tz_localize(None)).astype('datetime64[ns]'))
    out['CS'] = pd.to_numeric(r['Unknown'], errors='coerce').to_numpy()
    for v in L.IONO:
        x = r[v].to_numpy()
        bad = (x == '---') | (x == '0') | pd.isna(x)
        y = pd.to_numeric(pd.Series(x), errors='coerce').to_numpy(dtype=float)
        y[bad] = np.nan
        out[v] = y
        out[f'qd_{v}'] = r[QDCOL[v]].astype(str).str[1:2].to_numpy()
    out = out[~out.index.duplicated(keep='first')]
    return out.sort_index()


def filtro_pignalberi(x, idx, piso, dias=15, k=5.0):
    """True donde el valor es fiable según Pignalberi et al. (2018): |x − media| <= k·max(sd, piso), con media y sd
    de la misma hora UT en los `dias` días PREVIOS (sin el día actual); sd = piso si hay <= 5 datos. Sin datos previos
    no se evalúa (True). Causal."""
    ok = np.isfinite(x)
    d = pd.DatetimeIndex(idx).normalize()
    day0 = d.min()
    di = ((d - day0) // pd.Timedelta(days=1)).to_numpy()
    hr = pd.DatetimeIndex(idx).hour.to_numpy()
    nd = int(di.max()) + 1
    S = np.zeros((nd + 1, 24)); SS = np.zeros((nd + 1, 24)); N = np.zeros((nd + 1, 24))
    np.add.at(S, (di[ok] + 1, hr[ok]), x[ok]); np.add.at(SS, (di[ok] + 1, hr[ok]), x[ok] ** 2)
    np.add.at(N, (di[ok] + 1, hr[ok]), 1)
    cS, cSS, cN = S.cumsum(0), SS.cumsum(0), N.cumsum(0)           # fila j = acumulado de los días < j
    lo = np.maximum(di - dias, 0)
    n = cN[di, hr] - cN[lo, hr]
    m = (cS[di, hr] - cS[lo, hr]) / np.maximum(n, 1)
    var = (cSS[di, hr] - cSS[lo, hr]) / np.maximum(n, 1) - m ** 2
    sd = np.where(n > 5, np.sqrt(np.maximum(var, 0)), piso)
    res = np.ones(len(x), bool)
    ev = ok & (n > 0)
    res[ev] = np.abs(x[ev] - m[ev]) <= k * np.maximum(sd[ev], piso)
    return res


R_ch, R_st, R_cmp, R_f = [], [], [], []
for st in STS:
    ts = time.time()
    raw = cargar_crudo(st)
    if raw is None:
        print(f'[SKIP] {st}: sin outputs/{st}_data.txt'); continue
    raw = raw[(raw.index >= T0 - pd.Timedelta(hours=1)) & (raw.index <= T1 + pd.Timedelta(hours=1))]
    cs_ok = ((raw['CS'] >= 50) & (raw['CS'] != 55) & (raw['CS'] <= 100)) | (raw['CS'] == 999)
    fuera_lim = {}
    for v in L.IONO:
        x = raw[v].to_numpy(float).copy()
        n0 = int(np.isfinite(x).sum())
        f1 = np.isfinite(x) & ~cs_ok.to_numpy(); x[f1] = np.nan
        f2 = np.isfinite(x) & np.isin(raw[f'qd_{v}'].to_numpy(), ['D', 'E']); x[f2] = np.nan
        lo, hi = LIM[v]
        f3 = np.isfinite(x) & ((x < lo) | (x > hi) | ((x <= lo) & (lo == 0.0))); x[f3] = np.nan
        f4 = np.isfinite(x) & ~filtro_pignalberi(x, raw.index, PISO[v]); x[f4] = np.nan
        raw[v] = x
        fuera_lim[v] = int(f1.sum() + f2.sum() + f3.sum() + f4.sum())
        R_f.append(dict(station=st, variable=v, n_crudo=n0, quita_cs=int(f1.sum()), quita_qd=int(f2.sum()),
                        quita_limites=int(f3.sum()), quita_pignalberi=int(f4.sum()), n_final=int(np.isfinite(x).sum()),
                        pct_quitado=round(100 * fuera_lim[v] / max(n0, 1), 2),
                        **({'foF2_gt18_final': int((x > 18).sum()), 'foF2_gt20_final': int((x > 20).sum()),
                            'foF2_max_final': float(np.nanmax(x)) if np.isfinite(x).any() else np.nan}
                           if v == 'foF2' else {})))
    gidx = pd.date_range(max(raw.index.min().ceil('15min'), T0), min(raw.index.max().floor('15min'), T1), freq='15min')
    val = {v: alinear(raw[v], gidx) for v in L.IONO}
    obs = {v: np.isfinite(val[v]) for v in L.IONO}
    any_t = obs['foF2'] | obs['hmF2'] | obs['hF2']
    sin_t = ~any_t
    cortar = sin_t & (L.gap_lengths(sin_t) > args.cut_steps)
    # mediana de entrenamiento para el código 4
    med = {v: float(np.nanmedian(np.where(gidx <= L.TRAIN_END, val[v], np.nan))) if np.isfinite(
        np.where(gidx <= L.TRAIN_END, val[v], np.nan)).any() else float(np.nanmedian(val[v])) for v in L.IONO}
    for v in L.IONO:
        if not np.isfinite(med[v]):
            print(f'  [AVISO] {st}: {v} nunca medido; queda en 0 con fill_{v} = 4', flush=True); med[v] = 0.0
    lat, lon, qd = META[st]
    if not args.no_write:
        for d in (os.path.join(OUT, st), os.path.join(HOUT, st)):
            shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    k_out, pasos_out, descartados = 0, 0, 0
    obs_tot = {v: 0 for v in L.IONO}; cod_tot = {v: np.zeros(5, np.int64) for v in L.IONO}
    keep_idx = []
    for a, b in runs(~cortar):
        # recorta los bordes sin ningún target (restos de huecos <= cut_steps en los extremos)
        sub = np.where(any_t[a:b])[0]
        if len(sub) == 0:
            continue
        a2, b2 = a + sub[0], a + sub[-1] + 1
        n = b2 - a2
        if n < args.min_chunk:
            descartados += n; continue
        idx = gidx[a2:b2]
        df = pd.DataFrame(index=idx)
        for v in L.IONO:
            o = obs[v][a2:b2]
            x = pd.Series(np.where(o, val[v][a2:b2], np.nan), index=idx)
            gl = L.gap_lengths(~o)
            code = np.zeros(n, np.int8)
            code[(~o) & (gl <= args.short_steps)] = 1
            code[(~o) & (gl > args.short_steps) & (gl <= args.cut_steps)] = 2
            code[(~o) & (gl > args.cut_steps)] = 3
            first = np.argmax(o) if o.any() else n
            code[:first] = 4
            xf = x.ffill()
            xf.iloc[:first] = med[v]
            # chequeo de causalidad: cada relleno (código 1–3) es el último valor observado
            last_obs = x.ffill().to_numpy()
            r = (code >= 1) & (code <= 3)
            assert np.allclose(xf.to_numpy()[r], last_obs[r], equal_nan=False), f'{st} {v}: relleno no causal'
            df[v] = xf.to_numpy(np.float32)
            df[f'fill_{v}'] = code
            obs_tot[v] += int(o.sum()); cod_tot[v] += np.bincount(code, minlength=5)
        for T in L.TARGETS:
            o = obs[T][a2:b2]
            largo = (~o) & (L.gap_lengths(~o) > args.cut_steps)
            seg = np.cumsum(np.concatenate([[0], np.diff(largo.astype(np.int8)) == 1])).astype(np.int32)
            seg[largo] = -1
            df[f'seg_{T}'] = seg
        df['is_missing'] = (np.column_stack([df[f'fill_{v}'] for v in L.IONO]) > 0).any(axis=1).astype(np.int8)
        df['hour'] = idx.hour; df['dayofyear'] = idx.dayofyear
        df['Latitude'], df['Longitude'], df['QD_Lat'] = lat, lon, qd
        df['cosSZA'] = np.cos(np.deg2rad(L.solar_zenith(idx, lat, lon))).astype(np.float32)
        df['time_idx'] = np.arange(n)
        name = f'{st}_chunk_{k_out:03d}'
        df['Station_ID'] = st; df['Chunk_ID'] = name
        df.index.name = 'DATE'
        h = H_MASTER.reindex(idx)
        h.index.name = 'DATE'
        bad = {c: int(x) for c, x in df[L.IONO].isna().sum().items() if x}
        bad.update({c: int(x) for c, x in h.isna().sum().items() if x})
        if bad or not h.index.equals(df.index):
            raise RuntimeError(f'{st} {name} [{idx[0]} – {idx[-1]}]: NaN tras rellenar {bad}; '
                               f'medianas {med}; índices iguales {h.index.equals(df.index)}')
        if not args.no_write:
            df.to_parquet(os.path.join(OUT, st, name + '.parquet'), engine='pyarrow', compression='snappy')
            h.to_parquet(os.path.join(HOUT, st, name + '.parquet'), engine='pyarrow', compression='snappy')
        row = dict(station=st, chunk=name, inicio=idx[0], fin=idx[-1], pasos=n, dias=round(n / 96, 1),
                   apto_24h=bool(n >= args.min_chunk_24h),
                   **{f'obs_{v}_pct': round(100 * obs[v][a2:b2].mean(), 2) for v in L.IONO})
        for T in L.TARGETS:
            seg = df[f'seg_{T}'].to_numpy()
            nseg = [int((seg == s).sum()) for s in np.unique(seg[seg >= 0])]
            row[f'ventanas_288_24_{T}'] = int(sum(max(0, m - 312 + 1) for m in nseg))
        R_ch.append(row)
        keep_idx.append(idx)
        k_out += 1; pasos_out += n
    # concordancia con las máscaras de E14 (índice de los chunks viejos)
    mf = os.path.join(MDIR, f'{st}.parquet')
    if os.path.exists(mf):
        M = pd.read_parquet(mf)
        M.index = pd.DatetimeIndex(M.index).astype('datetime64[ns]')
        M = M[(M.index >= T0) & (M.index <= T1)]
        pos = gidx.get_indexer(M.index)
        ok = pos >= 0
        for v in L.IONO:
            if f'obs_{v}' not in M:
                continue
            mo = M[f'obs_{v}'].to_numpy(bool)
            mine = np.where(ok, obs[v][np.clip(pos, 0, None)], False)
            R_cmp.append(dict(station=st, variable=v, pasos_mascara_v5=len(M),
                              concordancia_pct=round(100 * (mine == mo).mean(), 4),
                              solo_mascara_v5=int((mo & ~mine).sum()), solo_v5_nuevo=int((~mo & mine).sum()),
                              fuera_de_limites_quitados=fuera_lim[v]))
    allidx = keep_idx[0].append(keep_idx[1:]) if keep_idx else pd.DatetimeIndex([])
    inside = gidx.isin(allidx)
    R_st.append(dict(station=st, chunks=k_out, pasos=pasos_out, anios=round(pasos_out / 96 / 365.25, 2),
                     desde=allidx.min() if len(allidx) else None, hasta=allidx.max() if len(allidx) else None,
                     pasos_descartados_chunk_corto=descartados,
                     **{f'obs_{v}': obs_tot[v] for v in L.IONO},
                     **{f'obs_{v}_fuera_de_chunks': int((obs[v] & ~inside).sum()) for v in L.TARGETS},
                     **{f'fill_{v}_{c}': int(cod_tot[v][c]) for v in L.TARGETS for c in range(1, 5)},
                     **{f'fuera_lim_{v}': fuera_lim[v] for v in L.IONO},
                     **{f'ventanas_288_24_{T}': sum(r[f'ventanas_288_24_{T}'] for r in R_ch if r['station'] == st)
                        for T in L.TARGETS},
                     segundos=round(time.time() - ts, 1)))
    print(f'{st}: {k_out} chunks, {pasos_out:,} pasos, {R_st[-1]["anios"]} años, '
          f'obs hmF2 {obs_tot["hmF2"]:,} ({time.time() - ts:.0f}s)', flush=True)

C, S, K, FL = pd.DataFrame(R_ch), pd.DataFrame(R_st), pd.DataFrame(R_cmp), pd.DataFrame(R_f)
FL.to_csv(os.path.join(ROUT, 'filtros.csv'), index=False)
# representatividad del subconjunto del modelo de 24 h: fracción de pasos en chunks aptos por estación, tercil de
# actividad (F10.7P de 80 y 122 sfu, los del striping) y estación del año
REP = []
if len(C):
    f107 = DAILY_PREV['F107P_prev']
    for _, r in C.iterrows():
        dd = pd.date_range(r.inicio, r.fin, freq='15min')
        f = f107.reindex(dd.normalize()).to_numpy()
        act = np.where(f < 80, 'baja', np.where(f < 122, 'moderada', 'alta'))
        mes = dd.month.to_numpy()
        sea = np.where(np.isin(mes, [12, 1, 2]), 'DEF', np.where(np.isin(mes, [3, 4, 5]), 'MAM',
                       np.where(np.isin(mes, [6, 7, 8]), 'JJA', 'SON')))
        g = pd.DataFrame({'actividad': act, 'temporada': sea}).value_counts().reset_index(name='pasos')
        g['station'] = r.station; g['apto_24h'] = r.apto_24h
        REP.append(g)
    RP = pd.concat(REP).groupby(['station', 'actividad', 'temporada', 'apto_24h'])['pasos'].sum().unstack(fill_value=0)
    RP = RP.reindex(columns=[False, True], fill_value=0)
    RP.columns = ['no_apto', 'apto']
    RP = RP.reset_index()
    RP['pct_en_24h'] = (100 * RP['apto'] / (RP['apto'] + RP['no_apto'])).round(1)
    RP.to_csv(os.path.join(ROUT, 'subconjunto_24h.csv'), index=False)
    tot = 100 * C.loc[C.apto_24h, 'pasos'].sum() / C.pasos.sum()
    por_act = RP.groupby('actividad')[['apto', 'no_apto']].sum()
    por_tem = RP.groupby('temporada')[['apto', 'no_apto']].sum()
    por_st = RP.groupby('station')[['apto', 'no_apto']].sum()
    pct = lambda d: (100 * d.apto / (d.apto + d.no_apto)).round(1).to_dict()
    REP_MD = [f'Pasos en chunks aptos para 24 h: {tot:.1f} % del total.\n',
              f'Por actividad: {pct(por_act)}\n', f'Por temporada: {pct(por_tem)}\n',
              f'Por estación: {pct(por_st)}\n']
else:
    REP_MD = []
C.to_csv(os.path.join(ROUT, 'chunks.csv'), index=False)
S.to_csv(os.path.join(ROUT, 'estaciones.csv'), index=False)
K.to_csv(os.path.join(ROUT, 'comparacion_mascara_v5.csv'), index=False)
md = ['# preprocess_v5: chunks regenerados\n',
      f'Desde outputs/{{EST}}_data.txt, {args.start} a {args.end}. Alineación ±{args.tol_min:g} min, máscara por variable, '
      f'relleno causal (forward-fill) marcado, corte donde ningún target mide por más de {args.cut_steps} pasos, '
      f'chunks >= {args.min_chunk} pasos. Escritura: {"NO (--no_write)" if args.no_write else OUT}.\n',
      '## Por estación\n', L.tabla_md(S[['station', 'chunks', 'pasos', 'anios', 'desde', 'hasta', 'obs_foF2', 'obs_hmF2',
                                          'obs_hF2', 'obs_hmF2_fuera_de_chunks', 'ventanas_288_24_foF2',
                                          'ventanas_288_24_hmF2', 'ventanas_288_24_hF2', 'segundos']]) + '\n',
      '## Códigos de relleno de los targets (1: <= 3 h, 2: 3–6 h, 3: > 6 h con otro target midiendo, 4: sin pasado)\n',
      L.tabla_md(S[['station'] + [f'fill_{v}_{c}' for v in L.TARGETS for c in range(1, 5)]]) + '\n',
      '## Control de calidad (lo que quita cada filtro, en orden: CS, letra D/E, límites, Pignalberi)\n',
      L.tabla_md(FL) + '\n',
      '## Subconjunto del modelo de 24 h (chunks >= %d pasos): ¿representativo?\n' % args.min_chunk_24h] + REP_MD + [
      '## Concordancia de lo observado con TFT_Masks_v5 (E14), en el índice de los chunks viejos\n',
      'Con el control de calidad nuevo ya no debe ser 100 %: `solo_mascara_v5` son valores que E14 tenía y los filtros quitan '
      '(debe ser <= `fuera_de_limites_quitados`); `solo_v5_nuevo` debe seguir en 0.\n',
      (L.tabla_md(K) if len(K) else '(sin máscaras)') + '\n',
      f'Faltantes de la serie Helio maestra antes del relleno causal: {HELIO_NAN}.\n',
      f'Tiempo total: {time.time() - t0:.0f} s.\n']
open(os.path.join(ROUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {ROUT} ({time.time() - t0:.0f}s)')
