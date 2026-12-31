"""
analisis_e19_v5.py — tablas reproducibles de E19 y de los modelos nuevos, listas para Gráficos (CPU, solo lee
inference/results_v5/). Reemplaza los scripts sueltos con que se calcularon las cifras de E19.
Partes (--partes, por defecto todas):
  lineas_base : MAE de TFT y líneas base sobre las mismas filas, por modelo, conjunto y grupo de estaciones.
  habilidad   : habilidad del TFT frente a IRI y a la persistencia diurna con IC 95 % (bootstrap de días), por estación
                y agrupada, y degradación del zero-shot (MAE zero-shot / MAE entrenadas − 1).
  pareado     : comparaciones sobre las mismas filas (Helio vs Base, SZA vs Helio, hora local vs Helio y vs SZA,
                semillas vs semilla 42...): MAE, pinball medio, interval score 80 %, ΔPICP80 y Δancho, IC por bootstrap
                de días; en calma y en tormenta.
  fase        : media observada, TFT e IRI y MAE por hora UT y por hora solar local, por estación (el error de fase).
  calibracion : PICP80 y ancho por modelo, conjunto, grupo, estación, régimen; y por horizonte.
  shapley     : todas las salidas de ablacion_v5 juntas, y la suficiencia del número de ventanas.
  zeroshot    : con las salidas *_zs18: habilidad por estación contra su distancia en latitud y en longitud al
                rango de entrenamiento, y regresión.
Salida: inference/results_v5/tablas/*.csv (+ resumen.md)
"""
import os, sys, glob, json, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--partes', nargs='*', default=['lineas_base', 'habilidad', 'pareado', 'fase', 'calibracion', 'shapley', 'zeroshot', 'lgbm'])
p.add_argument('--n_boot', type=int, default=400)
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args()
os.chdir(args.base_dir)
EV = os.path.join('inference', 'results_v5', 'eval')
OUT = os.path.join('inference', 'results_v5', 'tablas'); os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(3)
t0 = time.time()
MODELOS = sorted(os.path.basename(d) for d in glob.glob(os.path.join(EV, 'TFT_v5_*')) if os.path.exists(os.path.join(d, 'predicciones.parquet')))
PRINC = [m for m in MODELOS if not m.endswith(('_zs18', '_kpactual'))]


def target_de(m):
    for t in ('foF2', 'hmF2', 'hF2'):
        if f'_{t}' in m:
            return t


def cargar(m, cols=None):
    d = pd.read_parquet(os.path.join(EV, m, 'predicciones.parquet'), columns=cols)
    return d[d.obs] if 'obs' in d else d


def boot_dias(D, num, den, n=None):
    """Bootstrap de días sobre sumas diarias: devuelve (estimación, lo, hi) de 100·(1 − Σnum/Σden)."""
    n = n or args.n_boot
    a, b = D[num].to_numpy(), D[den].to_numpy()
    est = 100 * (1 - a.sum() / b.sum())
    I = rng.integers(0, len(a), (n, len(a)))
    bs = 100 * (1 - a[I].sum(1) / b[I].sum(1))
    return est, *np.percentile(bs, [2.5, 97.5])


def guardar(df, nombre):
    df.to_csv(os.path.join(OUT, nombre), index=False); print(f'  {nombre}: {len(df)} filas ({time.time() - t0:.0f}s)', flush=True)


# ── 1. líneas base ────────────────────────────────────────────────────────────
if 'lineas_base' in args.partes:
    R = []
    for m in PRINC + [x for x in MODELOS if x.endswith('_zs18')]:
        t = pd.read_csv(os.path.join(EV, m, 'metricas.csv'))
        t = t[(t.actividad == 'todas') & (t.regimen == 'todos') & (t.filas == 'comunes')]
        t['modelo'] = m; t['target'] = target_de(m); R.append(t[['modelo', 'target', 'set', 'grupo', 'station', 'metodo', 'n', 'MAE', 'RMSE', 'RMSE_LIFT', 'sesgo']])
    guardar(pd.concat(R), 'lineas_base.csv')

