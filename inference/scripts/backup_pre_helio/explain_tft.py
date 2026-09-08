"""
TFT Explainability — Variable importance + Attention maps
Uso: python explain_tft.py --ckpt last --model_name TFT_Exp_21_Dias
"""

import os, glob, argparse, warnings, logging
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
os.environ["SLURM_NTASKS"] = "1"
os.environ["SLURM_NTASKS_PER_NODE"] = "1"

from darts import TimeSeries
from darts.dataprocessing.transformers import Scaler
from darts.models import TFTModel
from darts.explainability.tft_explainer import TFTExplainer

parser = argparse.ArgumentParser()
parser.add_argument('--ckpt',       type=str, default='last')
parser.add_argument('--model_name', type=str, default='TFT_Exp_21_Dias')
parser.add_argument('--days',       type=int, default=21)
args = parser.parse_args()

BASE_DIR         = "/home/alvamau/forecast/ionosonde_coverage"
DATA_DIR         = os.path.join(BASE_DIR, "TFT_Chunks_Ready")
WORK_DIR         = os.path.join(BASE_DIR, "checkpoints")
OUT_DIR          = os.path.join(BASE_DIR, "inference", "results", "explainability")
STATIONS_TRAIN   = ["MILL", "JICA", "GRAH"]
STATIONS_UNSEEN  = ["PRUH", "EGLI"]
ALL_STATIONS     = STATIONS_TRAIN + STATIONS_UNSEEN

INPUT_CHUNK      = args.days * 96
FORECAST_HORIZON = 24
MIN_LENGTH       = INPUT_CHUNK + FORECAST_HORIZON
TRAIN_END        = pd.Timestamp('2022-12-31 23:59:59')

os.makedirs(OUT_DIR, exist_ok=True)

# ── SCALER ─────────────────────────────────────────────────────────────────────
print("Refiteando scalers...")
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
ckpt_file = "last.ckpt" if args.ckpt == 'last' else os.path.basename(
    min(glob.glob(os.path.join(ckpt_dir, "best-epoch=*.ckpt")),
        key=lambda f: float(f.split("val_loss=")[1].replace(".ckpt",""))))

print(f"[+] Modelo: {ckpt_file}")
model = TFTModel.load_from_checkpoint(
    model_name=args.model_name, work_dir=WORK_DIR,
    best=False, file_name=ckpt_file
)

# ── EXPLAINER POR ESTACIÓN ────────────────────────────────────────────────────
for station in ALL_STATIONS:
    print(f"\n{'='*50}\nEstación: {station}")
    archivos = sorted(glob.glob(os.path.join(DATA_DIR, station, "*.parquet")))
    chunks_validos = [a for a in archivos if len(pd.read_parquet(a)) >= MIN_LENGTH]

    if not chunks_validos:
        print(f"  [SKIP] Sin chunks válidos")
        continue

    chunk_repr = chunks_validos[len(chunks_validos) // 2]
    print(f"  Chunk representativo: {os.path.basename(chunk_repr)}")

    df = pd.read_parquet(chunk_repr)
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

    ts_ctx = ts_sc[:INPUT_CHUNK + FORECAST_HORIZON]
    tp_ctx = tp_sc[:INPUT_CHUNK + FORECAST_HORIZON]

    try:
        explainer = TFTExplainer(
            model,
            background_series          = ts_ctx,
            background_past_covariates = tp_ctx,
        )
        results = explainer.explain()

        # ── Variable importance ───────────────────────────────────────────────
        enc_imp = results.get_feature_importances()['encoder_importance']
        dec_imp = results.get_feature_importances()['decoder_importance']
        sta_imp = results.get_feature_importances()['static_covariates_importance']

        enc_df = pd.DataFrame(enc_imp).assign(station=station, type='encoder')
        dec_df = pd.DataFrame(dec_imp).assign(station=station, type='decoder')
        sta_df = pd.DataFrame(sta_imp).assign(station=station, type='static')

        imp_df = pd.concat([enc_df, dec_df, sta_df], ignore_index=True)
        imp_path = os.path.join(OUT_DIR, f"{station}_feature_importance.parquet")
        imp_df.to_parquet(imp_path, index=False)
        print(f"  [OK] Feature importance → {imp_path}")

        # ── Attention maps ────────────────────────────────────────────────────
        attn = results.get_attention()
        attn_path = os.path.join(OUT_DIR, f"{station}_attention.parquet")
        attn.to_dataframe().to_parquet(attn_path)
        print(f"  [OK] Attention map → {attn_path}")

        # ── Plots ─────────────────
        try:
            explainer.plot_variable_selection(results)
            fig = plt.gcf()
            fig.savefig(os.path.join(OUT_DIR, f"{station}_variable_selection.png"),
                        dpi=150, bbox_inches='tight')
            plt.close('all')
            print(f"  [OK] Plot variable selection guardado")
        except Exception as e:
            print(f"  [WARN] variable_selection plot falló: {e}")
        try:
            explainer.plot_attention(results, plot_type='all')
            fig = plt.gcf()
            fig.savefig(os.path.join(OUT_DIR, f"{station}_attention_all.png"),
                        dpi=150, bbox_inches='tight')
            plt.close('all')
            print(f"  [OK] Plot attention_all guardado")
        except Exception as e:
            print(f"  [WARN] attention_all plot falló: {e}")
        try:
            explainer.plot_attention(results, plot_type='heatmap')
            fig = plt.gcf()
            fig.savefig(os.path.join(OUT_DIR, f"{station}_attention_heatmap.png"),
                        dpi=150, bbox_inches='tight')
            plt.close('all')
            print(f"  [OK] Plot attention_heatmap guardado")
        except Exception as e:
            print(f"  [WARN] attention_heatmap plot falló: {e}")
        
    except Exception as e:
        print(f"  [ERROR] {e}")
        continue

print("\n[DONE] Explainability completa.")