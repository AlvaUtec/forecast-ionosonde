"""
lift_por_banda_v5.py (22-nov): comparación con LIFT por banda de latitud geomagnética, solo inferencia existente.

LIFT (Alford-Lago et al., arXiv 2502.15093v2, Tabla 4) estratifica su conjunto de prueba (estaciones enteras retenidas,
2000 a 2022) por latitud geomagnética: baja |lat| 0 a 20°, media 20 a 60°, alta 60 a 90°, y reporta la media sobre
pronósticos de 24 h del RMSE de cada pronóstico (RMSE "estilo LIFT"): hmF2 19.687 km (media), 26.466 (baja), 16.267 (alta),
21.810 (todo); foF2 0.528 / 0.760 / 0.319 / 0.600 MHz; PyIRI 33.241 km y 1.341 MHz en todo el conjunto.
Aquí: los modelos de 24 h con hora solar local, evaluados en las 18 estaciones no vistas (eval/<modelo>_zs18, set test =
bloques 2000 a 2023), agrupados por |latitud QD| (datos_v5.COORD) con los mismos umbrales. Por banda: RMSE_LIFT del TFT y
de nuestra IRI (PyIRI, hmF2 por BSE-1979, la única opción que trae PyIRI 0.1.7; LIFT dice usar SHU2015), habilidad
100·(1 − TFT/IRI) con IC 95 % por bootstrap de ventanas enteras agrupadas por el día de origen (como X2), PICP80 por ventana,
número de ventanas y de estaciones. También las estaciones de entrenamiento y el zero-shot completo.
Salida: results_v5/tablas/lift_por_banda.csv y .md
Uso: python inference/scripts/lift_por_banda_v5.py [--modelos TFT_v5_Helio_LST_H96_hmF2_zs18 TFT_v5_Helio_LST_H96_foF2_zs18]
"""
import os, sys, argparse, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--modelos', nargs='*', default=['TFT_v5_Helio_LST_H96_hmF2_zs18', 'TFT_v5_Helio_LST_H96_foF2_zs18'])
p.add_argument('--set', default='test')
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--seed', type=int, default=13)
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
EV = os.path.join('inference', 'results_v5', 'eval'); TAB = os.path.join('inference', 'results_v5', 'tablas')
rng = np.random.default_rng(args.seed); t0 = time.time()
LIFT = {'hmF2': dict(todo=21.810, baja=26.466, media=19.687, alta=16.267, iri=33.241),
        'foF2': dict(todo=0.600, baja=0.760, media=0.528, alta=0.319, iri=1.341)}


def banda(st):
    q = abs(DV.COORD[st][2])
    return 'baja' if q < 20 else ('media' if q < 60 else 'alta')


