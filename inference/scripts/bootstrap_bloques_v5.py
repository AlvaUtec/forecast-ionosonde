"""
bootstrap_bloques_v5.py (pedido del profesor, revisión del 18-nov, pág. 49): sensibilidad de los IC al largo del bloque del
bootstrap. Hoy todos los IC de las tablas usan bloques de 1 día (se remuestrean días enteros, con sus sumas). Aquí se
recalculan las cifras principales con bloques de 1, 3 y 7 días de calendario (un bloque = los días consecutivos que caen en
la misma ventana de B días; se remuestrean bloques enteros), sobre las predicciones existentes, y se reporta si algún IC
cambia de significancia (si incluye o deja de incluir el 0) al alargar el bloque.

Cifras recalculadas (por target, conjunto y grupo de estaciones; régimen todos y tormenta donde aplica):
  - habilidad del TFT frente a IRI y a la persistencia diurna (Base, Helio, SZA, LST; también LST en las 18 estaciones);
  - pareado Helio contra Base (MAE e interval score 80 %), semillas 42, 43 y 44, en todos y en tormenta;
  - pareado hora local (LST) contra Helio y contra SZA, en zero-shot y entrenamiento.
Salida: results_v5/tablas/bootstrap_bloques.csv (una fila por cifra y largo de bloque) y bootstrap_bloques.md.
Uso: python inference/scripts/bootstrap_bloques_v5.py [--bloques 1 3 7] [--n_boot 400]
"""
import os, sys, glob, argparse, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--bloques', nargs='*', type=int, default=[1, 3, 7])
p.add_argument('--n_boot', type=int, default=400)
p.add_argument('--seed', type=int, default=3)
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
EV = os.path.join('inference', 'results_v5', 'eval'); OUT = os.path.join('inference', 'results_v5', 'tablas'); os.makedirs(OUT, exist_ok=True)
t0 = time.time()
MODELOS = sorted(os.path.basename(d) for d in glob.glob(os.path.join(EV, 'TFT_v5_*')) if os.path.exists(os.path.join(d, 'predicciones.parquet')))
K = ['station', 'origin', 'time']


def target_de(m):
    for t in ('foF2', 'hmF2', 'hF2'):
        if f'_{t}' in m:
            return t


def cargar(m, cols=None):
    d = pd.read_parquet(os.path.join(EV, m, 'predicciones.parquet'), columns=cols)
    return d[d.obs] if 'obs' in d else d