# ── 2. habilidad y degradación ────────────────────────────────────────────────
if 'habilidad' in args.partes:
    R = []
    for m in PRINC + [x for x in MODELOS if x.endswith('_zs18')]:
        d = cargar(m, ['station', 'set', 'obs', 'y', 'q50', 'PersDiurna', 'dia', 'grupo'] + (['IRI'] if target_de(m) != 'hF2' else []))
        refs = ['PersDiurna'] + (['IRI'] if 'IRI' in d else [])
        d = d.dropna(subset=refs)
        for c in ['q50'] + refs:
            d['e_' + c] = (d.y - d[c]).abs()
        for s, x0 in d.groupby('set'):
            ambitos = [('grupo', g, x0[x0.grupo == g]) for g in x0.grupo.unique()] + [('estacion', st, x0[x0.station == st]) for st in x0.station.unique()]
            for tipo, amb, x in ambitos:
                D = x.groupby('dia')[['e_q50'] + ['e_' + r for r in refs]].sum()
                row = dict(modelo=m, target=target_de(m), set=s, tipo=tipo, ambito=amb,
                           grupo=x.grupo.iloc[0], n=len(x), n_dias=len(D), MAE=x.e_q50.mean())
                for r in refs:
                    e, lo, hi = boot_dias(D, 'e_q50', 'e_' + r)
                    row.update({f'hab_{r}': e, f'hab_{r}_lo': lo, f'hab_{r}_hi': hi, f'MAE_{r}': x['e_' + r].mean()})
                R.append(row)
    H = pd.DataFrame(R)
    ref = H[(H.tipo == 'grupo') & (H.ambito == 'Entrenamiento')].set_index(['modelo', 'set']).MAE
    H['degradacion_vs_entrenadas_%'] = [100 * (r.MAE / ref.get((r.modelo.replace('_zs18', ''), r.set), np.nan) - 1)
                                        if (r.modelo.replace('_zs18', ''), r.set) in ref.index else np.nan for r in H.itertuples()]
    guardar(H, 'habilidad.csv')

# ── 3. comparaciones pareadas ─────────────────────────────────────────────────
PARES = []
for t in ('hmF2', 'hF2', 'foF2'):
    PARES += [(f'TFT_v5_Base_{t}', f'TFT_v5_Helio_{t}', 'Helio vs Base'), (f'TFT_v5_Helio_{t}', f'TFT_v5_Helio_SZA_{t}', 'SZA vs Helio'),
              (f'TFT_v5_Helio_{t}', f'TFT_v5_Helio_LST_{t}', 'hora local vs Helio'), (f'TFT_v5_Helio_SZA_{t}', f'TFT_v5_Helio_LST_{t}', 'hora local vs SZA'),
              (f'TFT_v5_Helio_{t}', f'TFT_v5_Helio_{t}_kpactual', 'Kp sin retraso vs Kp_prev')]
    for s in (43, 44):
        PARES += [(f'TFT_v5_Base_{t}', f'TFT_v5_Base_{t}_s{s}', f'semilla {s} vs 42 (Base)'), (f'TFT_v5_Helio_{t}', f'TFT_v5_Helio_{t}_s{s}', f'semilla {s} vs 42 (Helio)'),
                  (f'TFT_v5_Base_{t}_s{s}', f'TFT_v5_Helio_{t}_s{s}', f'Helio vs Base (semilla {s})')]
    for tag in ('h32', 'h128', 'd0.2'):
        PARES.append((f'TFT_v5_Helio_{t}', f'TFT_v5_Helio_{t}_{tag}', f'{tag} vs Helio'))
K = ['station', 'origin', 'time']


def metricas_fila(m):
    d = cargar(m)
    e = d.y - d.q50
    pin = lambda q, tau: np.maximum(tau * (d.y - q), (tau - 1) * (d.y - q))
    d['ae'] = e.abs(); d['pin'] = (pin(d.q10, .1) + pin(d.q50, .5) + pin(d.q90, .9)) / 3
    d['wis'] = (d.q90 - d.q10) + 2 / .2 * ((d.q10 - d.y).clip(lower=0) + (d.y - d.q90).clip(lower=0))
    d['cub'] = ((d.y >= d.q10) & (d.y <= d.q90)).astype(float); d['an'] = d.q90 - d.q10
    return d[K + ['set', 'grupo', 'regimen', 'dia', 'ae', 'pin', 'wis', 'cub', 'an']]


