"""Tabla de concordancia de la interpretabilidad (pedido A1 del 20-nov). Solo CPU, sobre salidas existentes.

¿Los indicadores internos del TFT (atención por rezago, pesos de selección de variables) coinciden con medidas
independientes del modelo (ACF/PACF, correlación cruzada, Shapley por barajado, Granger y entropía de transferencia),
y predice la atención cuándo falla el modelo?

a. atención por rezago contra |ACF| y |PACF| del target (72 bins horarios; IC por bootstrap de bloques de 6 h; p por
   permutación de bloques), de results_v5/atencion_rezago/perfiles.csv.
b. atención por rezago contra la correlación cruzada con cada forzante (con signo, como el −0.35 de GRAH, y en valor absoluto).
c. pesos de selección del encoder (importancia.parquet) contra Shapley por variable (ablacion/*/por_variable.csv).
d. pesos de selección contra Granger (F) y entropía de transferencia (nats) de results/causality_v5_test (periodo de prueba,
   5 estaciones); también Shapley por variable contra lo mismo.
e. riesgo-cobertura en v5: ¿la entropía (o la concentración) del perfil de atención de la ventana predice su MAE?
   Spearman con IC por bootstrap de días, y MAE del 50 % y 80 % de ventanas retenidas contra el azar y el oráculo.

Salidas: results_v5/tablas/concordancia_interpretabilidad.csv (una fila por par de medidas, estación y modelo),
results_v5/tablas/riesgo_cobertura_v5.csv (curvas para Gráficos) y results_v5/tablas/concordancia_resumen.md.
"""
import argparse, os, glob
import numpy as np, pandas as pd
from scipy.stats import rankdata

p = argparse.ArgumentParser()
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--n_perm', type=int, default=1000)
p.add_argument('--seed', type=int, default=7)
args = p.parse_args()
os.chdir(args.base_dir)
R5 = os.path.join('inference', 'results_v5'); TAB = os.path.join(R5, 'tablas'); os.makedirs(TAB, exist_ok=True)
rng = np.random.default_rng(args.seed)
FORZ = ['Kp_prev', 'F107P_prev', 'Dst_prev', 'SN_prev']
ROWS, RC, MD = [], [], ['# Concordancia de la interpretabilidad (A1, v5)\n']


