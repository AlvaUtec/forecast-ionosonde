"""
qc_v5.py — control de calidad de los datos crudos de ionosonda (E17), compartido por preprocess_v5.py y
qc_sensibilidad.py para que la regeneración y el análisis de sensibilidad usen exactamente el mismo código.

Orden (lo que no pasa queda como faltante):
 1. Puntaje de confianza de ARTIST: CS >= 50 salvo 55 (Themens, Reid y Elvidge 2022, URSI Radio Sci. Lett. 4,
    doi:10.46620/22-0001; mismo filtro que LIFT, Alford-Lago et al. 2025, arXiv:2502.15093) y CS = 999.
    Se aplica a la fila: todas las variables salen del mismo ionograma.
 2. Borde del barrido: letra descriptiva URSI D o E (medición limitada por el borde superior o inferior del rango de
    frecuencias: es una cota, no un valor) → faltante. Por debajo del borde superior NO hay techo físico para foF2:
    como LIFT, se confía en el CS y en el filtro de picos. Su análogo para el borde inferior: foF2 < 1 MHz, frecuencia
    donde empieza el barrido de los Digisonde de GIRO (Pezzopane et al. 2011, doi:10.1029/2011JA016593).
 3. Alturas por debajo de la región E: h'F2 y hmF2 < 105 km. La altura virtual nunca es menor que la real y una traza
    F2 se refleja por encima del pico E, cuya altura observada está entre 105 y 120 km (Emmons et al. 2026, Ann.
    Geophys. 44, 17–34, doi:10.5194/angeo-44-17-2026, citando a Titheridge 2000). yF2 y scaleF2 <= 0 → faltante.
 4. Filtro causal de Pignalberi et al. (2018, Earth Planets Space 70:180, doi:10.1186/s40623-018-0952-z): fiable si
    |x − media| <= 5·max(sd, piso) con media y sd de la misma hora UT en los 15 días previos (sd = piso si hay <= 5
    datos; sin datos previos no se evalúa). Piso de foF2 = 0.5 MHz (del artículo); el resto, ~10 % de la mediana
    (criterio; su efecto se mide con qc_sensibilidad.py).
"""
import os
import numpy as np
import pandas as pd
import fase0_lib as L

FOF2_MIN_BARRIDO = 1.0           # MHz
ALTURA_MIN_REGION_E = 105.0      # km
PISO = {'foF2': 0.5, 'hF2': 25.0, 'hmF2': 25.0, 'yF2': 10.0, 'scaleF2': 5.0}
QDCOL = {'foF2': 'NN', 'hF2': 'NN2', 'hmF2': 'NN4', 'yF2': 'NN5', 'scaleF2': 'NN7'}


def cargar_crudo(st):
    """outputs/{EST}_data.txt con CS y letras QD. '---' y '0' → NaN por variable (regla del conversor v4), duplicados:
    el primero. Devuelve CS, las 5 variables y qd_{v} = carácter descriptivo de la letra QD (el segundo)."""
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
    """True donde el valor es fiable (ver cabecera). Causal: solo usa días previos."""
    ok = np.isfinite(x)
    res = np.ones(len(x), bool)
    if not ok.any():
        return res
    d = pd.DatetimeIndex(idx).normalize()
    di = ((d - d.min()) // pd.Timedelta(days=1)).to_numpy()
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
    ev = ok & (n > 0)
    res[ev] = np.abs(x[ev] - m[ev]) <= k * np.maximum(sd[ev], piso)
    return res


def aplicar_qc(raw, pisos=None, st=''):
    """Aplica los 4 pasos sobre una copia de raw (de cargar_crudo). Devuelve (raw filtrado, filas de conteo)."""
    pisos = pisos or PISO
    raw = raw.copy()
    cs = raw['CS']
    cs_ok = (((cs >= 50) & (cs != 55) & (cs <= 100)) | (cs == 999)).to_numpy()
    rows = []
    for v in L.IONO:
        x = raw[v].to_numpy(float).copy()
        n0 = int(np.isfinite(x).sum())
        f1 = np.isfinite(x) & ~cs_ok; x[f1] = np.nan
        borde = np.isin(raw[f'qd_{v}'].to_numpy(), ['D', 'E'])
        if v == 'foF2':
            borde = borde | (x < FOF2_MIN_BARRIDO)
        f2 = np.isfinite(x) & borde; x[f2] = np.nan
        if v in ('hF2', 'hmF2'):
            f3 = np.isfinite(x) & (x < ALTURA_MIN_REGION_E)
        elif v in ('yF2', 'scaleF2'):
            f3 = np.isfinite(x) & (x <= 0)
        else:
            f3 = np.zeros(len(x), bool)
        x[f3] = np.nan
        f4 = np.isfinite(x) & ~filtro_pignalberi(x, raw.index, pisos[v]); x[f4] = np.nan
        raw[v] = x
        q = int(f1.sum() + f2.sum() + f3.sum() + f4.sum())
        rows.append(dict(station=st, variable=v, n_crudo=n0, quita_cs=int(f1.sum()), quita_borde_barrido=int(f2.sum()),
                         quita_bajo_region_E=int(f3.sum()), quita_pignalberi=int(f4.sum()), n_final=int(np.isfinite(x).sum()),
                         pct_quitado=round(100 * q / max(n0, 1), 2),
                         **({'foF2_gt18_final': int((x > 18).sum()), 'foF2_gt20_final': int((x > 20).sum()),
                             'foF2_max_final': float(np.nanmax(x)) if np.isfinite(x).any() else np.nan}
                            if v == 'foF2' else {})))
    return raw, rows
