"""
fase0_striping.py — cierre de la Fase 0, punto 1: diseño de la partición por bloques (striping) con prueba de fuga.
Solo CPU, solo lectura.

Diseño evaluado:
  - Bloques de CALENDARIO globales de B días (los mismos para todas las estaciones: Kp, F10.7 y las tormentas son
    globales, así que un día de test en una estación no puede ser día de entrenamiento en otra) entre 2000-01-01 y
    --stripe_end (2023-12-31). 2024–2025 queda aparte como "test_futuro" (comparable con v4 y con E12).
  - Actividad solar de cada bloque = media de F10.7P (centrada de 81 d); clases baja / moderada / alta por terciles de
    los bloques. Dentro de cada clase, los bloques en orden cronológico se reparten con una secuencia de baja
    discrepancia (razón áurea) en proporciones --ratios (train/val/test), de modo que los tres conjuntos tengan las
    tres clases y queden repartidos a lo largo del registro.
  - Purga y embargo: una ventana (contexto L + horizonte H) solo pertenece a un conjunto si TODO su tramo cae en
    bloques de ese conjunto y dentro de un chunk; además, los pasos de entrenamiento a menos de E = L + H + margen de
    un bloque que no es de entrenamiento se descartan (embargo). El margen sale de la memoria medida en E13 (último
    rezago con |PACF| > 0.05): alturas 5 días (contexto 288), foF2 8 días (contexto 672).
  - Prueba de fuga explícita: para cada ventana de validación y de test (paso 24) se verifica que todo su tramo es del
    mismo conjunto y se mide la distancia mínima a cualquier paso de entrenamiento utilizable; debe ser >= E.
  - Partición actual replicada exactamente (train_tft_v4.py): train = chunks que terminan <= 2022 (los que cruzan
    2022/2023 no aportan entrenamiento), val = la parte 2023 de los chunks que cruzan, test = orígenes en 2024–2025.
Regla fijada de antemano para elegir B (B >= 27 d: una rotación solar, para que bloques contiguos no compartan el ciclo
de 27 d): el mayor número de ventanas de entrenamiento utilizables entre los B que dejan en validación y en test al
menos 5 bloques de cada clase de actividad (mínimo para un bootstrap por bloques dentro de cada clase).

Uso:   python inference/scripts/fase0_striping.py [--configs 288:5 672:8] [--block_days 27 50 81] [--mask_dir ...]
Salida: inference/results_v4/fase0/striping/  (asignacion_B*.csv, ventanas.csv, fuga.csv, composicion.csv, resumen.md)
"""
import os, sys, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--configs', nargs='*', default=['288:5', '672:8'], help='contexto_pasos:margen_dias')
p.add_argument('--block_days', nargs='*', type=int, default=[27, 50, 81, 120])
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--ratios', nargs=3, type=float, default=[0.70, 0.15, 0.15])
p.add_argument('--stripe_start', default='2000-01-01')
p.add_argument('--stripe_end', default='2023-12-31')
p.add_argument('--stations', nargs='*', default=L.ST5)
p.add_argument('--target', default='hmF2', help='para la fracción de horizontes válidos con la máscara')
p.add_argument('--mask_dir', default=None)
p.add_argument('--min_blocks_per_class', type=int, default=5,
               help='bloques por clase de actividad exigidos en val y en test (bootstrap por bloques dentro de cada clase)')
args = p.parse_args()

OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'striping')
os.makedirs(OUT, exist_ok=True)
SUF = f'_{args.target}' + ('_v5' if args.mask_dir else '')   # dos jobs (alturas y foF2) no se pisan
if args.horizon != 24:
    SUF += f'_H{args.horizon}'   # modelo de comparación a 24 h (H = 96)
G = L.load_gfz()
H = args.horizon
S0, S1 = pd.Timestamp(args.stripe_start), pd.Timestamp(args.stripe_end)
t0 = time.time()
PHI = (np.sqrt(5) - 1) / 2
r_tr, r_va, r_te = args.ratios


