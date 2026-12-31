"""
val_completa_v5.py — ¿el early stopping dispara sobre ruido de validación? (GPU, corto). Para un modelo con
checkpoint por época (ep-epoch=N.ckpt, desde el 15-nov) evalúa cada época sobre:
  * el subconjunto fijo de validación del entrenamiento (27 000 ventanas en el trío), y
  * la validación COMPLETA (todas las ventanas de validación, orígenes cada --stride pasos).
Métrica: pinball medio de los tres cuantiles y MAE de la mediana, solo pasos observados, en unidades del target.
Por época: valor, diferencia con la mejor época y su IC 95 % por bootstrap de días (pareado entre épocas), y si la
mejor época cambia entre el subconjunto y la validación completa.
Salida: inference/results_v5/val_completa/{MODELO}/ (por_epoca.csv, resumen.md)
"""
import os, sys, glob, re, argparse, time
import numpy as np
import pandas as pd
os.environ.setdefault('TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD', '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV
import eval_v5_lib as EL

p = argparse.ArgumentParser()
p.add_argument('--name', required=True)
p.add_argument('--stride', type=int, default=2)
p.add_argument('--batch', type=int, default=2048)
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--helio_dir', default='TFT_Chunks_v5_Helio')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
CFG = DV.leer_config(args.name)
T, L, H = CFG['target'], CFG['context'], CFG['horizon']
cols = DV.columnas(T, CFG['variant'], CFG['sza'], hora_local=CFG.get('hora_local', False), arch=CFG.get('arch', 'tft'))
OUT = os.path.join('inference', 'results_v5', 'val_completa', args.name); os.makedirs(OUT, exist_ok=True)
t0 = time.time()
G = DV.grilla(args.asignacion, B=81, context=L, horizon=H)
segs = []
for st in CFG.get('train_stations', DV.ST_TRAIN):
    segs += DV.segmentos_estacion(st, T, G, args.data_dir, args.helio_dir, apto_24h_only=(H == 96))
sub_idx, _ = DV.subconjunto_val(segs, G, T, n_total=int(27000 * len(CFG.get('train_stations', DV.ST_TRAIN)) / 3))
sub = set((int(i), int(a)) for i, a in sub_idx)
V, es_sub = [], []
for i, s in enumerate(segs):
    if s['split'] != 'val':
        continue
    df = s['df']; n = len(df) - L - H + 1
    if n <= 0:
        continue
    obs = (df[f'fill_{T}'].to_numpy() == 0)
    starts = sorted(set(range(0, n, args.stride)) | {a for (j, a) in sub if j == i})
    for a in starts:
        if not obs[a + L:a + L + H].any():
            continue
        w = df.iloc[a:a + L + H]
        V.append(dict(station=s['station'], w=w, dia=w.index[L].normalize())); es_sub.append((i, a) in sub)
es_sub = np.array(es_sub)
ck = sorted(glob.glob(os.path.join('checkpoints', args.name, 'checkpoints', 'ep-epoch=*.ckpt')),
            key=lambda f: int(re.search(r'epoch=(\d+)', f).group(1)))
assert ck, 'el modelo no tiene checkpoints por época (solo los entrenados desde el 15-nov)'
print(f'{args.name}: {len(V):,} ventanas de validación ({es_sub.sum():,} del subconjunto); {len(ck)} épocas ({time.time() - t0:.0f}s)', flush=True)
EL._stubs()
from darts.models import TFTModel
from ckpt_utils import load_training_scalers
sc_t, sc_p = load_training_scalers('checkpoints', args.name)
A = EL.preparar(V, cols, sc_t, sc_p, L, H)
dias = np.array([v['dia'] for v in V])
P, M = {}, {}
for f in ck:
    ep = int(re.search(r'epoch=(\d+)', f).group(1))
    m = TFTModel.load_from_checkpoint(model_name=args.name, work_dir='checkpoints', best=False, file_name=os.path.basename(f))
    q = EL.predecir(m, sc_t, A, batch=args.batch, H=H)
    y, o = A['y'], A['obs']
    pin = sum(np.maximum(tau * (y - q[:, :, j]), (tau - 1) * (y - q[:, :, j])) for j, tau in enumerate((0.1, 0.5, 0.9))) / 3
    P[ep] = np.where(o, pin, 0).sum(1); M[ep] = np.where(o, np.abs(y - q[:, :, 1]), 0).sum(1)
    print(f'  época {ep} ({time.time() - t0:.0f}s)', flush=True)
nobs = A['obs'].sum(1)
rng = np.random.default_rng(0)
filas = []
for univ, mk in [('subconjunto', es_sub), ('completa', np.ones(len(V), bool))]:
    ud, inv = np.unique(dias[mk], return_inverse=True)
    I = rng.integers(0, len(ud), (args.n_boot, len(ud)))
    nd = np.bincount(inv, nobs[mk])
    met = {ep: np.bincount(inv, P[ep][mk]) for ep in P}
    mae = {ep: np.bincount(inv, M[ep][mk]) for ep in M}
    val = {ep: met[ep].sum() / nd.sum() for ep in met}
    best = min(val, key=val.get)
    for ep in sorted(val):
        dif = (met[ep][I].sum(1) - met[best][I].sum(1)) / nd[I].sum(1)
        filas.append(dict(universo=univ, n_ventanas=int(mk.sum()), epoca=ep, pinball=val[ep], MAE=mae[ep].sum() / nd.sum(),
                          dif_vs_mejor=val[ep] - val[best], dif_lo=np.percentile(dif, 2.5), dif_hi=np.percentile(dif, 97.5),
                          mejor=ep == best))
R = pd.DataFrame(filas); R.to_csv(os.path.join(OUT, 'por_epoca.csv'), index=False)
log = pd.read_csv(os.path.join('checkpoints', args.name, 'resume_log.csv'))
bs, bc = R[R.mejor & (R.universo == 'subconjunto')].epoca.iloc[0], R[R.mejor & (R.universo == 'completa')].epoca.iloc[0]
md = [f'# Validación completa contra subconjunto — {args.name}\n',
      f'Mejor época: subconjunto {bs}, validación completa {bc}; en el entrenamiento (val_loss de Darts) {int(log.epoch[log.val_loss.idxmin()])}. '
      'Una diferencia con IC que cruza 0 es indistinguible de la mejor.\n', DV.tabla_md(R, 5) + '\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
