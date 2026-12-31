"""
baseline_iri.py — lineas base independientes del modelo, sobre los datos crudos.

Para cada estacion (MILL JICA GRAH PRUH EGLI) y cada instante de 15 min desde
--start, guarda en inference/{results_dir}/baselines/{EST}_baselines.parquet:

  obs_{var}     valor observado del chunk (foF2, hmF2, hF2). Es la verdad SIN pasar
                por ningun scaler.
  iri_{var}     IRI via PyIRI con el F10.7 diario           (solo foF2 y hmF2;
  iri81_{var}   IRI via PyIRI con la media de F10.7 de los   IRI no modela la
                81 dias previos                              altura virtual h'F2)
  clim_{var}    climatologia de ENTRENAMIENTO: media por (mes, hora del dia) con
                datos <= 2022 de la propia estacion. No usa el periodo de prueba.
  dpers_{var}   persistencia diurna: el valor observado 24 h antes. Para un
                pronostico de hasta 6 h siempre es un dato ya conocido en el origen.

CPU, sin GPU; tarda pocos minutos.  pip install PyIRI
"""
import os, glob, argparse, time
import numpy as np
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument('--results_dir', type=str, default='results_v3')
parser.add_argument('--start', type=str, default='2024-01-01')
parser.add_argument('--stations', nargs='*', default=['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'])
parser.add_argument('--ccir_or_ursi', type=int, default=0, help="0 = CCIR, 1 = URSI")
parser.add_argument('--no_iri', action='store_true', help="Solo climatologia y persistencia diurna")
args = parser.parse_args()

BASE_DIR  = os.environ.get("IONO_BASE_DIR", "/home/alvamau/forecast/ionosonde_coverage")
DATA_DIR  = os.path.join(BASE_DIR, "TFT_Chunks_Ready")
HELIO_DIR = os.path.join(BASE_DIR, "TFT_Chunks_Helio")
OUT_DIR   = os.path.join(BASE_DIR, "inference", args.results_dir, "baselines")
os.makedirs(OUT_DIR, exist_ok=True)

VARS      = ['foF2', 'hmF2', 'hF2']
IRI_MAP   = {'foF2': 'fo', 'hmF2': 'hm'}
TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')
START     = pd.Timestamp(args.start)


def read_all(directory, station, cols):
    frames = []
    for f in sorted(glob.glob(os.path.join(directory, station, "*.parquet"))):
        df = pd.read_parquet(f)
        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)
        frames.append(df[[c for c in cols if c in df.columns]])
    if not frames:
        return None
    d = pd.concat(frames).sort_index()
    return d[~d.index.duplicated(keep='first')]


# ── datos y coordenadas ────────────────────────────────────────────────────────
OBS, COORD = {}, {}
for st in args.stations:
    d = read_all(DATA_DIR, st, VARS + ['Latitude', 'Longitude'])
    if d is None:
        print(f"[SKIP] {st}: sin chunks"); continue
    COORD[st] = (float(d['Latitude'].iloc[0]), float(d['Longitude'].iloc[0]))
    OBS[st] = d[VARS].astype(np.float64)
    print(f"{st}: {len(d):,} puntos, {d.index.min().date()} a {d.index.max().date()}, lat/lon {COORD[st]}", flush=True)
stations = list(OBS)

# ── F10.7 diario (de los gemelos Helio de todas las estaciones) ───────────────
f107_parts = []
for st in os.listdir(HELIO_DIR) if os.path.isdir(HELIO_DIR) else []:
    h = read_all(HELIO_DIR, st, ['F10.7obs'])
    if h is not None and 'F10.7obs' in h:
        f107_parts.append(h['F10.7obs'].resample('1D').mean())
