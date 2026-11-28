"""
datos_v5.py — construcción de las series de la Fase 2 a partir de TFT_Chunks_v5 (preprocesamiento congelado, b7d3370).
Lo usan train_tft_v5.py y predict_v5.py, para que entrenamiento y evaluación partan exactamente igual.

Pasos:
  1. Partición por bloques de calendario (E14): asignación de `fase0_striping.py` con B = 81 días
     (results_v4/fase0/striping/asignacion_B81.csv), 2024–2025 = test_futuro. Del entrenamiento se quitan los pasos a
     menos de E = contexto + horizonte + margen (5 d) de cualquier paso de val/test/test_futuro (purga + embargo).
  2. Por chunk y target: tramos continuos con seg_{T} >= 0 (sin huecos > 6 h del target), cortados donde cambia el
     conjunto. Cada tramo de al menos contexto + horizonte pasos es una serie; así ninguna ventana cruza conjuntos.
  3. Peso por paso = 1 si fill_{T} == 0 (observado), 0 si es relleno. Va como sample_weight a la pérdida.
  4. Entradas: covariables pasadas = otros parámetros ionosféricos + banderas de relleno (m_{v} = fill_{v} > 0, incluida la
     del target) + en Helio solo forzantes causales (_prev); futuras = cosSZA si se pide (más los codificadores de hora y
     día del año del modelo); estáticas = Latitude, Longitude, QD_Lat.
"""
import os, glob
import numpy as np
import pandas as pd

S0 = pd.Timestamp('2000-01-01')
S1 = pd.Timestamp('2023-12-31 23:45')
FUT = pd.Timestamp('2024-01-01')
GEND = pd.Timestamp('2025-12-31 23:45')
IONO = ['foF2', 'hF2', 'hmF2', 'yF2', 'scaleF2']
HELIO_CAUSAL = ['Kp_prev', 'F107P_prev', 'Dst_prev', 'SN_prev']
HELIO_NO_CAUSAL = ['Kp', 'F10.7obs']
TERCILES_F107P = (80.0, 122.0)            # los del striping (E14)
ST_TRAIN = ['MILL', 'JICA', 'GRAH']
ST_6 = ['MILL', 'JICA', 'GRAH', 'CHIL', 'ASCE', 'HERM']      # variante de 6 estaciones: dos por régimen de latitud
ST_EVAL = ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI']            # las que se evalúan siempre (entrenadas o zero-shot)
COORD = {  # (Latitude, Longitude, QD_Lat), los mismos de preprocess_v5.META
    'MILL': (42.6, -71.5, 50.6), 'GRAH': (-33.3, 26.5, -41.5), 'PRUH': (50.0, 14.6, 45.5), 'JICA': (-12.0, -76.8, -0.5),
    'HERM': (-34.4, 19.2, -42.3), 'CHIL': (51.5, -0.6, 47.5), 'JEJU': (33.4, 126.3, 27.3), 'FORT': (-3.9, -38.4, -8.7),
    'EGLI': (30.5, -86.5, 40.4), 'LOUI': (-28.5, 21.2, -38.0), 'PORT': (-51.6, -57.9, -39.7), 'MADI': (-22.4, 30.9, -32.3),
    'GUAM': (13.6, 144.9, 6.0), 'ASCE': (-8.0, -14.4, -19.6), 'CACH': (-22.7, -45.0, -20.6), 'LEAR': (-21.8, 114.1, -31.7),
    'NICO': (35.0, 33.2, 29.6), 'BOA_': (2.8, -60.7, 8.9), 'LUAL': (21.4, -158.1, 21.1), 'KWAJ': (9.0, 167.2, 3.7),
    'MOSC': (55.5, 37.3, 51.8)}
LST = ['lst_sin', 'lst_cos']                                  # hora solar local media: UT + longitud / 15


ARCH_SIN_FUTURO = ('transformer', 'nhits')   # arquitecturas de Darts sin covariables futuras ni estáticas (E26)
ARCH_NOMBRE = {'tft': 'TFT', 'dlinear': 'DLinear', 'nlinear': 'NLinear', 'transformer': 'Transformer', 'tide': 'TiDE', 'nhits': 'NHiTS'}


