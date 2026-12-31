"""
ablacion_v5.py — descomposición de la predictibilidad del modelo v5 por Shapley exacto sobre grupos de entradas, más la
ablación de una variable a la vez (para el ranking que se compara con la atención y la causalidad).

QUÉ MIDE (también va en resumen.md): "quitar" un grupo es BARAJARLO en el tiempo dentro del contexto de la ventana (las
estáticas: se reemplazan por las de otra estación de entrenamiento; cosSZA: se baraja en toda la ventana). El modelo
recibe entonces entradas que nunca vio juntas. Por eso esto mide cuánto DEPENDE EL MODELO de cada grupo, no cuánta
información hay en los datos. La causalidad (causality_metrics.py --data_v5) se calcula sobre LOS DATOS: si el modelo
ignora una variable que sí informa, Shapley le da cero y la causalidad no. Son dos medidas de cosas distintas; se
reportan lado a lado y no se combinan.

Grupos (Shapley): historia propia (el contexto del target) / otros parámetros ionosféricos / banderas de relleno (todas,
incluida la del target: diagnóstico de si el forward-fill crea un atajo) / forzantes (Kp, F10.7P, Dst, SN previos; solo
Helio) / geografía (estáticas, más cosSZA en el modelo SZA).
Valor de una coalición S (grupos intactos; el resto barajado): v(S) = MAE(nada intacto) − MAE(S). Los aportes de Shapley
suman exactamente v(todo) = MAE(todo barajado) − MAE(modelo completo). Lo mismo con RMSE.
Ruido: K permutaciones independientes (--K, por defecto 10) → error estándar de cada aporte por permutación; además IC
95 % por bootstrap de días sobre las ventanas (incertidumbre de muestreo).
Ventanas: las de eval_v5_lib.ventanas (bloques de prueba intercalados = interpolar; 2024–2025 = extrapolar), solo pasos
observados.
Salida: inference/results_v5/ablacion/{MODEL}/ (shapley_mae.csv, shapley_rmse.csv, por_variable.csv, coaliciones.csv,
        ventanas.csv, resumen.md)
"""
import os, sys, time, json, argparse, itertools, math, warnings, logging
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
p.add_argument('--K', type=int, default=10, help='permutaciones por ventana')
p.add_argument('--n_tercil', type=int, default=100)
p.add_argument('--n_futuro', type=int, default=100)
p.add_argument('--min_obs', type=float, default=0.5)
p.add_argument('--stations', nargs='*', default=None, help='por defecto: las de entrenamiento del modelo + MILL JICA GRAH PRUH EGLI')
p.add_argument('--name', default=None, help='modelo por nombre; variante, SZA, hora local, horizonte y estaciones salen de su config')
p.add_argument('--bins_h', type=int, default=0, help='bandas de horizonte de este ancho en pasos (0 = las de siempre)')
p.add_argument('--solo_intervalo', action='store_true',
               help='solo ablación de una variable a la vez con interval score 80 %% y MAE, por estación y por régimen (tormenta = '
                    'Kp >= 5 en algún paso del horizonte); sin coaliciones. Responde qué forzante lleva la ganancia del intervalo')
p.add_argument('--donante', action='store_true',
               help='E2: en vez de permutar en el tiempo, cada entrada se reemplaza por la de OTRA ventana (K donantes al azar): '
                    'historia (donante de la misma estación y de cualquier estación) y cada forzante; MAE e interval score por régimen. '
                    'Mide la dependencia del NIVEL de entradas lentas (F10.7P, SN) que el barajado temporal no toca. Implica --solo_intervalo')
p.add_argument('--grupo_reloj', action='store_true',
               help='las covariables futuras (lst_sin/lst_cos o cosSZA) forman su propio grupo "reloj" en vez de ir con geografía; '
                    'asi la fraccion de geografia (solo coordenadas) es comparable con la del modelo con hora UT (A3)')
p.add_argument('--batch', type=int, default=2048)
p.add_argument('--emparejado', action='store_true', help='contraste 6 h vs 24 h: mismos orígenes (regla de 24 h, chunks apto_24h)')
p.add_argument('--n_boot', type=int, default=500)
p.add_argument('--seed', type=int, default=7)
p.add_argument('--asignacion', default='inference/results_v4/fase0/striping/asignacion_B81.csv')
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
L, H, K = args.context, args.horizon, args.K
NAME = args.name or EL.nombre(args.target, args.variant, args.sza, H)
CFG = DV.leer_config(NAME)
if args.name:
    args.variant, args.sza, H = CFG['variant'], CFG['sza'], CFG['horizon']
