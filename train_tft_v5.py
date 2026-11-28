"""
TFT Ionosfera v5 — Fase 2 (nov-2026). Parte de train_tft_v4.py (reanudación arreglada, scaler global, train_loss) y cambia:
  * Datos: TFT_Chunks_v5 (preprocesamiento congelado, b7d3370; docs/datos_v5.md), vía inference/scripts/datos_v5.py.
  * Partición por bloques de calendario de 81 días (E14) con purga y embargo; 2024–2025 aparte. Se verifica que no haya
    fuga antes de entrenar y se aborta si la hay.
  * Pérdida enmascarada: sample_weight = 1 donde el target está observado (fill = 0) y 0 en los rellenos, también en
    validación. Darts promedia la pérdida sobre TODOS los pasos (también los de peso 0), así que una ventana con 6 de 24
    pasos observados pesa 4 veces menos que una con 24 de 24: un peso implícito por fracción observada (se declara en
    la metodología).
  * Entradas: banderas de relleno por variable en lugar de is_missing global; en Helio solo forzantes causales
    (Kp_prev, F107P_prev, Dst_prev, SN_prev); --sza agrega cosSZA como covariable futura.
  * Contexto 288 (72 h); --horizon 24 (principal) o 96 (comparación con LIFT, solo chunks aptos).
  * Validación sobre un subconjunto FIJO de ventanas estratificado por estación × tercil de F10.7P (el mismo en todas
    las épocas y para Base y Helio del mismo target).
  * Épocas de --batches_per_epoch lotes; en cada corrida se encadenan épocas hasta agotar --run_hours (presupuesto
    medido en la corrida) y el early stopping (paciencia en épocas) se decide en el propio script, con el historial de
    resume_log.csv. Así una corrida de 6 h hace ~5 h de entrenamiento y se reanuda pocas veces.
  * --smoke: corrida corta para medir tiempo por lote y de validación (modelo aparte, *_smoke).
  * --seed (v4 no tenía).
  * 15-nov (revisión de supuestos): --train_stations (rotación, 6 estaciones; exige --tag), --hora_local (hora solar
    local como covariable futura en lugar del codificador de hora UT), --hidden/--dropout/--lr (ajuste ligero), y un
    checkpoint por época (ep-epoch=N.ckpt). Lightning 2.6 solo reescribe last-epoch cuando el top-k guardó algo, así
    que con save_top_k=1 el "last" era siempre el mejor: una reanudación habría vuelto a la mejor época. Ahora se
    reanuda desde la época más reciente. Cada modelo deja checkpoints/<modelo>/config_v5.json.
"""
import os, sys, glob, re, csv, json, time, logging, warnings, argparse, pickle, shutil
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"
# torch >= 2.6 carga checkpoints con weights_only=True y rechaza las clases de Darts; los checkpoints son nuestros
os.environ.setdefault("TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD", "1")
T_START = time.time()
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inference', 'scripts'))
import datos_v5 as DV

p = argparse.ArgumentParser(description="TFT Ionosfera v5")
p.add_argument('--target', required=True, choices=['foF2', 'hF2', 'hmF2'])
p.add_argument('--variant', required=True, choices=['base', 'helio'])
p.add_argument('--sza', action='store_true')
p.add_argument('--horizon', type=int, default=24)
p.add_argument('--context', type=int, default=288)
p.add_argument('--margin_days', type=float, default=5.0)
p.add_argument('--name', default=None)
p.add_argument('--batch', type=int, default=256)
p.add_argument('--batches_per_epoch', type=int, default=4000)
p.add_argument('--run_hours', type=float, default=5.2, help='presupuesto de la corrida (sin contar el margen del job)')
p.add_argument('--patience', type=int, default=3, help='épocas sin mejorar val_loss')
p.add_argument('--max_epochs', type=int, default=60)
p.add_argument('--val_windows', type=int, default=27000)
p.add_argument('--seed', type=int, default=42)
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--helio_dir', default='TFT_Chunks_v5_Helio')
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--smoke', action='store_true', help='mide tiempos: 2 épocas de --smoke_batches, fracción de chunks')
p.add_argument('--smoke_batches', type=int, default=300)
p.add_argument('--smoke_frac', type=float, default=0.3)
p.add_argument('--check_only', action='store_true', help='solo construye datos y corre los chequeos (CPU)')
p.add_argument('--accelerator', default='gpu')
p.add_argument('--num_workers', type=int, default=4, help='procesos del DataLoader (el job pide 8 CPU)')
p.add_argument('--train_stations', nargs='*', default=None, help='por defecto MILL JICA GRAH; otra lista exige --tag')
p.add_argument('--hora_local', action='store_true', help='hora solar local como covariable futura en vez de hora UT')
p.add_argument('--hidden', type=int, default=64)
p.add_argument('--dropout', type=float, default=0.1)
p.add_argument('--lr', type=float, default=1e-3)
p.add_argument('--tag', default='', help='sufijo del nombre (obligatorio si cambian las estaciones)')
p.add_argument('--print_name', action='store_true', help='imprime el nombre del modelo y sale (lo usa job_v5.sh)')
p.add_argument('--arch', default='tft', choices=['tft', 'dlinear', 'nlinear', 'transformer', 'tide', 'nhits'],
               help='E26: arquitectura de Darts con el mismo flujo (datos, pérdida cuantílica, parada). transformer y nhits no '
                    'admiten covariables futuras ni estáticas: la hora local pasa a covariable pasada y las estáticas se ignoran')
