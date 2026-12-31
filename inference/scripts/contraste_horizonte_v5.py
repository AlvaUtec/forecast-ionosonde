"""
contraste_horizonte_v5.py — prueba de sensibilidad de UNA afirmación: ¿el aporte del grupo de forzantes (Shapley,
MAE) crece con el horizonte? Compara el modelo Helio de 6 h con el Helio de 24 h sobre LAS MISMAS ventanas
(ablacion_v5.py --emparejado en ambos: mismos chunks apto_24h, mismos orígenes y contextos). Lo único que cambia es el
horizonte. No es una segunda descomposición: sale una frase para resultados y esta tabla para el apéndice.

Filas: modelo 6 h en 0-6 h; modelo 24 h en 0-6 h, 6-12 h, 12-24 h y 0-24 h. La fila "24 h en 0-6 h" separa el
efecto del plazo del efecto de entrenar para 24 h. IC 95 % por bootstrap de días PAREADO (los mismos días
remuestreados para los dos modelos), también para las diferencias.
Nota: los dos modelos no se entrenaron con la misma muestra (el de 24 h solo con chunks apto_24h); la evaluación sí es
idéntica.
Uso: python inference/scripts/contraste_horizonte_v5.py --target hmF2
"""
import os, math, argparse
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--target', default='hmF2')
p.add_argument('--grupo', default='forzantes')
p.add_argument('--n_boot', type=int, default=2000)
p.add_argument('--seed', type=int, default=11)
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
R = os.path.join('inference', 'results_v5', 'ablacion')
D = {'6 h': os.path.join(R, f'TFT_v5_Helio_{args.target}_emparejado'), '24 h': os.path.join(R, f'TFT_v5_Helio_H96_{args.target}_emparejado')}
OUT = os.path.join('inference', 'results_v5', 'contraste_horizonte', args.target); os.makedirs(OUT, exist_ok=True)

M = {k: pd.read_csv(os.path.join(d, 'ventanas.csv')) for k, d in D.items()}
Z = {k: np.load(os.path.join(d, 'sumas_por_ventana.npz')) for k, d in D.items()}
assert len(M['6 h']) == len(M['24 h']) and (M['6 h'][['station', 'origin']].values == M['24 h'][['station', 'origin']].values).all(), \
    'las ventanas no coinciden: correr ambos con --emparejado y la misma semilla'
for c in ('coaliciones', 'grupos'):
    assert (Z['6 h'][c] == Z['24 h'][c]).all(), f'{c} distintas entre modelos'
GR = list(Z['6 h']['grupos']); assert args.grupo in GR, f'{args.grupo} no está en {GR}'
CO = [frozenset(c.split('+')) if c else frozenset() for c in Z['6 h']['coaliciones']]
ic = {c: i for i, c in enumerate(CO)}
meta = M['6 h']; n = len(meta)
FILAS = [('6 h', 'todos', '0-6 h'), ('24 h', '0-6 h', '0-6 h'), ('24 h', '6-12 h', '6-12 h'),
         ('24 h', '12-24 h', '12-24 h'), ('24 h', 'todos', '0-24 h')]
S = {}
for mod, b, _ in FILAS:
    bins = list(Z[mod]['bins']); S[(mod, b)] = Z[mod]['sumas'][bins.index(b)].astype(np.float64)   # (coal, 3, n)


def shap(su, w):
    """su (coal, 3, n); w pesos por ventana (bootstrap). Devuelve φ por grupo (MAE), total y error completo."""
    a = su[:, 0] @ w; m = su[:, 2] @ w
    val = {c: a[ic[c]] / m[ic[c]] for c in CO}
    N = len(GR); phi = {}
    for g in GR:
        phi[g] = sum(math.factorial(len(c)) * math.factorial(N - len(c) - 1) / math.factorial(N) * (val[c] - val[c | {g}])
                     for c in CO if g not in c)
    full = val[frozenset(GR)]
    return phi, val[frozenset()] - full, full


