"""
lift_inspeccion_v5.py (E24, 23-nov): qué trae el paquete público de LIFT (Zenodo 10.5281/zenodo.16916149).

El zip trae: código de entrenamiento (PyTorch), listas de estaciones (station_list.csv: 124; station_train_list.csv: 105;
station_test_list.csv: 20), data/dataset_4day.pkl (3.0 GB, DataFrame de pandas con segmentos de >= 4 días) e
indices_4days_384win_12step.pkl. NO trae pesos entrenados. Este script abre el pickle (necesita ~15 GB de RAM: job de CPU)
y escribe: columnas y tipos, filas, estaciones, cadencia, rango de años, filas por estación con su lista (train/test), y
extrae las filas de nuestras 21 estaciones (con la IRI que LIFT usa, IRI_F2_fo e IRI_F2_hm, calculada por ellos con
PyIRI/SHU2015 según el artículo) a un parquet para compararla con la nuestra y para evaluar nuestro TFT contra SU IRI.
Uso: python inference/scripts/lift_inspeccion_v5.py --lift_dir ~/LIFT/LIFT_2025-08-18
Salida: inference/results_v5/lift/{resumen_dataset.md, estaciones.csv, lift_dataset_21.parquet}
"""
import os, sys, argparse, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos_v5 as DV

p = argparse.ArgumentParser()
p.add_argument('--lift_dir', default=os.path.expanduser('~/LIFT/LIFT_2025-08-18'))
p.add_argument('--base_dir', default=os.environ.get('IONO_BASE_DIR', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
args = p.parse_args(); os.chdir(args.base_dir)
OUT = os.path.join('inference', 'results_v5', 'lift'); os.makedirs(OUT, exist_ok=True); t0 = time.time()
URSI = {"ASCE": "AS00Q", "BOA_": "BVJ03", "CACH": "CAJ2M", "CHIL": "RL052", "EGLI": "EG931", "FORT": "FZA0M", "GRAH": "GR13L", "GUAM": "GU513",
        "HERM": "HE13N", "JEJU": "JJ433", "JICA": "JI91J", "KWAJ": "KJ609", "LEAR": "LM42B", "LOUI": "LV12P", "LUAL": "LL721", "MADI": "MU12K",
        "MILL": "MHJ45", "MOSC": "MO155", "NICO": "NI135", "PORT": "PSJ5J", "PRUH": "PQ052"}
tr = pd.read_csv(os.path.join(args.lift_dir, 'data', 'station_train_list.csv')); te = pd.read_csv(os.path.join(args.lift_dir, 'data', 'station_test_list.csv'))
al = pd.read_csv(os.path.join(args.lift_dir, 'data', 'station_list.csv'))
print(f'listas: {len(al)} estaciones, {len(tr)} entrenamiento, {len(te)} prueba', flush=True)
try:                                   # el pickle se escribió con numpy >= 2 (módulo numpy._core); con numpy 1.x se le da un alias
    import numpy._core  # noqa: F401
except ImportError:
    import numpy.core as _nc, numpy.core.multiarray as _ncm, numpy.core.numeric as _ncn
    sys.modules['numpy._core'] = _nc; sys.modules['numpy._core.multiarray'] = _ncm; sys.modules['numpy._core.numeric'] = _ncn
# Revisado el 29-nov con pickletools: el pickle solo reconstruye objetos de pandas y numpy (DataFrame, BlockManager, ndarray,
# DatetimeIndex); no importa nada más. Trae además las columnas CS, B0 y B1.
df = pd.read_pickle(os.path.join(args.lift_dir, 'data', 'dataset_4day.pkl'))
print(f'pickle: {df.shape} ({time.time() - t0:.0f}s); columnas: {list(df.columns)}', flush=True)
md = [f'# Paquete público de LIFT: dataset_4day.pkl\n', f'Filas {len(df):,}; columnas: {list(df.columns)}\n', 'Tipos:\n', df.dtypes.to_string(), '\n']
ts = pd.to_datetime(df['timestamp'])
md += [f'Rango: {ts.min()} a {ts.max()}; cadencia mediana {ts.sort_values().diff().median()}; segmentos: {df.segment.nunique():,}\n']
md += ['Resumen numérico:\n', df.describe().T.to_string(), '\n']
g = df.groupby('station_id').agg(filas=('timestamp', 'size'), inicio=('timestamp', 'min'), fin=('timestamp', 'max'),
                                 foF2_obs=('foF2', lambda x: int(x.notna().sum())), hmF2_obs=('hmF2', lambda x: int(x.notna().sum())),
                                 segmentos=('segment', 'nunique'), glat=('glat', 'first'), glon=('glon', 'first')).reset_index()
df['_e_hm'] = (df.IRI_F2_hm - df.hmF2) ** 2; df['_e_fo'] = (df.IRI_F2_fo - df.foF2) ** 2
r = df.groupby('station_id')[['_e_hm', '_e_fo']].mean() ** 0.5          # RMSE de SU IRI contra SU dato, por estación (todos los pasos)
g['IRI_hm_RMSE'] = g.station_id.map(r._e_hm); g['IRI_fo_RMSE'] = g.station_id.map(r._e_fo)
g['lista'] = np.where(g.station_id.isin(te.ID), 'test', np.where(g.station_id.isin(tr.ID), 'train', 'ninguna'))
inv = {v: k for k, v in URSI.items()}; g['nuestra'] = g.station_id.map(inv).fillna('')
g = g.merge(al[['ID', 'Name']], left_on='station_id', right_on='ID', how='left').drop(columns='ID')
g.to_csv(os.path.join(OUT, 'estaciones.csv'), index=False)
md += [f'## Estaciones con datos: {len(g)} (train {int((g.lista == "train").sum())}, test {int((g.lista == "test").sum())})\n', DV.tabla_md(g.sort_values('filas', ascending=False), 1), '\n']
n = df[df.station_id.isin(URSI.values())].copy(); n['station'] = n.station_id.map(inv)
cols = [c for c in ['station', 'station_id', 'timestamp', 'segment', 'CS', 'foF2', 'hmF2', 'TEC', 'glat', 'glon', 'sza', 'IRI_F2_fo', 'IRI_F2_hm',
                    'IRI_F2_B_bot', 'IRI_F2_B_top', 'Kp', 'Ap', 'SSN', 'F107', 'DST'] if c in n.columns]
n[cols].to_parquet(os.path.join(OUT, 'lift_dataset_21.parquet'), index=False)
md += [f'## Nuestras 21 estaciones en el dataset de LIFT: {n.station.nunique()} presentes, {len(n):,} filas; guardadas en lift_dataset_21.parquet\n',
       DV.tabla_md(n.groupby('station').agg(filas=('timestamp', 'size'), inicio=('timestamp', 'min'), fin=('timestamp', 'max'),
                                            IRI_hm_media=('IRI_F2_hm', 'mean'), hmF2_media=('hmF2', 'mean')).reset_index(), 1)]
tres = g[g.nuestra.isin(['CHIL', 'GUAM', 'LEAR'])][['nuestra', 'station_id', 'Name', 'lista', 'filas', 'inicio', 'fin', 'IRI_hm_RMSE', 'IRI_fo_RMSE']]
tres.to_csv(os.path.join(OUT, 'iri_lift_CHIL_GUAM_LEAR.csv'), index=False)
md += ['\n## IRI de LIFT en las tres estaciones de su prueba que compartimos (RMSE de su IRI contra su dato, todos los pasos)\n', DV.tabla_md(tres, 2)]
open(os.path.join(OUT, 'resumen_dataset.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f'[DONE] {OUT} ({time.time() - t0:.0f}s)')
