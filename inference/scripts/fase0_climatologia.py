"""
fase0_climatologia.py — cierre de la Fase 0, punto 5: climatología para las anomalías. Solo CPU.

E13 mostró que la climatología armónica de la Fase 0 (3 armónicos de la hora, 2 del día del año, F10.7P) deja un
residuo diurno: rezagos de la PACF en 24k + 1 h con |PACF| > 0.05 (R² 0.75–0.85 en foF2). La de mes × hora no lo deja
pero no modela la actividad solar. Se comparan, por estación y target (serie horaria, solo pasos observados):
  armonica_k3   la de la Fase 0 (hora 3, día 2, interacción 1, F10.7P × hora 2, F10.7P × día 1)
  armonica_k6   hora 6, día 3, interacciones 2, F10.7P × hora 4, F10.7P × día 2
  armonica_k8   hora 8, día 4, interacciones 3, F10.7P × hora 6, F10.7P × día 2
  mes_hora      media por (mes, hora)
  mes_hora_F107 media por (mes, hora, tercil de F10.7P)
Ajuste en <= 2022; métricas: R² dentro de muestra, R² fuera de muestra (2024–2025), y sobre la anomalía de <= 2022:
número de rezagos > 72 h con |PACF| > 0.05, media de |PACF| en los rezagos 24k + 1 (k = 3..20) frente al resto
(firma del residuo diurno) y último rezago con |PACF| > 0.05. Gana la que tenga mejor R² fuera de muestra sin
residuo diurno (media en 24k+1 no mayor que 1.5 veces la del resto).

Uso:   python inference/scripts/fase0_climatologia.py [--mask_dir TFT_Masks_v5]
Salida: inference/results_v4/fase0/climatologia/  (comparacion.csv, resumen.md)
"""
import os, sys, argparse
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--mask_dir', default=None)
p.add_argument('--stations', nargs='*', default=L.ST5)
p.add_argument('--targets', nargs='*', default=L.TARGETS)
args = p.parse_args()
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v4', 'fase0', 'climatologia')
os.makedirs(OUT, exist_ok=True)
G = L.load_gfz()
DISENOS = {'armonica_k3': dict(), 'armonica_k6': dict(n_hour=6, n_doy=3, n_inter=2, n_p_hour=4, n_p_doy=2),
           'armonica_k8': dict(n_hour=8, n_doy=4, n_inter=3, n_p_hour=6, n_p_doy=2)}
LAG24 = np.array([24 * k + 1 for k in range(3, 21)])


def ajustar(nombre, y, idx, fit, f107p):
    if nombre in DISENOS:
        X = L.climatology_design(idx, f107p, **DISENOS[nombre])
        ok = fit & np.isfinite(y) & np.isfinite(X).all(1)
        b, *_ = np.linalg.lstsq(X[ok], y[ok], rcond=None)
        return X @ b
    s = pd.Series(y, index=idx)
    keys = [idx.month, idx.hour]
    if nombre == 'mes_hora_F107':
        q = np.nanpercentile(f107p[fit], [33.3, 66.7])
        keys.append(np.digitize(f107p, q))
    kk = pd.MultiIndex.from_arrays(keys)
    clim = s[fit].groupby(pd.MultiIndex.from_arrays([k[fit] if hasattr(k, '__getitem__') else k for k in keys])).mean()
    return clim.reindex(kk).to_numpy()


rows = []
for st in args.stations:
    D = L.load_station(st, cols=args.targets + ['is_missing'])
    if D is None:
        continue
    for tgt in args.targets:
        Dt = L.aplicar_mascara_v5(D, tgt, args.mask_dir) if args.mask_dir else D
        if Dt is None:
            Dt = D
        Hm = L.hourly(Dt, [tgt], mask_missing=True)
        idx = Hm.index; y = Hm[tgt].to_numpy(float)
        f107p = L.daily_to_index(G['F10.7P_c'], idx)
        train = (idx <= L.TRAIN_END) & Hm['_chunk'].notna().to_numpy()
        test = idx >= '2024-01-01'
        for nombre in list(DISENOS) + ['mes_hora', 'mes_hora_F107']:
            fit = ajustar(nombre, y, idx, train & np.isfinite(y), f107p)
            res = y - fit
            r2 = lambda m: 1 - np.nanvar(res[m & np.isfinite(res)]) / np.nanvar(y[m & np.isfinite(res)]) if (m & np.isfinite(res)).sum() > 100 else np.nan
            a_tr = np.where(train, res, np.nan)
            r, n = L.pooled_acf(a_tr, Hm['_chunk'].to_numpy(), 504)
            pc = np.abs(L.pacf_from_acf(r)[1:]); lags = np.arange(1, 505)
            otros = (lags > 72) & ~np.isin(lags, LAG24)
            big = pc > 0.05
            rows.append(dict(station=st, target=tgt, climatologia=nombre, r2_dentro=round(r2(train), 3), r2_fuera_2024_2025=round(r2(test), 3),
                             gt005_mas_72h=int(big[lags > 72].sum()), ultimo_gt005_h=int(lags[big].max()) if big.any() else 0,
                             pacf_24k1=round(float(pc[LAG24 - 1].mean()), 4), pacf_resto=round(float(pc[otros].mean()), 4)))
        print(f'{st} {tgt} listo', flush=True)

C = pd.DataFrame(rows)
C['residuo_diurno'] = C['pacf_24k1'] > 1.5 * C['pacf_resto']
C.to_csv(os.path.join(OUT, f'comparacion{"_v5" if args.mask_dir else ""}.csv'), index=False)
agg = C.groupby(['target', 'climatologia'])[['r2_dentro', 'r2_fuera_2024_2025', 'gt005_mas_72h', 'ultimo_gt005_h', 'pacf_24k1', 'pacf_resto']].mean().round(4)
agg['estaciones_con_residuo'] = C.groupby(['target', 'climatologia'])['residuo_diurno'].sum()
agg = agg.reset_index()
win = []
for tgt, g in agg.groupby('target'):
    ok = g[g.estaciones_con_residuo == 0]
    pick = (ok if len(ok) else g).sort_values('r2_fuera_2024_2025', ascending=False).iloc[0]
    win.append(f'{tgt}: **{pick.climatologia}** (R² fuera {pick.r2_fuera_2024_2025:.3f}, estaciones con residuo diurno {int(pick.estaciones_con_residuo)})')
md = ['# Cierre de Fase 0, punto 5: climatología\n', f'Máscara: {"corregida" if args.mask_dir else "actual"}. Medias sobre estaciones.\n',
      L.tabla_md(agg) + '\n', 'Elegida por la regla del encabezado: ' + '; '.join(win) + '\n',
      '## Por estación\n', L.tabla_md(C) + '\n']
open(os.path.join(OUT, f'resumen{"_v5" if args.mask_dir else ""}.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('\n'.join(md[:4]))
