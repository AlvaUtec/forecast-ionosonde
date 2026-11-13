"""
fase0_mascara.py — cierre de la Fase 0, punto 2: máscara corregida. Solo CPU, no modifica TFT_Chunks_Ready.

Tres defectos del preprocesamiento actual (verificados en H5_converter.ipynb y Preprocesamiento.ipynb):
  a) el conversor a h5 descarta la FILA entera si cualquiera de las 5 variables vale '---' o '0';
  b) resample('15min').asfreq() solo conserva mediciones con marca EXACTA en :00/:15/:30/:45;
  c) interpolate(method='cubicspline', limit=12) rellena los primeros 12 pasos de TODO hueco (sin bandera)
     y la bandera is_missing es global (cualquier variable en NaN). El corte efectivo queda en 684 pasos.
Este script, por estación:
  1. Reconstruye el preprocesamiento actual desde outputs/{EST}_data.txt y mide su FIDELIDAD contra los chunks
     (fracción de instantes de los chunks presentes y concordancia de is_missing).
  2. Descompone los pasos "válidos" de hoy (is_missing = 0) en: observado en rejilla, spline de hueco corto
     (<= 12, legítimo según el diseño) y spline sin bandera al inicio de huecos largos (defecto c).
  3. Construye la máscara corregida POR VARIABLE: cada variable válida por separado (corrige a), alineada a la
     medición más cercana dentro de ±7.5 min (corrige b), interpolación solo en huecos de longitud total <= 12
     (corrige c). Cuenta pasos válidos frente a hoy, datos recuperables y pasos observados fuera de los chunks.
  4. Riesgo de fuga por interpolación: fracción de orígenes cuyo último paso de contexto es interpolado (la
     interpolación usa el valor siguiente al hueco, que puede caer en el horizonte).
  5. Ventanas con contexto 288 y horizonte 24 en entrenamiento (<= 2022): fracción con horizonte observado,
     con la máscara de hoy y con la corregida.
  6. Guarda, sobre el índice de los chunks actuales, TFT_Masks_v5/{EST}.parquet con obs_{v} (observado alineado),
     interp_{v} (hueco corto interpolable) y val_{v} (valor observado alineado; NaN donde no hay): con esto los
     análisis de la Fase 0 se pueden rehacer con datos corregidos sin regenerar los chunks.

Uso:   python inference/scripts/fase0_mascara.py [--stations ...] [--no_write]
Salida: inference/results_v4/fase0/mascara/ (fidelidad.csv, conteos.csv, ventanas.csv, resumen.md) y TFT_Masks_v5/
"""
import os, sys, argparse, time, warnings
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L
warnings.filterwarnings('ignore')

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--tol_min', type=float, default=7.5, help='tolerancia de alineación (min)')
p.add_argument('--interp_max', type=int, default=12)
p.add_argument('--context', type=int, default=288)
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--no_write', action='store_true')
p.add_argument('--suffix', default='')
args = p.parse_args()

DATA_DIR = os.path.join(L.BASE_DIR, 'TFT_Chunks_Ready')
MASK_DIR = os.path.join(L.BASE_DIR, 'TFT_Masks_v5')
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'mascara')
os.makedirs(OUT, exist_ok=True); os.makedirs(MASK_DIR, exist_ok=True)
todas = L.list_stations(DATA_DIR)
STS = args.stations or ([s for s in L.ST5 if s in todas] + [s for s in todas if s not in L.ST5])
TOL = pd.Timedelta(minutes=args.tol_min) - pd.Timedelta(seconds=1)
H, LC = args.horizon, args.context
t0 = time.time()


def runs_ge(mask, n):
    """True en posiciones de rachas de mask con longitud >= n."""
    return L.gap_lengths(mask) >= n


def reconstruir_actual(raw):
    """Preprocesamiento actual: filas completas, rejilla exacta, spline limit=12, bandera global, corte >= 672."""
    comp = raw.loc[raw['fila_completa'], L.IONO]
    grid = comp.resample('15min').asfreq()
    nan0 = grid.isna().to_numpy()                      # antes de interpolar (igual para las 5 variables)
    for c in L.IONO:
        if grid[c].notna().sum() >= 4:
            try:
                grid[c] = grid[c].interpolate(method='cubicspline', limit=12)
            except Exception:
                grid[c] = grid[c].interpolate(method='linear', limit=12)
    es_nan = grid.isna().any(axis=1).to_numpy()
    corte = es_nan & runs_ge(es_nan, 672)
    return grid.index, nan0, es_nan & ~corte, corte