def asignar(B):
    days = pd.date_range(S0, S1, freq='1D')
    blk = ((days - S0).days // B).to_numpy()
    f = G['F10.7P_c'].reindex(days).interpolate().to_numpy()
    bl = pd.DataFrame({'block': blk, 'f107p': f}).groupby('block')['f107p'].mean().rename('f107p_media').reset_index()
    q = np.nanpercentile(bl['f107p_media'], [100 / 3, 200 / 3])
    bl['actividad'] = np.where(bl.f107p_media < q[0], 'baja', np.where(bl.f107p_media < q[1], 'moderada', 'alta'))
    bl['split'] = ''
    for k, (cls, g) in enumerate(bl.groupby('actividad')):
        u = (np.arange(len(g)) * PHI + k / 3.0) % 1.0
        bl.loc[g.index, 'split'] = np.where(u < r_te, 'test', np.where(u < r_te + r_va, 'val', 'train'))
    bl['inicio'] = S0 + pd.to_timedelta(bl['block'] * B, unit='D')
    bl['fin'] = (bl['inicio'] + pd.Timedelta(days=B) - pd.Timedelta(minutes=15)).clip(upper=S1 + pd.Timedelta(hours=23, minutes=45))
    return bl, q


def etiquetas(bl, B, grid):
    """Etiqueta de cada paso de la rejilla global: train/val/test/test_futuro/fuera."""
    lab = np.full(len(grid), 'fuera', dtype=object)
    d = ((grid.normalize() - S0).days // B).to_numpy()
    m = (grid >= S0) & (grid <= S1 + pd.Timedelta(hours=23, minutes=45))
    mp = dict(zip(bl.block, bl.split))
    lab[m] = [mp[x] for x in d[m]]
    lab[grid >= '2024-01-01'] = 'test_futuro'
    return lab


def dist_a(mask_pos, n):
    """Distancia (en pasos) de cada posición a la posición True más cercana de mask_pos."""
    idx = np.where(mask_pos)[0]
    if len(idx) == 0:
        return np.full(n, np.inf)
    pos = np.arange(n)
    j = np.searchsorted(idx, pos)
    dl = np.where(j > 0, pos - idx[np.clip(j - 1, 0, None)], np.inf)
    dr = np.where(j < len(idx), idx[np.clip(j, None, len(idx) - 1)] - pos, np.inf)
    return np.minimum(dl, dr)


# rejilla global y datos por estación
GRID = pd.date_range(S0, '2025-12-31 23:45', freq='15min')
DATA = {}
for st in args.stations:
    D = L.load_station(st, cols=[args.target, 'is_missing'])
    if D is None:
        continue
    D = D[(D.index >= S0) & (D.index <= GRID[-1])]
    Dt = L.aplicar_mascara_v5(D, args.target, args.mask_dir) if args.mask_dir else D
    if Dt is None:
        Dt = D
    pos = GRID.get_indexer(Dt.index)
    DATA[st] = dict(pos=pos, chunk=Dt['_chunk'].to_numpy(), valid=(Dt['is_missing'].to_numpy() == 0), idx=Dt.index)

rows_w, rows_f, rows_c, rows_cur = [], [], [], []
for cfg in args.configs:
    Lc, marg = int(cfg.split(':')[0]), float(cfg.split(':')[1])
    E = Lc + H + int(marg * 96)
    # partición actual (train_tft_v4.py)
    for st, d in DATA.items():
        idx, ch = d['idx'], d['chunk']
        n_tr = n_va = n_te = 0
        for c in np.unique(ch):
            k = np.where(ch == c)[0]; ti = idx[k]
            if ti[-1] <= L.TRAIN_END:
                n_tr += max(0, len(k) - Lc - H + 1)
            elif ti[0] <= L.TRAIN_END:   # cruza: solo la parte de 2023 va a validación
                nv = int(((ti > L.TRAIN_END) & (ti <= L.VAL_END)).sum())
                n_va += max(0, nv - Lc - H + 1)
            o = np.arange(Lc, len(k) - H + 1)
            n_te += int((ti[o] >= '2024-01-01').sum())
        rows_cur.append(dict(contexto=Lc, station=st, train_actual=n_tr, val_actual=n_va, test_actual=n_te))
    for B in args.block_days:
        bl, q = asignar(B)
        lab = etiquetas(bl, B, GRID)
        nontrain = (lab != 'train') & (lab != 'fuera')
        dnt = dist_a(nontrain, len(GRID))
        train_ok = (lab == 'train') & (dnt >= E)
        # composición de bloques
        comp = bl.groupby(['split', 'actividad']).size().unstack(fill_value=0)
        for sp in comp.index:
            rows_c.append(dict(contexto=Lc, B=B, split=sp, **{f'bloques_{a}': int(comp.loc[sp].get(a, 0)) for a in ('baja', 'moderada', 'alta')},
                               f107p_media=round(bl[bl.split == sp].f107p_media.mean(), 1)))
        if cfg == args.configs[0]:
            bl.to_csv(os.path.join(OUT, f'asignacion_B{B}.csv'), index=False)
        dtr = dist_a(train_ok, len(GRID))
        for st, d in DATA.items():
            pos, ch, valid = d['pos'], d['chunk'], d['valid']
            cnt = {s: 0 for s in ('train', 'val', 'test', 'test_futuro')}
            hv = {s: 0 for s in cnt}
            fuga = {s: [np.inf, 0, 0] for s in ('val', 'test', 'test_futuro')}   # dist mínima, ventanas, violaciones
            for c in np.unique(ch):
                k = np.where(ch == c)[0]
                pk = pos[k]
                if len(k) < Lc + H:
                    continue
                labk = lab[pk]; tok = train_ok[pk]; vk = valid[k].astype(np.int64)
                cm_v = np.concatenate([[0], np.cumsum(vk)])
                for s in cnt:
                    good = tok if s == 'train' else (labk == s)
                    cg = np.concatenate([[0], np.cumsum(good.astype(np.int64))])
                    o = np.arange(Lc, len(k) - H + 1)
                    full = (cg[o + H] - cg[o - Lc]) == (Lc + H)
                    cnt[s] += int(full.sum())
                    hv[s] += int((full & ((cm_v[o + H] - cm_v[o]) == H)).sum())
                    if s != 'train':
                        o24 = o[full][::24]
                        if len(o24):
                            # distancia mínima del tramo [o-L, o+H) a un paso de entrenamiento utilizable
                            dmin = np.array([dtr[pk[a - Lc:a + H]].min() for a in o24])
                            fuga[s][0] = min(fuga[s][0], float(dmin.min()))
                            fuga[s][1] += len(o24)
                            fuga[s][2] += int((dmin < E).sum())
                            # y que todo el tramo sea del mismo conjunto (se exige arriba; se vuelve a contar)
                            mal = np.array([(labk[a - Lc:a + H] != s).any() for a in o24])
                            fuga[s][2] += int(mal.sum())
            rows_w.append(dict(contexto=Lc, margen_d=marg, embargo_pasos=E, B=B, station=st,
                               **{f'n_{s}': v for s, v in cnt.items()},
                               **{f'pct_hor_valido_{s}': round(100 * hv[s] / max(cnt[s], 1), 1) for s in cnt}))
            for s, (dm, nw, nv) in fuga.items():
                rows_f.append(dict(contexto=Lc, B=B, station=st, conjunto=s, ventanas_revisadas=nw,
                                   distancia_min_a_train_pasos=dm, embargo_pasos=E, violaciones=nv))
        print(f'contexto {Lc} B {B}: listo ({time.time() - t0:.0f}s)', flush=True)

W = pd.DataFrame(rows_w); F = pd.DataFrame(rows_f); C = pd.DataFrame(rows_c); CUR = pd.DataFrame(rows_cur)
W.to_csv(os.path.join(OUT, f'ventanas{SUF}.csv'), index=False); F.to_csv(os.path.join(OUT, f'fuga{SUF}.csv'), index=False)
C.to_csv(os.path.join(OUT, f'composicion{SUF}.csv'), index=False); CUR.to_csv(os.path.join(OUT, f'actual{SUF}.csv'), index=False)
tr = W[W.station.isin(L.ST_TRAIN)].groupby(['contexto', 'B'])[['n_train', 'n_val', 'n_test', 'n_test_futuro']].sum().reset_index()
cur = CUR[CUR.station.isin(L.ST_TRAIN)].groupby('contexto')[['train_actual', 'val_actual', 'test_actual']].sum().reset_index()
tr = tr.merge(cur, on='contexto')
tr['train_vs_actual_pct'] = (100 * tr.n_train / tr.train_actual).round(1)
tr['val_vs_actual_x'] = (tr.n_val / tr.val_actual.clip(lower=1)).round(1)
eleg = []
for Lc, g in tr.groupby('contexto'):
    okB = []
    for B in g.B:
        cc = C[(C.contexto == Lc) & (C.B == B) & C.split.isin(['val', 'test'])]
        if len(cc) == 2 and (cc[['bloques_baja', 'bloques_moderada', 'bloques_alta']] >= args.min_blocks_per_class).all().all():
            okB.append(B)
    gg = g[g.B.isin(okB)]
    pick = gg.sort_values('n_train', ascending=False).iloc[0] if len(gg) else None
    eleg.append(f'contexto {Lc}: B = {int(pick.B)} días' if pick is not None else f'contexto {Lc}: ningún B cumple la regla')
viol = int(F['violaciones'].sum())
md = ['# Cierre de Fase 0, punto 1: striping con purga, embargo y prueba de fuga\n',
      f'Bloques de calendario globales {S0.date()} a {S1.date()}; 2024–2025 aparte como test_futuro. Proporciones '
      f'train/val/test {args.ratios}. Embargo E = contexto + horizonte + margen (pasos). Horizonte válido = máscara '
      f'{"corregida" if args.mask_dir else "actual"} de {args.target}.\n',
      f'Terciles de actividad (F10.7P de los bloques, para el último B evaluado): {q[0]:.0f} y {q[1]:.0f} sfu.\n',
      '## Ventanas utilizables, estaciones de entrenamiento (paso 1)\n', L.tabla_md(tr) + '\n',
      '## Composición de bloques por conjunto y actividad\n', L.tabla_md(C) + '\n',
      '## Prueba de fuga (ventanas de val y test, paso 24)\n',
      f'**Violaciones totales: {viol}** (una violación = una ventana con algún paso fuera de su conjunto o a menos de E '
      'pasos de un paso de entrenamiento utilizable).\n',
      L.tabla_md(F.groupby(['contexto', 'B', 'conjunto'])[['ventanas_revisadas', 'violaciones']].sum()
                 .join(F.groupby(['contexto', 'B', 'conjunto'])['distancia_min_a_train_pasos'].min()).reset_index()) + '\n',
      '## Por estación\n', L.tabla_md(W) + '\n',
      f'Regla fijada de antemano (máximo de ventanas de entrenamiento con >= {args.min_blocks_per_class} bloques de cada clase '
      'en val y en test): ' + '; '.join(eleg) + '\n']
open(os.path.join(OUT, f'resumen{SUF}.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(md[-1]); print(f'violaciones de fuga: {viol}')
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
