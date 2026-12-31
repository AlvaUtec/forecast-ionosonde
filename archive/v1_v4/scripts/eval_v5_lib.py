"""
eval_v5_lib.py — utilidades comunes de la evaluación v5 (ablación, atención): carga de modelos v5, selección del
conjunto FIJO de ventanas de análisis y predicción por lotes desde arreglos (para poder barajar entradas).

Ventanas de análisis (las mismas para ablación y atención, y para Base, Helio y SZA del mismo target):
  * fuente "bloques": bloques de prueba de la partición (2000–2023). Están INTERCALADOS entre bloques de entrenamiento:
    fuera de muestra pero no futuro. Responden a la pregunta de interpolar entre bloques. Se estratifican por tercil de
    F10.7P en el origen (baja < 80, moderada < 122, alta) para poder reportar por fase solar.
  * fuente "futuro": 2024–2025, el único tramo posterior a todo lo que vio el modelo. Responde a extrapolar hacia
    adelante (y es casi todo actividad alta).
  Estaciones de entrenamiento (MILL, JICA, GRAH) y zero-shot (PRUH, EGLI); en zero-shot también solo bloques de prueba y
  2024–2025. Solo ventanas con al menos --min_obs del horizonte observado; el error se mide solo en pasos observados.
  Comparar con v4 es aproximado en ambos casos: las ventanas v5 salen de datos con control de calidad, alineación
  corregida y relleno causal.
"""
import os, sys, glob
import numpy as np
import pandas as pd
os.environ.setdefault('TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD', '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

FUT_ENC = ['hour_sin', 'hour_cos', 'dayofyear_sin', 'dayofyear_cos']   # codificadores cíclicos de Darts, en este orden


def _stubs():
    """Los checkpoints v5 guardan callbacks de train_tft_v5.py; para deserializarlos tienen que existir en __main__."""
    import __main__
    from pytorch_lightning.callbacks import Callback

    class EpocasV5(Callback):
        def __init__(self, *a, **k): pass
        def state_dict(self): return {}
        def load_state_dict(self, s): pass
    for n in ('EpocasV5', 'TimeBudgetCallback', 'StopAfterNEpochs', 'TrainLossMeter'):
        if not hasattr(__main__, n):
            setattr(__main__, n, EpocasV5)


def nombre(target, variant, sza=False, horizon=24):
    return (f"TFT_v5_{'Helio' if variant == 'helio' else 'Base'}{'_SZA' if sza else ''}"
            f"{'_H96' if horizon == 96 else ''}_{target}")


def cargar_modelo(name, ckpt='bestval'):
    _stubs()
    from ckpt_utils import resolve_bestval_ckpt, load_training_scalers
    import datos_v5 as DV
    ck = resolve_bestval_ckpt(os.path.join('checkpoints', name, 'checkpoints')) if ckpt == 'bestval' else ckpt
    m = DV.clase_modelo(DV.leer_config(name).get('arch', 'tft')).load_from_checkpoint(model_name=name, work_dir='checkpoints', best=False, file_name=ck)
    import torch
    if not torch.cuda.is_available():
        m.to_cpu()                                    # nodo sin GPU (jobs de CPU): el trainer guardado pedía 'gpu'
    sc_t, sc_p = load_training_scalers('checkpoints', name)
    return m, sc_t, sc_p, ck


H_EMP, H_CORTO = 96, 24      # contraste de horizonte: ventanas elegidas como si el horizonte fuera 96


def ventanas(target, G, stations, n_tercil=100, n_futuro=100, min_obs=0.5, seed=2026,
             data_dir='TFT_Chunks_v5', helio_dir='TFT_Chunks_v5_Helio', apto_24h_only=False, emparejado=False):
    """Lista de dicts {station, fuente, actividad, origin, w (DataFrame de contexto+horizonte), dia}.

    emparejado=True (contraste 6 h contra 24 h): los orígenes se eligen SIEMPRE con la regla de 24 h, sea cual sea el
    horizonte del modelo: solo chunks apto_24h, tramos de al menos L + 96 pasos, orígenes cada 96 pasos y al menos
    min_obs observado tanto en las primeras 24 como en las 96 posiciones del horizonte. Con la misma semilla, los
    modelos de 6 h y de 24 h reciben exactamente los mismos orígenes y contextos; cada uno se evalúa en su horizonte
    (w se recorta a L + H del modelo). El horizonte es lo único que cambia."""
    L, H = G['context'], G['horizon']
    Hs = H_EMP if emparejado else H
    assert H <= Hs, 'el horizonte del modelo no puede superar al de selección'
    Gs = dict(G, horizon=Hs)
    rng = np.random.default_rng(seed)
    out = []
    for st in stations:
        segs = DV.segmentos_estacion(st, target, Gs, data_dir, helio_dir, apto_24h_only=(apto_24h_only or emparejado))
        cand = []
        for s in segs:
            if s['split'] not in ('test', 'test_futuro'):
                continue
            df = s['df']; n = len(df) - L - Hs + 1
            if n <= 0:
                continue
            obs = (df[f'fill_{target}'].to_numpy() == 0).astype(np.int64)
            co = np.concatenate([[0], np.cumsum(obs)])
            a = np.arange(0, n, Hs)                                        # orígenes sin solape dentro del tramo
            frac = (co[a + L + Hs] - co[a + L]) / Hs
            if emparejado:
                frac = np.minimum(frac, (co[a + L + H_CORTO] - co[a + L]) / H_CORTO)
            f = df['F107P_prev'].to_numpy()[a + L - 1]
            act = np.where(f < DV.TERCILES_F107P[0], 'baja', np.where(f < DV.TERCILES_F107P[1], 'moderada', 'alta'))
            for k in np.where(frac >= min_obs)[0]:
                cand.append((s['split'], act[k], s, int(a[k])))
        if not cand:
            continue
        C = pd.DataFrame([(c[0], c[1], i) for i, c in enumerate(cand)], columns=['split', 'act', 'i'])
        elegidas = []
        for act, g in C[C.split == 'test'].groupby('act'):
            elegidas += list(g.i.to_numpy()[rng.choice(len(g), min(n_tercil, len(g)), replace=False)])
        g = C[C.split == 'test_futuro']
        if len(g):
            elegidas += list(g.i.to_numpy()[rng.choice(len(g), min(n_futuro, len(g)), replace=False)])
        for i in sorted(elegidas):
            split, act, s, a = cand[i]
            w = s['df'].iloc[a:a + L + H]
            out.append(dict(station=st, fuente='bloques' if split == 'test' else 'futuro', actividad=act,
                            origin=w.index[L - 1], w=w, dia=w.index[L].normalize()))
    return out


def preparar(V, cols, sc_t, sc_p, L, H):
    """Arreglos en la escala del modelo: T (n,L) target escalado del contexto, P (n,L+H,C), F (n,L+H,Cf) o None,
    S (n,3) estáticas, y (n,H) verdad sin escalar, obs (n,H), y las plantillas TimeSeries de cada ventana."""
    from darts import TimeSeries
    T, P, F, S, Y, O, tmpl = [], [], [], [], [], [], []
    for v in V:
        w = v['w']
        stat = pd.DataFrame({c: [float(w[c].iloc[0])] for c in cols['static']}).astype(np.float32)
        t = sc_t.transform(TimeSeries.from_dataframe(w.iloc[:L], value_cols=[cols['target']], static_covariates=stat).astype(np.float32))
        p = sc_p.transform(TimeSeries.from_dataframe(w, value_cols=cols['past']).astype(np.float32))
        f = TimeSeries.from_dataframe(w, value_cols=cols['future']).astype(np.float32) if cols['future'] else None
        T.append(t.values()[:, 0]); P.append(p.values()); S.append(stat.to_numpy()[0])
        if f is not None:
            F.append(f.values())
        Y.append(w[cols['target']].to_numpy()[L:]); O.append(w[f"fill_{cols['target']}"].to_numpy()[L:] == 0)
        tmpl.append((t, p, f))
    return dict(T=np.array(T), P=np.array(P), F=(np.array(F) if F else None), S=np.array(S, dtype=np.float32),
                y=np.array(Y), obs=np.array(O), tmpl=tmpl)


def predecir(model, sc_t, A, T=None, P=None, F=None, S=None, idx=None, batch=1024, capturar=False, H=24):
    """Cuantiles (q0.1, q0.5, q0.9) sin escalar para las ventanas idx. T, P, F, S son arreglos COMPLETOS (mismo n que A),
    opcionalmente modificados (barajados); por defecto los de A. capturar=True devuelve además los pesos internos del
    TFT por lote: atención por cabeza (B, H, cabezas, L+H) y selección de variables del encoder, decoder y estáticas."""
    from darts import TimeSeries
    idx = np.arange(len(A['tmpl'])) if idx is None else np.asarray(idx)
    T = A['T'] if T is None else T; P = A['P'] if P is None else P
    F = A['F'] if F is None else F; S = A['S'] if S is None else S
    q = np.zeros((len(idx), H, 3), np.float32); cap = []
    mm = model.model
    for b in range(0, len(idx), batch):
        ii = idx[b:b + batch]
        ss, pp, ff = [], [], []
        for i in ii:
            t0, p0, f0 = A['tmpl'][i]
            st = pd.DataFrame([S[i]], columns=t0.static_covariates.columns).astype(np.float32)
            ss.append(t0.with_values(T[i].reshape(-1, 1, 1).astype(np.float32)).with_static_covariates(st))
            pp.append(p0.with_values(P[i][:, :, None].astype(np.float32)))
            if f0 is not None:
                ff.append(f0.with_values(F[i][:, :, None].astype(np.float32)))
        pr = model.predict(n=H, series=ss, past_covariates=pp, future_covariates=(ff or None), num_samples=1,
                           predict_likelihood_parameters=True, batch_size=len(ii), verbose=False)
        mmx = sc_t._fitted_params[0]                     # MinMaxScaler global (v5): x = (x_esc − min_) / scale_
        for k, x in enumerate(pr):
            v = x.values(copy=False).reshape(H, -1)
            q[b + k] = (v[:, [0, v.shape[1] // 2, v.shape[1] - 1]] - mmx.min_[0]) / mmx.scale_[0]
        if capturar:
            cap.append(dict(att=mm._attn_out_weights.detach().float().cpu().numpy(),
                            enc=mm._encoder_sparse_weights.detach().float().cpu().numpy(),
                            dec=mm._decoder_sparse_weights.detach().float().cpu().numpy(),
                            sta=mm._static_covariate_var.detach().float().cpu().numpy()))
    return (q, cap) if capturar else q


def nombres_entradas(cols, model=None):
    """Nombres de las variables del encoder, decoder y estáticas en el orden en que el TFT las pesa: target, covariables
    pasadas, covariables futuras del usuario y después los codificadores cíclicos de Darts (que se apilan al final)."""
    enc_fut = FUT_ENC
    if model is not None and getattr(model, 'encoders', None) is not None:
        enc_fut = [c.replace('darts_enc_fc_cyc_', '') for c in model.encoders.future_components]
    enc = [cols['target']] + list(cols['past']) + list(cols['future']) + list(enc_fut)
    dec = list(cols['future']) + list(enc_fut)
    return enc, dec, list(cols['static'])
