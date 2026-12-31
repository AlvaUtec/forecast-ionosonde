"""
red_amplia_v5.py (E25, 28-nov): consolida la validación cruzada por estaciones de la red amplia.

Tres modelos TFT_v5_Helio_LST_<T>_cv{A,B,C}, cada uno entrenado con 14 estaciones y evaluado con --zero_shot_all en las 7
que no vio (eval/<modelo>_cv21/predicciones.parquet). Se juntan las filas zero-shot de los tres: cada una de las 21 estaciones
queda evaluada una vez como no vista. Por set (test = bloques 2000 a 2023; test_futuro = 2024 a 2025), en todas, por banda de
latitud geomagnética (|QD| < 20 baja, 20 a 60 media, como la Tabla 4 de LIFT) y por estación: MAE del TFT y de IRI, habilidad
100·(1 − TFT/IRI) en MAE con IC 95 % por bootstrap de días, RMSE estilo LIFT (media del RMSE por ventana), PICP80 por ventana,
y la comparación pareada con el modelo de 3 estaciones con hora local (--ref, sus filas zero-shot o de entrenamiento en las
mismas ventanas y pasos): mejora % del MAE de la red amplia sobre el de 3 estaciones, con IC por días.
Ámbito no_vistas_18 (y _baja, _media): solo las estaciones que tampoco vio el modelo de 3 estaciones (las 18 fuera de
MILL, JICA y GRAH; en 2024 a 2025, las que tengan datos), filas pareadas, con MAE de ambos modelos, mejora % e IC por días.
Solo pasos observados con la referencia externa: IRI en foF2 y hmF2; climatología de la estación en h'F2, que IRI no modela (--externa). Los grupos que falten se saltan y se declara en la salida.
Con --horizonte_tag _H96 (24 h) agrega, como lift_por_banda.csv: IC de la habilidad en RMSE estilo LIFT por bootstrap de
ventanas enteras agrupadas por día de origen, RMSE de LIFT por banda (Tabla 4) y RMSE estilo LIFT pareado contra el modelo de
3 estaciones de 24 h con su IC. En 6 h no hace nada de eso, así que la tabla de 6 h sale igual que en el commit 3af83ac.
Salida: results_v5/tablas/red_amplia_<T>.csv y .md (6 h) o red_amplia_<T>_H96.csv y .md (24 h)
Uso: python inference/scripts/red_amplia_v5.py --target hmF2 [--horizonte_tag ''|'_H96'] [--out_suffix '']
"""
import os, sys, argparse, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--target', default='hmF2')
p.add_argument('--horizonte_tag', default='', help="'' para 6 h, '_H96' para 24 h")
p.add_argument('--grupos', nargs='*', default=['A', 'B', 'C'])
p.add_argument('--eval_suffix', default='_cv21')
p.add_argument('--ref', default=None, help='modelo de 3 estaciones; por defecto TFT_v5_Helio_LST[_H96]_<T>_zs18')
p.add_argument('--n_boot', type=int, default=1000)
p.add_argument('--seed', type=int, default=17)
p.add_argument('--out_suffix', default='')
p.add_argument('--externa', default=None, help="referencia externa: IRI para foF2 y hmF2; Clim o PersDiurna para h'F2, que IRI no modela")
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
T, HT = args.target, args.horizonte_tag
EV = os.path.join('inference', 'results_v5', 'eval'); TAB = os.path.join('inference', 'results_v5', 'tablas'); os.makedirs(TAB, exist_ok=True)
REF = args.ref or f'TFT_v5_Helio_LST{HT}_{T}_zs18'
MODO_LIFT = HT == '_H96'          # 24 h: columnas como lift_por_banda.csv (set test, |QD| con los umbrales de la Tabla 4 de LIFT)
LIFT = {'hmF2': dict(todo=21.810, baja=26.466, media=19.687, alta=16.267), 'foF2': dict(todo=0.600, baja=0.760, media=0.528, alta=0.319)}.get(T, {})   # LIFT no pronostica h'F2
rng = np.random.default_rng(args.seed); t0 = time.time()
CLAVE = ['station', 'set', 'origin', 'time']
EXT = args.externa or ('IRI' if T in ('foF2', 'hmF2') else 'Clim')   # columna de referencia externa; internamente se llama IRI


def banda(st):
    q = abs(DV.COORD[st][2])
    return 'baja' if q < 20 else ('media' if q < 60 else 'alta')