def spearman(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    m = np.isfinite(x) & np.isfinite(y)
    if m.sum() < 4:
        return np.nan
    return _rho_filas(x[m][None, :], y[m][None, :])[0]


def _rho_filas(X, Y):
    """Spearman fila a fila de dos matrices (n_rep, N) (vectorizado)."""
    rx = rankdata(X, axis=1); ry = rankdata(Y, axis=1)
    rx = rx - rx.mean(1, keepdims=True); ry = ry - ry.mean(1, keepdims=True)
    d = np.sqrt((rx ** 2).sum(1) * (ry ** 2).sum(1))
    with np.errstate(invalid='ignore', divide='ignore'):
        return np.where(d > 0, (rx * ry).sum(1) / d, np.nan)


def _limpiar(x, y, grupos):
    x, y, g = np.asarray(x, float), np.asarray(y, float), np.asarray(grupos)
    m = np.isfinite(x) & np.isfinite(y)
    return x[m], y[m], g[m]


def boot_ic(x, y, grupos, n_boot):
    """IC 95 % de Spearman por bootstrap de grupos (bloques de rezagos, días o variables)."""
    x, y, g = _limpiar(x, y, grupos)
    u = np.unique(g); idx = [np.where(g == k)[0] for k in u]
    S = [np.concatenate([idx[j] for j in rng.integers(len(u), size=len(u))]) for _ in range(n_boot)]
    Lm = min(len(s) for s in S)                      # grupos de tamaño distinto: se recorta a la longitud mínima
    S = np.array([s[:Lm] for s in S])
    out = _rho_filas(x[S], y[S]); out = out[np.isfinite(out)]
    return (np.percentile(out, 2.5), np.percentile(out, 97.5)) if len(out) else (np.nan, np.nan)


def perm_p(x, y, grupos, n_perm, rho, modo='bloques'):
    """p bilateral por permutación. modo='bloques': se barajan bloques enteros de y (rezagos, bloques de 6 h del mismo
    tamaño); modo='dentro': se baraja y dentro de cada grupo (variables dentro de cada estación); si no, filas sueltas."""
    x, y, g = _limpiar(x, y, grupos)
    u = np.unique(g); idx = [np.where(g == k)[0] for k in u]
    if modo == 'dentro' and len(idx) > 1:
        S = np.array([np.concatenate([rng.permutation(i) for i in idx]) for _ in range(n_perm)])
    elif modo == 'bloques' and len(idx) > 1 and len(idx[0]) > 1 and all(len(i) == len(idx[0]) for i in idx):
        S = np.array([np.concatenate([idx[j] for j in rng.permutation(len(u))]) for _ in range(n_perm)])
    else:
        S = np.array([rng.permutation(len(y)) for _ in range(n_perm)])
    null = _rho_filas(np.broadcast_to(x, (n_perm, len(x))), y[S])
    return float((1 + np.sum(np.abs(null) >= abs(rho))) / (1 + len(null)))


def rangos_dentro(v, grupos):
    """Rangos normalizados dentro de cada grupo (para agrupar estaciones sin mezclar sus escalas)."""
    v = np.asarray(v, float); g = np.asarray(grupos); out = np.full(len(v), np.nan)
    for k in np.unique(g):
        i = np.where(g == k)[0]; out[i] = (rankdata(v[i]) - 1) / max(len(i) - 1, 1)
    return out


def fila(bloque, modelo, target, station, medida_modelo, medida_datos, x, y, grupos, fuente='bloques', modo='bloques', **extra):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if modo == 'dentro':                      # agrupado por estación: rangos dentro de cada estación y permutación dentro de ella
        x, y = rangos_dentro(x, grupos), rangos_dentro(y, grupos)
    rho = spearman(x, y)
    lo, hi = boot_ic(x, y, grupos, args.n_boot)
    pp = perm_p(x, y, grupos, args.n_perm, rho, modo)
    r = dict(bloque=bloque, modelo=modelo, target=target, station=station, fuente=fuente, medida_modelo=medida_modelo,
             medida_datos=medida_datos, n=int(np.isfinite(x * y).sum()), spearman=rho, ic_lo=lo, ic_hi=hi, p_perm=pp)
    r.update(extra); ROWS.append(r); return r


def tabla_md(d, nd=2):
    d = d.copy()
    for c in d.columns:
        if d[c].dtype.kind == 'f':
            d[c] = d[c].round(nd)
    return '| ' + ' | '.join(map(str, d.columns)) + ' |\n|' + '---|' * len(d.columns) + '\n' + \
        '\n'.join('| ' + ' | '.join(map(str, r)) + ' |' for r in d.itertuples(index=False)) + '\n'


# ---------------------------------------------------------------- a y b: atención por rezago contra los datos
P = pd.read_csv(os.path.join(R5, 'atencion_rezago', 'perfiles.csv'))
for (m, st), X in P.groupby(['modelo', 'station']):
    T = X.target.iloc[0]
    Xh = X.assign(hora=np.ceil(X.rezago_h).astype(int)).groupby('hora').mean(numeric_only=True).sort_index()
    blq = (np.arange(len(Xh)) // 6)
    att = Xh.att_media.to_numpy()
    for dp in ['acf', 'pacf']:
        fila('a', m, T, st, 'atencion_media', f'abs_{dp}', att, np.abs(Xh[dp].to_numpy()), blq)
    for c in [c for c in Xh.columns if c.startswith('xc_')]:
        fila('b', m, T, st, 'atencion_media', c, att, Xh[c].to_numpy(), blq)
        fila('b', m, T, st, 'atencion_media', f'abs_{c}', att, np.abs(Xh[c].to_numpy()), blq)
    for h in [c for c in Xh.columns if c.startswith('att_') and c != 'att_media']:
        fila('a', m, T, st, f'atencion_cabeza{h[4:]}', 'abs_acf', Xh[h].to_numpy(), np.abs(Xh.acf.to_numpy()), blq)
print('a, b listos', flush=True)

# ---------------------------------------------------------------- c: selección de variables contra Shapley por variable
SH = pd.read_csv(os.path.join(TAB, 'shapley_por_variable.csv'))
CAU = {T: pd.read_parquet(os.path.join('inference', 'results', 'causality_v5_test', T, 'causalidad.parquet'))
       for T in ['hmF2', 'foF2', 'hF2'] if os.path.exists(os.path.join('inference', 'results', 'causality_v5_test', T, 'causalidad.parquet'))}
VSN = {}
for d in sorted(glob.glob(os.path.join(R5, 'atencion', 'TFT_v5_*'))):
    m = os.path.basename(d)
    if m.endswith('_emparejado'):
        continue
    T = 'hF2' if m.endswith('_hF2') else ('foF2' if m.endswith('_foF2') else 'hmF2')
    I = pd.read_parquet(os.path.join(d, 'importancia.parquet'))
    I = I[(I.tipo == 'encoder') & (I.fuente == 'bloques')]
    w_all = I.groupby('variable').importancia.mean()
    w_st = I.groupby(['station', 'variable']).importancia.mean()
    VSN[m] = (T, w_all, w_st)
    sm = SH[(SH.corrida == m) & (SH.fuente == 'bloques') & (SH.actividad == 'todas')]
    ENT = sorted(sm[(sm.grupo == 'Entrenamiento') & (sm.station != 'todas')].station.unique())
    for st in ['todas'] + sorted(I.station.unique()):
        if st == 'todas':      # 'todas' = las estaciones de entrenamiento agrupadas (VSN promediado sobre ellas)
            w = w_st.loc[[e for e in ENT if e in w_st.index.get_level_values(0)]].groupby('variable').mean()
            s = sm[(sm.station == 'todas') & (sm.grupo == 'Entrenamiento')]
        else:
            w = w_st.loc[st]; s = sm[sm.station == st]
        w = w.rename(index={T: 'historia'})
        s = s.set_index('variable').delta_MAE_pct
        assert s.index.is_unique, (m, st)
        comunes = [v for v in w.index if v in s.index]
        if len(comunes) < 4:
            continue
        x, y = w.loc[comunes].to_numpy(), s.loc[comunes].to_numpy()
        peso_codif = 1 - w.loc[comunes].sum()
        top_m = '>'.join(w.loc[comunes].sort_values(ascending=False).index[:3])
        top_d = '>'.join(s.loc[comunes].sort_values(ascending=False).index[:3])
        fila('c', m, T, st, 'peso_seleccion_encoder', 'shapley_delta_MAE_pct', x, y, np.arange(len(x)),
             peso_codificadores_hora_dia=peso_codif, top3_modelo=top_m, top3_datos=top_d,
             peso_F107P=w.get('F107P_prev', np.nan), shapley_F107P_pct=s.get('F107P_prev', np.nan),
             peso_historia=w.get('historia', np.nan), shapley_historia_pct=s.get('historia', np.nan))
        # d: selección (y Shapley) contra Granger / TE en las 5 estaciones del estudio de causalidad
        if st != 'todas' and T in CAU:
            c = CAU[T]; c = c[c.station == st].set_index('driver')
            dr = [v for v in comunes if v in c.index]
            for sub, lst in [('todas_las_entradas', dr), ('solo_forzantes', [v for v in dr if v in FORZ])]:
                if len(lst) < 4:
                    continue
                for md_, mv in [('peso_seleccion_encoder', w), ('shapley_delta_MAE_pct', s)]:
                    for dd in ['granger_F', 'te_nats']:
                        fila('d', m, T, st, md_, f'{dd}_{sub}', mv.loc[lst].to_numpy(), c.loc[lst, dd].to_numpy(), np.arange(len(lst)))
print('c, d listos', flush=True)
# d agrupado: las 5 estaciones juntas (pares estación × variable), por target y modelo
for m, (T, w_all, w_st) in VSN.items():
    if T not in CAU:
        continue
    c = CAU[T]
    for sub in ['todas_las_entradas', 'solo_forzantes']:
        xs, ys_g, ys_t, zs, gg = [], [], [], [], []
        for st in c.station.unique():
            if st not in w_st.index.get_level_values(0):
                continue
            w = w_st.loc[st].rename(index={T: 'historia'})
            s = SH[(SH.corrida == m) & (SH.station == st) & (SH.fuente == 'bloques') & (SH.actividad == 'todas')].set_index('variable').delta_MAE_pct
            if not s.index.is_unique:
                continue
            cc = c[c.station == st].set_index('driver')
            dr = [v for v in w.index if v in cc.index and v in s.index and (sub == 'todas_las_entradas' or v in FORZ)]
            for v in dr:
                xs.append(w[v]); zs.append(s[v]); ys_g.append(cc.loc[v, 'granger_F']); ys_t.append(cc.loc[v, 'te_nats']); gg.append(st)
        if len(xs) >= 8:
            for md_, mv in [('peso_seleccion_encoder', xs), ('shapley_delta_MAE_pct', zs)]:
                fila('d', m, T, 'todas', md_, f'granger_F_{sub}', mv, ys_g, gg, modo='dentro')
                fila('d', m, T, 'todas', md_, f'te_nats_{sub}', mv, ys_t, gg, modo='dentro')

# ---------------------------------------------------------------- e: riesgo-cobertura
COV = np.arange(5, 101, 5)
for d in sorted(glob.glob(os.path.join(R5, 'atencion', 'TFT_v5_*'))):
    m = os.path.basename(d)
    if m.endswith('_emparejado'):
        continue
    T = 'hF2' if m.endswith('_hF2') else ('foF2' if m.endswith('_foF2') else 'hmF2')
    Rv = pd.read_parquet(os.path.join(d, 'resumen_ventanas.parquet')); V = pd.read_csv(os.path.join(d, 'ventanas.csv'))
    Rm = Rv[Rv.cabeza == 'media'].reset_index(drop=True)
    assert (Rm[['station', 'fuente', 'actividad']].to_numpy() == V[['station', 'fuente', 'actividad']].to_numpy()).all()
    D = pd.concat([V, Rm[['masa_0_6h', 'masa_0_24h', 'centro_masa_h', 'entropia', 'masa_decoder']]], axis=1)
    D = D[D.fuente == 'bloques'].copy()
    D['MAE_rel'] = D.MAE / D.groupby('station').MAE.transform('mean')
    for st in ['todas'] + sorted(D.station.unique()):
        S = D if st == 'todas' else D[D.station == st]
        err = 'MAE_rel' if st == 'todas' else 'MAE'
        dias = S.dia.astype(str).to_numpy()
        for sig in ['entropia', 'masa_0_6h', 'centro_masa_h', 'masa_decoder']:
            x, y = S[sig].to_numpy(float), S[err].to_numpy(float)
            rho = spearman(x, y)
            # orden "más fiable primero": si rho > 0, valores bajos de la señal = menos error
            asc = rho >= 0
            o = np.argsort(x if asc else -x); ym = y[o]; curva = np.cumsum(ym) / np.arange(1, len(ym) + 1)
            orc = np.cumsum(np.sort(y)) / np.arange(1, len(y) + 1)
            base = y.mean()
            def ret(c, cur=curva):
                return cur[max(int(round(c / 100 * len(cur))) - 1, 0)]
            # IC por bootstrap de días de la reducción al 50 %
            ud = np.unique(dias); idx = [np.where(dias == k)[0] for k in ud]
            Sb = [np.concatenate([idx[j] for j in rng.integers(len(ud), size=len(ud))]) for _ in range(args.n_boot)]
            Lm = min(len(s) for s in Sb); Sb = np.array([s[:Lm] for s in Sb])
            xb, yb = x[Sb], y[Sb]; ob = np.argsort(xb if asc else -xb, axis=1); yb = np.take_along_axis(yb, ob, axis=1)
            cb = np.cumsum(yb, axis=1) / np.arange(1, Lm + 1)
            red50 = 100 * (1 - cb[:, max(int(round(0.5 * Lm)) - 1, 0)] / yb.mean(1))
            fila('e', m, T, st, f'{sig}_ventana', err, x, y, dias,
                 orden='ascendente' if asc else 'descendente', MAE_sin_filtro=base,
                 MAE_50pct_retenido=ret(50), MAE_80pct_retenido=ret(80), reduccion_50pct=100 * (1 - ret(50) / base),
                 reduccion_50pct_lo=np.percentile(red50, 2.5), reduccion_50pct_hi=np.percentile(red50, 97.5),
                 reduccion_80pct=100 * (1 - ret(80) / base), reduccion_50pct_oraculo=100 * (1 - ret(50, orc) / base))
            for c in COV:
                RC.append(dict(modelo=m, target=T, station=st, senal=sig, cobertura_pct=c, MAE_retenido=ret(c),
                               MAE_oraculo=ret(c, orc), MAE_sin_filtro=base, error=err))
    print('e', m, flush=True)

C = pd.DataFrame(ROWS); C.to_csv(os.path.join(TAB, 'concordancia_interpretabilidad.csv'), index=False)
pd.DataFrame(RC).to_csv(os.path.join(TAB, 'riesgo_cobertura_v5.csv'), index=False)

# ---------------------------------------------------------------- resumen
MD += [f'Spearman con IC 95 % (bootstrap) y p por permutación; n_boot = {args.n_boot}, n_perm = {args.n_perm}. '
       'Bloque a y b: 72 bins horarios, bloques de 6 h. c y d: variables como unidades. e: ventanas "bloques", bootstrap por día.\n']
a = C[(C.bloque == 'a') & (C.medida_modelo == 'atencion_media')]
MD += ['## a. Atención por rezago contra |ACF| y |PACF| (media de cabezas)\n',
       tabla_md(a.pivot_table(index=['modelo', 'station'], columns='medida_datos', values=['spearman', 'ic_lo', 'ic_hi', 'p_perm']).reset_index()
                .pipe(lambda d: d.set_axis(['_'.join([str(x) for x in c if x]) for c in d.columns], axis=1)), 2)]
b = C[(C.bloque == 'b') & (~C.medida_datos.str.startswith('abs_'))]
MD += ['## b. Atención contra correlación cruzada con cada forzante (con signo)\n',
       tabla_md(b.pivot_table(index=['modelo', 'station'], columns='medida_datos', values=['spearman', 'p_perm']).reset_index()
                .pipe(lambda d: d.set_axis(['_'.join([str(x) for x in c if x]) for c in d.columns], axis=1)), 2),
       f'Filas con p < 0.05 en b (con signo o absoluto): {int((C[C.bloque == "b"].p_perm < 0.05).sum())} de {int((C.bloque == "b").sum())}.\n']
c = C[C.bloque == 'c']
MD += ['## c. Pesos de selección del encoder contra Shapley por variable\n',
       tabla_md(c[['modelo', 'station', 'n', 'spearman', 'ic_lo', 'ic_hi', 'p_perm', 'peso_codificadores_hora_dia', 'peso_F107P', 'shapley_F107P_pct', 'top3_modelo', 'top3_datos']], 2)]
d = C[(C.bloque == 'd') & (C.station == 'todas')]
MD += ['## d. Selección y Shapley contra Granger (F) y entropía de transferencia, 5 estaciones agrupadas\n',
       tabla_md(d[['modelo', 'medida_modelo', 'medida_datos', 'n', 'spearman', 'ic_lo', 'ic_hi', 'p_perm']], 2)]
e = C[(C.bloque == 'e')]
MD += ['## e. Riesgo-cobertura en v5 (ventanas bloques)\n',
       tabla_md(e[['modelo', 'station', 'medida_modelo', 'n', 'spearman', 'ic_lo', 'ic_hi', 'p_perm', 'orden', 'MAE_sin_filtro', 'MAE_50pct_retenido',
                   'reduccion_50pct', 'reduccion_50pct_lo', 'reduccion_50pct_hi', 'reduccion_80pct', 'reduccion_50pct_oraculo']], 2)]
open(os.path.join(TAB, 'concordancia_resumen.md'), 'w').write('\n'.join(MD))
print('listo:', len(C), 'filas')