rng = np.random.default_rng(args.seed)
dias = meta.dia.to_numpy()
rows, dif = [], []
for fu in ['ambas', 'bloques', 'futuro']:
    mf = np.ones(n, bool) if fu == 'ambas' else (meta.fuente == fu).to_numpy()
    for ge in ['Entrenamiento', 'Zero-shot']:
        mw = mf & (meta.grupo_est == ge).to_numpy()
        if mw.sum() < 20:
            continue
        ud = np.unique(dias[mw]); pos = {d: np.where(mw & (dias == d))[0] for d in ud}
        W = [mw.astype(np.float64)]
        for _ in range(args.n_boot):
            w = np.zeros(n)
            for d in rng.choice(ud, len(ud)):
                w[pos[d]] += 1
            W.append(w)
        res = {}
        for mod, b, et in FILAS:
            out = [shap(S[(mod, b)], w) for w in W]
            res[et if mod == '24 h' else '6h'] = out
            for g in GR:
                ph = np.array([o[0][g] for o in out]); tot = np.array([o[1] for o in out]); pc = 100 * ph / tot
                rows.append(dict(fuente=fu, grupo_est=ge, modelo=mod, plazo=et, grupo_entrada=g, aporte=ph[0],
                                 aporte_lo=np.percentile(ph[1:], 2.5), aporte_hi=np.percentile(ph[1:], 97.5),
                                 pct_del_total=pc[0], pct_lo=np.percentile(pc[1:], 2.5), pct_hi=np.percentile(pc[1:], 97.5),
                                 MAE_completo=out[0][2], ganancia_total=tot[0], n_ventanas=int(mw.sum()), n_dias=len(ud)))
        pct = lambda k: np.array([100 * o[0][args.grupo] / o[1] for o in res[k]])
        for a_, b_, nom in [('0-24 h', '6h', '24 h (0-24 h) menos 6 h (0-6 h): la afirmación'),
                            ('0-6 h', '6h', '24 h (0-6 h) menos 6 h (0-6 h): mismo plazo, otro modelo'),
                            ('0-24 h', '0-6 h', '24 h (0-24 h) menos 24 h (0-6 h): plazo, mismo modelo')]:
            d = pct(a_) - pct(b_)
            dif.append(dict(fuente=fu, grupo_est=ge, contraste=nom, delta_pct=d[0], lo=np.percentile(d[1:], 2.5),
                            hi=np.percentile(d[1:], 97.5)))
T = pd.DataFrame(rows); T.to_csv(os.path.join(OUT, 'contraste.csv'), index=False)
DF = pd.DataFrame(dif); DF.to_csv(os.path.join(OUT, 'diferencias.csv'), index=False)

f = lambda x: f'{x:.1f}'
md = [f'# Contraste de horizonte: aporte de "{args.grupo}", {args.target}\n',
      'Mismas ventanas para los dos modelos (chunks apto_24h, mismos orígenes y contextos); cambia solo el horizonte. '
      'Shapley por grupos sobre MAE; "quitar" = barajar, mide cuánto depende el modelo, no cuánta información hay. '
      f'IC 95 % por bootstrap de días pareado ({args.n_boot}). Los modelos no comparten muestra de entrenamiento '
      '(el de 24 h solo usó chunks apto_24h); la evaluación sí es idéntica.\n']
for (fu, ge), g in T[T.grupo_entrada == args.grupo].groupby(['fuente', 'grupo_est'], sort=False):
    a = g[g.modelo == '6 h'].iloc[0]; b = g[(g.modelo == '24 h') & (g.plazo == '0-24 h')].iloc[0]
    d = DF[(DF.fuente == fu) & (DF.grupo_est == ge)].iloc[0]
    md.append(f'**{fu}, {ge}** ({int(a.n_ventanas)} ventanas, {int(a.n_dias)} días): el aporte de {args.grupo} pasa de '
              f'{f(a.pct_del_total)} % [{f(a.pct_lo)}, {f(a.pct_hi)}] a 6 h a {f(b.pct_del_total)} % [{f(b.pct_lo)}, '
              f'{f(b.pct_hi)}] a 24 h; diferencia {f(d.delta_pct)} puntos [{f(d.lo)}, {f(d.hi)}].\n')
md += ['## Diferencias (puntos porcentuales del total)\n', DV.tabla_md(DF, 2) + '\n',
       f'## {args.grupo} por plazo\n',
       DV.tabla_md(T[T.grupo_entrada == args.grupo].drop(columns='grupo_entrada'), 3) + '\n',
       '## Todos los grupos (apéndice)\n', DV.tabla_md(T, 3) + '\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('\n'.join(md[:8]))
print(f'[DONE] {OUT}')
