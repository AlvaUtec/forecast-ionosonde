"""
fuga_interpolacion_v4.py — cuánto infló la interpolación spline las cifras v4 (E14, opción b). Solo CPU.

En TFT_Chunks_Ready los huecos se rellenaron con interpolate('cubicspline', limit=12): el valor interpolado en el
último paso del contexto usa la medición que viene DESPUÉS del hueco, que puede caer dentro del horizonte. Este
script clasifica el origen de cada pronóstico v4 existente (último paso del contexto = instante pronosticado −
horizon_step) con la reconstrucción exacta del preprocesamiento v4 (fidelidad 100 %, E14):
  obs_limpio      origen observado y sin ningún paso no observado en los 12 pasos previos
  obs_tras_hueco  origen observado, con algún paso interpolado o rellenado en los 12 previos (control: misma
                  cercanía a un hueco, pero sin información futura)
  spline          origen interpolado con spline y no marcado (is_missing = 0): contiene información futura
  ffill           origen rellenado con forward-fill y marcado (is_missing = 1): sin información futura
Para spline se separa d <= h (la medición que usó la interpolación cae en o antes del instante pronosticado) y d > h.
Solo se evalúan instantes pronosticados OBSERVADOS en la rejilla exacta (sin spline ni ffill en la verdad).

Salidas en inference/results_v4/fuga_interpolacion/:
  por_clase.csv      MAE por target, modelo, grupo, horizonte y clase de origen; también la persistencia (último
                     valor del contexto), que con origen spline también recibe la información futura
  contraste.csv      MAE(spline) − MAE(obs_tras_hueco) a 15 min y en las 24 horas, con IC 95 % por bootstrap de días
  (cada tabla trae los dos grupos y cada estación por separado: el agrupado mezcla el peso de GRAH, con 45 % de
   orígenes spline en 2024–2025)
  inflacion.csv      MAE "como se reportó en v4" (verdad con is_missing = 0, todos los orígenes) frente a MAE limpio
                     (verdad observada y origen no spline), y la parte de cada efecto
  resumen.md
Uso:   python inference/scripts/fuga_interpolacion_v4.py [--targets ...] [--period_start 2024-01-01]
"""
import os, sys, glob, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--res', default='results_v4')
p.add_argument('--targets', nargs='*', default=L.TARGETS)
p.add_argument('--ckpt', default='bestval')
p.add_argument('--period_start', default='2024-01-01')
p.add_argument('--period_end', default='2025-12-31 23:59:59')
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--seed', type=int, default=0)
args = p.parse_args()

RES = os.path.join(L.BASE_DIR, 'inference', args.res)
OUT = os.path.join(RES, 'fuga_interpolacion'); os.makedirs(OUT, exist_ok=True)
MODELS = {'Base': ('test', 'unseen'), 'Helio': ('test_helio', 'unseen_helio')}
GROUPS = {'Entrenamiento': L.ST_TRAIN, 'Zero-shot': ['PRUH', 'EGLI']}
P0, P1 = pd.Timestamp(args.period_start), pd.Timestamp(args.period_end)
CLASES = ['obs_limpio', 'obs_tras_hueco', 'spline', 'ffill']
rng = np.random.default_rng(args.seed)
t0 = time.time()


def pred_path(sub, target, st, test):
    d = os.path.join(RES, sub, args.ckpt) if test else os.path.join(RES, sub)
    cands = [os.path.join(d, target, f'{st}_predictions.parquet')]
    if target == 'foF2':
        cands.append(os.path.join(d, f'{st}_predictions.parquet'))
    return next((c for c in cands if os.path.exists(c)), None)


# ── clases por instante de la rejilla, por estación ──────────────────────────
CL = {}
for st in L.ST5:
    raw = L.load_raw_txt(st)
    if raw is None:
        print(f'[SKIP] {st}: sin txt'); continue
    gidx, nan0, ism, corte = L.reconstruir_preproc_v4(raw)
    gidx = pd.DatetimeIndex(gidx).astype('datetime64[ns]')
    noobs = nan0 | ism | corte
    cs = np.concatenate([[0], np.cumsum(noobs)])
    k = np.arange(len(gidx))
    prev12 = cs[k] - cs[np.maximum(k - 12, 0)]           # no observados en los 12 pasos previos
    cls = np.where(ism, 'ffill', np.where(nan0 & ~corte, 'spline', np.where(prev12 > 0, 'obs_tras_hueco', 'obs_limpio')))
    cls = np.where(corte, 'cortado', cls)
    d_next = L.pasos_hasta_siguiente(~nan0)               # pasos hasta la siguiente medición real
    D = L.load_station(st, cols=L.TARGETS + ['is_missing'])
    CL[st] = dict(idx=gidx, cls=cls, d=d_next, obs=~nan0 & ~ism & ~corte, D=D)
    print(f'{st}: clases listas ({time.time() - t0:.0f}s) ' +
          str({c: int((cls == c).sum()) for c in CLASES}), flush=True)