args = p.parse_args()

L, H = args.context, args.horizon
EST = args.train_stations or list(DV.ST_TRAIN)
assert EST == list(DV.ST_TRAIN) or args.tag or args.name, '--train_stations distinto del trío exige --tag'
NAME = args.name or DV.nombre_modelo(args.target, args.variant, args.sza, H, args.hora_local, args.seed, args.hidden,
                                     args.dropout, args.lr, args.tag, args.arch)
if args.print_name:
    print(NAME); sys.exit(0)
if args.smoke:
    NAME += '_smoke'
WORK_DIR = 'checkpoints'
MODEL_DIR = os.path.join(WORK_DIR, NAME)
CKPT_DIR = os.path.join(MODEL_DIR, 'checkpoints')
SCALER_PATH = os.path.join(MODEL_DIR, 'scalers.pkl')
RESUME_LOG = os.path.join(MODEL_DIR, 'resume_log.csv')
DONE_FILE = os.path.join(MODEL_DIR, 'DONE')
OUT_DIR = os.path.join('inference', 'results_v5', 'train'); os.makedirs(OUT_DIR, exist_ok=True)
if args.smoke and os.path.exists(MODEL_DIR):
    shutil.rmtree(MODEL_DIR)
os.makedirs(MODEL_DIR, exist_ok=True)

cols = DV.columnas(args.target, args.variant, args.sza, hora_local=args.hora_local, arch=args.arch)
print('=' * 70)
print(f'TFT v5 — {NAME} | target {args.target} | contexto {L} | horizonte {H} | batch {args.batch} | seed {args.seed}')
print(f'past: {cols["past"]}\nfuture: {cols["future"]} + codificadores hora/día del año | static: {cols["static"]}')
print('=' * 70, flush=True)

# ── DATOS ─────────────────────────────────────────────────────────────────────
G = DV.grilla(args.asignacion, B=81, context=L, horizon=H, margin_days=args.margin_days)
segs = []
for st in EST:
    segs += DV.segmentos_estacion(st, args.target, G, args.data_dir, args.helio_dir, apto_24h_only=(H == 96),
                                  frac=(args.smoke_frac if args.smoke else 1.0), seed=args.seed)
chk = DV.verificar(segs, G, args.target, cols)
vt, vv = DV.ventanas(segs, 'train', G), DV.ventanas(segs, 'val', G)
val_idx, val_tabla = DV.subconjunto_val(segs, G, args.target, n_total=int(args.val_windows * len(EST) / 3))
print(f'chequeos: {chk}')
print(f'ventanas train {vt} (total {sum(vt.values()):,}) | val {vv} (total {sum(vv.values()):,})')
print(f'subconjunto de validación ({len(val_idx):,} ventanas):\n{val_tabla.to_string(index=False)}', flush=True)
info = dict(name=NAME, target=args.target, variant=args.variant, sza=args.sza, context=L, horizon=H, cols=cols,
            chequeos=chk, ventanas_train=vt, ventanas_val=vv, val_subconjunto=val_tabla.to_dict('records'),
            series={s: sum(1 for x in segs if x['split'] == s) for s in ('train', 'val', 'test', 'test_futuro')},
            t_carga_s=round(time.time() - T_START, 1))
