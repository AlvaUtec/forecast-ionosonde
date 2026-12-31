"""
fase0_huecos.py — Fase 0, bloque 1: auditoría de huecos sobre TFT_Chunks_Ready. Solo CPU, solo lectura.

Contexto: el preprocesamiento corta la serie en huecos >= 1 semana (672 pasos), interpola con spline los
de <= 3 h (12 pasos, SIN bandera) y rellena con forward-fill los de 3 h a 1 semana (is_missing = 1).
Así, 672 pasos es el techo de una racha rellenada (un tercio exacto de un contexto de 2016) y un origen
dentro de una racha tiene sus 24 pasos de horizonte constantes.

Por estación (todas las de TFT_Chunks_Ready; las 5 del proyecto primero) calcula:
  1. Rachas con is_missing = 1: número, longitudes (cuantiles, histograma), pasos rellenados (%), por periodo.
     Chequeos de coherencia: rachas <= 12 pasos (deberían ser spline, sin bandera) y > 672 (no deberían existir).
  2. Rachas planas OCULTAS: tramos con is_missing = 0 en los que foF2/hF2/hmF2 no cambian durante >= 8 pasos (2 h).
  3. Ventanas (todos los orígenes posibles, paso 1, como en el muestreo de entrenamiento) para contextos de
     2016, 672 y 288 pasos + 24 de horizonte: fracción con contexto limpio, con contexto + horizonte limpios,
     con algún paso rellenado en el horizonte, con el horizonte entero rellenado (target constante: copiar basta),
     y fracción media de pasos rellenados en el contexto.
  4. Coste de cada política sobre el entrenamiento (MILL, JICA, GRAH, <= 2022) y sobre todo:
       - actual (todas las ventanas, la pérdida puntúa los rellenados),
       - enmascarar la pérdida (todas las ventanas; fracción de targets que dejan de puntuar),
       - descartar ventanas con algún paso rellenado (contexto + horizonte),
       - descartar solo si el horizonte tiene relleno,
       - bajar el umbral de corte a T pasos (las rachas > T cortan la serie; las <= T quedan rellenadas):
         T = 288, 96, 48, 24 (con T = 12 equivale a descartar todo relleno).

Uso:   python inference/scripts/fase0_huecos.py [--stations ...]
Salida: inference/results_v4/fase0/huecos/  (rachas.csv, ventanas.csv, politicas.csv, ocultas.csv, resumen.md)
"""
import os, sys, glob, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--contexts', nargs='*', type=int, default=[2016, 672, 288])
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--cut_thresholds', nargs='*', type=int, default=[672, 288, 96, 48, 24])
p.add_argument('--flat_min', type=int, default=8)
args = p.parse_args()

DATA_DIR = os.path.join(L.BASE_DIR, 'TFT_Chunks_Ready')
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'huecos')
os.makedirs(OUT, exist_ok=True)
H = args.horizon
todas = L.list_stations(DATA_DIR)
STS = args.stations or ([s for s in L.ST5 if s in todas] + [s for s in todas if s not in L.ST5])
BINS = [0.5, 12.5, 24.5, 48.5, 96.5, 192.5, 384.5, 671.5, 672.5, 10 ** 9]
BIN_LAB = ['<=12', '13-24', '25-48', '49-96', '97-192', '193-384', '385-671', '=672', '>672']


def runs(m):
    """(inicio, longitud) de las rachas de m == 1."""
    d = np.diff(np.concatenate([[0], m.astype(np.int8), [0]]))
    s = np.where(d == 1)[0]; e = np.where(d == -1)[0]
    return s, e - s


def flat_hidden(v, m, kmin):
    """pasos con is_missing = 0 dentro de tramos constantes con >= kmin pasos OBSERVADOS
    (el último paso observado antes de una racha rellenada no cuenta)."""
    same = np.concatenate([[False], np.diff(v) == 0]) & np.isfinite(v)
    grp = np.cumsum(~same)
    cnt_obs = np.bincount(grp, weights=(m == 0).astype(float))[grp]
    return int(((cnt_obs >= kmin) & (m == 0)).sum())


