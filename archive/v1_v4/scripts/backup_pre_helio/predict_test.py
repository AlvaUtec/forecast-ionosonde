"""

Inferencia Rolling — Test Set (2024-2025)

Uso: python predict_test.py --ckpt last|best --model_name TFT_Exp_21_Dias

"""



import os, glob, argparse, warnings, logging

import pandas as pd

import numpy as np



warnings.filterwarnings("ignore")

logging.disable(logging.CRITICAL)

os.environ["SLURM_NTASKS"] = "1"

os.environ["SLURM_NTASKS_PER_NODE"] = "1"



from darts import TimeSeries

from darts.dataprocessing.transformers import Scaler

from darts.models import TFTModel

from darts.metrics import mae, rmse, mape, smape, mql, mql



parser = argparse.ArgumentParser()

parser.add_argument('--ckpt',       type=str, default='last',           help="'last' o 'best'")

parser.add_argument('--model_name', type=str, default='TFT_Exp_21_Dias')

parser.add_argument('--days',       type=int, default=21)

args = parser.parse_args()



# ── CONFIG ─────────────────────────────────────────────────────────────────────

BASE_DIR         = "/home/alvamau/forecast/ionosonde_coverage"

DATA_DIR         = os.path.join(BASE_DIR, "TFT_Chunks_Ready")

WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")

OUT_DIR          = os.path.join(BASE_DIR, "inference", "results", "test", args.ckpt)

STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]



INPUT_CHUNK      = args.days * 96

FORECAST_HORIZON = 24

MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON



TRAIN_END = pd.Timestamp('2022-12-31 23:59:59')

VAL_END   = pd.Timestamp('2023-12-31 23:59:59')



os.makedirs(OUT_DIR, exist_ok=True)



# ── CARGA TODOS LOS CHUNKS (para refitear scalers) ─────────────────────────────

print("Cargando chunks para refitear scalers...")

all_targets, all_past = [], []



for station in STATIONS_TRAIN:

    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet"))):

        df = pd.read_parquet(archivo)

        if len(df) < MIN_LENGTH:

            continue

        float_cols = df.select_dtypes(include=['float64','float32']).columns

        df[float_cols] = df[float_cols].astype(np.float32)



        static_df = pd.DataFrame({

            'Latitude':  [df['Latitude'].iloc[0]],

            'Longitude': [df['Longitude'].iloc[0]],

            'QD_Lat':    [df['QD_Lat'].iloc[0]]

        }).astype(np.float32)



        ts_t = TimeSeries.from_dataframe(df, value_cols=['foF2'],

                                         static_covariates=static_df).astype(np.float32)

        ts_p = TimeSeries.from_dataframe(df, value_cols=['hF2','hmF2','yF2',

                                                          'scaleF2','is_missing']).astype(np.float32)

        all_targets.append(ts_t)

        all_past.append(ts_p)



# Split y scaler — solo fitear sobre train

train_t, train_p, test_t, test_p = [], [], [], []

for t, p in zip(all_targets, all_past):

    try:

        if t.end_time() <= TRAIN_END:

            train_t.append(t); train_p.append(p)

        elif t.start_time() > VAL_END:

            test_t.append(t); test_p.append(p)

    except Exception:

        continue



print(f"  Train: {len(train_t)} series | Test: {len(test_t)} series")



scaler_t = Scaler(); scaler_p = Scaler()

scaler_t.fit(train_t); scaler_p.fit(train_p)



test_t_sc = [s.astype(np.float32) for s in scaler_t.transform(test_t)]

test_p_sc = [s.astype(np.float32) for s in scaler_p.transform(test_p)]



# ── CARGA MODELO ───────────────────────────────────────────────────────────────

ckpt_dir = os.path.join(WORK_DIR, args.model_name, "checkpoints")

if args.ckpt == 'last':

    ckpt_file = "last.ckpt"

else:

    # El best es el que tiene val_loss más bajo en el nombre

    candidates = glob.glob(os.path.join(ckpt_dir, "best-epoch=*.ckpt"))

    ckpt_file  = os.path.basename(min(candidates,

                                      key=lambda f: float(f.split("val_loss=")[1].replace(".ckpt",""))))



print(f"\n[+] Cargando modelo desde: {ckpt_file}")

model = TFTModel.load_from_checkpoint(

    model_name=args.model_name, work_dir=WORK_DIR,

    best=False, file_name=ckpt_file

)



# ── INFERENCIA ROLLING ─────────────────────────────────────────────────────────

print("\nIniciando inferencia rolling sobre test set...")



# Estaciones disponibles en test

station_map = {}

for ts, tp, t_orig in zip(test_t_sc, test_p_sc, test_t):

    # Identificamos la estación por las coordenadas estáticas

    lat = float(t_orig.static_covariates['Latitude'].values[0])

    lon = float(t_orig.static_covariates['Longitude'].values[0])

    key = f"{lat:.2f}_{lon:.2f}"

    if key not in station_map:

        station_map[key] = []

    station_map[key].append((ts, tp, t_orig))



