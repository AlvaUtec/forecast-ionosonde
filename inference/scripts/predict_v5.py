"""
predict_v5.py — evaluación de los modelos v5 (Fase 2). GPU recomendada (CPU funciona, más lento).

Ventanas: las de la partición v5 (datos_v5.py: misma lógica que el entrenamiento), en los conjuntos pedidos
(test = bloques de prueba 2000–2023, que cubren las tres fases solares; test_futuro = 2024–2025), con orígenes cada
--stride pasos (por defecto el horizonte: pronósticos sin solape). Estaciones de entrenamiento (MILL, JICA, GRAH) y
zero-shot (por defecto PRUH, EGLI; --zero_shot_all para las 18). En zero-shot también solo bloques de prueba y
2024–2025: en las fechas de entrenamiento el modelo vio el mismo estado geomagnético en otras estaciones.
Se evalúa SOLO en pasos observados (fill_{T} == 0).

Métodos sobre exactamente las mismas filas: TFT (mediana), persistencia (último valor del contexto), persistencia
diurna (valor observado 24 h antes del instante pronosticado), climatología (media mes × hora de los pasos observados
de la estación en los bloques de ENTRENAMIENTO) e IRI/IRI81 vía PyIRI (baselines_v5.py; solo foF2 y hmF2).

Métricas (por conjunto, grupo de estaciones, estación, fase solar, régimen geomagnético y horizonte):
  MAE; RMSE agrupado (sobre todos los pasos); RMSE_LIFT = media sobre ventanas del RMSE de cada ventana (así reporta
  LIFT su Tabla 3: "Avg. model RMSE" de la distribución por segmento de 24 h, Fig. 19);
  habilidad frente a IRI = 100·(1 − métrica_TFT / métrica_IRI) para MAE, RMSE y RMSE_LIFT, con IC 95 % por bootstrap
  de días; es la cifra portable entre estudios;
  PICP del intervalo q0.10–q0.90 (nominal 80 %) agrupado y por ventana (como LIFT: fracción de pasos dentro, por
  ventana, promediada), con su desvío del nominal. LIFT reporta el 90 % (q0.05–q0.95) y el IQR: el nivel no es el mismo,
  se compara el desvío del nominal.
Salida: inference/results_v5/eval/{MODEL}/ (predicciones.parquet, metricas.csv, habilidad_iri.csv, por_horizonte.csv,
        resumen.md)
"""
import os, sys, glob, json, time, argparse, warnings, logging
import numpy as np
import pandas as pd
warnings.filterwarnings('ignore'); logging.disable(logging.CRITICAL)
os.environ.setdefault('TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD', '1')
os.environ['SLURM_NTASKS'] = '1'; os.environ['SLURM_NTASKS_PER_NODE'] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--target', required=True, choices=['foF2', 'hF2', 'hmF2'])
p.add_argument('--variant', required=True, choices=['base', 'helio'])
p.add_argument('--sza', action='store_true')
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--context', type=int, default=288)
p.add_argument('--name', default=None)
p.add_argument('--ckpt', default='bestval')
p.add_argument('--sets', nargs='*', default=['test', 'test_futuro'])
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--zero_shot_all', action='store_true')
p.add_argument('--stride', type=int, default=None)
p.add_argument('--batch', type=int, default=512)
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--kp_storm', type=float, default=5.0)
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--helio_dir', default='TFT_Chunks_v5_Helio')
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--out_suffix', default='', help='sufijo de la carpeta de salida (p. ej. _zs18, _kpactual)')
p.add_argument('--kp_sin_retraso', action='store_true',
               help='prueba de latencia: en Kp_prev se pone el Kp del intervalo en curso (sin la demora de publicación)')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
L, H = args.context, args.horizon
STRIDE = args.stride or H
NAME = args.name or DV.nombre_modelo(args.target, args.variant, args.sza, H)
CFG = DV.leer_config(NAME)
if args.name:                                   # el modelo manda: variante, SZA, hora local, horizonte, estaciones
    args.variant, args.sza, H = CFG['variant'], CFG['sza'], CFG['horizon']; STRIDE = args.stride or H
EST = CFG.get('train_stations', DV.ST_TRAIN)
OUT = os.path.join('inference', 'results_v5', 'eval', NAME + args.out_suffix); os.makedirs(OUT, exist_ok=True)
T = args.target
cols = DV.columnas(T, args.variant, args.sza, hora_local=CFG.get('hora_local', False), arch=CFG.get('arch', 'tft'))
if args.kp_sin_retraso:
    assert 'Kp_prev' in cols['past'], '--kp_sin_retraso solo tiene sentido con Helio'