assert all(vv.get(s, 0) > 0 for s in EST), f'estación sin ventanas de validación: {vv}'
CONFIG = dict(name=NAME, target=args.target, variant=args.variant, sza=args.sza, hora_local=args.hora_local, horizon=H,
              context=L, train_stations=EST, seed=args.seed, hidden=args.hidden, dropout=args.dropout, lr=args.lr,
              cols=cols, val_windows=len(val_idx), arch=args.arch)
info['config'] = CONFIG
with open(os.path.join(MODEL_DIR, 'config_v5.json'), 'w') as f:
    json.dump(CONFIG, f, indent=1)
with open(os.path.join(OUT_DIR, f'{NAME}_datos.json'), 'w') as f:
    json.dump(info, f, indent=1, default=str)
if args.check_only:
    print('[check_only] datos y chequeos OK.'); sys.exit(0)

# ── SERIES DE DARTS ───────────────────────────────────────────────────────────
from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel
from darts.utils.likelihood_models.torch import QuantileRegression
import pytorch_lightning as pl
from pytorch_lightning.callbacks import ModelCheckpoint, Callback


def a_series(s):
    df = s['df']
    stat = pd.DataFrame({c: [float(df[c].iloc[0])] for c in cols['static']}).astype(np.float32)
    t = TimeSeries.from_dataframe(df, value_cols=[args.target], static_covariates=stat).astype(np.float32)
    pc = TimeSeries.from_dataframe(df, value_cols=cols['past']).astype(np.float32)
    fc = TimeSeries.from_dataframe(df, value_cols=cols['future']).astype(np.float32) if cols['future'] else None
    w = TimeSeries.from_times_and_values(t.time_index, DV.pesos(df, args.target).reshape(-1, 1)).astype(np.float32)
    return t, pc, fc, w


tr = [a_series(s) for s in segs if s['split'] == 'train']
va_map = {i: a_series(s) for i, s in enumerate(segs) if s['split'] == 'val'}
if os.path.exists(SCALER_PATH):
    with open(SCALER_PATH, 'rb') as f:
        sc_t, sc_p = pickle.load(f)
else:
    sc_t, sc_p = Scaler(global_fit=True), Scaler(global_fit=True)
    sc_t.fit([x[0] for x in tr]); sc_p.fit([x[1] for x in tr])
    with open(SCALER_PATH, 'wb') as f:
        pickle.dump((sc_t, sc_p), f)
TR_T = sc_t.transform([x[0] for x in tr]); TR_P = sc_p.transform([x[1] for x in tr])
TR_F = [x[2] for x in tr] if cols['future'] else None
TR_W = [x[3] for x in tr]
# validación: se escala la serie completa y después se cortan las ventanas fijas
va_sc = {i: (sc_t.transform(v[0]), sc_p.transform(v[1]), v[2], v[3]) for i, v in va_map.items()}
VA_T, VA_P, VA_F, VA_W = [], [], [], []
for i, a in val_idx:
    t, pc, fc, w = va_sc[i]
    VA_T.append(t[int(a):int(a) + L + H]); VA_P.append(pc[int(a):int(a) + L + H]); VA_W.append(w[int(a):int(a) + L + H])
    if fc is not None:
        VA_F.append(fc[int(a):int(a) + L + H])
VA_F = VA_F or None
print(f'series: train {len(TR_T)} | val {len(VA_T)} ventanas fijas | preparación {time.time() - T_START:.0f}s', flush=True)


# ── CALLBACKS ─────────────────────────────────────────────────────────────────
class TimeBudgetCallback(Callback):          # stub para deserializar checkpoints viejos
    def __init__(self, *a, **k): pass
    def state_dict(self): return {}
    def load_state_dict(self, s): pass