EST = list(CFG.get('train_stations', DV.ST_TRAIN))
if args.stations is None:
    args.stations = EST + [s for s in DV.ST_EVAL if s not in EST]
if args.donante:
    args.solo_intervalo = True
SUF = ('_emparejado' if args.emparejado else '') + (f'_bins{args.bins_h}' if args.bins_h else '') + ('_donante' if args.donante else '_intervalo' if args.solo_intervalo else '') \
    + ('_reloj' if args.grupo_reloj else '')
OUT = os.path.join('inference', 'results_v5', 'ablacion', NAME + SUF); os.makedirs(OUT, exist_ok=True)
t0 = time.time()
cols = DV.columnas(args.target, args.variant, args.sza, hora_local=CFG.get('hora_local', False))
G = DV.grilla(args.asignacion, B=81, context=L, horizon=H)
model, sc_t, sc_p, ck = EL.cargar_modelo(NAME)
V = EL.ventanas(args.target, G, args.stations, args.n_tercil, args.n_futuro, args.min_obs, apto_24h_only=(H == 96),
                emparejado=args.emparejado)
A = EL.preparar(V, cols, sc_t, sc_p, L, H)
n = len(V)
meta = pd.DataFrame([{k: v[k] for k in ('station', 'fuente', 'actividad', 'origin', 'dia')} for v in V])
meta['grupo_est'] = np.where(meta.station.isin(EST), 'Entrenamiento', 'Zero-shot')
meta.to_csv(os.path.join(OUT, 'ventanas.csv'), index=False)
print(f'{NAME} ({ck}): {n} ventanas | {meta.groupby(["fuente", "station"]).size().to_dict()} ({time.time() - t0:.0f}s)', flush=True)

past = list(cols['past'])
idx_otros = [j for j, c in enumerate(past) if not c.startswith('m_') and c not in DV.HELIO_CAUSAL]
idx_band = [j for j, c in enumerate(past) if c.startswith('m_')]
idx_forz = [j for j, c in enumerate(past) if c in DV.HELIO_CAUSAL]
if args.grupo_reloj and not cols['future']:
    raise SystemExit('--grupo_reloj solo tiene sentido en modelos con covariables futuras (LST o SZA)')
GRUPOS = ['historia', 'otros_iono', 'banderas'] + (['forzantes'] if idx_forz else []) + ['geografia'] + (['reloj'] if args.grupo_reloj else [])
STATIC_TR = {}
for st in EST:
    m_ = meta.station == st
    if m_.any():
        STATIC_TR[st] = A['S'][np.where(m_)[0][0]]
if len(STATIC_TR) < 2:
    raise SystemExit('Hacen falta al menos 2 estaciones de entrenamiento entre las ventanas para intercambiar estáticas.')
rng = np.random.default_rng(args.seed)
PERM = [np.array([rng.permutation(L) for _ in range(n)]) for _ in range(K)]
PERMF = [np.array([rng.permutation(L + H) for _ in range(n)]) for _ in range(K)]
DON = []
for _ in range(K):
    d = np.zeros_like(A['S'])
    for i in range(n):
        ops = [s for s in STATIC_TR if s != V[i]['station']]
        d[i] = STATIC_TR[ops[rng.integers(len(ops))]]
    DON.append(d)
fila = np.arange(n)[:, None]
if args.donante:                                   # donantes: otra ventana al azar, de la misma estación o de cualquiera
    est_v = meta.station.to_numpy(); DON_M, DON_C = [], []
    for k_ in range(K):
        dm = np.empty(n, int); dc = np.empty(n, int)
        for i in range(n):
            cand = np.where((est_v == est_v[i]) & (np.arange(n) != i))[0]; dm[i] = cand[rng.integers(len(cand))]
            dc[i] = (i + 1 + rng.integers(n - 1)) % n
        DON_M.append(dm); DON_C.append(dc)