if 'pareado' in args.partes:
    R = []; cache = {}
    for a, b, nom in PARES:
        if a not in MODELOS or b not in MODELOS:
            continue
        for m in (a, b):
            if m not in cache:
                cache[m] = metricas_fila(m)
        d = cache[a].merge(cache[b][K + ['ae', 'pin', 'wis', 'cub', 'an']], on=K, suffixes=('_a', '_b'))
        ambitos = [((s, g, 'todas'), x) for (s, g), x in d.groupby(['set', 'grupo'])] + \
                  [((s, g, st), x) for (s, g, st), x in d.groupby(['set', 'grupo', 'station'])]
        for (s, g, st), x0 in ambitos:
            for reg in ['todos', 'calma', 'tormenta']:
                x = x0 if reg == 'todos' else x0[x0.regimen == reg]
                if len(x) < 100:
                    continue
                D = x.groupby('dia')[[f'{c}_{t}' for c in ['ae', 'pin', 'wis', 'cub', 'an'] for t in 'ab']].sum(); nd = x.groupby('dia').size()
                row = dict(comparacion=nom, modelo_a=a, modelo_b=b, target=target_de(a), set=s, grupo=g, station=st, regimen=reg, n=len(x), n_dias=len(D))
                for c, nc in [('ae', 'MAE'), ('pin', 'pinball'), ('wis', 'interval_score')]:
                    e, lo, hi = boot_dias(D, f'{c}_b', f'{c}_a')
                    row.update({f'mejora_{nc}_%': e, f'mejora_{nc}_lo': lo, f'mejora_{nc}_hi': hi})
                I = rng.integers(0, len(D), (args.n_boot, len(D)))
                dp = 100 * (D.cub_b.to_numpy()[I].sum(1) - D.cub_a.to_numpy()[I].sum(1)) / nd.to_numpy()[I].sum(1)
                row.update(PICP80_a=100 * D.cub_a.sum() / nd.sum(), PICP80_b=100 * D.cub_b.sum() / nd.sum(),
                           dPICP80_pp=100 * (D.cub_b.sum() - D.cub_a.sum()) / nd.sum(), dPICP80_lo=np.percentile(dp, 2.5), dPICP80_hi=np.percentile(dp, 97.5),
                           dancho_pct=100 * (D.an_b.sum() / D.an_a.sum() - 1))
                R.append(row)
    guardar(pd.DataFrame(R), 'pareado.csv')

# ── 3b. LightGBM y Ridge contra cada TFT (semillas incluidas), mismas filas ───
if 'lgbm' in args.partes:
    R = []
    for t in ('hmF2', 'hF2', 'foF2'):
        f = os.path.join('inference', 'results_v5', 'baselines_ml', f'{t}_helio', 'predicciones.parquet')
        if not os.path.exists(f):
            continue
        B = pd.read_parquet(f, columns=K + ['y', 'obs', 'gbm_q50', 'ridge_q50', 'gbm_q10', 'gbm_q90'])
        B = B[B.obs].drop(columns='obs')
        for m in [x for x in MODELOS if x.startswith(('TFT_v5_Base_' + t, 'TFT_v5_Helio_' + t)) and not x.endswith(('_zs18', '_kpactual'))
                  and ('_s4' in x or x in (f'TFT_v5_Base_{t}', f'TFT_v5_Helio_{t}'))]:
            d = cargar(m, K + ['obs', 'y', 'q50', 'q10', 'q90', 'set', 'grupo', 'regimen', 'dia']).drop(columns=['obs', 'y'])
            d = d.merge(B, on=K)
            d['ae_t'] = (d.y - d.q50).abs(); d['ae_g'] = (d.y - d.gbm_q50).abs(); d['ae_r'] = (d.y - d.ridge_q50).abs()
            d['wis_t'] = (d.q90 - d.q10) + 10 * ((d.q10 - d.y).clip(lower=0) + (d.y - d.q90).clip(lower=0))
            d['wis_g'] = (d.gbm_q90 - d.gbm_q10) + 10 * ((d.gbm_q10 - d.y).clip(lower=0) + (d.y - d.gbm_q90).clip(lower=0))
            ambitos = [((s, g, 'todas'), x) for (s, g), x in d.groupby(['set', 'grupo'])] + \
                      [((s, g, st), x) for (s, g, st), x in d.groupby(['set', 'grupo', 'station'])]
            for (s, g, st), x0 in ambitos:
                for reg in ['todos', 'tormenta']:
                    x = x0 if reg == 'todos' else x0[x0.regimen == reg]
                    if len(x) < 100:
                        continue
                    D = x.groupby('dia')[['ae_t', 'ae_g', 'ae_r', 'wis_t', 'wis_g']].sum()
                    row = dict(tft=m, target=t, set=s, grupo=g, station=st, regimen=reg, n=len(x), MAE_TFT=x.ae_t.mean(),
                               MAE_LightGBM=x.ae_g.mean(), MAE_Ridge=x.ae_r.mean())
                    for num, den, nom in [('ae_g', 'ae_t', 'LightGBM_mejor_que_TFT_MAE_%'), ('ae_r', 'ae_t', 'Ridge_mejor_que_TFT_MAE_%'),
                                          ('wis_g', 'wis_t', 'LightGBM_mejor_que_TFT_IS_%')]:
                        e, lo, hi = boot_dias(D, num, den)
                        row.update({nom: e, nom + '_lo': lo, nom + '_hi': hi})
                    R.append(row)
    guardar(pd.DataFrame(R), 'lgbm_vs_tft.csv')

