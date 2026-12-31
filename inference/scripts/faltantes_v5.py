"""
faltantes_v5.py — diagnóstico de falta de dato no aleatoria (CPU, solo lectura). Por estación y target, sobre la
rejilla de 15 min entre el primer y el último registro de la estación, cada paso es:
  observado   : hay registro a ±7.5 min y el valor sobrevive al control de calidad de v5 (qc_v5.aplicar_qc);
  filtrado    : hay registro con valor, pero el control de calidad lo quita (CS, borde del barrido, región E, Pignalberi);
  sin_registro: no hay registro con valor a ±7.5 min.
Se estratifica por Kp (intervalo que contiene el paso), tercil de F10.7P (80 / 122 sfu, el del striping), hora solar
local (UT + longitud/15) y estación del año LOCAL (verano = DEF en el sur). Dos universos: todos los pasos del periodo
de la estación, y solo los días con al menos un registro ("dias_activos"), que separa las caídas largas del equipo de
la pérdida dentro del día. Si la falta depende de Kp o de la actividad, los pasos observados no son una muestra al
azar y eso sesga el error que medimos en tormenta y en actividad alta.
Salida: inference/results_v5/faltantes/ (faltantes.csv en formato largo, resumen.md).
"""
import os, sys, time, argparse
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L
import qc_v5 as Q
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None, help='por defecto las 21')
p.add_argument('--targets', nargs='*', default=['hmF2', 'foF2', 'hF2'])
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
OUT = os.path.join('inference', 'results_v5', 'faltantes'); os.makedirs(OUT, exist_ok=True)
STS = args.stations or list(DV.COORD)
TOL = pd.Timedelta(minutes=7.5) - pd.Timedelta(seconds=1)
t0 = time.time()

G = L.load_gfz()
f = G['F10.7obs'].ffill()
med27p = f.shift(1).rolling(27, min_periods=10).median()
f_c = f.mask(f / med27p > 1.5).ffill()
F107P = ((f_c + f_c.shift(1).rolling(81, min_periods=1).mean()) / 2).shift(1, freq='1D')     # como F107P_prev


def a_rejilla(s, gidx):
    s = s.dropna()
    m = pd.merge_asof(pd.DataFrame({'t': gidx}), pd.DataFrame({'t': s.index, 'v': s.to_numpy()}), on='t',
                      direction='nearest', tolerance=TOL)
    return np.isfinite(m['v'].to_numpy(np.float64))


filas = []
for st in STS:
    raw = Q.cargar_crudo(st)
    if raw is None or not len(raw):
        print(f'{st}: sin datos crudos'); continue
    qc, _ = Q.aplicar_qc(raw, st=st)
    gidx = pd.date_range(raw.index.min().ceil('15min'), min(raw.index.max(), pd.Timestamp('2025-12-31 23:45')), freq='15min')
    lat, lon, _ = DV.COORD[st]
    kp = L.kp_to_index(G, gidx)
    fp = F107P.reindex(gidx.normalize()).to_numpy()
    lt = ((gidx.hour + gidx.minute / 60 + lon / 15) % 24).astype(int)
    mes = gidx.month.to_numpy()
    sur = lat < 0
    est_local = np.select([np.isin(mes, [6, 7, 8]) ^ sur, np.isin(mes, [12, 1, 2]) ^ sur], ['verano', 'invierno'], 'equinoccio')
    F = pd.DataFrame({
        'Kp': pd.cut(kp, [-0.1, 2, 4, 5, 9.1], labels=['0-2', '2-4', '4-5', '>=5 (tormenta)'], right=False).astype(str),
        'actividad': np.where(fp < DV.TERCILES_F107P[0], 'baja', np.where(fp < DV.TERCILES_F107P[1], 'moderada', 'alta')),
        'hora_local': (lt // 3 * 3).astype(str),
        'estacion_del_anio': est_local})
    F.loc[~np.isfinite(fp), 'actividad'] = 'sin_dato'
    for T in args.targets:
        medido = a_rejilla(raw[T], gidx); obs = a_rejilla(qc[T], gidx)
        estado = np.where(obs, 'observado', np.where(medido, 'filtrado', 'sin_registro'))
        dia_activo = pd.Series(medido, index=gidx).groupby(gidx.normalize()).transform('any').to_numpy()
        for univ, mu in [('todos', np.ones(len(gidx), bool)), ('dias_activos', dia_activo)]:
            for fac in F.columns:
                tab = pd.crosstab(F[fac][mu], estado[mu])
                for nivel, r in tab.iterrows():
                    n = int(r.sum()); nm = int(r.get('observado', 0) + r.get('filtrado', 0))
                    filas.append(dict(station=st, target=T, universo=univ, factor=fac, nivel=nivel, n_pasos=n,
                                      pct_observado=100 * r.get('observado', 0) / n, pct_sin_registro=100 * r.get('sin_registro', 0) / n,
                                      pct_filtrado_de_medidos=100 * r.get('filtrado', 0) / nm if nm else np.nan))
    print(f'{st}: {len(gidx):,} pasos ({time.time() - t0:.0f}s)', flush=True)

D = pd.DataFrame(filas)
D.to_csv(os.path.join(OUT, 'faltantes.csv'), index=False)
# resumen: cuánto se aleja cada nivel de la media de su estación (puntos porcentuales de pasos observados)
base = D.groupby(['station', 'target', 'universo', 'factor']).apply(
    lambda g: np.average(g.pct_observado, weights=g.n_pasos)).rename('media').reset_index()
D = D.merge(base, on=['station', 'target', 'universo', 'factor'])
D['desvio_pp'] = D.pct_observado - D.media
cl = ['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI']
md = ['# Falta de dato no aleatoria (v5)\n',
      'Pasos de 15 min entre el primer y el último registro de cada estación. `desvio_pp` = % observado del nivel menos '
      'el promedio de la estación (positivo = se observa más). "dias_activos": solo días con al menos un registro.\n']
for T in args.targets:
    for univ in ['todos', 'dias_activos']:
        x = D[(D.target == T) & (D.universo == univ) & D.station.isin(cl)]
        md.append(f'## {T}, {univ}: % observado por nivel (estaciones del estudio)\n')
        md.append(DV.tabla_md(x.pivot_table(index=['factor', 'nivel'], columns='station', values='pct_observado').reset_index(), 1) + '\n')
        md.append(f'### % filtrado por el control de calidad, de los medidos\n')
        md.append(DV.tabla_md(x.pivot_table(index=['factor', 'nivel'], columns='station', values='pct_filtrado_de_medidos').reset_index(), 1) + '\n')
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