def entradas_donante(barajar, k):
    """Como entradas(), pero cada entrada de `barajar` se toma de una ventana donante (índice DON_*[k])."""
    T, P, F, S = A['T'], A['P'], A['F'], A['S']
    if 'historia_misma_estacion' in barajar:
        T = A['T'][DON_M[k]]
    if 'historia_cualquier_estacion' in barajar:
        T = A['T'][DON_C[k]]
    cj = []
    if 'forzantes' in barajar: cj += idx_forz
    cj += [past.index(c[4:]) for c in barajar if c.startswith('var:') and c[4:] in past]
    if cj:
        P = P.copy()
        for j in sorted(set(cj)):
            P[:, :L, j] = A['P'][DON_C[k], :L, j]
    return T, P, F, S


def entradas(barajar, k):
    """Arreglos con los grupos/variables de `barajar` barajados con la permutación k."""
    T, P, F, S = A['T'], A['P'], A['F'], A['S']
    pk = PERM[k]
    if 'historia' in barajar:
        T = T[fila, pk]
    cj = []
    if 'otros_iono' in barajar: cj += idx_otros
    if 'banderas' in barajar: cj += idx_band
    if 'forzantes' in barajar: cj += idx_forz
    cj += [past.index(c[4:]) for c in barajar if c.startswith('var:') and c[4:] in past]
    if cj:
        P = P.copy()
        for j in sorted(set(cj)):
            P[:, :L, j] = A['P'][:, :L, j][fila, pk]
    if 'geografia' in barajar or 'var:estaticas' in barajar:
        S = DON[k]
    if F is not None:                      # covariables futuras del usuario (cosSZA, hora local): van con geografía, o con 'reloj' si --grupo_reloj
        gf = 'reloj' if args.grupo_reloj else 'geografia'
        jf = [j for j, c in enumerate(cols['future']) if gf in barajar or f'var:{c}' in barajar]
        if jf:
            F = F.copy()
            for j in jf:
                F[:, :, j] = A['F'][:, :, j][fila, PERMF[k]]
    return T, P, F, S


def errores(q):
    e = (q[:, :, 1] - A['y']).astype(np.float32)
    return np.where(A['obs'], e, np.nan)


def intervalo(q):
    """Interval score del [q0.10, q0.90] por paso (menor es mejor), NaN fuera de lo observado."""
    y = A['y']; lo, hi = q[:, :, 0], q[:, :, 2]
    w = (hi - lo) + 10.0 * (np.clip(lo - y, 0, None) + np.clip(y - hi, 0, None))
    return np.where(A['obs'], w.astype(np.float32), np.nan)


