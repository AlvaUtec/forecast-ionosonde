"""
fetch_madrigal_tec.py — TEC vertical (mapas GNSS de Madrigal, instrumento 8000,
1 x 1 grado, 5 min) en la posicion de cada ionosonda.

Para cada dia: busca el experimento GNSS del dia, descarga el archivo de TEC binned
(gps*g.*.hdf5), extrae las celdas a menos de --radius grados de cada estacion, guarda
TEC_raw/{EST}/{YYYY-MM-DD}.parquet y BORRA el hdf5. Es reanudable: salta los dias ya
guardados (y los marcados como sin datos), asi que se puede relanzar cuantas veces haga falta.

Columnas de salida (cada 5 min): tec (media ponderada por 1/dtec^2 de las celdas
cercanas), dtec (error de esa media), n_cells, min_dist_deg.

Uso:  python tec/fetch_madrigal_tec.py --year 2024
      python tec/fetch_madrigal_tec.py --year 2024 --days 1       # prueba de un dia
Requiere: pip install madrigalWeb h5py  y salida a internet (cedar.openmadrigal.org).
"""
import os, sys, glob, time, argparse, tempfile
import numpy as np
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument('--year', type=int, required=True)
parser.add_argument('--days', type=int, default=None, help="Solo los primeros N dias (prueba)")
parser.add_argument('--stations', nargs='*', default=['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'])
parser.add_argument('--radius', type=float, default=1.5, help="Radio en grados alrededor de la estacion")
parser.add_argument('--url', type=str, default='https://cedar.openmadrigal.org')
parser.add_argument('--user_name', type=str, default=os.environ.get('MADRIGAL_USER', 'Alvaro Garcia'))
parser.add_argument('--user_email', type=str, default=os.environ.get('MADRIGAL_EMAIL', 'alvamau@mit.edu'))
parser.add_argument('--user_affil', type=str, default=os.environ.get('MADRIGAL_AFFIL', 'MIT Haystack Observatory'))
parser.add_argument('--time_budget_min', type=float, default=330, help="Sale limpio antes de este tiempo")
args = parser.parse_args()

BASE_DIR = os.environ.get("IONO_BASE_DIR", "/home/alvamau/forecast/ionosonde_coverage")
DATA_DIR = os.path.join(BASE_DIR, "TFT_Chunks_Ready")
OUT_DIR  = os.path.join(BASE_DIR, "TEC_raw")
GNSS_KINST = 8000
T_START = time.time()


def station_coords(st):
    f = sorted(glob.glob(os.path.join(DATA_DIR, st, "*.parquet")))
    if not f:
        return None
    d = pd.read_parquet(f[0], columns=['Latitude', 'Longitude'])
    return float(d['Latitude'].iloc[0]), float(d['Longitude'].iloc[0])


COORDS = {st: station_coords(st) for st in args.stations}
COORDS = {k: v for k, v in COORDS.items() if v is not None}
print("Estaciones:", COORDS, flush=True)


def extract(h5path, coords, radius):
    """Lee la 'Table Layout' de un archivo de TEC de Madrigal y devuelve {EST: DataFrame}."""
    import h5py
    with h5py.File(h5path, 'r') as f:
        t = f['Data']['Table Layout']
        names = t.dtype.names
        cols = {n: t[n] for n in ('ut1_unix', 'gdlat', 'glon', 'tec', 'dtec') if n in names}
    lat, lon = cols['gdlat'].astype(float), cols['glon'].astype(float)
    out = {}
    for st, (la, lo) in coords.items():
        dlon = (lon - lo + 180.0) % 360.0 - 180.0
        dist = np.sqrt((lat - la) ** 2 + (dlon * np.cos(np.radians(la))) ** 2)
        m = dist <= radius
        if not m.any():
            continue
        tec = cols['tec'][m].astype(float)
        dtec = cols['dtec'][m].astype(float) if 'dtec' in cols else np.ones(m.sum())
        dtec = np.where(np.isfinite(dtec) & (dtec > 0), dtec, np.nan)
        df = pd.DataFrame({'t': pd.to_datetime(cols['ut1_unix'][m], unit='s'), 'tec': tec, 'w': 1.0 / dtec ** 2,
                           'dist': dist[m]}).dropna(subset=['tec'])
        df['w'] = df['w'].fillna(df['w'].median() if df['w'].notna().any() else 1.0)
        df['wtec'] = df['w'] * df['tec']
        g = df.groupby('t')
        res = pd.DataFrame({
            'tec': g['wtec'].sum() / g['w'].sum(),
            'dtec': g['w'].sum() ** -0.5,
            'n_cells': g.size(),
            'min_dist_deg': g['dist'].min()})
        res.index.name = 'time'
        out[st] = res
    return out