ZS_DEF = ['PRUH', 'EGLI']
todas = sorted(d for d in os.listdir(args.data_dir) if os.path.isdir(os.path.join(args.data_dir, d)))
ZS = [s for s in todas if s not in EST] if args.zero_shot_all else [s for s in DV.ST_EVAL if s not in EST]
STS = args.stations or (list(EST) + ZS)
t0 = time.time()

from darts import TimeSeries
from darts.models import TFTModel
from pytorch_lightning.callbacks import Callback


class EpocasV5(Callback):            # stubs: los checkpoints v5 guardan estos callbacks de train_tft_v5.py
    def __init__(self, *a, **k): pass
    def state_dict(self): return {}
    def load_state_dict(self, s): pass


class TimeBudgetCallback(EpocasV5):
    pass


from ckpt_utils import resolve_bestval_ckpt, load_training_scalers
ckdir = os.path.join('checkpoints', NAME, 'checkpoints')
ck = resolve_bestval_ckpt(ckdir) if args.ckpt == 'bestval' else args.ckpt
model = TFTModel.load_from_checkpoint(model_name=NAME, work_dir='checkpoints', best=False, file_name=ck)
sc_t, sc_p = load_training_scalers('checkpoints', NAME)
G = DV.grilla(args.asignacion, B=81, context=L, horizon=H)

# IRI (opcional: si no existe, la habilidad frente a IRI queda vacía)
IRI = None
fi = sorted(glob.glob(os.path.join('inference', 'results_v5', 'baselines', 'iri_*.parquet')))
if fi and T in ('foF2', 'hmF2'):
    IRI = pd.concat([pd.read_parquet(f, columns=['time', 'station', f'iri_{T}', f'iri81_{T}']) for f in fi])
    IRI['time'] = pd.DatetimeIndex(IRI['time']).astype('datetime64[ns]')
    IRI = IRI.set_index(['station', 'time']).sort_index()