class EpocasV5(Callback):
    """Registra cada época en resume_log.csv, decide el early stopping con TODO el historial y detiene la corrida antes
    de que la siguiente época se pase del presupuesto. Mide tiempo por lote (para --smoke)."""

    def __init__(self, budget_s, patience, smoke=False):
        self.budget_s, self.patience, self.smoke = budget_s, patience, smoke
        self.t_ep = None; self.durs = []; self.tb = []; self._t = None; self.tot = 0.0; self.n = 0; self.t_val0 = None
        self.val_s = []

    def state_dict(self): return {}
    def load_state_dict(self, s): pass

    def on_train_epoch_start(self, trainer, pm):
        self.t_ep = time.time(); self.tot, self.n = 0.0, 0

    def on_train_batch_start(self, trainer, pm, batch, bi):
        self._t = time.time()

    def on_train_batch_end(self, trainer, pm, out, batch, bi):
        self.tb.append(time.time() - self._t)
        loss = out['loss'] if isinstance(out, dict) else out
        try:
            self.tot += float(loss.detach().cpu()); self.n += 1
        except Exception:
            pass

    def on_validation_epoch_start(self, trainer, pm):
        self.t_val0 = time.time()

    def on_validation_epoch_end(self, trainer, pm):
        if trainer.sanity_checking:
            return
        self.val_s.append(time.time() - self.t_val0)
        vl = trainer.callback_metrics.get('val_loss')
        vl = float(vl) if vl is not None else float('nan')
        tl = self.tot / self.n if self.n else float('nan')
        nuevo = not os.path.exists(RESUME_LOG)
        with open(RESUME_LOG, 'a', newline='') as f:
            w = csv.writer(f)
            if nuevo:
                w.writerow(['timestamp', 'slurm_job_id', 'epoch', 'global_step', 'val_loss', 'train_loss', 'epoch_s'])
            w.writerow([pd.Timestamp.now().isoformat(), os.environ.get('SLURM_JOB_ID', '-'), trainer.current_epoch,
                        trainer.global_step, f'{vl:.6f}', f'{tl:.6f}', round(time.time() - self.t_ep, 1)])
        d = pd.read_csv(RESUME_LOG)
        since = len(d) - 1 - int(d['val_loss'].idxmin())
        print(f'[época {trainer.current_epoch}] val_loss={vl:.6f} train_loss={tl:.6f} | sin mejorar: {since} | '
              f'{time.time() - self.t_ep:.0f}s', flush=True)
        if since >= self.patience and not self.smoke:
            open(DONE_FILE, 'w').write(f'early stopping: {since} épocas sin mejorar\n')
            trainer.should_stop = True

    def on_train_epoch_end(self, trainer, pm):
        self.durs.append(time.time() - self.t_ep)
        elapsed = time.time() - T_START
        if elapsed + 1.15 * max(self.durs) > self.budget_s:
            print(f'[presupuesto] {elapsed / 3600:.2f} h usadas; la próxima época no cabe → fin de corrida.', flush=True)
            trainer.should_stop = True


def resolve_last_ckpt(d):
    """Checkpoint más reciente: el por época (ep-epoch=N) o el last de Darts, el de mayor época."""
    c = glob.glob(os.path.join(d, 'last-epoch=*.ckpt')) + glob.glob(os.path.join(d, 'ep-epoch=*.ckpt'))
    if not c:
        return None
    ep = lambda f: int(re.search(r'epoch=(\d+)\.ckpt', os.path.basename(f)).group(1))
    return os.path.basename(max(c, key=lambda f: (ep(f), os.path.basename(f).startswith('ep-'), os.path.getmtime(f))))


def ckpt_por_epoca():
    return ModelCheckpoint(dirpath=CKPT_DIR, filename='ep-{epoch}', save_top_k=-1, every_n_epochs=1, monitor=None)


def darts_ckpt_cb():
    cb = ModelCheckpoint(dirpath=CKPT_DIR, save_last=True, monitor='val_loss', filename='best-{epoch}-{val_loss:.4f}')
    cb.CHECKPOINT_NAME_LAST = 'last-{epoch}'
    return cb


budget = (0.25 if args.smoke else args.run_hours) * 3600
epocas = EpocasV5(budget, args.patience, smoke=args.smoke)
bpe = args.smoke_batches if args.smoke else args.batches_per_epoch
OVR = {'accelerator': args.accelerator, 'devices': 1, 'enable_progress_bar': False, 'log_every_n_steps': 200,
       'limit_train_batches': bpe, 'limit_val_batches': 1.0, 'enable_checkpointing': True, 'default_root_dir': MODEL_DIR}
max_ep = 2 if args.smoke else args.max_epochs
if os.path.exists(DONE_FILE):
    print(f'[!] {DONE_FILE} existe: el modelo ya terminó.'); sys.exit(0)
ck = resolve_last_ckpt(CKPT_DIR) if os.path.isdir(CKPT_DIR) else None
if ck:
    print(f'[+] Reanudando desde {ck}', flush=True)
    model = DV.clase_modelo(args.arch).load_from_checkpoint(model_name=NAME, work_dir=WORK_DIR, best=False, file_name=ck)
    tp = model.trainer_params
    cbs = [c for c in tp.get('callbacks', []) if isinstance(c, ModelCheckpoint)] or [darts_ckpt_cb()]
    if not any(getattr(c, 'filename', '') == 'ep-{epoch}' for c in cbs):
        cbs.append(ckpt_por_epoca())
    for c in cbs:
        c.dirpath = CKPT_DIR
    tp.update(OVR); tp['callbacks'] = cbs + [epocas]
    model.n_epochs = max_ep; tp['max_epochs'] = max_ep
    assert model.load_ckpt_path is not None
