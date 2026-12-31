"""
relleno_contexto_v5.py — error según cuánto relleno tiene el contexto (CPU, descriptivo, sobre predicciones existentes).
Las banderas no crean atajo (Shapley ≈ 0, E19); esto mira si los VALORES rellenados (forward-fill causal) estorban.
Para cada ventana evaluada por predict_v5.py se calcula, sobre las 72 h de contexto:
  frac_relleno_target : fracción de pasos del contexto con el target rellenado (fill > 0);
  frac_relleno_otros  : fracción media de relleno de las otras variables ionosféricas de entrada;
  ultimo_relleno      : si el último paso del contexto (el origen) es relleno.
Y se estratifica el MAE (pasos observados del horizonte) del TFT y de la persistencia diurna, más la habilidad del
TFT frente a ella, por estación y agrupado. La persistencia diurna no usa el contexto salvo el día previo, así que
sirve de control de dificultad: si el TFT empeora con el relleno más que ella, el relleno estorba.
Salida: inference/results_v5/relleno_contexto/ (por_ventana.parquet, tabla.csv, resumen.md)
"""
import os, sys, glob, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--modelos', nargs='*', default=['TFT_v5_Base_hmF2', 'TFT_v5_Helio_hmF2', 'TFT_v5_Base_hF2', 'TFT_v5_Helio_hF2',
                                                 'TFT_v5_Base_foF2', 'TFT_v5_Helio_foF2'])
p.add_argument('--context', type=int, default=288)
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
OUT = os.path.join('inference', 'results_v5', 'relleno_contexto'); os.makedirs(OUT, exist_ok=True)
L = args.context; t0 = time.time()
CORTES = [-1e-9, 0, 0.05, 0.15, 0.30, 1.0]
ETIQ = ['0', '0-5 %', '5-15 %', '15-30 %', '> 30 %']
_cache = {}


def fills(st):
    if st not in _cache:
        d = pd.concat([pd.read_parquet(f, columns=[f'fill_{v}' for v in DV.IONO])
                       for f in sorted(glob.glob(os.path.join(args.data_dir, st, '*.parquet')))])
        d.index = pd.DatetimeIndex(d.index).astype('datetime64[ns]')
        _cache[st] = (d[~d.index.duplicated()].sort_index() > 0)
    return _cache[st]


filas, ventanas = [], []
for m in args.modelos:
    f = os.path.join('inference', 'results_v5', 'eval', m, 'predicciones.parquet')
    if not os.path.exists(f):
        print(f'{m}: sin predicciones'); continue
    T = m.split('_')[-1]
    D = pd.read_parquet(f, columns=['station', 'set', 'origin', 'y', 'obs', 'q50', 'PersDiurna', 'grupo'])
    D = D[D.obs & D.PersDiurna.notna()]
    W = []
    for st, g in D.groupby('station'):
        F = fills(st); otras = [v for v in DV.IONO if v != T]
        cs_t = np.concatenate([[0], np.cumsum(F[f'fill_{T}'].to_numpy())])
        cs_o = np.concatenate([[0], np.cumsum(F[[f'fill_{v}' for v in otras]].mean(1).to_numpy())])
        org = pd.DatetimeIndex(g.origin.unique())
        pos = F.index.get_indexer(org)
        ok = pos >= L - 1
        org, pos = org[ok], pos[ok]
        W.append(pd.DataFrame({'station': st, 'origin': org,
                               'frac_relleno_target': (cs_t[pos + 1] - cs_t[pos + 1 - L]) / L,
                               'frac_relleno_otros': (cs_o[pos + 1] - cs_o[pos + 1 - L]) / L,
                               'ultimo_relleno': F[f'fill_{T}'].to_numpy()[pos]}))
    W = pd.concat(W)
    X = D.merge(W, on=['station', 'origin'])
    X['ae_tft'] = (X.y - X.q50).abs(); X['ae_pd'] = (X.y - X.PersDiurna).abs()
    X['bin'] = pd.cut(X.frac_relleno_target, CORTES, labels=ETIQ).astype(str)
    W['modelo'] = m; ventanas.append(W)
    for (gr, st), x0 in list(X.groupby(['grupo', 'station'])) + [((g, 'todas'), v) for g, v in X.groupby('grupo')]:
        for cl, col in [('frac_relleno_target', 'bin'), ('ultimo_relleno', 'ultimo_relleno')]:
            for nv, x in x0.groupby(col):
                filas.append(dict(modelo=m, target=T, grupo=gr, station=st, medida=cl, nivel=str(nv), n=len(x),
                                  n_ventanas=x.origin.nunique(), MAE_TFT=x.ae_tft.mean(), MAE_PersDiurna=x.ae_pd.mean(),
                                  habilidad_vs_PersDiurna=100 * (1 - x.ae_tft.mean() / x.ae_pd.mean())))
    print(f'{m}: {len(X):,} filas ({time.time() - t0:.0f}s)', flush=True)
R = pd.DataFrame(filas)
orden = {e: i for i, e in enumerate(ETIQ + ['0.0', '1.0'])}
R = R.sort_values(['modelo', 'grupo', 'station', 'medida', 'nivel'], key=lambda c: c.map(orden).fillna(c) if c.name == 'nivel' else c)
R.to_csv(os.path.join(OUT, 'tabla.csv'), index=False)
pd.concat(ventanas).to_parquet(os.path.join(OUT, 'por_ventana.parquet'), index=False)
md = ['# Error según el relleno del contexto (v5)\n',
      'Ventanas de predict_v5 (bloques y 2024–2025), MAE en pasos observados del horizonte. `habilidad_vs_PersDiurna` '
      'controla la dificultad: si cae al subir el relleno, los valores rellenados estorban al TFT.\n']
for m in R.modelo.unique():
    x = R[(R.modelo == m) & (R.medida == 'frac_relleno_target') & (R.station == 'todas')]
    md += [f'## {m}\n', DV.tabla_md(x[['grupo', 'nivel', 'n_ventanas', 'MAE_TFT', 'MAE_PersDiurna', 'habilidad_vs_PersDiurna']], 3) + '\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT}')