def window_stats(m, per, L_ctx, cut_T=None):
    """Estadísticos de ventanas de un chunk para contexto L_ctx. Si cut_T, primero corta el chunk en
    las rachas > cut_T (quitando esos pasos) y evalúa cada segmento por separado."""
    out = {}
    if cut_T is None:
        segs = [(0, len(m))]
    else:
        s, l = runs(m)
        big = [(a, a + b) for a, b in zip(s, l) if b > cut_T]
        segs, prev = [], 0
        for a, b in big:
            segs.append((prev, a)); prev = b
        segs.append((prev, len(m)))
    for a, b in segs:
        mm = m[a:b]; pp = per[a:b]; n = len(mm)
        if n < L_ctx + H:
            continue
        cm = np.concatenate([[0], np.cumsum(mm)])
        o = np.arange(L_ctx, n - H + 1)
        fc = cm[o] - cm[o - L_ctx]
        fh = cm[o + H] - cm[o]
        po = pp[o]
        for per_name in ('train', 'val', 'test'):
            k = po == per_name
            if not k.any():
                continue
            r = out.setdefault(per_name, dict(n=0, ctx_limpio=0, todo_limpio=0, hor_con_relleno=0,
                                              hor_entero=0, frac_ctx=0.0, frac_hor=0.0))
            r['n'] += int(k.sum())
            r['ctx_limpio'] += int((fc[k] == 0).sum())
            r['todo_limpio'] += int(((fc[k] == 0) & (fh[k] == 0)).sum())
            r['hor_con_relleno'] += int((fh[k] > 0).sum())
            r['hor_entero'] += int((fh[k] == H).sum())
            r['frac_ctx'] += float((fc[k] / L_ctx).sum())
            r['frac_hor'] += float((fh[k] / H).sum())
    return out


