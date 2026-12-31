"""A3 (20-nov): ¿qué es la "geografía" del Shapley? Helio (hora UT) contra LST (hora solar local), hmF2 y foF2, sobre las
ablaciones existentes. Dos lecturas, porque en el modelo LST la ablación baraja lst_sin/lst_cos JUNTO con las estáticas
dentro del grupo "geografia" (ablacion_v5.py: las covariables futuras van con geografía):
  1. Shapley por grupo (shapley_mae.csv): fracción de geografía, historia y resto, con IC. En LST "geografia" = coordenadas + reloj.
  2. Barajado de una sola variable (por_variable.csv): coordenadas solas (estaticas: se cambian por las de otra estación de
     entrenamiento), reloj solo (lst_sin, lst_cos) y cosSZA. Es la comparación limpia de "cuánto dependen las coordenadas"
     cuando el reloj está explícito frente a cuando el modelo tiene que deducirlo de ellas.
Salida: results_v5/tablas/geografia_helio_vs_lst.csv y geografia_helio_vs_lst.md
"""
import argparse, os
import numpy as np, pandas as pd

p = argparse.ArgumentParser()
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
AB = os.path.join('inference', 'results_v5', 'ablacion'); TAB = os.path.join('inference', 'results_v5', 'tablas')
MOD = {'hmF2': ['TFT_v5_Helio_hmF2', 'TFT_v5_Helio_SZA_hmF2', 'TFT_v5_Helio_LST_hmF2'],
       'foF2': ['TFT_v5_Helio_foF2', 'TFT_v5_Helio_SZA_foF2', 'TFT_v5_Helio_LST_foF2']}
rows = []
for T, ms in MOD.items():
    for m in ms:
        if not os.path.exists(os.path.join(AB, m, 'shapley_mae.csv')):
            continue
        reloj = 'LST' if '_LST_' in m else ('SZA' if '_SZA_' in m else 'UT')
        S = pd.read_csv(os.path.join(AB, m, 'shapley_mae.csv')); V = pd.read_csv(os.path.join(AB, m, 'por_variable.csv'))
        S = S[(S.station == 'todas') & (S.actividad == 'todas') & (S.horizonte == 'todos')]
        V = V[(V.station == 'todas') & (V.actividad == 'todas')]
        for (fu, gr), s in S.groupby(['fuente', 'grupo']):
            s = s.set_index('grupo_entrada'); tot = s.aporte.sum()
            r = dict(target=T, modelo=m, reloj=reloj, fuente=fu, grupo_est=gr, MAE_completo=s.error_modelo_completo.iloc[0],
                     MAE_todo_barajado=s.error_todo_barajado.iloc[0], total_shapley=tot)
            for g in ['geografia', 'historia']:
                r[f'shap_{g}_pct'] = s.loc[g, 'pct_del_total']; r[f'shap_{g}_km'] = s.loc[g, 'aporte']
                r[f'shap_{g}_se'] = s.loc[g, 'se_permutacion']
                r[f'shap_{g}_pct_lo'] = 100 * s.loc[g, 'ic_lo'] / tot; r[f'shap_{g}_pct_hi'] = 100 * s.loc[g, 'ic_hi'] / tot
            r['shap_resto_pct'] = 100 - r['shap_geografia_pct'] - r['shap_historia_pct']
            v = V[(V.fuente == fu) & (V.grupo == gr)].set_index('variable')
            for var in ['estaticas', 'lst_sin', 'lst_cos', 'cosSZA', 'historia']:
                if var in v.index:
                    r[f'solo_{var}_pct'] = v.loc[var, 'delta_MAE_pct']
                    r[f'solo_{var}_se_pct'] = 100 * v.loc[var, 'se_permutacion'] / v.loc[var, 'MAE_completo']
            r['nota'] = ('geografia = coordenadas + reloj local (lst barajado con las estaticas)' if reloj == 'LST' else
                         'geografia = coordenadas + cosSZA' if reloj == 'SZA' else 'geografia = coordenadas; la hora UT viene de los codificadores y no se baraja')
            rows.append(r)
D = pd.DataFrame(rows)
# diferencias LST − UT y SZA − UT por target, fuente y grupo
dif = []
for (T, fu, gr), g in D.groupby(['target', 'fuente', 'grupo_est']):
    g = g.set_index('reloj')
    if 'UT' not in g.index:
        continue
    for rl in ['SZA', 'LST']:
        if rl in g.index:
            a, b = g.loc[rl], g.loc['UT']
            d = dict(target=T, fuente=fu, grupo_est=gr, comparacion=f'{rl} menos UT',
                     d_shap_geografia_pct=a.shap_geografia_pct - b.shap_geografia_pct,
                     d_shap_geografia_km=a.shap_geografia_km - b.shap_geografia_km,
                     d_shap_geografia_km_se=np.sqrt(a.shap_geografia_se ** 2 + b.shap_geografia_se ** 2),
                     d_shap_historia_pct=a.shap_historia_pct - b.shap_historia_pct,
                     d_solo_estaticas_pct=a.get('solo_estaticas_pct', np.nan) - b.get('solo_estaticas_pct', np.nan),
                     d_solo_estaticas_se=np.sqrt(a.get('solo_estaticas_se_pct', np.nan) ** 2 + b.get('solo_estaticas_se_pct', np.nan) ** 2),
                     d_MAE_completo=a.MAE_completo - b.MAE_completo)
            dif.append(d)
Df = pd.DataFrame(dif)
D.to_csv(os.path.join(TAB, 'geografia_helio_vs_lst.csv'), index=False)
Df.to_csv(os.path.join(TAB, 'geografia_helio_vs_lst_diferencias.csv'), index=False)


def tabla_md(d, nd=1):
    d = d.copy()
    for c in d.columns:
        if d[c].dtype.kind == 'f':
            d[c] = d[c].round(nd)
    return '| ' + ' | '.join(map(str, d.columns)) + ' |\n|' + '---|' * len(d.columns) + '\n' + \
        '\n'.join('| ' + ' | '.join(map(str, r)) + ' |' for r in d.itertuples(index=False)) + '\n'


md = ['# Geografía del Shapley: UT contra SZA contra LST (A3)\n', __doc__,
      '## Shapley por grupo (% del total) y barajado de una sola variable (% del MAE del modelo completo)\n',
      tabla_md(D[['target', 'reloj', 'fuente', 'grupo_est', 'MAE_completo', 'shap_geografia_pct', 'shap_geografia_pct_lo', 'shap_geografia_pct_hi',
                  'shap_historia_pct', 'shap_resto_pct', 'solo_estaticas_pct', 'solo_estaticas_se_pct', 'solo_lst_sin_pct', 'solo_lst_cos_pct', 'solo_cosSZA_pct', 'solo_historia_pct']]),
      '## Diferencias respecto del modelo con hora UT\n', tabla_md(Df)]
open(os.path.join(TAB, 'geografia_helio_vs_lst.md'), 'w').write('\n'.join(md))
print(tabla_md(D[D.fuente == 'ambas'][['target', 'reloj', 'grupo_est', 'MAE_completo', 'shap_geografia_pct', 'shap_historia_pct', 'solo_estaticas_pct', 'solo_lst_sin_pct', 'solo_lst_cos_pct', 'solo_cosSZA_pct']]))
print(tabla_md(Df[Df.fuente == 'ambas']))