# ── coaliciones (subconjuntos de grupos INTACTOS) ───────────────────────────────
E = {}
q_full = EL.predecir(model, sc_t, A, batch=args.batch, H=H)
E_full = errores(q_full)
if args.solo_intervalo:
    kp = np.array([v['w']['Kp'].to_numpy()[L:] for v in V]); meta['tormenta'] = np.nanmax(kp, 1) >= 5.0
    VARS = ['forzantes'] + [f'var:{c}' for c in past if c in DV.HELIO_CAUSAL]
    if args.donante:
        VARS = ['historia_misma_estacion', 'historia_cualquier_estacion'] + VARS
    ENT = entradas_donante if args.donante else entradas
    I_full = intervalo(q_full); EVI, EVM = {}, {}
    for v in VARS:
        qs = [EL.predecir(model, sc_t, A, *ENT({v}, k), batch=args.batch, H=H) for k in range(K)]
        EVI[v] = np.stack([intervalo(q) for q in qs]); EVM[v] = np.stack([errores(q) for q in qs])
        print(f'  {v}: listo ({time.time() - t0:.0f}s)', flush=True)
    rows = []
    for fu in ['bloques', 'futuro', 'ambas']:
        mf = np.ones(n, bool) if fu == 'ambas' else (meta.fuente == fu).to_numpy()
        for st in ['todas'] + sorted(meta.station.unique()):
            ms = mf & (np.ones(n, bool) if st == 'todas' else (meta.station == st).to_numpy())
            ge = 'todas' if st == 'todas' else ('Entrenamiento' if st in EST else 'Zero-shot')
            for reg in ['todos', 'tormenta', 'calma']:
                mr = ms & (np.ones(n, bool) if reg == 'todos' else (meta.tormenta.to_numpy() == (reg == 'tormenta')))
                if A['obs'][mr].sum() < 200:
                    continue
                i0 = np.nanmean(I_full[mr]); m0 = np.nanmean(np.abs(E_full[mr]))
                for v in VARS:
                    di = [100 * (np.nanmean(EVI[v][k][mr]) / i0 - 1) for k in range(K)]
                    dm = [100 * (np.nanmean(np.abs(EVM[v][k][mr])) / m0 - 1) for k in range(K)]
                    rows.append(dict(fuente=fu, grupo=ge, station=st, regimen=reg, n_ventanas=int(mr.sum()),
                                     variable=v.replace('var:', ''), IS_completo=i0, MAE_completo=m0,
                                     delta_IS_pct=float(np.mean(di)), se_IS=float(np.std(di, ddof=1) / math.sqrt(K)) if K > 1 else np.nan,
                                     delta_MAE_pct=float(np.mean(dm)), se_MAE=float(np.std(dm, ddof=1) / math.sqrt(K)) if K > 1 else np.nan))
    R_ = pd.DataFrame(rows); R_.to_csv(os.path.join(OUT, 'por_variable_donante.csv' if args.donante else 'por_variable_intervalo.csv'), index=False)
    meta.to_csv(os.path.join(OUT, 'ventanas.csv'), index=False)
    md = [f'# {"Ablación por donante" if args.donante else "Qué forzante lleva la ganancia del intervalo"} — {NAME} (checkpoint {ck})\n',
          ('delta = cambio porcentual del interval score 80 % y del MAE al REEMPLAZAR esa entrada por la de otra ventana al azar '
           f'({K} donantes; historia con donante de la misma estación o de cualquier estación; forzantes con donante de cualquier ventana). '
           'Mide la dependencia del nivel, no solo del orden temporal.' if args.donante else
           'delta_IS_pct = cambio porcentual del interval score 80 % al barajar esa entrada (positivo = el intervalo empeora sin '
           f'ella, o sea la entrada ayuda). {K} permutaciones') + '; tormenta = Kp >= 5 en algún paso del horizonte. Solo observados.\n',
          '## Por régimen, todas las estaciones\n',
          DV.tabla_md(R_[(R_.station == 'todas')][['fuente', 'regimen', 'variable', 'n_ventanas', 'delta_IS_pct', 'se_IS', 'delta_MAE_pct', 'se_MAE']], 2) + '\n',
          '## En tormenta, por estación\n',
          DV.tabla_md(R_[(R_.regimen == 'tormenta') & (R_.station != 'todas') & (R_.fuente == 'ambas')][['station', 'grupo', 'variable', 'n_ventanas', 'delta_IS_pct', 'se_IS', 'delta_MAE_pct']], 2) + '\n']
    open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
    print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)'); sys.exit(0)
coal = [frozenset(c) for r in range(len(GRUPOS) + 1) for c in itertools.combinations(GRUPOS, r)]
for c in coal:
    if len(c) == len(GRUPOS):
        E[c] = np.repeat(E_full[None], K, 0); continue
    E[c] = np.stack([errores(EL.predecir(model, sc_t, A, *entradas(set(GRUPOS) - c, k), batch=args.batch, H=H))
                     for k in range(K)])
    print(f'  coalición {sorted(c)}: listo ({time.time() - t0:.0f}s)', flush=True)
# ── una variable a la vez ─────────────────────────────────────────────────────
VARS = ['historia'] + [f'var:{c}' for c in past] + [f'var:{c}' for c in cols['future']] + ['var:estaticas']
EV = {}
for v in VARS:
    EV[v] = np.stack([errores(EL.predecir(model, sc_t, A, *entradas({v}, k), batch=args.batch, H=H)) for k in range(K)])
print(f'  variables sueltas: listo ({time.time() - t0:.0f}s)', flush=True)

# ── agregación ────────────────────────────────────────────────────────────────
BINS = {'todos': np.arange(H)}
cortes = (list(range(0, H + 1, args.bins_h)) if args.bins_h else ([0, 4, 12, 24] if H == 24 else [0, 24, 48, 96]))
for a, b in zip(cortes[:-1], cortes[1:]):
    BINS[f'{a / 4:g}-{b / 4:g} h'] = np.arange(a, b)


