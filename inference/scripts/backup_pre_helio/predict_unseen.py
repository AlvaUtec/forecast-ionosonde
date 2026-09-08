"""

Inferencia Zero-Shot — Estaciones no vistas (PRUH, EGLI)

Uso: python predict_unseen.py --stations PRUH EGLI --ckpt last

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

parser.add_argument('--stations',   nargs='+', default=['PRUH', 'EGLI'])

parser.add_argument('--ckpt',       type=str,  default='last')

parser.add_argument('--model_name', type=str,  default='TFT_Exp_21_Dias')

parser.add_argument('--days',       type=int,  default=21)

args = parser.parse_args()



BASE_DIR         = "/home/alvamau/forecast/ionosonde_coverage"

DATA_DIR         = os.path.join(BASE_DIR, "TFT_Chunks_Ready")

WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")

OUT_DIR          = os.path.join(BASE_DIR, "inference", "results", "unseen")

STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]



INPUT_CHUNK      = args.days * 96

FORECAST_HORIZON = 24

MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON

TRAIN_END        = pd.Timestamp('2022-12-31 23:59:59')



os.makedirs(OUT_DIR, exist_ok=True)



# ── SCALER desde train ─────────────────────────────────────────────────────────

print("Refiteando scalers desde train set...")

train_t, train_p = [], []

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

        try:

            if ts_t.end_time() <= TRAIN_END:

                train_t.append(ts_t); train_p.append(ts_p)

        except Exception:

            pass



scaler_t = Scaler(); scaler_p = Scaler()

scaler_t.fit(train_t); scaler_p.fit(train_p)



# ── MODELO ────────────────────────────────────────────────────────────────────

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



# ── INFERENCIA POR ESTACIÓN UNSEEN ────────────────────────────────────────────

for station in args.stations:

    print(f"\nEstación: {station}")

    archivos = sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))

    all_rows = []



    for chunk_idx, archivo in enumerate(archivos):

        df = pd.read_parquet(archivo)

        if len(df) < MIN_LENGTH:

            print(f"  [SKIP] {os.path.basename(archivo)} — muy corto")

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



        ts_sc = scaler_t.transform(ts_t).astype(np.float32)

        tp_sc = scaler_p.transform(ts_p).astype(np.float32)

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

                        'chunk_idx':    chunk_idx,

                        'chunk_file':   os.path.basename(archivo),

                        'time':         pred_vals.index[h],

                        'horizon_step': h + 1,

                        'horizon_h':    (h + 1) * 0.25,

                        'foF2_true':    y_true,

                        'foF2_q50':     y_pred,

                        'abs_error':    abs(y_pred - y_true),

                        'sq_error':     (y_pred - y_true) ** 2,

                        'pct_error':    abs(y_pred - y_true) / (abs(y_true) + 1e-8) * 100,

                    })

            except Exception:

                continue



    df_out = pd.DataFrame(all_rows)

    out_path = os.path.join(OUT_DIR, f"{station}_predictions.parquet")

    df_out.to_parquet(out_path, index=False)

    print(f"  [OK] {len(df_out)} predicciones → {out_path}")

    if len(df_out):

        print(f"  MAE: {df_out['abs_error'].mean():.4f} | RMSE: {np.sqrt(df_out['sq_error'].mean()):.4f}")
