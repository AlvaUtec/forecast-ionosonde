"""
atencion_v5.py — atención y selección de variables del TFT v5 sobre el MISMO conjunto de ventanas que ablacion_v5.py
(eval_v5_lib.ventanas: bloques de prueba intercalados y 2024–2025). Une lo que en v4 hacían explain_tft_windows.py y
extract_attention_heads.py, en una pasada, leyendo los pesos internos del modelo en cada lote.

Por ventana se guarda:
  - atención de cada cabeza sobre las L + H posiciones, promediada sobre los H pasos del horizonte;
  - pesos de selección de variables del encoder (promedio sobre el contexto), del decoder y de las estáticas;
  - error (MAE y RMSE en pasos observados).
Métricas de perfil (por cabeza y para el promedio de cabezas, solo la parte del encoder): masa en las últimas 6 h, en las
últimas 24 h, en 24–48 h y en 48–72 h; masa en la banda de rezagos de 22–26 h (memoria diurna); centro de masa (h);
entropía normalizada.
Salida: inference/results_v5/atencion/{MODEL}/ (heads.npz, perfiles.parquet, importancia.parquet, resumen_ventanas.parquet,
        resumen.md)
"""
import os, sys, time, argparse, warnings, logging
import numpy as np
import pandas as pd
warnings.filterwarnings('ignore'); logging.disable(logging.CRITICAL)
os.environ['SLURM_NTASKS'] = '1'; os.environ['SLURM_NTASKS_PER_NODE'] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV
import eval_v5_lib as EL

p = argparse.ArgumentParser()
p.add_argument('--target', required=True, choices=['foF2', 'hF2', 'hmF2'])
p.add_argument('--variant', required=True, choices=['base', 'helio'])
p.add_argument('--sza', action='store_true')
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--context', type=int, default=288)
p.add_argument('--n_tercil', type=int, default=100)
p.add_argument('--n_futuro', type=int, default=100)
p.add_argument('--min_obs', type=float, default=0.5)
p.add_argument('--stations', nargs='*', default=None, help='por defecto: las de entrenamiento del modelo + MILL JICA GRAH PRUH EGLI')
p.add_argument('--name', default=None, help='modelo por nombre; variante, SZA, hora local, horizonte y estaciones salen de su config')
p.add_argument('--batch', type=int, default=512)
p.add_argument('--emparejado', action='store_true', help='contraste 6 h vs 24 h: mismos orígenes (regla de 24 h, chunks apto_24h)')
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
L, H = args.context, args.horizon
NAME = args.name or EL.nombre(args.target, args.variant, args.sza, H)
CFG = DV.leer_config(NAME)
if args.name:
    args.variant, args.sza, H = CFG['variant'], CFG['sza'], CFG['horizon']
EST = list(CFG.get('train_stations', DV.ST_TRAIN))
if args.stations is None:
    args.stations = EST + [s for s in DV.ST_EVAL if s not in EST]
SUF = '_emparejado' if args.emparejado else ''
OUT = os.path.join('inference', 'results_v5', 'atencion', NAME + SUF); os.makedirs(OUT, exist_ok=True)
t0 = time.time()
cols = DV.columnas(args.target, args.variant, args.sza, hora_local=CFG.get('hora_local', False))
G = DV.grilla(args.asignacion, B=81, context=L, horizon=H)
model, sc_t, sc_p, ck = EL.cargar_modelo(NAME)
V = EL.ventanas(args.target, G, args.stations, args.n_tercil, args.n_futuro, args.min_obs, apto_24h_only=(H == 96),
                emparejado=args.emparejado)
A = EL.preparar(V, cols, sc_t, sc_p, L, H)
n = len(V)
meta = pd.DataFrame([{k: v[k] for k in ('station', 'fuente', 'actividad', 'origin', 'dia')} for v in V])
q, cap = EL.predecir(model, sc_t, A, batch=args.batch, capturar=True, H=H)
att = np.concatenate([c['att'] for c in cap])           # (n, H, cabezas, L+H)
enc = np.concatenate([c['enc'] for c in cap])[:, :, 0, :]   # (n, L, n_enc)
dec = np.concatenate([c['dec'] for c in cap])[:, :, 0, :]   # (n, H, n_dec)
sta = np.concatenate([c['sta'] for c in cap])[:, 0, :]      # (n, n_static)
assert att.shape[0] == n and att.shape[-1] == L + H, f'forma inesperada de la atención: {att.shape}'
names_enc, names_dec, names_sta = EL.nombres_entradas(cols, model)
assert enc.shape[-1] == len(names_enc), f'{enc.shape} vs {names_enc}'
nh = att.shape[2]
A_h = att.mean(1)                                          # (n, cabezas, L+H): promedio sobre el horizonte
np.savez_compressed(os.path.join(OUT, 'heads.npz'), attn=A_h.astype(np.float16), window=np.arange(n),
                    origin=meta.origin.astype(str).to_numpy(), station=meta.station.to_numpy())
