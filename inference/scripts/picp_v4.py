"""
picp_v4.py — Fase 0, bloque 5: calibración de los intervalos de los modelos v4. Solo CPU.

Necesita predicciones con columnas {T}_q10, {T}_q50, {T}_q90 (predict_test.py / predict_unseen.py con --median
desde el 12-nov). Para cada target, modelo (Base, Helio) y estación, en pasos OBSERVADOS (is_missing = 0):
  PICP 80 %   fracción de verdades dentro de [q0.10, q0.90] (nominal 80 %)
  bajo q10 / sobre q90   (nominal 10 % cada uno: la asimetría dice hacia dónde falla)
  cobertura de q50 (fracción de verdades por debajo de la mediana, nominal 50 %)
  ancho medio del intervalo, interval score (Gneiting y Raftery 2007, alfa = 0.2) y pinball medio de los 3 cuantiles
  cuantiles cruzados (q10 > q50 o q50 > q90)
Agrupado: estaciones de entrenamiento (2024–2025), zero-shot (2024–2025 y todos los años). Por horizonte y por
régimen (tormenta = Kp >= 5 en el instante pronosticado). IC 95 % de la PICP por bootstrap de bloques de 1 día.
Referencia: LIFT reporta 89.047 % para un intervalo nominal del 90 % en foF2; aquí el nominal es 80 %, así que lo
comparable es el desvío respecto del nominal.

Uso:   python inference/scripts/picp_v4.py [--res results_v4] [--targets ...]
Salida: inference/{res}/fase0/picp/  (picp.csv, picp_horizonte.csv, resumen.md)
"""
import os, sys, argparse
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--res', default='results_v4')
p.add_argument('--targets', nargs='*', default=L.TARGETS)
p.add_argument('--ckpt', default='bestval')
p.add_argument('--kp_storm', type=float, default=5.0)
p.add_argument('--n_boot', type=int, default=1000)
args = p.parse_args()

RES = os.path.join(L.BASE_DIR, 'inference', args.res)
OUT = os.path.join(RES, 'fase0', 'picp')
os.makedirs(OUT, exist_ok=True)
HELIO_DIR = os.path.join(L.BASE_DIR, 'TFT_Chunks_Helio')
MODELS = {'Base': ('test', 'unseen'), 'Helio': ('test_helio', 'unseen_helio')}
P0, P1 = pd.Timestamp('2024-01-01'), pd.Timestamp('2025-12-31 23:59:59')
ALPHA = 0.2
rng = np.random.default_rng(0)


def pred_file(model, tgt, st):
    sub = MODELS[model][0 if st in L.ST_TRAIN else 1]
    d = os.path.join(RES, sub, args.ckpt, tgt) if st in L.ST_TRAIN else os.path.join(RES, sub, tgt)
    f = os.path.join(d, f'{st}_predictions.parquet')
    return f if os.path.exists(f) else None


def boot_picp(inside, blocks):
    codes, uniq = pd.factorize(blocks)
    B = len(uniq)
    if B < 3:
        return np.nan, np.nan
    s = np.bincount(codes, weights=inside.astype(float), minlength=B); c = np.bincount(codes, minlength=B)
    idx = rng.integers(0, B, (args.n_boot, B))
    m = s[idx].sum(1) / c[idx].sum(1)
    return float(np.percentile(m, 2.5)) * 100, float(np.percentile(m, 97.5)) * 100


def metricas(d):
    y, a, m, b = d['y'].to_numpy(), d['q10'].to_numpy(), d['q50'].to_numpy(), d['q90'].to_numpy()
    inside = (y >= a) & (y <= b)
    lo, hi = boot_picp(inside, d['blk'].to_numpy())
    w = b - a
    iscore = w + (2 / ALPHA) * (a - y) * (y < a) + (2 / ALPHA) * (y - b) * (y > b)
    pin = lambda q, tau: np.mean(np.maximum(tau * (y - q), (tau - 1) * (y - q)))
    return dict(n=len(y), picp=100 * inside.mean(), picp_lo=lo, picp_hi=hi,
                bajo_q10=100 * (y < a).mean(), sobre_q90=100 * (y > b).mean(), bajo_q50=100 * (y < m).mean(),
                ancho_medio=w.mean(), interval_score=iscore.mean(),
                pinball_medio=(pin(a, .1) + pin(m, .5) + pin(b, .9)) / 3,
                pct_cruzados=100 * ((a > m) | (m > b)).mean())


