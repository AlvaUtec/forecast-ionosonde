"""

Backtest Rolling — Por año

Uso: python predict_backtest.py --year 2000 --ckpt last --model_name TFT_Exp_21_Dias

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



parser = argparse.ArgumentParser()

parser.add_argument('--year',       type=int, required=True)

parser.add_argument('--ckpt',       type=str, default='last')

parser.add_argument('--model_name', type=str, default='TFT_Exp_21_Dias')

parser.add_argument('--days',       type=int, default=21)

args = parser.parse_args()



BASE_DIR         = "/home/alvamau/forecast/ionosonde_coverage"

DATA_DIR         = os.path.join(BASE_DIR, "TFT_Chunks_Ready")

WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")

OUT_DIR          = os.path.join(BASE_DIR, "inference", "results", "backtest", args.ckpt)

STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]



INPUT_CHUNK      = args.days * 96

FORECAST_HORIZON = 24

MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON

TRAIN_END        = pd.Timestamp('2022-12-31 23:59:59')

VAL_END          = pd.Timestamp('2023-12-31 23:59:59')

YEAR_START       = pd.Timestamp(f'{args.year}-01-01')

YEAR_END         = pd.Timestamp(f'{args.year}-12-31 23:59:59')



os.makedirs(OUT_DIR, exist_ok=True)

print(f"Backtest año {args.year} | ckpt: {args.ckpt}")



# ── CARGA Y SCALER (igual que predict_test) ────────────────────────────────────

all_targets, all_past = [], []

year_targets, year_past = [], []

station_labels_year = []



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



        # Para scaler: solo train

        try:

            if ts_t.end_time() <= TRAIN_END:

                all_targets.append(ts_t); all_past.append(ts_p)

        except Exception:

            pass



        # Para backtest: chunks que caen dentro del año pedido

        try:

            if ts_t.start_time() <= YEAR_END and ts_t.end_time() >= YEAR_START:

                # Recortamos al año

                ts_t_yr = ts_t.slice(YEAR_START, YEAR_END)

                ts_p_yr = ts_p.slice(YEAR_START, YEAR_END)

                if len(ts_t_yr) >= MIN_LENGTH:

                    year_targets.append(ts_t_yr)

                    year_past.append(ts_p_yr)

                    station_labels_year.append(station)

        except Exception:

            pass



print(f"  Train para scaler: {len(all_targets)} | Chunks año {args.year}: {len(year_targets)}")



scaler_t = Scaler(); scaler_p = Scaler()

scaler_t.fit(all_targets); scaler_p.fit(all_past)



year_t_sc = [s.astype(np.float32) for s in scaler_t.transform(year_targets)]

year_p_sc = [s.astype(np.float32) for s in scaler_p.transform(year_past)]



# ── CARGA MODELO ───────────────────────────────────────────────────────────────

ckpt_dir = os.path.join(WORK_DIR, args.model_name, "checkpoints")

if args.ckpt == 'last':

    ckpt_file = "last.ckpt"

else:

    candidates = glob.glob(os.path.join(ckpt_dir, "best-epoch=*.ckpt"))

    ckpt_file  = os.path.basename(min(candidates,

                  key=lambda f: float(f.split("val_loss=")[1].replace(".ckpt",""))))



print(f"[+] Modelo: {ckpt_file}")

model = TFTModel.load_from_checkpoint(

    model_name=args.model_name, work_dir=WORK_DIR,

    best=False, file_name=ckpt_file

)



# ── ROLLING ────────────────────────────────────────────────────────────────────

all_rows = []

for chunk_idx, (ts_sc, tp_sc, ts_orig, station) in enumerate(

        zip(year_t_sc, year_p_sc, year_targets, station_labels_year)):



    ts_real = scaler_t.inverse_transform(ts_sc)

    n_steps = len(ts_sc) - INPUT_CHUNK



    for step in range(0, n_steps, FORECAST_HORIZON):

        end_ctx = INPUT_CHUNK + step

        if end_ctx + FORECAST_HORIZON > len(ts_sc):

            break

        ctx_t = ts_sc[:end_ctx]

        ctx_p = tp_sc[:end_ctx + FORECAST_HORIZON]



        try:

            pred      = model.predict(n=FORECAST_HORIZON, series=ctx_t,

                                      past_covariates=ctx_p, num_samples=1)

            pred_real = scaler_t.inverse_transform(pred)

            true_win  = ts_real[end_ctx: end_ctx + FORECAST_HORIZON]



            pred_vals = pred_real.to_dataframe()

            true_vals = true_win.to_dataframe()



            for h in range(FORECAST_HORIZON):

                if h >= len(pred_vals) or h >= len(true_vals):

                    break

                y_pred = float(pred_vals.iloc[h]['foF2'])

                y_true = float(true_vals.iloc[h]['foF2'])

                all_rows.append({

                    'station':      station,

                    'year':         args.year,

                    'chunk_idx':    chunk_idx,

                    'time':         pred_vals.index[h],

                    'horizon_step': h + 1,

                    'horizon_h':    (h + 1) * 0.25,

                    'foF2_true':    y_true,

                    'foF2_q50':     y_pred,

                    'abs_error':    abs(y_pred - y_true),

                    'sq_error':     (y_pred - y_true) ** 2,

                    'pct_error':    abs(y_pred - y_true) / (abs(y_true) + 1e-8) * 100,

                })

        except Exception as e:

            continue



df_out = pd.DataFrame(all_rows)

out_path = os.path.join(OUT_DIR, f"backtest_{args.year}.parquet")

df_out.to_parquet(out_path, index=False)

print(f"[DONE] {len(df_out)} predicciones → {out_path}")

print(f"  MAE global: {df_out['abs_error'].mean():.4f}")

print(f"  RMSE global: {np.sqrt(df_out['sq_error'].mean()):.4f}")