def leer(m):
    f = os.path.join(EV, m, 'predicciones.parquet')
    if not os.path.exists(f):
        return None
    return pd.read_parquet(f, columns=CLAVE + ['h', 'y', 'obs', 'q10', 'q50', 'q90', EXT, 'grupo', 'ventana', 'dia']).rename(columns={EXT: 'IRI'})


faltan, partes = [], []
for g in args.grupos:
    m = f'TFT_v5_Helio_LST{HT}_{T}_cv{g}'
    D = leer(m + args.eval_suffix)
    if D is None:
        faltan.append(m); continue
    D = D[(D.grupo == 'Zero-shot') & D.obs & D.IRI.notna()].copy(); D['modelo_cv'] = g
    partes.append(D); print(f'  {m}: {D.station.nunique()} estaciones retenidas, {len(D):,} filas ({time.time() - t0:.0f}s)', flush=True)
if not partes:
    sys.exit(f'Ningún grupo evaluado todavía (faltan {faltan}).')
CV = pd.concat(partes, ignore_index=True)
R = leer(REF)
if R is not None:
    R = R[R.obs][CLAVE + ['q50', 'grupo']].rename(columns={'q50': 'q50_ref', 'grupo': 'grupo_ref'})
    CV = CV.merge(R, on=CLAVE, how='left')
else:
    CV['q50_ref'] = np.nan; CV['grupo_ref'] = ''
CV['banda'] = CV.station.map(banda)
CV['ae'] = (CV.q50 - CV.y).abs(); CV['ae_iri'] = (CV.IRI - CV.y).abs(); CV['ae_ref'] = (CV.q50_ref - CV.y).abs()
CV['dentro'] = ((CV.y >= CV.q10) & (CV.y <= CV.q90)).astype(float)


def boot_razon(num, den, dia):
    S = pd.DataFrame({'a': num, 'b': den, 'd': dia}).groupby('d')[['a', 'b']].sum()
    a, b = S.a.to_numpy(), S.b.to_numpy()
    I = rng.integers(0, len(a), (args.n_boot, len(a)))
    bs = 100 * (1 - a[I].sum(1) / b[I].sum(1))
    return np.percentile(bs, 2.5), np.percentile(bs, 97.5)


AGR = {'todas': 'todas', 'baja': 'baja', 'media': 'media', 'alta': 'alta', 'no_vistas_18': 'todas',
       'no_vistas_18_baja': 'baja', 'no_vistas_18_media': 'media', 'no_vistas_18_alta': 'alta'}
rows = []
for s in sorted(CV.set.unique()):
    X0 = CV[CV.set == s]
    X18 = X0[X0.grupo_ref == 'Zero-shot']      # estaciones que tampoco vio el modelo de 3 estaciones (las 18 fuera del trío)
    amb = [('todas', X0)] + [(b, X0[X0.banda == b]) for b in ['baja', 'media', 'alta']] \
        + [('no_vistas_18', X18)] + [(f'no_vistas_18_{b}', X18[X18.banda == b]) for b in ['baja', 'media', 'alta']] \
        + [(st, X0[X0.station == st]) for st in sorted(X0.station.unique())]
    for nombre, X in amb:
        if len(X) < 50:
            continue
        rv = pd.DataFrame({'t': ((X.q50 - X.y) ** 2).groupby(X.ventana).mean() ** 0.5, 'i': ((X.IRI - X.y) ** 2).groupby(X.ventana).mean() ** 0.5})
        lo, hi = boot_razon(X.ae.to_numpy(), X.ae_iri.to_numpy(), X.dia.to_numpy())
        P = X[X.ae_ref.notna()]
        r = dict(set=s, ambito=nombre, banda=AGR[nombre] if nombre in AGR else banda(nombre),
                 modelo_cv=' '.join(sorted(X.modelo_cv.unique())), n_estaciones=X.station.nunique(), n_ventanas=X.ventana.nunique(), n=len(X),
                 MAE_TFT=X.ae.mean(), MAE_IRI=X.ae_iri.mean(), habilidad_MAE_pct=100 * (1 - X.ae.sum() / X.ae_iri.sum()), hab_lo=lo, hab_hi=hi,
                 RMSE_LIFT_TFT=rv.t.mean(), RMSE_LIFT_IRI=rv.i.mean(), habilidad_RMSE_LIFT_pct=100 * (1 - rv.t.mean() / rv.i.mean()),
                 PICP80_por_ventana=100 * X.groupby('ventana').dentro.mean().mean(),
                 n_pareado_ref=len(P), grupo_ref=' '.join(sorted(P.grupo_ref.dropna().unique())))
        if len(P) >= 50:
            plo, phi = boot_razon(P.ae.to_numpy(), P.ae_ref.to_numpy(), P.dia.to_numpy())
            r.update(MAE_ref_3est=P.ae_ref.mean(), MAE_TFT_pareado=P.ae.mean(), mejora_vs_3est_pct=100 * (1 - P.ae.sum() / P.ae_ref.sum()),
                     mejora_lo=plo, mejora_hi=phi, habilidad_ref_3est_pct=100 * (1 - P.ae_ref.sum() / P.ae_iri.sum()))
        if MODO_LIFT:                     # 24 h: RMSE estilo LIFT con IC por ventanas enteras agrupadas por día de origen (como X2)
            W = pd.DataFrame({'t': ((X.q50 - X.y) ** 2).groupby(X.ventana).mean() ** 0.5,
                              'i': ((X.IRI - X.y) ** 2).groupby(X.ventana).mean() ** 0.5,
                              'r': ((X.q50_ref - X.y) ** 2).groupby(X.ventana).mean() ** 0.5})
            W['d'] = W.index.map(lambda v: pd.Timestamp(v.split('|')[1]).normalize())
            lo2, hi2 = boot_razon(W.t.to_numpy(), W.i.to_numpy(), W.d.to_numpy())
            r.update(hab_RMSE_LIFT_lo=lo2, hab_RMSE_LIFT_hi=hi2,
                     LIFT_RMSE=LIFT.get('todo' if r['banda'] == 'todas' else r['banda'], np.nan) if nombre in AGR else np.nan)
            Wp = W.dropna(subset=['r'])
            if len(Wp) >= 10:
                lo3, hi3 = boot_razon(Wp.t.to_numpy(), Wp.r.to_numpy(), Wp.d.to_numpy())
                r.update(RMSE_LIFT_ref_3est=Wp.r.mean(), RMSE_LIFT_TFT_pareado=Wp.t.mean(), mejora_RMSE_LIFT_vs_3est_pct=100 * (1 - Wp.t.mean() / Wp.r.mean()),
                         mejora_RMSE_LIFT_lo=lo3, mejora_RMSE_LIFT_hi=hi3, n_ventanas_pareadas=len(Wp))
        rows.append(r)