def clase_modelo(arch='tft'):
    """Clase de Darts de cada arquitectura (E26). Todas aceptan likelihood cuantílica y add_encoders."""
    from darts.models import TFTModel, DLinearModel, NLinearModel, TransformerModel, TiDEModel, NHiTSModel
    return {'tft': TFTModel, 'dlinear': DLinearModel, 'nlinear': NLinearModel, 'transformer': TransformerModel,
            'tide': TiDEModel, 'nhits': NHiTSModel}[arch]


def columnas(target, variant, sza=False, no_scalef2=None, hora_local=False, arch='tft'):
    """Listas de columnas por rol. no_scalef2 por defecto como en v4: se excluye scaleF2 salvo para foF2.
    hora_local=True agrega la hora solar local (seno y coseno) como covariable futura; el modelo usa entonces solo el
    codificador de día del año y no el de hora UT."""
    if no_scalef2 is None:
        no_scalef2 = target != 'foF2'
    iono = [v for v in IONO if v != target and not (no_scalef2 and v == 'scaleF2')]
    flags = [f'm_{v}' for v in [target] + iono]
    past = iono + flags + (HELIO_CAUSAL if variant in ('helio',) else [])
    fut = (['cosSZA'] if sza else []) + (LST if hora_local else [])
    if arch in ARCH_SIN_FUTURO:          # sin covariables futuras: cosSZA y hora local entran como covariables pasadas
        past = past + fut; fut = []
    assert not set(past) & set(HELIO_NO_CAUSAL), 'forzante no causal en las entradas'
    return dict(target=target, past=past, future=fut, static=['Latitude', 'Longitude', 'QD_Lat'])