R_runs, R_win, R_pol, R_flat = [], [], [], []
t0 = time.time()
for st in STS:
    fs = sorted(glob.glob(os.path.join(DATA_DIR, st, '*.parquet')))
    lens_all = {'train': [], 'val': [], 'test': [], 'todo': []}
    nsteps = {'train': 0, 'val': 0, 'test': 0}; nfill = {'train': 0, 'val': 0, 'test': 0}
    flat = {c: 0 for c in L.TARGETS}; nobs = 0
    win = {}
    pol = {}
    for f in fs:
        d = pd.read_parquet(f, columns=[c for c in ['is_missing'] + L.TARGETS])
        idx = pd.DatetimeIndex(pd.to_datetime(d.index))
        m = d['is_missing'].to_numpy().astype(np.int64)
        per = L.periodo(idx)
        for k in nsteps:
            nsteps[k] += int((per == k).sum()); nfill[k] += int(((per == k) & (m == 1)).sum())
        s, l = runs(m)
        perrun = per[s] if len(s) else np.array([])
        for k in ('train', 'val', 'test'):
            lens_all[k] += list(l[perrun == k])
        lens_all['todo'] += list(l)
        nobs += int((m == 0).sum())
        for c in L.TARGETS:
            if c in d:
                flat[c] += flat_hidden(d[c].to_numpy(float), m, args.flat_min)
        for Lc in args.contexts:
            for per_name, r in window_stats(m, per, Lc).items():
                acc = win.setdefault((Lc, per_name), dict(n=0, ctx_limpio=0, todo_limpio=0, hor_con_relleno=0,
                                                          hor_entero=0, frac_ctx=0.0, frac_hor=0.0))
                for kk in acc:
                    acc[kk] += r[kk]
            for T in args.cut_thresholds:
                for per_name, r in window_stats(m, per, Lc, cut_T=T).items():
                    acc = pol.setdefault((Lc, T, per_name), dict(n=0, todo_limpio=0, frac_hor=0.0))
                    for kk in acc:
                        acc[kk] += r[kk]
    # 1. rachas
    for k, ls in lens_all.items():
        ls = np.asarray(ls)
        tot = sum(nsteps.values()) if k == 'todo' else nsteps[k]
        fil = sum(nfill.values()) if k == 'todo' else nfill[k]
        row = dict(station=st, periodo=k, pasos=tot, pasos_rellenados=fil,
                   pct_rellenado=round(100 * fil / tot, 3) if tot else np.nan, n_rachas=len(ls))
        if len(ls):
            row.update(mediana=float(np.median(ls)), p90=float(np.percentile(ls, 90)), maxima=int(ls.max()),
                       pct_pasos_en_rachas_ge_96=round(100 * ls[ls >= 96].sum() / ls.sum(), 1),
                       pct_pasos_en_rachas_ge_288=round(100 * ls[ls >= 288].sum() / ls.sum(), 1))
            h = np.histogram(ls, bins=BINS)[0]
            row.update({f'n_{b}': int(c) for b, c in zip(BIN_LAB, h)})
        R_runs.append(row)
    R_flat.append(dict(station=st, pasos_observados=nobs,
                       **{f'planos_ocultos_{c}': v for c, v in flat.items()},
                       **{f'pct_planos_ocultos_{c}': round(100 * v / max(nobs, 1), 3) for c, v in flat.items()}))
    for (Lc, per_name), r in win.items():
        n = max(r['n'], 1)
        R_win.append(dict(station=st, contexto=Lc, periodo=per_name, n_ventanas=r['n'],
                          pct_ctx_limpio=round(100 * r['ctx_limpio'] / n, 2),
                          pct_todo_limpio=round(100 * r['todo_limpio'] / n, 2),
                          pct_hor_con_relleno=round(100 * r['hor_con_relleno'] / n, 2),
                          pct_hor_entero_relleno=round(100 * r['hor_entero'] / n, 3),
                          pct_medio_relleno_ctx=round(100 * r['frac_ctx'] / n, 3),
                          pct_targets_rellenados=round(100 * r['frac_hor'] / n, 3),
                          _n=r['n'], _todo_limpio=r['todo_limpio'], _ctx_limpio=r['ctx_limpio'],
                          _hor_relleno=r['hor_con_relleno'], _frac_hor=r['frac_hor']))
    for (Lc, T, per_name), r in pol.items():
        R_pol.append(dict(station=st, contexto=Lc, corte_T=T, periodo=per_name, n_ventanas=r['n'],
                          n_limpias=r['todo_limpio'], frac_hor=r['frac_hor']))
    print(f'{st}: {len(fs)} chunks, {sum(nsteps.values()):,} pasos, '
          f'{100 * sum(nfill.values()) / max(sum(nsteps.values()), 1):.2f} % rellenado ({time.time() - t0:.0f}s)', flush=True)

RR = pd.DataFrame(R_runs); W = pd.DataFrame(R_win); P = pd.DataFrame(R_pol); F = pd.DataFrame(R_flat)
RR.to_csv(os.path.join(OUT, 'rachas.csv'), index=False)
W.drop(columns=[c for c in W.columns if c.startswith('_')]).to_csv(os.path.join(OUT, 'ventanas.csv'), index=False)
F.to_csv(os.path.join(OUT, 'ocultas.csv'), index=False)

