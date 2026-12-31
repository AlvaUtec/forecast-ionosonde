"""
desfase_v5.py (A4, 20-nov): desfase artificial del reloj. Solo inferencia.

Pregunta: ¿el fallo del zero-shot con hora UT es un fallo de FASE que depende de la diferencia de hora local? La prueba causal
directa: en las estaciones de entrenamiento (donde el modelo funciona) se desplaza el índice temporal de cada ventana k horas
(k = −6 … +6) y se mide el MAE contra k. Al desplazar el índice, los codificadores cíclicos de Darts (hora UT, día del año)
ven una hora distinta mientras los datos (target, covariables pasadas y futuras, estáticas) quedan iguales: es exactamente lo
que le pasa al modelo con hora UT cuando lo llevan a una longitud nueva. En el modelo con hora solar local (LST) no hay
codificador de hora, así que el mismo desplazamiento no debería cambiar nada (control): la hora local es una columna de datos.
En el modelo con SZA el codificador de hora UT se desplaza pero el cosSZA sigue correcto (control intermedio).

Luego se compara la curva MAE(k) con el MAE real en zero-shot de las 18 estaciones contra su desfase en horas respecto de la
estación entrenada más cercana en longitud (tablas/zeroshot_distancia.csv, columna desfase_horas).

Uso: python inference/scripts/desfase_v5.py --name TFT_v5_Helio_hmF2 [--k_max 6] [--paso_h 1]
Salida: inference/results_v5/desfase/{NAME}/ (ventanas.parquet con el MAE por ventana y k, resumen.csv, resumen.md)
        y results_v5/tablas/desfase_artificial.csv (se acumula una fila por modelo, estación, fuente y k).
"""
import os, sys, time, argparse, warnings, logging
import numpy as np, pandas as pd
warnings.filterwarnings('ignore'); logging.disable(logging.CRITICAL)
os.environ['SLURM_NTASKS'] = '1'; os.environ['SLURM_NTASKS_PER_NODE'] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV
import eval_v5_lib as EL

p = argparse.ArgumentParser()
p.add_argument('--name', required=True)
p.add_argument('--k_max', type=float, default=6)
p.add_argument('--paso_h', type=float, default=1)
p.add_argument('--n_tercil', type=int, default=100)
p.add_argument('--n_futuro', type=int, default=100)
p.add_argument('--min_obs', type=float, default=0.5)
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--batch', type=int, default=2048)
p.add_argument('--n_boot', type=int, default=500)
p.add_argument('--seed', type=int, default=7)
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--out_suffix', default='', help='sufijo de la carpeta de salida (p. ej. _fino); con sufijo la tabla acumulada es desfase_artificial<sufijo>.csv')
p.add_argument('--solo_resumen', action='store_true', help='rehace resumen.csv, resumen.md y la tabla acumulada desde ventanas.parquet, sin predecir')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
NAME = args.name; CFG = DV.leer_config(NAME)
L, H = CFG.get('context', 288), CFG['horizon']
target, variant = CFG['target'], CFG['variant']
EST = list(CFG.get('train_stations', DV.ST_TRAIN))
if args.stations is None:
    args.stations = EST + [s for s in DV.ST_EVAL if s not in EST]
OUT = os.path.join('inference', 'results_v5', 'desfase', NAME + args.out_suffix); os.makedirs(OUT, exist_ok=True)
TAB = os.path.join('inference', 'results_v5', 'tablas'); os.makedirs(TAB, exist_ok=True)
t0 = time.time()
RELOJ = 'LST' if CFG.get('hora_local') else ('SZA' if CFG['sza'] else 'UT')
KS = np.round(np.arange(-args.k_max, args.k_max + 1e-9, args.paso_h), 2)
res = []
if args.solo_resumen:
    R = pd.read_parquet(os.path.join(OUT, 'ventanas.parquet')); KS = np.sort(R.k_h.unique()); ck = 'resumen rehecho'
    meta = R[R.k_h == KS[0]].sort_values('window')[['station', 'fuente', 'actividad', 'origin', 'dia', 'grupo_est']].reset_index(drop=True)
else:
    cols = DV.columnas(target, variant, CFG['sza'], hora_local=CFG.get('hora_local', False))
    G = DV.grilla(args.asignacion, B=81, context=L, horizon=H)
    model, sc_t, sc_p, ck = EL.cargar_modelo(NAME)
    V = EL.ventanas(target, G, args.stations, args.n_tercil, args.n_futuro, args.min_obs, apto_24h_only=(H == 96))
    A = EL.preparar(V, cols, sc_t, sc_p, L, H)
    n = len(V)
    meta = pd.DataFrame([{k: v[k] for k in ('station', 'fuente', 'actividad', 'origin', 'dia')} for v in V])
    meta['grupo_est'] = np.where(meta.station.isin(EST), 'Entrenamiento', 'Zero-shot')
    print(f'{NAME} ({ck}): {n} ventanas; reloj = {RELOJ} ({time.time() - t0:.0f}s)', flush=True)