# Mapa coordenadas → nombre estación

coord_to_name = {}

for station in STATIONS_TRAIN:

    for archivo in sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))[:1]:

        df = pd.read_parquet(archivo)

        lat = round(float(df['Latitude'].iloc[0]), 2)

        lon = round(float(df['Longitude'].iloc[0]), 2)

        coord_to_name[f"{lat:.2f}_{lon:.2f}"] = station



all_rows = []



for coord_key, series_list in station_map.items():

    station_name = coord_to_name.get(coord_key, coord_key)

    print(f"\n  Estación: {station_name} — {len(series_list)} chunks de test")



    for chunk_idx, (ts_sc, tp_sc, ts_orig) in enumerate(series_list):

        # Desescalamos para tener los valores reales

        ts_real = scaler_t.inverse_transform(ts_sc)



        # Rolling: avanzamos de FORECAST_HORIZON en FORECAST_HORIZON

        n_steps = len(ts_sc) - INPUT_CHUNK

        if n_steps <= 0:

            continue



        for step in range(0, n_steps, FORECAST_HORIZON):

            end_ctx = INPUT_CHUNK + step

            if end_ctx + FORECAST_HORIZON > len(ts_sc):

                break



            # Contexto escalado para el modelo

            ctx_t = ts_sc[:end_ctx]

            ctx_p = tp_sc[:end_ctx + FORECAST_HORIZON]



            try:

                pred = model.predict(

                    n               = FORECAST_HORIZON,

                    series          = ctx_t,

                    past_covariates = ctx_p,

                    num_samples     = 1,  # predicción puntual (cuantiles via likelihood)

                )

            except Exception as e:

                print(f"    [SKIP step {step}] {e}")

                continue



            # Desescalamos predicción

            pred_real = scaler_t.inverse_transform(pred)



            # Verdad real en ese horizonte

            true_window = ts_real[end_ctx: end_ctx + FORECAST_HORIZON]



            # Extraemos valores por paso de horizonte

            pred_vals = pred_real.to_dataframe()

            true_vals = true_window.to_dataframe()



            for h in range(FORECAST_HORIZON):

                if h >= len(pred_vals) or h >= len(true_vals):

                    break

                t_idx       = pred_vals.index[h]

                y_pred_q50  = float(pred_vals.iloc[h]['foF2'])

                y_true      = float(true_vals.iloc[h]['foF2'])



                all_rows.append({

                    'station':     station_name,

                    'chunk_idx':   chunk_idx,

                    'time':        t_idx,

                    'horizon_step': h + 1,          # 1..24

                    'horizon_h':   (h + 1) * 0.25,  # horas: 0.25..6.0

                    'foF2_true':   y_true,

                    'foF2_q50':    y_pred_q50,

                    'abs_error':   abs(y_pred_q50 - y_true),

                    'sq_error':    (y_pred_q50 - y_true) ** 2,

                    'pct_error':   abs(y_pred_q50 - y_true) / (abs(y_true) + 1e-8) * 100,

                })



# ── GUARDA RESULTADOS ──────────────────────────────────────────────────────────

df_out = pd.DataFrame(all_rows)



# Métricas agregadas por estación y horizonte

metrics_rows = []

for station in df_out['station'].unique():

    for h in df_out['horizon_step'].unique():

        mask = (df_out['station'] == station) & (df_out['horizon_step'] == h)

        sub  = df_out[mask]

        if len(sub) == 0:

            continue

        metrics_rows.append({

            'station':     station,

            'horizon_step': h,

            'horizon_h':   h * 0.25,

            'MAE':         sub['abs_error'].mean(),

            'RMSE':        np.sqrt(sub['sq_error'].mean()),

            'MAPE':        sub['pct_error'].mean(),

            'n_samples':   len(sub),

        })



df_metrics = pd.DataFrame(metrics_rows)



# Guarda por estación

for station in df_out['station'].unique():

    pred_path = os.path.join(OUT_DIR, f"{station}_predictions.parquet")

    metr_path = os.path.join(OUT_DIR, f"{station}_metrics.parquet")

    df_out[df_out['station'] == station].to_parquet(pred_path, index=False)

    df_metrics[df_metrics['station'] == station].to_parquet(metr_path, index=False)

    print(f"  [OK] {station} → {pred_path}")



# Resumen global

summary_path = os.path.join(OUT_DIR, "summary_metrics.parquet")

df_metrics.to_parquet(summary_path, index=False)

print(f"\n[DONE] Resumen guardado en {summary_path}")

print(df_metrics.groupby('horizon_step')[['MAE','RMSE','MAPE']].mean().to_string())