rows, rows_h, falta = [], [], []
for tgt in args.targets:
    for model in MODELS:
        parts = []
        for st in L.ST5:
            f = pred_file(model, tgt, st)
            if f is None:
                falta.append(f'{tgt} {model} {st}: sin archivo'); continue
            d = pd.read_parquet(f)
            need = [f'{tgt}_true', f'{tgt}_q10', f'{tgt}_q50', f'{tgt}_q90']
            if not all(c in d for c in need):
                falta.append(f'{tgt} {model} {st}: sin cuantiles (re-ejecutar predict con --median)'); continue
            d = d[['time', 'horizon_step'] + need].rename(columns=dict(zip(need, ['y', 'q10', 'q50', 'q90'])))
            d['time'] = pd.DatetimeIndex(pd.to_datetime(d['time'])).astype('datetime64[ns]')
            D = L.load_station(st, cols=[tgt, 'is_missing'], helio_dir=HELIO_DIR)
            t = pd.DatetimeIndex(d['time'])
            d['is_missing'] = D['is_missing'].reindex(t).to_numpy()
            d['Kp'] = D['Kp'].reindex(t).to_numpy() if 'Kp' in D else np.nan
            d['station'] = st
            d['blk'] = st + '_' + t.strftime('%Y%m%d')
            d['en_periodo'] = (t >= P0) & (t <= P1)
            parts.append(d)
        if not parts:
            continue
        A = pd.concat(parts, ignore_index=True)
        A = A[A['is_missing'] == 0]
        A['regimen'] = np.where(A['Kp'] >= args.kp_storm, 'tormenta', 'calma')
        scopes = [(st, (A.station == st) & A.en_periodo, '2024-2025') for st in L.ST5]
        scopes += [('Entrenamiento', A.station.isin(L.ST_TRAIN) & A.en_periodo, '2024-2025'),
                   ('Zero-shot', A.station.isin(['PRUH', 'EGLI']) & A.en_periodo, '2024-2025')]
        scopes += [(st, A.station == st, 'todos_los_años') for st in ('PRUH', 'EGLI')]
        for sc, msk, per in scopes:
            for reg in ('todos', 'calma', 'tormenta'):
                mm = msk if reg == 'todos' else msk & (A.regimen == reg)
                if mm.sum() < 50:
                    continue
                rows.append(dict(target=tgt, modelo=model, scope=sc, periodo=per, regimen=reg, **metricas(A[mm])))
        for sc, msk in [('Entrenamiento', A.station.isin(L.ST_TRAIN) & A.en_periodo),
                        ('Zero-shot', A.station.isin(['PRUH', 'EGLI']) & A.en_periodo)]:
            S = A[msk]
            for h, g in S.groupby('horizon_step'):
                inside = (g.y >= g.q10) & (g.y <= g.q90)
                rows_h.append(dict(target=tgt, modelo=model, scope=sc, horizon_h=h * 0.25, n=len(g),
                                   picp=100 * inside.mean(), ancho_medio=float((g.q90 - g.q10).mean())))
        print(f'[{tgt} {model}] listo', flush=True)

R = pd.DataFrame(rows); RH = pd.DataFrame(rows_h)
md = ['# Fase 0, bloque 5: calibración de los intervalos (PICP)\n',
      'Intervalo [q0.10, q0.90], nominal 80 %. Solo pasos observados. IC 95 % por bootstrap de bloques de 1 día. '
      'LIFT reporta 89.0 % para un nominal de 90 % (desvío −1.0 pp); aquí el desvío es PICP − 80.\n']
if falta:
    md.append('**Faltan:** ' + '; '.join(falta) + '\n')
if len(R):
    R.to_csv(os.path.join(OUT, 'picp.csv'), index=False); RH.to_csv(os.path.join(OUT, 'picp_horizonte.csv'), index=False)
    for tgt in R.target.unique():
        U = L.NAME.get(tgt, tgt)
        md.append(f'## {U}\n')
        q = R[(R.target == tgt) & (R.regimen == 'todos')].copy()
        q['PICP [IC]'] = q.apply(lambda r: f"{r.picp:.1f} [{r.picp_lo:.1f}, {r.picp_hi:.1f}]", axis=1)
        md.append(L.tabla_md(q[['modelo', 'scope', 'periodo', 'n', 'PICP [IC]', 'bajo_q10', 'sobre_q90', 'bajo_q50',
                                'ancho_medio', 'interval_score', 'pct_cruzados']].round(2)) + '\n')
        q = R[(R.target == tgt) & (R.regimen != 'todos') & R.scope.isin(['Entrenamiento', 'Zero-shot']) & (R.periodo == '2024-2025')]
        md.append('Tormenta frente a calma:\n')
        md.append(L.tabla_md(q[['modelo', 'scope', 'regimen', 'n', 'picp', 'picp_lo', 'picp_hi', 'bajo_q10', 'sobre_q90', 'ancho_medio']].round(2)) + '\n')
        h = RH[(RH.target == tgt) & RH.horizon_h.isin([0.25, 1, 3, 6])].pivot_table(index=['modelo', 'scope'], columns='horizon_h', values='picp').round(1)
        md.append('PICP por horizonte (h):\n')
        md.append(L.tabla_md(h.reset_index()) + '\n')
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('\n'.join(md[:3]))
print(f'[DONE] {OUT}')