def sumas(Ek, cols_h):
    """Por ventana: suma de |e|, suma de e² y n observados en los pasos cols_h. Ek: (K, n, H)."""
    x = Ek[..., cols_h]
    return np.nansum(np.abs(x), -1), np.nansum(x ** 2, -1), np.sum(np.isfinite(x), -1)


def shapley(val):
    """val: dict coalición → métrica (error). Devuelve φ por grupo con v(S) = err(∅) − err(S)."""
    N = len(GRUPOS); phi = {}
    for g in GRUPOS:
        s = 0.0
        for c in coal:
            if g in c:
                continue
            w = math.factorial(len(c)) * math.factorial(N - len(c) - 1) / math.factorial(N)
            s += w * (val[c] - val[c | {g}])
        phi[g] = s
    return phi


def ambitos():
    for fu in ['bloques', 'futuro', 'ambas']:
        mf = np.ones(n, bool) if fu == 'ambas' else (meta.fuente == fu).to_numpy()
        for ge in ['Entrenamiento', 'Zero-shot']:
            mg = mf & (meta.grupo_est == ge).to_numpy()
            if not mg.any():
                continue
            yield dict(fuente=fu, grupo=ge, station='todas', actividad='todas'), mg
            for st in sorted(meta.station[mg].unique()):
                yield dict(fuente=fu, grupo=ge, station=st, actividad='todas'), mg & (meta.station == st).to_numpy()
            for ac in ['baja', 'moderada', 'alta']:
                ma = mg & (meta.actividad == ac).to_numpy()
                if ma.sum() >= 20:
                    yield dict(fuente=fu, grupo=ge, station='todas', actividad=ac), ma


rows_sh = {'MAE': [], 'RMSE': []}; rows_c, rows_v = [], []
S_coal = {hb: {c: sumas(E[c], ix) for c in coal} for hb, ix in BINS.items()}
S_var = {hb: {v: sumas(EV[v], ix) for v in VARS} for hb, ix in BINS.items()}
if args.emparejado:                                    # insumo de contraste_horizonte_v5.py (bootstrap pareado)
    CL = [frozenset(c) for c in coal]
    arr = np.array([[[S_coal[hb][c][0].mean(0), S_coal[hb][c][1].mean(0), S_coal[hb][c][2][0]] for c in CL] for hb in BINS],
                   dtype=np.float32)                   # (bins, coaliciones, [suma|e|, suma e², n], ventanas), media en K
    np.savez_compressed(os.path.join(OUT, 'sumas_por_ventana.npz'), sumas=arr, bins=np.array(list(BINS)),
                        coaliciones=np.array(['+'.join(sorted(c)) for c in CL]), grupos=np.array(GRUPOS))
dias = meta.dia.to_numpy()
for base, mw in ambitos():
    ud = np.unique(dias[mw]); win_by_day = {d: np.where(mw & (dias == d))[0] for d in ud}
    for hb in BINS:
        Sc = S_coal[hb]
        def met_coal(sel, k=None):
            out = {}
            for c in coal:
                a, q2, m_ = Sc[c]
                a, q2, m_ = (a.mean(0), q2.mean(0), m_[0]) if k is None else (a[k], q2[k], m_[k])
                nn = m_[sel].sum()
                out[c] = (a[sel].sum() / nn, math.sqrt(q2[sel].sum() / nn)) if nn else (np.nan, np.nan)
            return out
        sel = np.where(mw)[0]
        if A['obs'][sel][:, BINS[hb]].sum() < 50:
            continue
        m0 = met_coal(sel)
        mks = [met_coal(sel, k) for k in range(K)]
        mbs = []
        boot = hb == 'todos' or (args.bins_h and base['station'] == 'todas' and base['actividad'] == 'todas')
        if boot and len(ud) > 5:                          # bootstrap de días: horizonte completo (y cada banda con --bins_h)
            for _ in range(args.n_boot):
                dd = rng.choice(ud, len(ud))
                mbs.append(met_coal(np.concatenate([win_by_day[d] for d in dd])))
        for j, metr in enumerate(['MAE', 'RMSE']):
            val = {c: m0[c][j] for c in coal}
            phi = shapley(val)
            phik = [shapley({c: mk[c][j] for c in coal}) for mk in mks]
            bs = [shapley({c: mb[c][j] for c in coal}) for mb in mbs]
            total = val[frozenset()] - val[frozenset(GRUPOS)]
            for g in GRUPOS:
                se = float(np.std([x[g] for x in phik], ddof=1) / math.sqrt(K)) if K > 1 else np.nan
                lo, hi = (np.percentile([x[g] for x in bs], [2.5, 97.5]) if bs else (np.nan, np.nan))
                rows_sh[metr].append(dict(base, horizonte=hb, grupo_entrada=g, aporte=phi[g], se_permutacion=se,
                                          ic_lo=lo, ic_hi=hi, pct_del_total=100 * phi[g] / total if total else np.nan,
                                          error_modelo_completo=val[frozenset(GRUPOS)], error_todo_barajado=val[frozenset()],
                                          n_ventanas=len(sel)))
            if metr == 'MAE' and hb == 'todos':
                for c in coal:
                    rows_c.append(dict(base, intactos='+'.join(sorted(c)) or '(ninguno)', MAE=m0[c][0], RMSE=m0[c][1]))
        if hb == 'todos':
            a0, _, m0_ = Sc[frozenset(GRUPOS)]
            ref = a0[0][sel].sum() / m0_[0][sel].sum()
            for v in VARS:
                a, _, m_ = S_var[hb][v]
                dk = [a[k][sel].sum() / m_[k][sel].sum() - ref for k in range(K)]
                rows_v.append(dict(base, variable=v.replace('var:', ''), delta_MAE=float(np.mean(dk)),
                                   se_permutacion=float(np.std(dk, ddof=1) / math.sqrt(K)) if K > 1 else np.nan,
                                   delta_MAE_pct=100 * float(np.mean(dk)) / ref, MAE_completo=ref))