for k in ([] if args.solo_resumen else KS):
    pasos = int(round(k * 4))                                  # 1 paso = 15 min
    A2 = dict(A); A2['tmpl'] = [(t.shift(pasos), p_.shift(pasos), (f.shift(pasos) if f is not None else None)) for t, p_, f in A['tmpl']]
    q = EL.predecir(model, sc_t, A2, batch=args.batch, H=H)
    e = np.where(A['obs'], q[:, :, 1] - A['y'], np.nan)
    d = meta.copy(); d['k_h'] = k; d['MAE'] = np.nanmean(np.abs(e), 1); d['MAE_0_1h'] = np.nanmean(np.abs(e[:, :4]), 1)
    d['MAE_5_6h'] = np.nanmean(np.abs(e[:, -4:]), 1) if H == 24 else np.nanmean(np.abs(e[:, 20:24]), 1)
    d['window'] = np.arange(n); res.append(d)
    print(f'  k = {k:+.2f} h: MAE entrenamiento {d[d.grupo_est == "Entrenamiento"].MAE.mean():.3f}, zero-shot {d[d.grupo_est == "Zero-shot"].MAE.mean():.3f} ({time.time() - t0:.0f}s)', flush=True)
if not args.solo_resumen:
    R = pd.concat(res, ignore_index=True); R.to_parquet(os.path.join(OUT, 'ventanas.parquet'), index=False)

# resumen: MAE(k) y degradación respecto de k = 0, pareada por ventana, IC por bootstrap de días
rng = np.random.default_rng(args.seed)
base = R[R.k_h == 0].set_index('window').MAE
rows = []
for k in KS:
    rk = R[R.k_h == k].set_index('window')
    for fu in ['bloques', 'futuro', 'ambas']:
        for st in ['Entrenamiento', 'Zero-shot'] + sorted(meta.station.unique()):
            m = (rk.station == st) if st in meta.station.unique() else (rk.grupo_est == st)
            if fu != 'ambas':
                m &= rk.fuente == fu
            if m.sum() < 20:
                continue
            x = rk[m]; b = base.loc[x.index]; dif = x.MAE - b; dias = x.dia.astype(str).to_numpy()
            ud = np.unique(dias); idx = {u: np.where(dias == u)[0] for u in ud}; bs = []
            for _ in range(args.n_boot):
                s = np.concatenate([idx[u] for u in rng.choice(ud, len(ud), replace=True)])
                bs.append(100 * dif.to_numpy()[s].mean() / b.to_numpy()[s].mean())
            rows.append(dict(modelo=NAME, target=target, reloj=RELOJ,
                             fuente=fu, ambito=st, k_h=k, n=int(m.sum()), MAE=x.MAE.mean(), MAE_k0=b.mean(),
                             degradacion_pct=100 * dif.mean() / b.mean(), degradacion_lo=np.percentile(bs, 2.5), degradacion_hi=np.percentile(bs, 97.5),
                             MAE_0_1h=x.MAE_0_1h.mean(), MAE_5_6h=x.MAE_5_6h.mean()))
S = pd.DataFrame(rows); S.to_csv(os.path.join(OUT, 'resumen.csv'), index=False)
# tabla acumulada para Gráficos: se reconstruye desde los resumen.csv de todos los modelos (sin estado compartido entre jobs)
import glob
dirs = [d for d in sorted(glob.glob(os.path.join('inference', 'results_v5', 'desfase', '*'))) if os.path.getsize(os.path.join(d, 'resumen.csv')) > 0 if os.path.exists(os.path.join(d, 'resumen.csv'))
        and (d.endswith(args.out_suffix) if args.out_suffix else not d.endswith('_fino'))]
TODOS = pd.concat([pd.read_csv(os.path.join(d, 'resumen.csv')) for d in dirs], ignore_index=True)
TODOS.to_csv(os.path.join(TAB, f'desfase_artificial{args.out_suffix}.csv'), index=False)

# referencia: el zero-shot real contra el desfase en horas (si existe la evaluación zs18 de este modelo)
md = [f'# Desfase artificial del reloj: {NAME} ({ck})\n', __doc__,
      '## MAE(k) y degradación respecto de k = 0 (fuente ambas)\n',
      DV.tabla_md(S[(S.fuente == 'ambas') & (S.ambito.isin(['Entrenamiento', 'Zero-shot']))]
                  [['ambito', 'k_h', 'n', 'MAE', 'degradacion_pct', 'degradacion_lo', 'degradacion_hi', 'MAE_0_1h', 'MAE_5_6h']], 2) + '\n',
      '## Por estación (fuente ambas)\n',
      DV.tabla_md(S[(S.fuente == 'ambas') & (~S.ambito.isin(['Entrenamiento', 'Zero-shot']))].pivot_table(index='ambito', columns='k_h', values='degradacion_pct').reset_index(), 1) + '\n']
fz = os.path.join(TAB, 'zeroshot_distancia.csv')
if os.path.exists(fz):
    Z = pd.read_csv(fz); Z = Z[(Z.modelo == NAME + '_zs18') & (Z.set == 'test')]
    if len(Z):
        Z = Z[['ambito', 'entrenada', 'lat', 'lon', 'dist_lon_min', 'desfase_horas', 'MAE', 'hab_IRI']].sort_values('desfase_horas')
        md += ['## Referencia: zero-shot real (zs18, periodo de prueba) contra el desfase natural en horas\n', DV.tabla_md(Z, 2) + '\n',
               'Lectura: si el fallo es de fase, la degradación artificial a k horas en las estaciones entrenadas debería parecerse a la '
               'degradación natural de las estaciones no vistas con ese desfase (misma latitud).\n']
open(os.path.join(OUT, 'resumen.md'), 'w').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)', flush=True)