# 4. políticas (entrenamiento = MILL+JICA+GRAH, periodo train; y las 21 estaciones, todos los periodos)
def politicas(Wsub, Psub, etiqueta):
    filas = []
    for Lc in args.contexts:
        w = Wsub[Wsub.contexto == Lc]
        n = w['_n'].sum()
        if n == 0:
            continue
        base = dict(grupo=etiqueta, contexto=Lc, n_ventanas_actual=int(n))
        filas.append(dict(base, politica='actual (pérdida puntúa rellenados)', ventanas_utiles=int(n),
                          pct_vs_actual=100.0, pct_targets_rellenados=round(100 * w['_frac_hor'].sum() / n, 3)))
        filas.append(dict(base, politica='enmascarar la pérdida', ventanas_utiles=int(n), pct_vs_actual=100.0,
                          pct_targets_rellenados=0.0))
        k = int(n - w['_hor_relleno'].sum())
        filas.append(dict(base, politica='descartar si el horizonte tiene relleno', ventanas_utiles=k,
                          pct_vs_actual=round(100 * k / n, 2), pct_targets_rellenados=0.0))
        k = int(w['_todo_limpio'].sum())
        filas.append(dict(base, politica='descartar si contexto u horizonte tienen relleno', ventanas_utiles=k,
                          pct_vs_actual=round(100 * k / n, 2), pct_targets_rellenados=0.0))
        for T in args.cut_thresholds:
            q = Psub[(Psub.contexto == Lc) & (Psub.corte_T == T)]
            k = int(q['n_ventanas'].sum())
            filas.append(dict(base, politica=f'cortar en rachas > {T} pasos ({T / 4:g} h)', ventanas_utiles=k,
                              pct_vs_actual=round(100 * k / n, 2),
                              pct_targets_rellenados=round(100 * q['frac_hor'].sum() / max(k, 1), 3)))
    return filas


Wt = W[W.station.isin(L.ST_TRAIN) & (W.periodo == 'train')]
Pt = P[P.station.isin(L.ST_TRAIN) & (P.periodo == 'train')]
POL = pd.DataFrame(politicas(Wt, Pt, 'entrenamiento (MILL+JICA+GRAH, <=2022)') + politicas(W, P, f'todas ({len(STS)} estaciones, todos los años)'))
POL.to_csv(os.path.join(OUT, 'politicas.csv'), index=False)

md = ['# Fase 0, bloque 1: auditoría de huecos (TFT_Chunks_Ready)\n',
      f'{len(STS)} estaciones. Rachas = tramos con is_missing = 1 (forward-fill de huecos de 3 h a 1 semana). '
      'Los huecos <= 3 h se interpolaron con spline y no están marcados.\n',
      '## Pasos rellenados y rachas (todos los años)\n',
      L.tabla_md(RR[RR.periodo == 'todo'][['station', 'pasos', 'pct_rellenado', 'n_rachas', 'mediana', 'p90', 'maxima',
                                         'pct_pasos_en_rachas_ge_96', 'pct_pasos_en_rachas_ge_288', 'n_<=12', 'n_=672', 'n_>672']].round(2)) + '\n',
      'Coherencia: `n_<=12` debería ser 0 (huecos cortos con spline) y `n_>672` debería ser 0 (corte a 1 semana).\n',
      '## Pasos rellenados por periodo (5 estaciones del proyecto)\n',
      L.tabla_md(RR[RR.station.isin(L.ST5) & (RR.periodo != 'todo')].pivot(index='station', columns='periodo', values='pct_rellenado').reset_index()) + '\n',
      '## Ventanas limpias por contexto (5 estaciones, periodo de entrenamiento y de prueba)\n',
      L.tabla_md(W[W.station.isin(L.ST5) & W.periodo.isin(['train', 'test'])]
                 [['station', 'periodo', 'contexto', 'n_ventanas', 'pct_ctx_limpio', 'pct_todo_limpio',
                   'pct_hor_con_relleno', 'pct_hor_entero_relleno', 'pct_medio_relleno_ctx']]
                 .sort_values(['periodo', 'station', 'contexto'], ascending=[False, True, False])) + '\n',
      '## Coste de cada política de huecos\n',
      'ventanas_utiles = ventanas de entrenamiento disponibles; pct_vs_actual = respecto de hoy; '
      'pct_targets_rellenados = porcentaje de pasos del horizonte que siguen siendo relleno.\n',
      L.tabla_md(POL) + '\n',
      f'## Rachas planas ocultas (is_missing = 0 y valor constante >= {args.flat_min} pasos)\n',
      L.tabla_md(F[F.station.isin(L.ST5)][['station', 'pasos_observados'] + [c for c in F.columns if c.startswith('pct_')]]) + '\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