O = pd.DataFrame(rows)
O.insert(2, 'referencia', EXT)
if EXT != 'IRI':                  # h'F2: las columnas *_IRI son frente a la referencia externa elegida
    O.columns = [c.replace('IRI', EXT) for c in O.columns]
nom = f'red_amplia_{T}{HT}{args.out_suffix}'   # 6 h: red_amplia_hmF2 (igual que en 3af83ac); 24 h: red_amplia_hmF2_H96
O.to_csv(os.path.join(TAB, nom + '.csv'), index=False)
cols = ['set', 'ambito', 'modelo_cv', 'n_estaciones', 'n_ventanas', 'MAE_TFT', 'MAE_IRI', 'habilidad_MAE_pct', 'hab_lo', 'hab_hi',
        'RMSE_LIFT_TFT', 'habilidad_RMSE_LIFT_pct', 'PICP80_por_ventana', 'habilidad_ref_3est_pct', 'MAE_TFT_pareado', 'MAE_ref_3est',
        'mejora_vs_3est_pct', 'mejora_lo', 'mejora_hi']
if MODO_LIFT:
    cols += ['hab_RMSE_LIFT_lo', 'hab_RMSE_LIFT_hi', 'LIFT_RMSE', 'RMSE_LIFT_ref_3est', 'RMSE_LIFT_TFT_pareado', 'mejora_RMSE_LIFT_vs_3est_pct',
             'mejora_RMSE_LIFT_lo', 'mejora_RMSE_LIFT_hi']
if EXT != 'IRI':
    cols = [c.replace('IRI', EXT) for c in cols]
cols = ['referencia'] + [c for c in cols if c in O]
agr = O.ambito.isin(list(AGR))
md = [f'# Red amplia, validación cruzada por estaciones ({T}{HT})\n', __doc__,
      f'Grupos evaluados: {sorted(CV.modelo_cv.unique())}; faltan: {faltan or "ninguno"}. Referencia de 3 estaciones: {REF}'
      f'{"" if R is not None else " (no encontrada)"}.\n',
      '## Agregados\n', DV.tabla_md(O[agr][cols], 2) + '\n', '## Por estación (cada una evaluada como no vista)\n', DV.tabla_md(O[~agr][cols], 2) + '\n']
open(os.path.join(TAB, nom + '.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'Referencia externa: {EXT}')
print(O[agr][cols].round(2).to_string(index=False))
print(f'[DONE] {nom} ({time.time() - t0:.0f}s)')
