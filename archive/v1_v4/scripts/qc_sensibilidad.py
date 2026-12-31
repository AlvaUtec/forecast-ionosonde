"""
qc_sensibilidad.py — sensibilidad del filtro de Pignalberi a sus pisos (cierre del QC, 13-nov). Solo CPU, solo lectura.

El piso de foF2 (0.5 MHz) viene de Pignalberi et al. (2018); los de las demás variables (25 km alturas, 10 km yF2,
5 km scaleF2, ~10 % de la mediana) son criterio. Se corre el QC completo de qc_v5.py con esos pisos a la mitad, igual
y al doble (foF2 fijo en 0.5) y, como referencia, también escalando el de foF2. Se reporta cuánto quita el filtro de
Pignalberi y cuánto cambian las observaciones finales, por estación y variable.
Regla para la metodología: si el cambio en observaciones finales es pequeño (p. ej. < 0.5 % de lo que queda en todas
las estaciones y variables), el parámetro es de criterio pero irrelevante, y se escribe con la cifra.
Salida: inference/results_v5/qc/sensibilidad_pisos.csv y sensibilidad_pisos.md
Uso:   python inference/scripts/qc_sensibilidad.py [--stations ...]
"""
import os, sys, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L
import qc_v5 as Q

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--factores', nargs='*', type=float, default=[0.5, 1.0, 2.0])
args = p.parse_args()
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v5', 'qc'); os.makedirs(OUT, exist_ok=True)
STS = args.stations or L.list_stations(os.path.join(L.BASE_DIR, 'TFT_Chunks_v5'))   # las 21 estaciones con chunks
t0 = time.time()
R = []
for st in STS:
    raw = Q.cargar_crudo(st)
    if raw is None:
        continue
    raw = raw[(raw.index >= '2000-01-01') & (raw.index <= '2025-12-31 23:59')]
    for esc in ('sin_foF2', 'con_foF2'):
        for f in args.factores:
            if esc == 'con_foF2' and f == 1.0:
                continue
            pis = {v: Q.PISO[v] * (f if (v != 'foF2' or esc == 'con_foF2') else 1.0) for v in L.IONO}
            _, filas = Q.aplicar_qc(raw, pisos=pis, st=st)
            for r in filas:
                R.append(dict(escenario=esc, factor=f, **{k: r[k] for k in ('station', 'variable', 'n_crudo',
                                                                             'quita_pignalberi', 'n_final')}))
    print(f'{st}: listo ({time.time() - t0:.0f}s)', flush=True)

D = pd.DataFrame(R)
base = D[(D.escenario == 'sin_foF2') & (D.factor == 1.0)].set_index(['station', 'variable'])
D = D.join(base[['quita_pignalberi', 'n_final']].rename(columns={'quita_pignalberi': 'quita_base', 'n_final': 'final_base'}),
           on=['station', 'variable'])
D['cambio_quitados'] = D.quita_pignalberi - D.quita_base
D['cambio_final_pct'] = (100 * (D.n_final - D.final_base) / D.final_base).round(3)
D['quitado_pct_crudo'] = (100 * D.quita_pignalberi / D.n_crudo).round(3)
D.to_csv(os.path.join(OUT, 'sensibilidad_pisos.csv'), index=False)
res = (D.groupby(['escenario', 'factor', 'variable'])
       .agg(quitados=('quita_pignalberi', 'sum'), crudo=('n_crudo', 'sum'), final=('n_final', 'sum'),
            max_abs_cambio_final_pct_estacion=('cambio_final_pct', lambda s: float(np.abs(s).max())))
       .reset_index())
res['quitado_pct'] = (100 * res.quitados / res.crudo).round(3)
b = res[(res.escenario == 'sin_foF2') & (res.factor == 1.0)].set_index('variable')['final']
res['cambio_final_pct_total'] = (100 * (res.final - res.variable.map(b)) / res.variable.map(b)).round(3)
md = ['# Sensibilidad del filtro de Pignalberi a sus pisos\n',
      f'Pisos base: {Q.PISO}. `sin_foF2`: se escalan solo los pisos de criterio (foF2 fijo en 0.5 MHz, del artículo); '
      '`con_foF2`: también el de foF2, como referencia. `cambio_final_pct`: cambio en las observaciones que sobreviven '
      'todo el QC respecto de los pisos base.\n',
      L.tabla_md(res) + '\n',
      '## Peores casos por estación\n',
      L.tabla_md(D[D.factor != 1.0].reindex(D[D.factor != 1.0].cambio_final_pct.abs().sort_values(ascending=False).index)
                 .head(15)[['escenario', 'factor', 'station', 'variable', 'quita_base', 'quita_pignalberi',
                            'cambio_final_pct']]) + '\n',
      f'Tiempo: {time.time() - t0:.0f} s.\n']
open(os.path.join(OUT, 'sensibilidad_pisos.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT}')