rows = []
for m in args.modelos:
    T = 'foF2' if '_foF2' in m else 'hmF2'
    D = pd.read_parquet(os.path.join(EV, m, 'predicciones.parquet'))
    D = D[(D.set == args.set) & D.obs & D.IRI.notna()].copy()
    D['banda'] = D.station.map(banda); D['qd'] = D.station.map(lambda s: DV.COORD[s][2])
    e_t = (D.q50 - D.y) ** 2; e_i = (D.IRI - D.y) ** 2; dentro = ((D.y >= D.q10) & (D.y <= D.q90)).astype(float)
    W = pd.DataFrame({'rt': e_t.groupby(D.ventana).mean() ** 0.5, 'ri': e_i.groupby(D.ventana).mean() ** 0.5,
                      'picp': dentro.groupby(D.ventana).mean(), 'n': e_t.groupby(D.ventana).size()})
    W['station'] = W.index.map(lambda v: v.split('|')[0]); W['dia'] = W.index.map(lambda v: pd.Timestamp(v.split('|')[1]).normalize())
    W['grupo'] = D.groupby('ventana').grupo.first().reindex(W.index); W['banda'] = W.station.map(banda)
    ambitos = [('Zero-shot, todas', W[W.grupo == 'Zero-shot'])] + [(f'Zero-shot, {b}', W[(W.grupo == 'Zero-shot') & (W.banda == b)]) for b in ['baja', 'media', 'alta']] \
        + [('Entrenamiento', W[W.grupo == 'Entrenamiento'])] + [(f'Zero-shot, {st}', W[(W.grupo == 'Zero-shot') & (W.station == st)]) for st in sorted(W[W.grupo == 'Zero-shot'].station.unique())]
    for nombre, X in ambitos:
        if len(X) < 10:
            continue
        S = X.groupby('dia')[['rt', 'ri']].sum(); a, b = S.rt.to_numpy(), S.ri.to_numpy()
        I = rng.integers(0, len(a), (args.n_boot, len(a))); bs = 100 * (1 - a[I].sum(1) / b[I].sum(1))
        clave = nombre.split(', ')[-1]
        rows.append(dict(modelo=m, target=T, set=args.set, ambito=nombre, n_ventanas=len(X), n_estaciones=X.station.nunique(),
                         estaciones=' '.join(sorted(X.station.unique())) if X.station.nunique() <= 6 else '', qd_min=round(X.station.map(lambda s: DV.COORD[s][2]).min(), 1),
                         qd_max=round(X.station.map(lambda s: DV.COORD[s][2]).max(), 1),
                         RMSE_LIFT_TFT=X.rt.mean(), RMSE_LIFT_IRI=X.ri.mean(), habilidad_pct=100 * (1 - X.rt.mean() / X.ri.mean()),
                         hab_lo=np.percentile(bs, 2.5), hab_hi=np.percentile(bs, 97.5), PICP80_por_ventana=100 * X.picp.mean(),
                         LIFT_RMSE=LIFT[T].get(clave if clave in ('baja', 'media', 'alta') else ('todo' if nombre == 'Zero-shot, todas' else ''), np.nan),
                         LIFT_IRI_todo=LIFT[T]['iri'], LIFT_habilidad_todo_pct=100 * (1 - LIFT[T]['todo'] / LIFT[T]['iri'])))
    print(f'  {m} ({time.time() - t0:.0f}s)', flush=True)
R = pd.DataFrame(rows); R.to_csv(os.path.join(TAB, 'lift_por_banda.csv'), index=False)
md = ['# Comparación con LIFT por banda de latitud geomagnética (modelos de 24 h con hora solar local, 18 estaciones no vistas)\n', __doc__,
      '## Por banda\n', DV.tabla_md(R[~R.ambito.str.contains('Zero-shot, [A-Z]{4}', regex=True)]
                                     [['modelo', 'ambito', 'n_ventanas', 'n_estaciones', 'qd_min', 'qd_max', 'RMSE_LIFT_TFT', 'RMSE_LIFT_IRI', 'habilidad_pct', 'hab_lo', 'hab_hi', 'PICP80_por_ventana', 'LIFT_RMSE']], 2) + '\n',
      '## Por estación (zero-shot)\n', DV.tabla_md(R[R.ambito.str.contains('Zero-shot, [A-Z]{4}', regex=True)]
                                                   [['modelo', 'ambito', 'n_ventanas', 'qd_min', 'RMSE_LIFT_TFT', 'RMSE_LIFT_IRI', 'habilidad_pct', 'hab_lo', 'hab_hi', 'PICP80_por_ventana']], 2) + '\n']
open(os.path.join(TAB, 'lift_por_banda.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(R[~R.ambito.str.contains('Zero-shot, [A-Z]{4}', regex=True)][['modelo', 'ambito', 'n_ventanas', 'n_estaciones', 'RMSE_LIFT_TFT', 'RMSE_LIFT_IRI', 'habilidad_pct', 'hab_lo', 'hab_hi', 'PICP80_por_ventana', 'LIFT_RMSE']].round(2).to_string(index=False))
print('[DONE]')
