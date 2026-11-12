"""
fase0_causalidad_comparar.py — Fase 0, bloque 4b–e: auditoría de las versiones de causalidad y su contraste con
la ablación. Solo CPU, solo lectura de resultados.

Versiones (inference/results/<carpeta>/{target}/causalidad.parquet y _config.json):
  causality        v1: serie CRUDA, con relleno, p paramétricos (lo que usa el notebook 10 y las cifras de v3/v4)
  causality_v2     v2: sin relleno, anomalía mes x hora en el periodo de prueba, F-test paramétrico
  causality_v3     v3: sin relleno, anomalía completa (hora, día del año, F10.7P) sobre todo el registro, F10.7 sin
                   tendencia, Granger y TE con surrogates circulares y Benjamini-Hochberg   (especificación principal)
  causality_v3_raw v3 en niveles (sensibilidad), con Toda-Yamamoto
Para cada versión: configuración real, cuántos pares (estación, driver) salen significativos con cada criterio,
y correlación de Spearman de cada métrica contra la importancia por ablación del modelo Helio v4 (aumento % del MAE
al permutar la covariable, mismas 300 ventanas), por target y agrupada.

Uso:   python inference/scripts/fase0_causalidad_comparar.py
Salida: inference/results_v4/fase0/causalidad/  (configuraciones.csv, significativos.csv, vs_ablacion.csv, resumen.md)
"""
import os, sys, json, glob
import numpy as np
import pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

R = os.path.join(L.BASE_DIR, 'inference', 'results')
ABL = os.path.join(L.BASE_DIR, 'inference', 'results_v4')
OUT = os.path.join(ABL, 'fase0', 'causalidad')
os.makedirs(OUT, exist_ok=True)
VERS = ['causality', 'causality_v2', 'causality_v3', 'causality_v3_raw']
TGT = ['hmF2', 'hF2', 'foF2']

conf, data = [], {}
BASES = [R, os.path.join(L.BASE_DIR, 'inference', 'results_v3'), ABL]   # v1 vive en results_v3/causality (la copia el job de notebooks)
for v in VERS:
    for t in TGT:
        cand = [os.path.join(b, v, t) for b in BASES if os.path.exists(os.path.join(b, v, t, 'causalidad.parquet'))]
        if not cand:
            continue
        dd = cand[0]
        f = os.path.join(dd, 'causalidad.parquet')
        c = json.load(open(os.path.join(dd, '_config.json'))) if os.path.exists(os.path.join(dd, '_config.json')) else {}
        conf.append(dict(version=v, target=t, carpeta=os.path.relpath(dd, L.BASE_DIR), periodo=c.get('period'), mask_missing=c.get('mask_missing', False),
                         anomalia=c.get('anomaly_mode', 'monthhour' if c.get('anomaly') else 'none'),
                         n_surrogates=c.get('n_surrogates'), granger_surrogates=c.get('granger_surrogates', 0),
                         toda_yamamoto=c.get('toda_yamamoto', False), f107_driver=c.get('f107_driver', 'F10.7obs'),
                         generado=c.get('generado')))
        d = pd.read_parquet(f); d['version'] = v
        data[(v, t)] = d
C = pd.DataFrame(conf)
C.to_csv(os.path.join(OUT, 'configuraciones.csv'), index=False)

# significativos
rows = []
for (v, t), d in data.items():
    r = dict(version=v, target=t, pares=len(d))
    for col, name in [('granger_p', 'Granger F paramétrico p<0.05'), ('granger_p_surr', 'Granger surrogates p<0.05'),
                      ('granger_q_surr', 'Granger surrogates q<0.05 (BH)'), ('te_p', 'TE surrogates p<0.05'),
                      ('te_q', 'TE q<0.05 (BH)'), ('ty_p', 'Toda-Yamamoto p<0.05'), ('ty_q', 'Toda-Yamamoto q<0.05 (BH)')]:
        if col in d:
            r[name] = int((d[col] < 0.05).sum())
    rows.append(r)
S = pd.DataFrame(rows)
S.to_csv(os.path.join(OUT, 'significativos.csv'), index=False)

# importancia por ablación (Helio v4, porque tiene Kp y F10.7)
def ablacion(t):
    fs = sorted(glob.glob(os.path.join(ABL, 'ablation_helio', t, '*_abl_summary.parquet')))
    out = []
    for f in fs:
        A = pd.read_parquet(f)
        mae = A.groupby('variant')['mae'].mean()
        if 'pipe_median' not in mae:
            continue
        st = A['station'].iloc[0]
        for var, val in mae.items():
            if var.startswith('abl:') and var[4:] not in ('todas', 'exogenas'):
                out.append(dict(station=st, driver=var[4:], abl_pct=100 * (val - mae['pipe_median']) / mae['pipe_median']))
    return pd.DataFrame(out)


rows = []
for t in TGT:
    A = ablacion(t)
    if A.empty:
        continue
    for v in VERS:
        if (v, t) not in data:
            continue
        m = data[(v, t)].merge(A, on=['station', 'driver'])
        for met in ('granger_F', 'granger_neglog10p', 'delta_r2', 'te_nats', 'te_z'):
            if met in m and m[met].notna().sum() >= 5:
                k = m[[met, 'abl_pct']].dropna()
                rho, pv = stats.spearmanr(k[met], k['abl_pct'])
                rows.append(dict(target=t, version=v, metrica=met, n=len(k), rho=rho, p=pv))
    # agrupado hmF2 + h'F2 (como en E10)
for v in VERS:
    parts = []
    for t in ('hmF2', 'hF2'):
        if (v, t) in data:
            A = ablacion(t)
            if not A.empty:
                parts.append(data[(v, t)].merge(A, on=['station', 'driver']).assign(target=t))
    if parts:
        m = pd.concat(parts)
        for met in ('granger_F', 'delta_r2', 'te_nats', 'te_z'):
            if met in m and m[met].notna().sum() >= 5:
                k = m[[met, 'abl_pct']].dropna()
                rho, pv = stats.spearmanr(k[met], k['abl_pct'])
                rows.append(dict(target='hmF2+hF2', version=v, metrica=met, n=len(k), rho=rho, p=pv))
V = pd.DataFrame(rows)
V.to_csv(os.path.join(OUT, 'vs_ablacion.csv'), index=False)

md = ['# Fase 0, bloque 4b–e: auditoría de la causalidad\n',
      '## Sobre qué series se calculó cada versión\n', L.tabla_md(C) + '\n',
      '`causality` (v1) es la que lee el notebook 10 (job_notebooks.sh copia `results_v3/causality`): serie cruda, con el '
      'forward-fill y p paramétricos. Ahí salen las cifras de atención contra causalidad de v3 (ρ ≈ 0.8) y de E7.\n',
      '## Pares (estación, driver) significativos\n', L.tabla_md(S) + '\n',
      '## Spearman de cada métrica contra la ablación (Helio v4, aumento % del MAE)\n',
      L.tabla_md(V.round(3)) + '\n' if len(V) else 'Sin ablación disponible.\n']
open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('\n'.join(md))