else:
    print('[*] Modelo desde cero.', flush=True)
    enc = ['dayofyear'] if args.hora_local else ['hour', 'dayofyear']
    comun = dict(input_chunk_length=L, output_chunk_length=H, batch_size=args.batch, n_epochs=max_ep,
                 add_encoders={'cyclic': {('past' if args.arch in DV.ARCH_SIN_FUTURO else 'future'): enc}},
                 likelihood=QuantileRegression([0.1, 0.5, 0.9]), optimizer_kwargs={'lr': args.lr},
                 random_state=args.seed, model_name=NAME, work_dir=WORK_DIR, save_checkpoints=True, force_reset=False,
                 pl_trainer_kwargs={**OVR, 'callbacks': [ckpt_por_epoca(), epocas]})
    # E26: hiperparámetros por defecto de cada arquitectura, de tamaño comparable al TFT (hidden 64); se ajustan solo con validación
    ESPEC = {'tft': dict(hidden_size=args.hidden, lstm_layers=2, num_attention_heads=4, dropout=args.dropout),
             'dlinear': dict(kernel_size=25, const_init=True, use_static_covariates=True),
             'nlinear': dict(normalize=False, const_init=True, use_static_covariates=True),  # normalize=True no admite likelihood
             'transformer': dict(d_model=args.hidden, nhead=4, num_encoder_layers=2, num_decoder_layers=2, dim_feedforward=2 * args.hidden, dropout=args.dropout),
             'tide': dict(num_encoder_layers=1, num_decoder_layers=1, decoder_output_dim=16, hidden_size=2 * args.hidden,
                          temporal_width_past=4, temporal_width_future=4, use_layer_norm=True, dropout=args.dropout, use_static_covariates=True),
             'nhits': dict(num_stacks=3, num_blocks=1, num_layers=2, layer_widths=4 * args.hidden, dropout=args.dropout)}
    model = DV.clase_modelo(args.arch)(**comun, **ESPEC[args.arch])

print('\n=== FIT ===', flush=True)
model.fit(series=TR_T, past_covariates=TR_P, future_covariates=TR_F, sample_weight=TR_W,
          val_series=VA_T, val_past_covariates=VA_P, val_future_covariates=VA_F, val_sample_weight=VA_W,
          verbose=False,
          dataloader_kwargs={'num_workers': args.num_workers, 'pin_memory': args.accelerator == 'gpu',
                             'persistent_workers': args.num_workers > 0})
trn = model.trainer
print(f'FIN DE CORRIDA — epoch={trn.current_epoch} global_step={trn.global_step} | {(time.time() - T_START) / 3600:.2f} h',
      flush=True)

if args.smoke:
    tb = np.array(epocas.tb[20:] if len(epocas.tb) > 40 else epocas.tb)
    s_lote = float(np.median(tb)); val_s = float(np.median(epocas.val_s)) if epocas.val_s else float('nan')
    util = args.run_hours * 3600 - info['t_carga_s'] * (1 / args.smoke_frac)
    lotes_corrida = int(util / (s_lote + val_s / args.batches_per_epoch))
    res = dict(info, s_por_lote_mediana=s_lote, s_por_lote_media=float(tb.mean()), s_validacion=val_s,
               lotes_validacion=int(np.ceil(len(VA_T) / args.batch)),
               lotes_por_corrida_estimados=lotes_corrida,
               epocas_de_4000_por_corrida=round(lotes_corrida / args.batches_per_epoch, 1),
               nota='s_por_lote incluye carga del lote; util descuenta la carga de datos escalada a todos los chunks')
    with open(os.path.join(OUT_DIR, f'{NAME}_tiempos.json'), 'w') as f:
        json.dump(res, f, indent=1, default=str)
    print(json.dumps({k: res[k] for k in ('s_por_lote_mediana', 's_validacion', 'lotes_por_corrida_estimados',
                                          'epocas_de_4000_por_corrida')}, indent=1), flush=True)
print('Entrenamiento finalizado.', flush=True)
