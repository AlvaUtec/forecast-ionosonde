"""
baselines_v5.py — IRI para la evaluación v5 (CPU). Las demás líneas base (persistencia, persistencia diurna,
climatología de los bloques de entrenamiento) las calcula predict_v5.py, porque dependen de la partición.

IRI vía PyIRI (la misma línea base que LIFT, Alford-Lago et al. 2025, que usa PyIRI parametrizado con el F10.7 del
último paso del contexto):
  iri_{v}    con el F10.7obs diario de GFZ (día del instante)
  iri81_{v}  con la media de F10.7obs de los 81 días previos
para foF2 y hmF2 (IRI no modela h'F2), a 15 min, en los días con chunks v5 de cada estación, 2000–2025.
Guarda un archivo por año (se puede reanudar si el job se reencola).
Salida: inference/results_v5/baselines/iri_{AÑO}.parquet  (time, station, iri_foF2, iri_hmF2, iri81_foF2, iri81_hmF2)
Uso:   python inference/scripts/baselines_v5.py [--stations ...] [--years 2000 2025]
"""
import os, sys, glob, argparse, time
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase0_lib as L

p = argparse.ArgumentParser()
p.add_argument('--stations', nargs='*', default=None)
p.add_argument('--years', nargs=2, type=int, default=[2000, 2025])
p.add_argument('--data_dir', default='TFT_Chunks_v5')
p.add_argument('--ccir_or_ursi', type=int, default=0, help='0 = CCIR, 1 = URSI (como v3)')
args = p.parse_args()
DATA = os.path.join(L.BASE_DIR, args.data_dir)
OUT = os.path.join(L.BASE_DIR, 'inference', 'results_v5', 'baselines'); os.makedirs(OUT, exist_ok=True)
STS = args.stations or L.list_stations(DATA)
t0 = time.time()

COORD, DAYS = {}, {}
for st in STS:
    fs = sorted(glob.glob(os.path.join(DATA, st, '*.parquet')))
    if not fs:
        continue
    d0 = pd.read_parquet(fs[0], columns=['Latitude', 'Longitude'])
    COORD[st] = (float(d0['Latitude'].iloc[0]), float(d0['Longitude'].iloc[0]))
    dd = set()
    for f in fs:
        idx = pd.DatetimeIndex(pd.read_parquet(f, columns=['time_idx']).index)
        dd.update(idx.normalize().unique())
    DAYS[st] = dd
stations = list(COORD)
G = L.load_gfz()
f107 = G['F10.7obs'].ffill()
f107_81 = f107.shift(1).rolling(81, min_periods=27).mean()
import PyIRI
import PyIRI.main_library as ml
aUT = np.arange(0, 24, 0.25)
alat = np.array([COORD[s][0] for s in stations]); alon = np.array([COORD[s][1] % 360.0 for s in stations])
aalt = np.arange(100.0, 700.0, 100.0)
for year in range(args.years[0], args.years[1] + 1):
    fout = os.path.join(OUT, f'iri_{year}.parquet')
    if os.path.exists(fout):
        print(f'{year}: ya existe'); continue
    days = sorted(d for d in set().union(*DAYS.values()) if d.year == year and d in f107.index and np.isfinite(f107.loc[d]))
    rows = []
    for day in days:
        res = {}
        for tag, f in (('iri', float(f107.loc[day])), ('iri81', float(f107_81.loc[day]) if np.isfinite(f107_81.loc[day]) else float(f107.loc[day]))):
            f2 = ml.IRI_density_1day(day.year, day.month, day.day, aUT, alon, alat, aalt, f, PyIRI.coeff_dir, args.ccir_or_ursi)[0]
            res[(tag, 'foF2')] = np.asarray(f2['fo']).reshape(len(aUT), len(stations))
            res[(tag, 'hmF2')] = np.asarray(f2['hm']).reshape(len(aUT), len(stations))
        t = day + pd.to_timedelta(aUT, unit='h')
        for j, st in enumerate(stations):
            if day not in DAYS[st]:
                continue
            rows.append(pd.DataFrame({'time': t, 'station': st, **{f'{tag}_{v}': res[(tag, v)][:, j] for (tag, v) in res}}))
    if rows:
        pd.concat(rows, ignore_index=True).to_parquet(fout, index=False)
    print(f'{year}: {len(days)} días ({time.time() - t0:.0f}s)', flush=True)
print('[DONE]', OUT)
