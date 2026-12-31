"""
ic_rmse_lift_v5.py (X2, 22-nov): IC corregido de la habilidad en RMSE estilo LIFT.

RMSE_LIFT = media sobre ventanas del RMSE de cada ventana de pronóstico (como la Tabla 3 de LIFT). El bootstrap de
predict_v5.py remuestrea DÍAS de filas, y una ventana de 24 h cruza dos días: en cada réplica las ventanas quedan partidas y el
IC sale sesgado (hay casos en que no contiene la estimación). Aquí se precalcula el RMSE por ventana del TFT y de IRI sobre las
mismas filas y se remuestrean VENTANAS ENTERAS agrupadas por el día de su origen (bloques de 1 día de origen). No hace falta
volver a predecir: lee eval/<modelo>/predicciones.parquet y reescribe la columna IC_RMSE_LIFT de habilidad_iri.csv (la vieja
queda en IC_RMSE_LIFT_dias_de_filas). También recalcula habilidad_RMSE_LIFT_% como control (debe coincidir).
Uso: python inference/scripts/ic_rmse_lift_v5.py --modelos TFT_v5_Helio_H96_hmF2 TFT_v5_Helio_LST_H96_hmF2 TFT_v5_Helio_LST_H96_foF2
"""
import os, argparse, time
import numpy as np, pandas as pd

p = argparse.ArgumentParser()
p.add_argument('--modelos', nargs='+', required=True)
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--seed', type=int, default=11)
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
EV = os.path.join('inference', 'results_v5', 'eval'); rng = np.random.default_rng(args.seed); t0 = time.time()


def rmse_ventana(g, col):
    e2 = (g[col] - g.y) ** 2
    return e2.groupby(g.ventana.to_numpy()).mean() ** 0.5


for m in args.modelos:
    D = pd.read_parquet(os.path.join(EV, m, 'predicciones.parquet'))
    D = D[D.obs & D.IRI.notna()].copy()
    D['dia_origen'] = pd.to_datetime(D.origin).dt.normalize()
    H = pd.read_csv(os.path.join(EV, m, 'habilidad_iri.csv'))
    if 'IC_RMSE_LIFT_dias_de_filas' not in H:
        H['IC_RMSE_LIFT_dias_de_filas'] = H['IC_RMSE_LIFT']
    nuevos, ctrl = [], []
    for r in H.itertuples():
        g = D[D.set == r.set]
        if r.grupo != 'todas':
            g = g[g.grupo == r.grupo]
        if r.station != 'todas':
            g = g[g.station == r.station]
        if r.actividad != 'todas':
            g = g[g.actividad == r.actividad]
        if r.regimen != 'todos':
            g = g[g.regimen == r.regimen]
        rt, ri = rmse_ventana(g, 'q50'), rmse_ventana(g, 'IRI')
        W = pd.DataFrame({'rt': rt, 'ri': ri})
        W['dia'] = W.index.map(lambda v: pd.Timestamp(v.split('|')[1]).normalize())
        S = W.groupby('dia')[['rt', 'ri']].agg(['sum', 'size'])
        a, b, nw = S[('rt', 'sum')].to_numpy(), S[('ri', 'sum')].to_numpy(), S[('rt', 'size')].to_numpy()
        h0 = 100 * (1 - a.sum() / b.sum())
        if len(a) > 1:
            I = rng.integers(0, len(a), (args.n_boot, len(a)))
            bs = 100 * (1 - a[I].sum(1) / b[I].sum(1))
            nuevos.append(f'[{np.percentile(bs, 2.5):.1f}, {np.percentile(bs, 97.5):.1f}]')
        else:
            nuevos.append('')
        ctrl.append(round(h0, 2))
    H['IC_RMSE_LIFT'] = nuevos; H['habilidad_RMSE_LIFT_%_control'] = ctrl; H['n_ventanas'] = [None] * len(H)
    H.to_csv(os.path.join(EV, m, 'habilidad_iri.csv'), index=False)
    x = H[(H.station == 'todas') & (H.actividad == 'todas') & (H.regimen == 'todos')]
    print(f'== {m} ({time.time() - t0:.0f}s)')
    print(x[['set', 'grupo', 'habilidad_RMSE_LIFT_%', 'habilidad_RMSE_LIFT_%_control', 'IC_RMSE_LIFT_dias_de_filas', 'IC_RMSE_LIFT']].to_string(index=False))
print('[DONE]')