def boot_diff(a_err, a_day, b_err, b_day):
    """IC 95 % de mean(a) − mean(b) remuestreando días (bloques), con sumas y conteos por día."""
    days = np.unique(np.concatenate([a_day, b_day]))
    def agg(e, dd):
        g = pd.DataFrame({'d': dd, 'e': e}).groupby('d')['e'].agg(['sum', 'count']).reindex(days, fill_value=0)
        return g['sum'].to_numpy(float), g['count'].to_numpy(float)
    sa, ca = agg(a_err, a_day); sb, cb = agg(b_err, b_day)
    S = rng.integers(0, len(days), size=(args.n_boot, len(days)))
    out = sa[S].sum(1) / np.maximum(ca[S].sum(1), 1) - sb[S].sum(1) / np.maximum(cb[S].sum(1), 1)
    return np.percentile(out, [2.5, 97.5])


R_cls, R_con, R_inf, CHK = [], [], [], []
for tgt in args.targets:
    for model, (sub_t, sub_u) in MODELS.items():
        parts = []
        for st in L.ST5:
            if st not in CL:
                continue
            test = st in L.ST_TRAIN
            f = pred_path(sub_t if test else sub_u, tgt, st, test)
            if f is None:
                print(f'[{tgt} {model} {st}] sin predicciones'); continue
            d = pd.read_parquet(f)
            yt, yp = f'{tgt}_true', f'{tgt}_q50'
            d = d[['time', 'horizon_step', yt, yp]].rename(columns={yt: 'y', yp: 'yhat'}).drop_duplicates(['time', 'horizon_step'])
            d['time'] = pd.DatetimeIndex(pd.to_datetime(d['time'])).astype('datetime64[ns]')
            d = d[(d.time >= P0) & (d.time <= P1)]
            h0 = int(d.horizon_step.min())
            h = d.horizon_step.to_numpy() - h0 + 1                 # 1..24
            c = CL[st]
            pt = c['idx'].get_indexer(d.time)
            po = c['idx'].get_indexer(d.time - pd.to_timedelta(h * 15, unit='min'))
            ok = (pt >= 0) & (po >= 0)
            d, h, pt, po = d[ok], h[ok], pt[ok], po[ok]
            ism_t = c['D']['is_missing'].reindex(d.time).to_numpy()
            pers = c['D'][tgt].reindex(d.time - pd.to_timedelta(h * 15, unit='min')).to_numpy()
            w = pd.DataFrame(dict(station=st, h=h, y=d.y.to_numpy(), err=np.abs(d.yhat.to_numpy() - d.y.to_numpy()),
                                  err_pers=np.abs(pers - d.y.to_numpy()), cls=c['cls'][po], d_next=c['d'][po],
                                  verdad_obs=c['obs'][pt], ism_t=ism_t, day=d.time.dt.floor('D').to_numpy()))
            CHK.append(dict(target=tgt, model=model, station=st, h0=h0, filas=len(w), sin_rejilla=int((~ok).sum()),
                            pct_verdad_obs=round(100 * w.verdad_obs.mean(), 2),
                            **{f'pct_origen_{k}': round(100 * (w.cls == k).mean(), 2) for k in CLASES}))
            parts.append(w)
        if not parts:
            continue
        W = pd.concat(parts, ignore_index=True)
        W['sub'] = np.where(W.cls != 'spline', W.cls, np.where(W.d_next <= W.h, 'spline_d<=h', 'spline_d>h'))
        for g, sts in list(GROUPS.items()) + [(x, [x]) for x in L.ST5]:   # grupos y cada estación sola
            G_ = W[W.station.isin(sts)]
            E = G_[G_.verdad_obs]
            # por clase y horizonte
            for (hh, cl), r in E.groupby(['h', 'sub']):
                R_cls.append(dict(target=tgt, model=model, grupo=g, h=hh, clase=cl, n=len(r),
                                  MAE=r.err.mean(), MAE_pers=r.err_pers.mean()))
            for cl, r in E.groupby('sub'):
                R_cls.append(dict(target=tgt, model=model, grupo=g, h='todos', clase=cl, n=len(r),
                                  MAE=r.err.mean(), MAE_pers=r.err_pers.mean()))
            # contraste spline − obs_tras_hueco
            for hz, sel in (('15 min', E.h == 1), ('1-24', E.h >= 1)):
                a, b = E[sel & (E.cls == 'spline')], E[sel & (E.cls == 'obs_tras_hueco')]
                if len(a) < 20 or len(b) < 20:
                    continue
                for col, nm in (('err', model), ('err_pers', 'Persistencia')):
                    lo, hi = boot_diff(a[col].to_numpy(), a.day.to_numpy(), b[col].to_numpy(), b.day.to_numpy())
                    R_con.append(dict(target=tgt, model=model, metodo=nm, grupo=g, horizonte=hz, n_spline=len(a),
                                      n_control=len(b), MAE_spline=a[col].mean(), MAE_control=b[col].mean(),
                                      dif=a[col].mean() - b[col].mean(), ic_lo=lo, ic_hi=hi,
                                      dif_pct=100 * (a[col].mean() - b[col].mean()) / b[col].mean()))
            # inflación de la cifra reportada
            rep = G_[G_.ism_t == 0]                                  # como reeval_v4 ("observados")
            sin_spl_verdad = G_[G_.verdad_obs]                         # verdad observada, todos los orígenes
            limpio = G_[G_.verdad_obs & (G_.cls != 'spline')]          # además, origen sin información futura
            m_rep, m_v, m_l = rep.err.mean(), sin_spl_verdad.err.mean(), limpio.err.mean()
            R_inf.append(dict(target=tgt, model=model, grupo=g, n_reportado=len(rep), MAE_reportado=m_rep,
                              MAE_verdad_observada=m_v, MAE_limpio=m_l, n_limpio=len(limpio),
                              efecto_verdad_spline_pct=100 * (m_rep - m_v) / m_v,
                              efecto_origen_spline_pct=100 * (m_v - m_l) / m_l,
                              total_pct=100 * (m_rep - m_l) / m_l,
                              MAE_limpio_15min=limpio[limpio.h == 1].err.mean(),
                              MAE_reportado_15min=rep[rep.h == 1].err.mean()))
        print(f'[{tgt} {model}] listo ({time.time() - t0:.0f}s)', flush=True)