# ── 4. fase diaria ────────────────────────────────────────────────────────────
if 'fase' in args.partes:
    R = []
    for m in PRINC:
        d = cargar(m, ['station', 'set', 'obs', 'time', 'y', 'q50'] + (['IRI'] if target_de(m) != 'hF2' else []))
        lon = d.station.map(lambda s: DV.COORD[s][1])
        d['hora_UT'] = d.time.dt.hour
        d['hora_local'] = ((d.time.dt.hour + d.time.dt.minute / 60 + lon / 15) % 24).astype(int)
        for reloj in ['hora_UT', 'hora_local']:
            agg = dict(obs_media=('y', 'mean'), TFT_media=('q50', 'mean'), n=('y', 'size'))
            g = d.assign(ae=(d.y - d.q50).abs()).groupby(['set', 'station', reloj])
            r = g.agg(**agg, MAE_TFT=('ae', 'mean')).reset_index().rename(columns={reloj: 'hora'})
            if 'IRI' in d:
                r2 = d.assign(ai=(d.y - d.IRI).abs()).groupby(['set', 'station', reloj]).agg(IRI_media=('IRI', 'mean'), MAE_IRI=('ai', 'mean')).reset_index().rename(columns={reloj: 'hora'})
                r = r.merge(r2, on=['set', 'station', 'hora'])
            r['reloj'] = reloj; r['modelo'] = m; r['target'] = target_de(m); R.append(r)
    guardar(pd.concat(R), 'fase_horaria.csv')

# ── 5. calibración ────────────────────────────────────────────────────────────
if 'calibracion' in args.partes:
    R, Hz = [], []
    for m in PRINC:
        t = pd.read_csv(os.path.join(EV, m, 'metricas.csv'))
        t = t[(t.metodo == 'TFT') & t.PICP80.notna()]; t['modelo'] = m; t['target'] = target_de(m); R.append(t)
        h = pd.read_csv(os.path.join(EV, m, 'por_horizonte.csv')); h['modelo'] = m; h['target'] = target_de(m); Hz.append(h)
    guardar(pd.concat(R), 'calibracion.csv'); guardar(pd.concat(Hz), 'por_horizonte.csv')