e = np.where(A['obs'], q[:, :, 1] - A['y'], np.nan)
meta['MAE'] = np.nanmean(np.abs(e), 1); meta['RMSE'] = np.sqrt(np.nanmean(e ** 2, 1))

lag_h = (L - np.arange(L)) / 4.0                           # rezago en horas de cada posición del encoder (1 = 15 min)


def metricas(w):
    """w: (n, L) atención sobre el encoder (sin normalizar). Devuelve dict de arreglos (n,)."""
    tot = w.sum(1, keepdims=True); p_ = w / np.where(tot > 0, tot, 1)
    m = lambda lo, hi: p_[:, (lag_h > lo) & (lag_h <= hi)].sum(1)
    ent = -(p_ * np.log(np.clip(p_, 1e-12, None))).sum(1) / np.log(L)
    return dict(masa_0_6h=m(0, 6), masa_0_24h=m(0, 24), masa_24_48h=m(24, 48), masa_48_72h=m(48, 72),
                masa_banda_22_26h=m(22, 26), centro_masa_h=(p_ * lag_h).sum(1), entropia=ent,
                masa_decoder=None)


rows = []
for hh in list(range(nh)) + ['media']:
    W = A_h.mean(1) if hh == 'media' else A_h[:, hh]
    mt = metricas(W[:, :L]); mt['masa_decoder'] = W[:, L:].sum(1) / W.sum(1)
    d = meta[['station', 'fuente', 'actividad']].copy(); d['cabeza'] = str(hh)
    for k_, v_ in mt.items():
        d[k_] = v_
    rows.append(d)
R = pd.concat(rows, ignore_index=True); R.to_parquet(os.path.join(OUT, 'resumen_ventanas.parquet'), index=False)
# perfiles medios por estación, fuente y cabeza (en función del rezago)
P = []
for (st, fu), g in meta.groupby(['station', 'fuente']):
    ii = g.index.to_numpy()
    for hh in list(range(nh)) + ['media']:
        W = (A_h[ii].mean(1) if hh == 'media' else A_h[ii, hh])[:, :L]
        W = W / W.sum(1, keepdims=True)
        P.append(pd.DataFrame({'station': st, 'fuente': fu, 'cabeza': str(hh), 'rezago_h': lag_h, 'peso': W.mean(0)}))
pd.concat(P, ignore_index=True).to_parquet(os.path.join(OUT, 'perfiles.parquet'), index=False)
# importancia por variable (selección de variables), por ventana, formato largo
imp = []
for nombre_, arr, tipo in ((names_enc, enc.mean(1), 'encoder'), (names_dec, dec.mean(1), 'decoder'), (names_sta, sta, 'static')):
    for j, v in enumerate(nombre_):
        imp.append(pd.DataFrame({'window': np.arange(n), 'station': meta.station, 'fuente': meta.fuente,
                                 'actividad': meta.actividad, 'tipo': tipo, 'variable': v, 'importancia': arr[:, j]}))
I = pd.concat(imp, ignore_index=True); I.to_parquet(os.path.join(OUT, 'importancia.parquet'), index=False)
meta.to_csv(os.path.join(OUT, 'ventanas.csv'), index=False)
tab = lambda d: DV.tabla_md(d, 4)
md = [f'# Atención y selección de variables — {NAME} (checkpoint {ck})\n',
      f'{n} ventanas ({meta.groupby("fuente").size().to_dict()}), las mismas de ablacion_v5.py. "bloques" = bloques de prueba '
      'intercalados (interpolar); "futuro" = 2024–2025 (extrapolar). La atención y los pesos de selección describen cómo '
      'el modelo combina sus entradas; no son una medida de importancia causal ni de dependencia (para eso, ablación y '
      'causalidad).\n',
      '## Perfil de atención (promedio de cabezas y por cabeza)\n',
      tab(R.groupby(['fuente', 'cabeza'])[['masa_0_6h', 'masa_0_24h', 'masa_24_48h', 'masa_48_72h', 'masa_banda_22_26h',
                                            'centro_masa_h', 'entropia', 'masa_decoder']].mean().reset_index()) + '\n',
      '## Selección de variables del encoder (media por fuente)\n',
      tab(I[I.tipo == 'encoder'].groupby(['fuente', 'variable']).importancia.mean().unstack(0).reset_index()
          .sort_values(by=I.fuente.unique()[0], ascending=False)) + '\n',
      '## Estáticas\n', tab(I[I.tipo == 'static'].groupby(['fuente', 'variable']).importancia.mean().unstack(0).reset_index()) + '\n',
      f'Tiempo: {time.time() - t0:.0f} s.\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