def procesar_dia(mad, day, tag):
    """Descarga y extrae un dia. Devuelve True si guardo algo o lo marco como vacio."""
    t0 = time.time()
    exps = mad.getExperiments(GNSS_KINST, day.year, day.month, day.day, 0, 0, 0,
                              day.year, day.month, day.day, 23, 59, 59)
    prefijo = f"gps{day:%y%m%d}g"
    files = []
    for e in exps:
        for f in mad.getExperimentFiles(e.id):
            nm = os.path.basename(f.name).lower()
            if nm.startswith(prefijo) and nm.endswith(('.h5', '.hdf5')):
                files.append(f.name)
    files = sorted(set(files))[-1:]
    if not files:
        open(os.path.join(OUT_DIR, "_empty", tag), 'w').close()
        print(f"{tag}: sin archivo de TEC", flush=True)
        return True
    with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR', None)) as tmp:
        dest = os.path.join(tmp, os.path.basename(files[0]))
        mad.downloadFile(files[0], dest, args.user_name, args.user_email, args.user_affil, format='hdf5')
        mb = os.path.getsize(dest) / 1e6
        res = extract(dest, COORDS, args.radius)
    res = {st: r[(r.index >= day) & (r.index < day + pd.Timedelta(days=1))] for st, r in res.items()}
    for st in COORDS:
        df = res.get(st, pd.DataFrame(columns=['tec', 'dtec', 'n_cells', 'min_dist_deg']))
        df.reset_index().to_parquet(os.path.join(OUT_DIR, st, f"{tag}.parquet"), index=False)
    print(f"{tag}: {os.path.basename(files[0])} {mb:.0f} MB, " +
          ", ".join(f"{st} {len(res.get(st, []))}" for st in COORDS) + f" ({time.time()-t0:.0f}s)", flush=True)
    return True


def main():
    import madrigalWeb.madrigalWeb as mw
    mad = mw.MadrigalData(args.url)
    days = pd.date_range(f"{args.year}-01-01", f"{args.year}-12-31", freq='1D')
    if args.days:
        days = days[:args.days]
    for st in COORDS:
        os.makedirs(os.path.join(OUT_DIR, st), exist_ok=True)
    os.makedirs(os.path.join(OUT_DIR, "_empty"), exist_ok=True)
    n_new = n_err = 0
    for day in days:
        tag = day.strftime('%Y-%m-%d')
        done = all(os.path.exists(os.path.join(OUT_DIR, st, f"{tag}.parquet")) for st in COORDS)
        if done or os.path.exists(os.path.join(OUT_DIR, "_empty", tag)):
            continue
        if (time.time() - T_START) / 60 > args.time_budget_min:
            print(f"[i] presupuesto de tiempo agotado; quedan dias pendientes", flush=True)
            sys.exit(3)
        ok = False
        for intento in range(1, 4):
            t0 = time.time()
            try:
                ok = procesar_dia(mad, day, tag)
                break
            except Exception as ex:
                print(f"{tag}: [ERROR intento {intento}/3] {type(ex).__name__}: {str(ex)[:200]}", flush=True)
                time.sleep(30 * intento)
        if ok:
            n_new += 1
        else:
            n_err += 1
    print(f"[DONE] {args.year}: {n_new} dias nuevos, {n_err} dias fallidos tras 3 intentos", flush=True)
    if n_err:
        sys.exit(4)   # el job se reencola para reintentar los dias fallidos


if __name__ == '__main__':
    main()
