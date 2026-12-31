"""
intervalo_semillas_v5.py (E3, 22-nov): consolida las ablaciones por forzante con interval score (ablacion_v5 --solo_intervalo) de
las semillas 42, 43 y 44 en una tabla con columna `semilla`, para responder si "Kp lleva la mejora del intervalo en tormenta" se
sostiene entre semillas o si alguna usa Dst. Lee results_v5/ablacion/TFT_v5_Helio_<T>[_s43|_s44]_intervalo/por_variable_intervalo.csv.
Salida: results_v5/tablas/intervalo_por_forzante_semillas.csv y .md
"""
import os, sys, glob, re, argparse
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
AB = os.path.join('inference', 'results_v5', 'ablacion'); TAB = os.path.join('inference', 'results_v5', 'tablas')
rows = []
for d in sorted(glob.glob(os.path.join(AB, 'TFT_v5_Helio_*_intervalo'))):
    m = re.match(r'TFT_v5_Helio_(hmF2|foF2|hF2)(?:_s(\d+))?_intervalo$', os.path.basename(d))
    if not m:
        continue
    x = pd.read_csv(os.path.join(d, 'por_variable_intervalo.csv'))
    x.insert(0, 'semilla', int(m.group(2) or 42)); x.insert(0, 'target', m.group(1)); rows.append(x)
R = pd.concat(rows, ignore_index=True); R.to_csv(os.path.join(TAB, 'intervalo_por_forzante_semillas.csv'), index=False)
x = R[(R.station == 'todas') & (R.fuente == 'ambas') & (R.regimen == 'tormenta')]
piv = x.pivot_table(index=['target', 'variable'], columns='semilla', values=['delta_IS_pct', 'delta_MAE_pct'], aggfunc='first').reset_index()
piv.columns = ['_'.join(str(c) for c in col if c != '') for col in piv.columns]
md = ['# Qué forzante lleva la ganancia del intervalo en tormenta, por semilla (E3)\n', __doc__,
      '## Tormenta, estaciones de entrenamiento y zero-shot juntas (station = todas), bloques y futuro juntos\n', DV.tabla_md(piv, 2),
      '\n## Calma\n', DV.tabla_md(R[(R.station == 'todas') & (R.fuente == 'ambas') & (R.regimen == 'calma')].pivot_table(
          index=['target', 'variable'], columns='semilla', values='delta_IS_pct', aggfunc='first').reset_index(), 2)]
open(os.path.join(TAB, 'intervalo_por_forzante_semillas.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {len(R)} filas; semillas por target:', R.groupby('target').semilla.nunique().to_dict())