A, Cn, I, K = pd.DataFrame(R_cls), pd.DataFrame(R_con), pd.DataFrame(R_inf), pd.DataFrame(CHK)
A.to_csv(os.path.join(OUT, 'por_clase.csv'), index=False); Cn.to_csv(os.path.join(OUT, 'contraste.csv'), index=False)
I.to_csv(os.path.join(OUT, 'inflacion.csv'), index=False); K.to_csv(os.path.join(OUT, 'chequeos.csv'), index=False)
r3 = lambda df: df.round(3)
md = ['# Fuga por interpolación spline en las cifras v4\n',
      f'Periodo {P0.date()} a {P1.date()} (zero-shot restringido al mismo periodo). Origen = instante pronosticado − horizonte. '
      'Verdad: solo instantes observados en la rejilla exacta. IC 95 % por bootstrap de días.\n',
      '## Chequeos (h0 = horizonte mínimo en el archivo; % de orígenes por clase)\n', L.tabla_md(K) + '\n',
      '## Contraste: origen spline frente a origen observado tras un hueco\n',
      'dif > 0 con IC que no cruza 0: el origen spline tiene MÁS error (no hay ventaja por fuga). dif < 0: el modelo o la '
      'persistencia aciertan más cuando el origen contiene información futura → fuga aprovechada.\n',
      L.tabla_md(r3(Cn)) + '\n',
      '## Inflación de la cifra reportada\n',
      '`efecto_verdad_spline_pct`: cuánto cambia el MAE al quitar los instantes pronosticados que eran spline (verdad '
      'suavizada). `efecto_origen_spline_pct`: cuánto cambia al quitar además los orígenes spline (fuga). Negativo = la '
      'cifra reportada era optimista.\n',
      L.tabla_md(r3(I)) + '\n',
      '## MAE en todas las horas por clase de origen\n',
      L.tabla_md(r3(A[A.h == 'todos'])) + '\n',
      f'Tiempo: {time.time() - t0:.0f} s.\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT}')
