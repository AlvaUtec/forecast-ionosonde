"""
build_tec_chunks.py — une el TEC de Madrigal (TEC_raw/) con los chunks de ionosonda.

Para cada chunk de TFT_Chunks_Ready/{EST}: agrega las columnas
  TEC          TEC vertical a 15 min (media de los mapas de 5 min), TECU
  tec_missing  1 donde no habia TEC y se interpolo
Los huecos de TEC de hasta --max_gap_h horas se interpolan linealmente; los mas
largos parten el chunk. Solo se guardan los tramos de al menos --min_days dias.
Salida: TFT_Chunks_TEC/{EST}/{chunk}_sNN.parquet, con las mismas columnas del chunk
original mas TEC y tec_missing, para que todos los scripts lo lean con --data_dir.
"""
import os, glob, argparse
import numpy as np
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument('--stations', nargs='*', default=['MILL', 'JICA', 'GRAH', 'PRUH', 'EGLI'])
parser.add_argument('--max_gap_h', type=float, default=2.0)
parser.add_argument('--min_days', type=float, default=21.25, help="21 dias de contexto + 6 h de horizonte")
args = parser.parse_args()

BASE_DIR = os.environ.get("IONO_BASE_DIR", "/home/alvamau/forecast/ionosonde_coverage")
DATA_DIR = os.path.join(BASE_DIR, "TFT_Chunks_Ready")
RAW_DIR  = os.path.join(BASE_DIR, "TEC_raw")
OUT_DIR  = os.path.join(BASE_DIR, "TFT_Chunks_TEC")
MAX_GAP  = int(round(args.max_gap_h * 4))
MIN_LEN  = int(round(args.min_days * 96))

summary = []
for st in args.stations:
    fs = sorted(glob.glob(os.path.join(RAW_DIR, st, "*.parquet")))
    if not fs:
        print(f"[SKIP] {st}: sin TEC_raw"); continue
    raw = pd.concat([pd.read_parquet(f) for f in fs], ignore_index=True)
    raw = raw.dropna(subset=['tec'])
    if raw.empty:
        print(f"[SKIP] {st}: TEC_raw vacio"); continue
    raw['time'] = pd.to_datetime(raw['time'])
    tec15 = raw.set_index('time')['tec'].sort_index().resample('15min').mean()
    os.makedirs(os.path.join(OUT_DIR, st), exist_ok=True)
    n_in = n_out = steps_out = 0
    for f in sorted(glob.glob(os.path.join(DATA_DIR, st, "*.parquet"))):
        df = pd.read_parquet(f)
        if not isinstance(df.index, pd.DatetimeIndex):
            df.index = pd.to_datetime(df.index)
        n_in += 1
        tec = tec15.reindex(df.index)
        if tec.notna().sum() == 0:
            continue
        missing = tec.isna()
        # solo se rellenan huecos completos de hasta MAX_GAP pasos (no el borde de uno largo)
        run_id = (missing != missing.shift()).cumsum()
        run_len = missing.groupby(run_id).transform('size')
        filled = tec.interpolate('linear', limit_area='inside')
        filled[missing & (run_len > MAX_GAP)] = np.nan
        # tramos sin NaN tras la interpolacion
        ok = filled.notna().values
        edges = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0]))
        for k, (a, b) in enumerate(zip(edges[::2], edges[1::2])):
            if b - a < MIN_LEN:
                continue
            seg = df.iloc[a:b].copy()
            seg['TEC'] = filled.iloc[a:b].astype(np.float32).values
            seg['tec_missing'] = missing.iloc[a:b].astype(np.float32).values
            name = os.path.basename(f).replace('.parquet', f'_s{k:02d}.parquet')
            seg.to_parquet(os.path.join(OUT_DIR, st, name))
            n_out += 1; steps_out += len(seg)
    span = (tec15.dropna().index.min(), tec15.dropna().index.max())
    summary.append(dict(station=st, tec_from=span[0], tec_to=span[1], chunks_in=n_in, chunks_out=n_out,
                        days_out=round(steps_out / 96, 1)))
    print(f"{st}: {n_in} chunks de entrada -> {n_out} tramos con TEC ({steps_out/96:.0f} dias)", flush=True)

print(pd.DataFrame(summary).to_string(index=False))