# ── 6. Shapley y suficiencia de ventanas ──────────────────────────────────────
if 'shapley' in args.partes:
    R = []
    for f in sorted(glob.glob(os.path.join('inference', 'results_v5', 'ablacion', '*', 'shapley_mae.csv'))):
        s = pd.read_csv(f); s['corrida'] = os.path.basename(os.path.dirname(f)); R.append(s)
    S = pd.concat(R); guardar(S, 'shapley.csv')
    V = []
    for f in sorted(glob.glob(os.path.join('inference', 'results_v5', 'ablacion', '*', 'por_variable.csv'))):
        v = pd.read_csv(f); v['corrida'] = os.path.basename(os.path.dirname(f)); V.append(v)
    guardar(pd.concat(V), 'shapley_por_variable.csv')
    # suficiencia: media mitad del IC por bootstrap (ventanas por día) y error estándar por permutación, frente al
    # aporte; n necesario para que la mitad del IC sea 0.5 puntos del total, escalando por 1/sqrt(n)
    x = S[(S.station == 'todas') & (S.actividad == 'todas') & (S.horizonte == 'todos')].copy()
    x['mitad_IC'] = (x.ic_hi - x.ic_lo) / 2
    x['mitad_IC_pct_total'] = 100 * x.mitad_IC / (x.error_todo_barajado - x.error_modelo_completo)
    x['n_para_mitad_IC_0.5pp'] = np.ceil(x.n_ventanas * (x.mitad_IC_pct_total / 0.5) ** 2)
    guardar(x[['corrida', 'fuente', 'grupo', 'grupo_entrada', 'n_ventanas', 'aporte', 'se_permutacion', 'mitad_IC', 'pct_del_total',
               'mitad_IC_pct_total', 'n_para_mitad_IC_0.5pp']], 'suficiencia_ventanas.csv')

# ── 7. zero-shot sobre 18 estaciones ──────────────────────────────────────────
if 'zeroshot' in args.partes and os.path.exists(os.path.join(OUT, 'habilidad.csv')):
    H = pd.read_csv(os.path.join(OUT, 'habilidad.csv'))
    Z = H[H.modelo.str.endswith('_zs18') & (H.tipo == 'estacion')].copy()
    if len(Z):
        def dist(v, lo, hi, circ=False):
            if lo <= v <= hi:
                return 0.0
            d = min(abs(v - lo), abs(v - hi))
            return min(d, 360 - d) if circ else d
        out = []
        for m, g in Z.groupby('modelo'):
            cfg = DV.leer_config(m.replace('_zs18', ''))
            est = cfg.get('train_stations', DV.ST_TRAIN)
            lats = [DV.COORD[s][0] for s in est]; lons = [DV.COORD[s][1] for s in est]
            for r in g.itertuples():
                la, lo_, qd = DV.COORD[r.ambito]
                dlon = min(min(abs(lo_ - l), 360 - abs(lo_ - l)) for l in lons)           # a la entrenada más cercana
                out.append(dict(r._asdict(), lat=la, lon=lo_, qd=qd, dist_lat=dist(la, min(lats), max(lats)),
                                dist_lon_min=dlon, desfase_horas=dlon / 15, entrenada=r.ambito in est))
        Zd = pd.DataFrame(out).drop(columns=['Index']); guardar(Zd, 'zeroshot_distancia.csv')
        # regresión simple: habilidad frente a IRI contra distancia en longitud y en latitud (estaciones no entrenadas)
        reg = []
        for (m, s), g in Zd[~Zd.entrenada & Zd.hab_IRI.notna()].groupby(['modelo', 'set']):
            if len(g) < 5:
                continue
            Xm = np.column_stack([np.ones(len(g)), g.dist_lon_min, g.dist_lat])
            b, *_ = np.linalg.lstsq(Xm, g.hab_IRI.to_numpy(), rcond=None)
            res = g.hab_IRI.to_numpy() - Xm @ b
            sig2 = res @ res / max(len(g) - 3, 1); se = np.sqrt(np.diag(sig2 * np.linalg.pinv(Xm.T @ Xm)))
            rho_lon = g[['dist_lon_min', 'hab_IRI']].corr('spearman').iloc[0, 1]; rho_lat = g[['dist_lat', 'hab_IRI']].corr('spearman').iloc[0, 1]
            reg.append(dict(modelo=m, set=s, n_estaciones=len(g), intercepto=b[0], pend_lon_por_grado=b[1], se_lon=se[1],
                            pend_lat_por_grado=b[2], se_lat=se[2], spearman_lon=rho_lon, spearman_lat=rho_lat))
        guardar(pd.DataFrame(reg), 'zeroshot_regresion.csv')
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