SH = pd.DataFrame(rows_sh['MAE']); SH.to_csv(os.path.join(OUT, 'shapley_mae.csv'), index=False)
pd.DataFrame(rows_sh['RMSE']).to_csv(os.path.join(OUT, 'shapley_rmse.csv'), index=False)
CO = pd.DataFrame(rows_c); CO.to_csv(os.path.join(OUT, 'coaliciones.csv'), index=False)
PV = pd.DataFrame(rows_v); PV.to_csv(os.path.join(OUT, 'por_variable.csv'), index=False)
tab = lambda d: DV.tabla_md(d, 4)
sel = (SH.station == 'todas') & (SH.actividad == 'todas') & (SH.horizonte == 'todos')
md = [f'# Ablación y Shapley — {NAME} (checkpoint {ck})\n',
      '**Qué mide.** "Quitar" un grupo es barajarlo en el tiempo dentro del contexto (estáticas: las de otra estación de '
      'entrenamiento; cosSZA: barajado en la ventana). El modelo recibe combinaciones que nunca vio. Por eso esto mide '
      '**cuánto depende el modelo** de cada grupo, **no cuánta información hay en los datos**. La causalidad se calcula '
      'sobre los datos: si el modelo ignora una variable informativa, Shapley le da cero y la causalidad no. Se reportan '
      'lado a lado y no se combinan.\n',
      f'Grupos: {GRUPOS}. Aporte de Shapley en unidades del target (MAE): suma exactamente error(todo barajado) − '
      f'error(modelo completo). {K} permutaciones por ventana (se_permutacion = error estándar por permutación); IC 95 % '
      f'por bootstrap de días ({args.n_boot}). Ventanas: {n} ({meta.groupby("fuente").size().to_dict()}); '
      '"bloques" = bloques de prueba intercalados entre los de entrenamiento (interpolar, fuera de muestra pero no futuro); '
      '"futuro" = 2024–2025, posterior a todo lo visto (extrapolar). Solo pasos observados.\n',
      '## Aporte por grupo (MAE, todas las estaciones del grupo, todos los horizontes)\n',
      tab(SH[sel][['fuente', 'grupo', 'grupo_entrada', 'aporte', 'se_permutacion', 'ic_lo', 'ic_hi', 'pct_del_total',
                   'error_modelo_completo', 'error_todo_barajado', 'n_ventanas']]) + '\n',
      '## Una variable a la vez (ΔMAE al barajar solo esa entrada)\n',
      tab(PV[(PV.station == 'todas') & (PV.actividad == 'todas')][['fuente', 'grupo', 'variable', 'delta_MAE',
                                                                    'se_permutacion', 'delta_MAE_pct']]) + '\n',
      f'Tiempo: {time.time() - t0:.0f} s.\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