F107 = None
if f107_parts:
    F107 = pd.concat(f107_parts, axis=1).mean(axis=1).sort_index()
    F107 = F107.reindex(pd.date_range(F107.index.min(), F107.index.max(), freq='1D')).interpolate('time').ffill().bfill()
    F107_81 = F107.rolling(81, min_periods=27).mean().shift(1).bfill()   # 81 dias PREVIOS, sin el dia actual
    print(f"F10.7 diario: {F107.index.min().date()} a {F107.index.max().date()}, media {F107.mean():.1f}", flush=True)

# ── IRI ────────────────────────────────────────────────────────────────────────
IRI = {st: {} for st in stations}
if not args.no_iri and F107 is not None:
    import PyIRI
    import PyIRI.main_library as ml
    aUT  = np.arange(0, 24, 0.25)
    alat = np.array([COORD[s][0] for s in stations])
    alon = np.array([COORD[s][1] % 360.0 for s in stations])
    aalt = np.arange(100.0, 700.0, 100.0)
    end  = max(OBS[s].index.max() for s in stations).normalize()
    days = pd.date_range(START.normalize(), end, freq='1D')
    days = [d for d in days if d in F107.index]
    acc = {(tag, v): [] for tag in ('iri', 'iri81') for v in IRI_MAP}
    idx = []
    t0 = time.time()
    for i, day in enumerate(days):
        for tag, f in (('iri', float(F107.loc[day])), ('iri81', float(F107_81.loc[day]))):
            f2 = ml.IRI_density_1day(day.year, day.month, day.day, aUT, alon, alat, aalt, f,
                                     PyIRI.coeff_dir, args.ccir_or_ursi)[0]
            for v, key in IRI_MAP.items():
                acc[(tag, v)].append(np.asarray(f2[key]).reshape(len(aUT), len(stations)))
        idx.append(day + pd.to_timedelta(aUT, unit='h'))
        if (i + 1) % 100 == 0:
            print(f"  IRI {i+1}/{len(days)} dias ({time.time()-t0:.0f}s)", flush=True)
    tindex = pd.DatetimeIndex(np.concatenate([x.values for x in idx]))
    for (tag, v), parts in acc.items():
        M = np.vstack(parts)
        for j, st in enumerate(stations):
            IRI[st][f"{tag}_{v}"] = pd.Series(M[:, j], index=tindex)
    print(f"IRI calculado para {len(days)} dias ({time.time()-t0:.0f}s)", flush=True)
else:
    print("IRI omitido (--no_iri o sin F10.7).", flush=True)

# ── climatologia de entrenamiento, persistencia diurna y guardado ──────────────
for st in stations:
    obs = OBS[st]
    tr = obs[obs.index <= TRAIN_END]
    out = obs[obs.index >= START].copy()
    out.columns = [f"obs_{c}" for c in out.columns]
    key_out = pd.MultiIndex.from_arrays([out.index.month, out.index.hour * 4 + out.index.minute // 15])
    for v in VARS:
        if len(tr):
            cl = tr[v].groupby([tr.index.month, tr.index.hour * 4 + tr.index.minute // 15]).mean()
            out[f"clim_{v}"] = cl.reindex(key_out).values
        else:
            out[f"clim_{v}"] = np.nan
        out[f"dpers_{v}"] = obs[v].reindex(out.index - pd.Timedelta(hours=24)).values
    for name, s in IRI[st].items():
        out[name] = s.reindex(out.index).values
    out.insert(0, 'station', st)
    out.index.name = 'time'
    out.reset_index().to_parquet(os.path.join(OUT_DIR, f"{st}_baselines.parquet"), index=False)
    line = [f"{st}: {len(out):,} filas"]
    for v in VARS:
        for b in ('clim', 'dpers', 'iri', 'iri81'):
            c = f"{b}_{v}"
            if c in out and out[c].notna().any():
                line.append(f"{c} MAE={np.nanmean(np.abs(out[c] - out[f'obs_{v}'])):.2f}")
    print(" | ".join(line), flush=True)

print(f"\n[DONE] {OUT_DIR}", flush=True)