def por_bloque(D, B):
    """D: sumas por día (índice = fecha). Suma por bloques de B días de calendario."""
    dias = pd.to_datetime(pd.Index(D.index))
    g = ((dias - dias.min()).days // B)
    return D.groupby(np.asarray(g)).sum()


def razon(Db, num, den, rng):
    a, b = Db[num].to_numpy(), Db[den].to_numpy()
    est = 100 * (1 - a.sum() / b.sum())
    I = rng.integers(0, len(a), (args.n_boot, len(a)))
    bs = 100 * (1 - a[I].sum(1) / b[I].sum(1))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return est, lo, hi


ROWS = []


def fila(cantidad, B, Db, num, den, **meta):
    rng = np.random.default_rng(args.seed)             # misma semilla para cada largo: la diferencia es solo el bloque
    est, lo, hi = razon(Db, num, den, rng)
    ROWS.append(dict(cantidad=cantidad, bloque_dias=B, n_bloques=len(Db), estimacion=est, ic_lo=lo, ic_hi=hi,
                     ancho_ic=hi - lo, significativo=bool(lo > 0 or hi < 0), **meta))


# ── 1. habilidad frente a IRI y persistencia diurna ─────────────────────────
PRINC = [m for m in MODELOS if any(m == f'TFT_v5_{v}_{t}' for v in ('Base', 'Helio', 'Helio_SZA', 'Helio_LST') for t in ('hmF2', 'foF2', 'hF2'))]
ZS18 = [m for m in MODELOS if m.endswith('_zs18') and ('_LST_' in m or m.startswith(('TFT_v5_Base_', 'TFT_v5_Helio_hmF2', 'TFT_v5_Helio_foF2', 'TFT_v5_Helio_hF2')))]
for m in PRINC + ZS18:
    T = target_de(m)
    d = cargar(m, ['station', 'set', 'obs', 'y', 'q50', 'PersDiurna', 'dia', 'grupo'] + (['IRI'] if T != 'hF2' else []))
    refs = ['PersDiurna'] + (['IRI'] if 'IRI' in d else [])
    d = d.dropna(subset=refs)
    for c in ['q50'] + refs:
        d['e_' + c] = (d.y - d[c]).abs()
    for (s, g), x in d.groupby(['set', 'grupo']):
        D = x.groupby('dia')[['e_q50'] + ['e_' + r for r in refs]].sum()
        for B in args.bloques:
            Db = por_bloque(D, B)
            for r in refs:
                fila(f'habilidad_vs_{r}_%', B, Db, 'e_q50', 'e_' + r, modelo=m, target=T, set=s, grupo=g, station='todas', regimen='todos', n_dias=len(D))
    print(f'  habilidad {m} ({time.time() - t0:.0f}s)', flush=True)

# ── 2. pareados ──────────────────────────────────────────────────────────────
PARES = []
for t in ('hmF2', 'hF2', 'foF2'):
    PARES += [(f'TFT_v5_Base_{t}', f'TFT_v5_Helio_{t}', 'Helio vs Base'),
              (f'TFT_v5_Helio_{t}', f'TFT_v5_Helio_LST_{t}', 'hora local vs Helio'), (f'TFT_v5_Helio_SZA_{t}', f'TFT_v5_Helio_LST_{t}', 'hora local vs SZA')]
    for s in (43, 44):
        PARES.append((f'TFT_v5_Base_{t}_s{s}', f'TFT_v5_Helio_{t}_s{s}', f'Helio vs Base (semilla {s})'))


def metricas_fila(m):
    d = cargar(m)
    d['ae'] = (d.y - d.q50).abs()
    d['wis'] = (d.q90 - d.q10) + 2 / .2 * ((d.q10 - d.y).clip(lower=0) + (d.y - d.q90).clip(lower=0))
    return d[K + ['set', 'grupo', 'regimen', 'dia', 'ae', 'wis']]


cache = {}
for a, b, nom in PARES:
    if a not in MODELOS or b not in MODELOS:
        continue
    for m in (a, b):
        if m not in cache:
            cache[m] = metricas_fila(m)
    d = cache[a].merge(cache[b][K + ['ae', 'wis']], on=K, suffixes=('_a', '_b'))
    for (s, g), x0 in d.groupby(['set', 'grupo']):
        for reg in ['todos', 'tormenta']:
            x = x0 if reg == 'todos' else x0[x0.regimen == reg]
            if len(x) < 100:
                continue
            D = x.groupby('dia')[['ae_a', 'ae_b', 'wis_a', 'wis_b']].sum()
            for B in args.bloques:
                Db = por_bloque(D, B)
                fila('mejora_MAE_%', B, Db, 'ae_b', 'ae_a', comparacion=nom, modelo=b, modelo_a=a, target=target_de(a), set=s, grupo=g, station='todas', regimen=reg, n_dias=len(D))
                fila('mejora_interval_score_%', B, Db, 'wis_b', 'wis_a', comparacion=nom, modelo=b, modelo_a=a, target=target_de(a), set=s, grupo=g, station='todas', regimen=reg, n_dias=len(D))
    print(f'  pareado {nom} {target_de(a)} ({time.time() - t0:.0f}s)', flush=True)

R = pd.DataFrame(ROWS)
R['comparacion'] = R.get('comparacion', pd.Series(index=R.index, dtype=object)).fillna('')
R['modelo_a'] = R.get('modelo_a', pd.Series(index=R.index, dtype=object)).fillna('')
# cambio respecto del bloque de 1 día
clave = ['cantidad', 'modelo', 'comparacion', 'target', 'set', 'grupo', 'regimen']
b1 = R[R.bloque_dias == min(args.bloques)].set_index(clave)
R['sig_1d'] = [b1.significativo.get(tuple(r[c] for c in clave), np.nan) for _, r in R.iterrows()]
R['ancho_1d'] = [b1.ancho_ic.get(tuple(r[c] for c in clave), np.nan) for _, r in R.iterrows()]
R['cambia_significancia'] = R.significativo != R.sig_1d
R['ancho_relativo_a_1d'] = R.ancho_ic / R.ancho_1d
R.to_csv(os.path.join(OUT, 'bootstrap_bloques.csv'), index=False)

cam = R[(R.bloque_dias != min(args.bloques)) & R.cambia_significancia]
md = ['# Sensibilidad del bootstrap al largo del bloque\n', __doc__,
      f'n_boot = {args.n_boot}; bloques = {args.bloques} días. {len(R)} filas; cifras distintas: {len(b1)}.\n',
      f'## Resumen\n\n- Ancho del IC con bloques de 3 días respecto de 1 día: mediana {R[R.bloque_dias == 3].ancho_relativo_a_1d.median():.2f} '
      f'(rango {R[R.bloque_dias == 3].ancho_relativo_a_1d.min():.2f} a {R[R.bloque_dias == 3].ancho_relativo_a_1d.max():.2f}); con 7 días: '
      f'mediana {R[R.bloque_dias == 7].ancho_relativo_a_1d.median():.2f} (rango {R[R.bloque_dias == 7].ancho_relativo_a_1d.min():.2f} a {R[R.bloque_dias == 7].ancho_relativo_a_1d.max():.2f}).\n'
      f'- Cifras cuyo IC cambia de significancia al alargar el bloque: **{len(cam)}** de {len(R[R.bloque_dias != min(args.bloques)])} (bloque, cifra).\n',
      '## Las que cambian\n', DV.tabla_md(cam[['cantidad', 'comparacion', 'modelo', 'target', 'set', 'grupo', 'regimen', 'bloque_dias', 'estimacion', 'ic_lo', 'ic_hi', 'sig_1d']], 2) if len(cam) else '(ninguna)',
      '\n## Cifras principales por largo de bloque\n']
sel = R[((R.cantidad == 'habilidad_vs_IRI_%') & (R.grupo.isin(['Entrenamiento', 'Zero-shot']))) |
        ((R.comparacion.str.startswith('Helio vs Base')) & (R.grupo == 'Entrenamiento')) |
        ((R.comparacion.str.startswith('hora local')) & (R.grupo == 'Zero-shot') & (R.regimen == 'todos'))]
sel = sel.assign(estimacion=sel.estimacion.round(2))
piv = sel.pivot_table(index=['cantidad', 'comparacion', 'modelo', 'target', 'set', 'grupo', 'regimen', 'estimacion'], columns='bloque_dias',
                      values=['ic_lo', 'ic_hi'], aggfunc='first').reset_index()
piv.columns = ['_'.join(str(c) for c in col if c != '') for col in piv.columns]
md.append(DV.tabla_md(piv, 2))
open(os.path.join(OUT, 'bootstrap_bloques.md'), 'w').write('\n'.join(md))
print(f'[DONE] {len(R)} filas; cambian de significancia: {len(cam)} ({time.time() - t0:.0f}s)')