filas = []
for st in STS:
    segs = DV.segmentos_estacion(st, T, G, args.data_dir, args.helio_dir, apto_24h_only=(H == 96))
    # climatología de la estación: pasos observados en los bloques de entrenamiento (train_ok), mes × hora
    obs_tr = pd.concat([s['df'].loc[s['df'][f'fill_{T}'] == 0, T] for s in segs if s['split'] == 'train']) \
        if any(s['split'] == 'train' for s in segs) else None
    if obs_tr is None or not len(obs_tr):   # zero-shot: su propio dato en fechas de entrenamiento (nunca visto por el modelo)
        todos = []
        for f in sorted(glob.glob(os.path.join(args.data_dir, st, '*.parquet'))):
            d = pd.read_parquet(f, columns=[T, f'fill_{T}']); d.index = pd.DatetimeIndex(d.index).astype('datetime64[ns]')
            pos = G['grid'].get_indexer(d.index)
            ok = (d[f'fill_{T}'] == 0).to_numpy() & (pos >= 0)
            ok[ok] = G['lab'][pos[ok]] == 'train'
            todos.append(d.loc[ok, T])
        obs_tr = pd.concat(todos)
    clim = obs_tr.groupby([obs_tr.index.month, obs_tr.index.hour]).mean()
    ev = [s for s in segs if s['split'] in args.sets]
    print(f'{st}: {len(ev)} tramos de evaluación ({time.time() - t0:.0f}s)', flush=True)
    S, P, F, META = [], [], [], []
    for s in ev:
        df = s['df']; n = len(df)
        for a in range(0, n - L - H + 1, STRIDE):
            w = df.iloc[a:a + L + H]
            obs_h = (w[f'fill_{T}'].to_numpy()[L:] == 0)
            if not obs_h.any():
                continue
            stat = pd.DataFrame({c: [float(w[c].iloc[0])] for c in cols['static']}).astype(np.float32)
            t_ = TimeSeries.from_dataframe(w.iloc[:L], value_cols=[T], static_covariates=stat).astype(np.float32)
            S.append(sc_t.transform(t_))
            wp = w
            if args.kp_sin_retraso:
                wp = w.copy(); wp['Kp_prev'] = w['Kp'].to_numpy()
            P.append(sc_p.transform(TimeSeries.from_dataframe(wp, value_cols=cols['past']).astype(np.float32)))
            if cols['future']:
                F.append(TimeSeries.from_dataframe(w, value_cols=cols['future']).astype(np.float32))
            META.append((s['split'], w))
    for b in range(0, len(S), args.batch):
        pr = model.predict(n=H, series=S[b:b + args.batch], past_covariates=P[b:b + args.batch],
                           future_covariates=(F[b:b + args.batch] if F else None), num_samples=1,
                           predict_likelihood_parameters=True, verbose=False)
        for k, pp in enumerate(pr):
            split, w = META[b + k]
            v = pp.values(copy=True).reshape(H, -1)
            qs = [sc_t.inverse_transform(TimeSeries.from_times_and_values(pp.time_index, v[:, j].astype(np.float32),
                                                                         columns=[T])).values().ravel()
                  for j in (0, v.shape[1] // 2, v.shape[1] - 1)]
            ti = w.index[L:]
            y = w[T].to_numpy()[L:]
            obs = w[f'fill_{T}'].to_numpy()[L:] == 0
            ctx = w[T].to_numpy()[:L]
            d24 = w.index[L:] - pd.Timedelta(hours=24)
            ser = w[T].where(w[f'fill_{T}'] == 0)
            dp = ser.reindex(d24).to_numpy()
            cl = clim.reindex(list(zip(ti.month, ti.hour))).to_numpy()
            row = pd.DataFrame({'station': st, 'set': split, 'origin': w.index[L - 1], 'time': ti, 'h': np.arange(1, H + 1),
                                'y': y, 'obs': obs, 'q10': qs[0], 'q50': qs[1], 'q90': qs[2],
                                'Pers': ctx[-1], 'PersDiurna': dp, 'Clim': cl,
                                'F107P': w['F107P_prev'].to_numpy()[L - 1], 'Kp': w['Kp'].to_numpy()[L:]})
            filas.append(row)
    print(f'{st}: {len(S)} ventanas pronosticadas ({time.time() - t0:.0f}s)', flush=True)

D = pd.concat(filas, ignore_index=True)
D['grupo'] = np.where(D.station.isin(EST), 'Entrenamiento', 'Zero-shot')
D['actividad'] = np.where(D.F107P < DV.TERCILES_F107P[0], 'baja', np.where(D.F107P < DV.TERCILES_F107P[1], 'moderada', 'alta'))
D['regimen'] = np.where(D.Kp >= args.kp_storm, 'tormenta', 'calma')
D['ventana'] = D.station + '|' + D.origin.astype(str)
D['dia'] = D.time.dt.floor('D')
if IRI is not None:
    k = pd.MultiIndex.from_arrays([D.station, D.time])
    D['IRI'] = IRI[f'iri_{T}'].reindex(k).to_numpy(); D['IRI81'] = IRI[f'iri81_{T}'].reindex(k).to_numpy()
D.to_parquet(os.path.join(OUT, 'predicciones.parquet'), index=False)
E = D[D.obs].copy()
METODOS = ['TFT', 'Pers', 'PersDiurna', 'Clim'] + (['IRI', 'IRI81'] if 'IRI' in E else [])
E['TFT'] = E.q50
rng = np.random.default_rng(0)


def met(g, m):
    e = (g[m] - g.y).to_numpy(); ok = np.isfinite(e)
    if not ok.any():
        return dict(n=0)
    e = e[ok]; gg = g[ok]
    rw = pd.Series(e ** 2).groupby(gg['ventana'].to_numpy()).mean() ** 0.5
    return dict(n=int(ok.sum()), MAE=float(np.abs(e).mean()), RMSE=float(np.sqrt((e ** 2).mean())),
                RMSE_LIFT=float(rw.mean()), sesgo=float(e.mean()))


def picp(g):
    dentro = ((g.y >= g.q10) & (g.y <= g.q90)).astype(float)
    pv = dentro.groupby(g['ventana']).mean()
    return dict(PICP80=100 * float(dentro.mean()), PICP80_por_ventana=100 * float(pv.mean()),
                desvio_nominal_pp=100 * float(dentro.mean()) - 80.0, ancho=float((g.q90 - g.q10).mean()))


def ambitos(E):
    for s in args.sets:
        Es = E[E.set == s]
        for gname, g in Es.groupby('grupo'):
            yield (s, gname, 'todas', 'todas', 'todos'), g
            for st, gs in g.groupby('station'):
                yield (s, gname, st, 'todas', 'todos'), gs
            for a, ga in g.groupby('actividad'):
                yield (s, gname, 'todas', a, 'todos'), ga
            for r, gr in g.groupby('regimen'):
                yield (s, gname, 'todas', 'todas', r), gr


R, SK = [], []
for (s, gname, st, act, reg), g in ambitos(E):
    base = dict(set=s, grupo=gname, station=st, actividad=act, regimen=reg)
    comunes = g.dropna(subset=[m for m in METODOS if m in g])     # mismas filas para todos los métodos
    for m in METODOS:
        R.append(dict(base, metodo=m, filas='comunes', **met(comunes, m)))
    R.append(dict(base, metodo='TFT', filas='todas', **met(g, 'TFT'), **picp(g)))
    if 'IRI' in g:
        gi = g.dropna(subset=['IRI'])
        if len(gi):
            dias = gi['dia'].to_numpy(); ud = np.unique(dias); ix = pd.Series(np.arange(len(gi))).groupby(dias).apply(np.array)
            def hab(gg):
                a, b = met(gg, 'TFT'), met(gg, 'IRI')
                return {k: 100 * (1 - a[k] / b[k]) for k in ('MAE', 'RMSE', 'RMSE_LIFT')}
            h0 = hab(gi); bs = []
            for _ in range(args.n_boot if len(ud) > 1 else 0):
                sel = np.concatenate(ix.reindex(rng.choice(ud, len(ud))).to_numpy())
                bs.append(hab(gi.iloc[sel]))
            fila = dict(base, n=len(gi), **{f'habilidad_{k}_%': round(v, 2) for k, v in h0.items()})
            for k in ('MAE', 'RMSE', 'RMSE_LIFT'):
                if bs:
                    vals = np.array([x[k] for x in bs]); fila[f'IC_{k}'] = f'[{np.percentile(vals, 2.5):.1f}, {np.percentile(vals, 97.5):.1f}]'
            fila.update({f'TFT_{k}': met(gi, 'TFT')[k] for k in ('MAE', 'RMSE', 'RMSE_LIFT')})
            fila.update({f'IRI_{k}': met(gi, 'IRI')[k] for k in ('MAE', 'RMSE', 'RMSE_LIFT')})
            fila.update(picp(gi))
            SK.append(fila)
M = pd.DataFrame(R); M.to_csv(os.path.join(OUT, 'metricas.csv'), index=False)
SKd = pd.DataFrame(SK); SKd.to_csv(os.path.join(OUT, 'habilidad_iri.csv'), index=False)
HZ = (E.assign(ae=(E.TFT - E.y).abs(), se=(E.TFT - E.y) ** 2, dentro=((E.y >= E.q10) & (E.y <= E.q90)))
      .groupby(['set', 'grupo', 'h']).agg(MAE=('ae', 'mean'), RMSE=('se', lambda x: float(np.sqrt(x.mean()))),
                                          PICP80=('dentro', lambda x: 100 * x.mean()), n=('ae', 'size')).reset_index())
HZ.to_csv(os.path.join(OUT, 'por_horizonte.csv'), index=False)
tab = lambda d: DV.tabla_md(d, 3)
principal = M[(M.station == 'todas') & (M.actividad == 'todas') & (M.regimen == 'todos') & (M.filas == 'comunes')]
md = [f'# Evaluación {NAME} (checkpoint {ck})\n',
      f'Contexto {L}, horizonte {H}, orígenes cada {STRIDE} pasos. Solo pasos observados. Conjuntos: {args.sets}. '
      f'Estaciones: {STS}.\n',
      '## TFT y líneas base sobre las mismas filas\n', tab(principal[['set', 'grupo', 'metodo', 'n', 'MAE', 'RMSE', 'RMSE_LIFT', 'sesgo']]) + '\n',
      '## Habilidad frente a IRI (portable entre estudios) y calibración\n',
      'habilidad = 100·(1 − TFT/IRI); IC 95 % por bootstrap de días. PICP80 nominal 80 %; LIFT reporta el 90 % (89.0 % foF2, '
      '88.0 % hmF2) y el IQR (48.3 %, 47.6 %), Tabla 4.\n',
      tab(SKd) + '\n',
      '## Calibración del TFT\n', tab(M[(M.filas == 'todas')][['set', 'grupo', 'station', 'actividad', 'regimen', 'n', 'MAE', 'RMSE',
                                                                'PICP80', 'PICP80_por_ventana', 'desvio_nominal_pp', 'ancho']]) + '\n',
      f'Tiempo: {time.time() - t0:.0f} s.\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
