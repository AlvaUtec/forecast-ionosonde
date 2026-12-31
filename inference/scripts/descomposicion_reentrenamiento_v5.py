"""
descomposicion_reentrenamiento_v5.py (E1, 22-nov): descomposición de la predictibilidad por REENTRENAMIENTO con Ridge y LightGBM.

Pregunta: ¿cuánta precisión se pierde cuando el modelo no tiene un grupo de entradas y se vuelve a entrenar sin él? Es la
descomposición a nivel de información (no depende del barajado ni del TFT). Lee las corridas de baselines_ml_v5.py hechas con
--sin <grupo> / --solo <grupo> (carpetas baselines_ml/<T>_helio_sin_<grupo>/ y _solo_<grupo>/) y las compara con el modelo
completo (<T>_helio/) sobre las mismas filas (solo observados), por conjunto, grupo de estaciones y estación, y por régimen
(todos / tormenta, Kp >= 5 en el instante pronosticado). Cambio porcentual del MAE respecto del modelo completo con IC 95 %
por bootstrap de días. Incluye como referencia el TFT Helio, la persistencia diurna e IRI sobre las mismas filas.
Salida: results_v5/tablas/descomposicion_reentrenamiento.csv y .md
Uso: python inference/scripts/descomposicion_reentrenamiento_v5.py [--targets hmF2 foF2 hF2] [--n_boot 500]
"""
import os, sys, glob, argparse, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--targets', nargs='*', default=['hmF2', 'foF2', 'hF2'])
p.add_argument('--n_boot', type=int, default=500)
p.add_argument('--seed', type=int, default=5)
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
BM = os.path.join('inference', 'results_v5', 'baselines_ml'); TAB = os.path.join('inference', 'results_v5', 'tablas'); os.makedirs(TAB, exist_ok=True)
rng = np.random.default_rng(args.seed); t0 = time.time()
K = ['station', 'origin', 'time']
rows = []
for T in args.targets:
    f0 = os.path.join(BM, f'{T}_helio', 'predicciones.parquet')
    if not os.path.exists(f0):
        continue
    F = pd.read_parquet(f0); F = F[F.obs]
    refs = ['q50', 'PersDiurna'] + (['IRI'] if 'IRI' in F else [])
    F = F.dropna(subset=['PersDiurna'] + (['IRI'] if 'IRI' in F else []))
    variantes = sorted(d for d in glob.glob(os.path.join(BM, f'{T}_helio_sin_*')) + glob.glob(os.path.join(BM, f'{T}_helio_solo_*'))
                       if os.path.exists(os.path.join(d, 'predicciones.parquet')))
    for d in [None] + variantes:
        if d is None:
            M = F.copy(); M['gbm_v'] = M.gbm_q50; M['ridge_v'] = M.ridge_q50; etiqueta = 'completo'
        else:
            etiqueta = os.path.basename(d).replace(f'{T}_helio_', '')
            V = pd.read_parquet(os.path.join(d, 'predicciones.parquet'), columns=K + ['gbm_q50', 'ridge_q50'])
            M = F.merge(V.rename(columns={'gbm_q50': 'gbm_v', 'ridge_q50': 'ridge_v'}), on=K, how='inner')
        for c in ['gbm_v', 'ridge_v', 'gbm_q50', 'ridge_q50'] + refs:
            M['e_' + c] = (M.y - M[c]).abs()
        ambitos = [((s, g, 'todas'), x) for (s, g), x in M.groupby(['set', 'grupo'])] + [((s, g, st), x) for (s, g, st), x in M.groupby(['set', 'grupo', 'station'])]
        for (s, g, st), x0 in ambitos:
            for reg in ['todos', 'tormenta']:
                x = x0 if reg == 'todos' else x0[x0.regimen == reg]
                if len(x) < 100:
                    continue
                D = x.groupby('dia')[['e_gbm_v', 'e_ridge_v', 'e_gbm_q50', 'e_ridge_q50'] + ['e_' + r for r in refs]].sum()
                I = rng.integers(0, len(D), (args.n_boot, len(D)))
                for mod, cv, cf in [('LightGBM', 'e_gbm_v', 'e_gbm_q50'), ('Ridge', 'e_ridge_v', 'e_ridge_q50')]:
                    a, b = D[cv].to_numpy(), D[cf].to_numpy()
                    bs = 100 * (a[I].sum(1) / b[I].sum(1) - 1)
                    rows.append(dict(target=T, variante=etiqueta, modelo=mod, set=s, grupo=g, station=st, regimen=reg, n=len(x), n_dias=len(D),
                                     MAE=x[cv].mean(), MAE_completo=x[cf].mean(), cambio_pct=100 * (a.sum() / b.sum() - 1),
                                     cambio_lo=np.percentile(bs, 2.5), cambio_hi=np.percentile(bs, 97.5),
                                     MAE_TFT=x.e_q50.mean(), MAE_PersDiurna=x.e_PersDiurna.mean(), MAE_IRI=x.e_IRI.mean() if 'e_IRI' in x else np.nan))
        print(f'  {T} {etiqueta} ({time.time() - t0:.0f}s)', flush=True)
R = pd.DataFrame(rows); R.to_csv(os.path.join(TAB, 'descomposicion_reentrenamiento.csv'), index=False)
md = ['# Descomposición por reentrenamiento (E1)\n', __doc__, '## Estaciones de entrenamiento y zero-shot, régimen todos, bloques y 2024 a 2025\n']
for T in R.target.unique():
    x = R[(R.target == T) & (R.station == 'todas') & (R.regimen == 'todos')]
    md += [f'### {T}\n', DV.tabla_md(x[['variante', 'modelo', 'set', 'grupo', 'n', 'MAE', 'MAE_completo', 'cambio_pct', 'cambio_lo', 'cambio_hi', 'MAE_TFT', 'MAE_PersDiurna', 'MAE_IRI']], 2) + '\n']
    xt = R[(R.target == T) & (R.station == 'todas') & (R.regimen == 'tormenta') & (R.grupo == 'Entrenamiento')]
    md += [f'### {T}, tormenta, estaciones de entrenamiento\n', DV.tabla_md(xt[['variante', 'modelo', 'set', 'n', 'MAE', 'MAE_completo', 'cambio_pct', 'cambio_lo', 'cambio_hi']], 2) + '\n']
open(os.path.join(TAB, 'descomposicion_reentrenamiento.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {len(R)} filas ({time.time() - t0:.0f}s)')