def alinear(raw, v, grid_idx):
    """Medición válida de la variable v más cercana a cada instante de la rejilla (±tol)."""
    s = raw[[v]].dropna().reset_index().rename(columns={'index': 't', 'DATE': 't'})
    s.columns = ['t', 'val']
    g = pd.DataFrame({'t': grid_idx})
    m = pd.merge_asof(g, s.sort_values('t'), on='t', direction='nearest', tolerance=TOL)
    exact = g['t'].isin(s['t']).to_numpy()
    return m['val'].to_numpy(np.float32), exact


R_fid, R_cnt, R_win = [], [], []
for st in STS:
    raw = L.load_raw_txt(st)
    if raw is None:
        print(f'[SKIP] {st}: sin outputs/{st}_data.txt'); continue
    D = L.load_station(st, DATA_DIR, cols=L.TARGETS + ['is_missing'])
    if D is None:
        print(f'[SKIP] {st}: sin chunks'); continue
    cidx = D.index
    gidx, nan0, ism_rec, corte = reconstruir_actual(raw)
    pos = pd.Index(gidx).get_indexer(cidx)
    en_rejilla = pos >= 0
    ism_c = D['is_missing'].to_numpy().astype(bool)
    ism_r = np.where(en_rejilla, ism_rec[np.clip(pos, 0, None)], True)
    corte_r = np.where(en_rejilla, corte[np.clip(pos, 0, None)], True)
    R_fid.append(dict(station=st, pasos_chunks=len(cidx), pct_en_rejilla=round(100 * en_rejilla.mean(), 3),
                      pct_cortados_en_reconstruccion=round(100 * corte_r.mean(), 3),
                      concordancia_is_missing=round(100 * (ism_r == ism_c).mean(), 3),
                      falsos_pos=int((ism_r & ~ism_c).sum()), falsos_neg=int((~ism_r & ism_c).sum())))
    nan0_c = np.where(en_rejilla[:, None], nan0[np.clip(pos, 0, None)], True)   # NaN crudo en rejilla exacta
    gl0 = L.gap_lengths(nan0[:, 0])
    gl0_c = np.where(en_rejilla, gl0[np.clip(pos, 0, None)], 0)
    per = L.periodo(cidx)
    masks = {}
    for j, v in enumerate(L.IONO):
        val, exact = alinear(raw, v, gidx)
        obs = np.isfinite(val)
        gl = L.gap_lengths(~obs)
        interp = (~obs) & (gl <= args.interp_max)
        # sobre el índice de los chunks
        g = lambda a: np.where(en_rejilla, a[np.clip(pos, 0, None)], False)
        obs_c, interp_c, exact_c = g(obs), g(interp), g(exact & obs)
        val_c = np.where(en_rejilla, val[np.clip(pos, 0, None)], np.nan).astype(np.float32)
        valido_hoy = ~ism_c
        obs_hoy = valido_hoy & ~nan0_c[:, j]
        spl_corto = valido_hoy & nan0_c[:, j] & (gl0_c <= 12)
        spl_prefijo = valido_hoy & nan0_c[:, j] & (gl0_c > 12)
        valido_corr = obs_c | interp_c
        fuera = obs & ~np.isin(gidx, cidx)
        R_cnt.append(dict(station=st, variable=v, pasos_chunks=len(cidx),
                          validos_hoy=int(valido_hoy.sum()), obs_hoy=int(obs_hoy.sum()),
                          spline_corto_hoy=int(spl_corto.sum()), spline_prefijo_sin_bandera=int(spl_prefijo.sum()),
                          obs_corregido=int(obs_c.sum()), obs_exacto_corregido=int(exact_c.sum()),
                          recuperado_fuera_de_rejilla=int((obs_c & ~exact_c).sum()),
                          recuperado_fila_descartada=int((exact_c & nan0_c[:, j]).sum()),
                          interp_corregido=int(interp_c.sum()), validos_corregido=int(valido_corr.sum()),
                          cambio_validos_pct=round(100 * (valido_corr.sum() - valido_hoy.sum()) / max(valido_hoy.sum(), 1), 3),
                          cambio_obs_pct=round(100 * (obs_c.sum() - obs_hoy.sum()) / max(obs_hoy.sum(), 1), 3),
                          hoy_valido_corr_no=int((valido_hoy & ~valido_corr).sum()),
                          hoy_rellenado_corr_obs=int((~valido_hoy & obs_c).sum()),
                          obs_fuera_de_chunks=int(fuera.sum())))
        masks[f'obs_{v}'] = obs_c; masks[f'interp_{v}'] = interp_c; masks[f'val_{v}'] = val_c
        # fuga por interpolación y ventanas (solo targets)
        if v in L.TARGETS:
            ch = D['_chunk'].to_numpy()
            for nombre, m_valid, m_interp in (('hoy', valido_hoy, spl_corto | spl_prefijo), ('corregido', valido_corr, interp_c)):
                tot = n_cl = n_lk = n_hor = 0.0
                for c in np.unique(ch):
                    k = np.where(ch == c)[0]
                    if len(k) < LC + H:
                        continue
                    mv = m_valid[k].astype(np.int64); mi = m_interp[k]
                    cm = np.concatenate([[0], np.cumsum(mv)])
                    o = np.arange(LC, len(k) - H + 1)
                    o = o[per[k][o] == 'train']
                    if len(o) == 0:
                        continue
                    hv = cm[o + H] - cm[o]
                    tot += len(o); n_hor += (hv == H).sum(); n_cl += (hv / H).sum(); n_lk += mi[o - 1].sum()
                if tot:
                    R_win.append(dict(station=st, target=v, mascara=nombre, ventanas_train=int(tot),
                                      pct_horizonte_todo_valido=round(100 * n_hor / tot, 2),
                                      pct_targets_validos=round(100 * n_cl / tot, 2),
                                      pct_origen_tras_interpolado=round(100 * n_lk / tot, 3)))
    if not args.no_write:
        M = pd.DataFrame(masks, index=cidx)
        M.index.name = 'time'
        M.to_parquet(os.path.join(MASK_DIR, f'{st}.parquet'))
    print(f'{st}: listo ({time.time() - t0:.0f}s)', flush=True)