def grilla(asignacion_csv, B=81, context=288, horizon=24, margin_days=5.0):
    """Etiquetas de la rejilla global 2000–2025 y máscara train_ok (train y a >= E pasos de todo lo que no es train)."""
    bl = pd.read_csv(asignacion_csv)
    grid = pd.date_range(S0, GEND, freq='15min')
    lab = np.full(len(grid), 'fuera', dtype=object)
    d = ((grid.normalize() - S0).days // B).to_numpy()
    m = grid <= S1
    mp = dict(zip(bl.block, bl.split))
    lab[m] = [mp[x] for x in d[m]]
    lab[grid >= FUT] = 'test_futuro'
    E = int(context + horizon + margin_days * 96)
    nontrain = (lab != 'train') & (lab != 'fuera')
    dist = _dist_a(nontrain, len(grid))
    train_ok = (lab == 'train') & (dist >= E)
    return dict(grid=grid, lab=lab, train_ok=train_ok, E=E, B=B, context=context, horizon=horizon)


def _dist_a(mask, n):
    idx = np.where(mask)[0]
    if len(idx) == 0:
        return np.full(n, np.inf)
    pos = np.arange(n)
    j = np.searchsorted(idx, pos)
    dl = np.where(j > 0, pos - idx[np.clip(j - 1, 0, None)], np.inf)
    dr = np.where(j < len(idx), idx[np.clip(j, None, len(idx) - 1)] - pos, np.inf)
    return np.minimum(dl, dr)


def segmentos_estacion(st, target, G, data_dir, helio_dir, apto_24h_only=False, frac=1.0, seed=0):
    """Lista de dicts {split, station, chunk, df} con df = tramo continuo (columnas completas del chunk + gemelo Helio)."""
    L, H = G['context'], G['horizon']
    files = sorted(glob.glob(os.path.join(data_dir, st, '*.parquet')))
    if frac < 1.0:
        rng = np.random.default_rng(seed)
        files = sorted(rng.choice(files, max(1, int(round(frac * len(files)))), replace=False))
    out = []
    for f in files:
        df = pd.read_parquet(f)
        df.index = pd.DatetimeIndex(df.index).astype('datetime64[ns]')
        if apto_24h_only and len(df) < 384:
            continue
        h = pd.read_parquet(os.path.join(helio_dir, st, os.path.basename(f)))
        h.index = pd.DatetimeIndex(h.index).astype('datetime64[ns]')
        assert h.index.equals(df.index), f'gemelo desalineado: {f}'
        for c in h.columns:
            df[c] = h[c].to_numpy()
        for v in IONO:
            df[f'm_{v}'] = (df[f'fill_{v}'] > 0).astype(np.float32)
        hl = (df.index.hour + df.index.minute / 60.0 + float(df['Longitude'].iloc[0]) / 15.0) % 24.0
        df['lst_sin'] = np.sin(2 * np.pi * hl / 24.0).astype(np.float32)
        df['lst_cos'] = np.cos(2 * np.pi * hl / 24.0).astype(np.float32)
        pos = G['grid'].get_indexer(df.index)
        assert (pos >= 0).all() and (np.diff(pos) == 1).all(), f'chunk fuera de la rejilla o no contiguo: {f}'
        lab = G['lab'][pos]
        eff = np.where(G['train_ok'][pos], 'train', np.where(lab == 'train', 'embargo', lab))
        seg = df[f'seg_{target}'].to_numpy()
        key = np.where(seg >= 0, pd.Series(seg).astype(str).to_numpy() + '|' + eff.astype(str), '')
        cambio = np.concatenate([[True], key[1:] != key[:-1]])
        ids = np.cumsum(cambio)
        for g in np.unique(ids):
            k = np.where(ids == g)[0]
            sp = eff[k[0]]
            if key[k[0]] == '' or len(k) < L + H or sp in ('embargo', 'fuera'):
                continue
            out.append(dict(split=sp, station=st, chunk=os.path.basename(f), pos0=int(pos[k[0]]), df=df.iloc[k[0]:k[-1] + 1]))
    return out


def pesos(df, target):
    w = (df[f'fill_{target}'].to_numpy() == 0).astype(np.float32)
    return w


def verificar(segs, G, target, cols):
    """Chequeos de la Prueba 1 sobre las series construidas. Devuelve dict de resultados; lanza AssertionError si falla."""
    L, H, E = G['context'], G['horizon'], G['E']
    res = {}
    # (a) peso 0 exactamente en los rellenos y 1 en lo observado
    malos = 0
    for s in segs:
        w = pesos(s['df'], target); fl = s['df'][f'fill_{target}'].to_numpy()
        malos += int(((w == 0) != (fl > 0)).sum())
    res['pesos_mal_asignados'] = malos
    assert malos == 0, 'peso distinto de 0 en un relleno o de 1 en un observado'
    # (b) ninguna serie mezcla conjuntos; train solo con pasos train_ok
    mezcla = 0
    for s in segs:
        p = np.arange(s['pos0'], s['pos0'] + len(s['df']))
        if s['split'] == 'train':
            mezcla += int((~G['train_ok'][p]).sum())
        else:
            mezcla += int((G['lab'][p] != s['split']).sum())
    res['pasos_fuera_de_su_conjunto'] = mezcla
    assert mezcla == 0, 'una serie cruza conjuntos'
    # (c) fuga: distancia mínima de cualquier paso de val/test a un paso usado en entrenamiento >= E
    tr = np.unique(np.concatenate([np.arange(s['pos0'], s['pos0'] + len(s['df'])) for s in segs if s['split'] == 'train'])) \
        if any(s['split'] == 'train' for s in segs) else np.array([], int)
    dmin = np.inf; viol = 0
    for s in segs:
        if s['split'] == 'train' or len(tr) == 0:
            continue
        p = np.arange(s['pos0'], s['pos0'] + len(s['df']))
        j = np.searchsorted(tr, p)
        dl = np.where(j > 0, p - tr[np.clip(j - 1, 0, None)], np.inf)
        dr = np.where(j < len(tr), tr[np.clip(j, None, len(tr) - 1)] - p, np.inf)
        d = np.minimum(dl, dr)
        dmin = min(dmin, float(d.min())); viol += int((d < E).sum())
    res['distancia_min_eval_a_train'] = dmin; res['embargo'] = E; res['violaciones_fuga'] = viol
    assert viol == 0, 'fuga: un paso de evaluación a menos de E pasos de un paso de entrenamiento'
    # (d) solo forzantes causales
    res['forzantes_en_entrada'] = [c for c in cols['past'] if c in HELIO_CAUSAL + HELIO_NO_CAUSAL]
    assert not set(cols['past']) & set(HELIO_NO_CAUSAL)
    return res


def ventanas(segs, split, G):
    """Número de ventanas (contexto + horizonte) por estación en un conjunto."""
    L, H = G['context'], G['horizon']
    c = {}
    for s in segs:
        if s['split'] == split:
            c[s['station']] = c.get(s['station'], 0) + len(s['df']) - L - H + 1
    return c


def subconjunto_val(segs, G, target, n_total=27000, seed=12345):
    """Ventanas fijas de validación estratificadas por estación × tercil de F10.7P (en el origen). Solo ventanas con al
    menos un paso observado en el horizonte. Devuelve (lista de (índice de serie val, inicio), tabla de conteos)."""
    L, H = G['context'], G['horizon']
    filas = []
    vsegs = [(i, s) for i, s in enumerate(segs) if s['split'] == 'val']
    for i, s in vsegs:
        n = len(s['df']) - L - H + 1
        if n <= 0:
            continue
        w = pesos(s['df'], target)
        cw = np.concatenate([[0], np.cumsum(w)])
        st = np.arange(n)
        obs_h = cw[st + L + H] - cw[st + L]
        f = s['df']['F107P_prev'].to_numpy()[st + L - 1]
        act = np.where(f < TERCILES_F107P[0], 'baja', np.where(f < TERCILES_F107P[1], 'moderada', 'alta'))
        ok = obs_h > 0
        filas.append(pd.DataFrame({'serie': i, 'inicio': st[ok], 'station': s['station'], 'actividad': act[ok]}))
    if not filas:
        return [], pd.DataFrame()
    W = pd.concat(filas, ignore_index=True)
    celdas = W.groupby(['station', 'actividad'])
    cuota = int(np.ceil(n_total / max(celdas.ngroups, 1)))
    rng = np.random.default_rng(seed)
    elegidas = []
    for _, g in celdas:
        elegidas.append(g.iloc[rng.choice(len(g), min(cuota, len(g)), replace=False)])
    S = pd.concat(elegidas).sort_values(['serie', 'inicio'])
    tabla = (W.groupby(['station', 'actividad']).size().rename('disponibles').to_frame()
             .join(S.groupby(['station', 'actividad']).size().rename('elegidas')).fillna(0).astype(int).reset_index())
    return list(zip(S.serie.to_numpy(), S.inicio.to_numpy())), tabla


def tabla_md(d, nd=3):
    """Tabla markdown sin depender de tabulate (no está en darts_env)."""
    if not len(d):
        return '(vacío)'
    d = d.round(nd)
    f = lambda x: '' if pd.isna(x) else (f'{x:g}' if isinstance(x, float) else str(x))
    filas = ['| ' + ' | '.join(map(str, d.columns)) + ' |', '|' + '---|' * len(d.columns)]
    filas += ['| ' + ' | '.join(f(x) for x in r) + ' |' for r in d.itertuples(index=False)]
    return '\n'.join(filas)


def nombre_modelo(target, variant, sza=False, horizon=24, hora_local=False, seed=42, hidden=64, dropout=0.1, lr=1e-3,
                  tag='', arch='tft'):
    """Nombre canónico de un modelo v5. Los 8 modelos de E18 conservan su nombre (sin sufijos)."""
    n = f"{ARCH_NOMBRE[arch]}_v5_{'Helio' if variant == 'helio' else 'Base'}{'_SZA' if sza else ''}{'_LST' if hora_local else ''}"
    n += f"{'_H96' if horizon == 96 else ''}_{target}"
    if hidden != 64: n += f'_h{hidden}'
    if abs(dropout - 0.1) > 1e-9: n += f'_d{dropout:g}'
    if abs(lr - 1e-3) > 1e-12: n += f'_lr{lr:g}'
    if seed != 42: n += f'_s{seed}'
    if tag: n += f'_{tag}'
    return n


def leer_config(name, work_dir='checkpoints'):
    """config_v5.json del modelo (lo escribe train_tft_v5.py). Para los 8 modelos de E18, que no lo tienen, se deduce
    del nombre con los valores por defecto."""
    import json
    f = os.path.join(work_dir, name, 'config_v5.json')
    if os.path.exists(f):
        return json.load(open(f))
    parts = name.split('_')
    tgt = parts[-1]
    return dict(name=name, target=tgt, variant='helio' if 'Helio' in parts else 'base', sza='SZA' in parts,
                hora_local='LST' in parts, horizon=96 if 'H96' in parts else 24, context=288,
                train_stations=list(ST_TRAIN))