F = pd.DataFrame(R_fid); C = pd.DataFrame(R_cnt); W = pd.DataFrame(R_win)
suf = args.suffix
F.to_csv(os.path.join(OUT, f'fidelidad{suf}.csv'), index=False)
C.to_csv(os.path.join(OUT, f'conteos{suf}.csv'), index=False)
W.to_csv(os.path.join(OUT, f'ventanas{suf}.csv'), index=False)
md = ['# Cierre de Fase 0, punto 2: máscara corregida\n',
      f'Alineación a la medición más cercana (±{args.tol_min:g} min), máscara por variable, interpolación solo en huecos de '
      f'longitud total <= {args.interp_max}. Conteos sobre el índice de los chunks actuales.\n',
      '## Fidelidad de la reconstrucción del preprocesamiento actual\n', L.tabla_md(F) + '\n',
      'Si la concordancia de is_missing es ~100 %, la descripción de los defectos es exacta y las máscaras derivadas son fieles.\n',
      '## Pasos válidos hoy frente a la máscara corregida (targets)\n',
      L.tabla_md(C[C.variable.isin(L.TARGETS)][['station', 'variable', 'validos_hoy', 'obs_hoy', 'spline_corto_hoy',
                                                 'spline_prefijo_sin_bandera', 'obs_corregido', 'recuperado_fuera_de_rejilla',
                                                 'recuperado_fila_descartada', 'interp_corregido', 'validos_corregido',
                                                 'cambio_validos_pct', 'cambio_obs_pct', 'obs_fuera_de_chunks']]) + '\n',
      '## Ventanas de entrenamiento (contexto 288, horizonte 24, <= 2022)\n',
      '`pct_origen_tras_interpolado` = orígenes cuyo último paso de contexto es interpolado: la interpolación usa el valor '
      'que viene después del hueco, que puede estar dentro del horizonte (fuga).\n',
      L.tabla_md(W) + '\n']
open(os.path.join(OUT, f'resumen{suf}.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
