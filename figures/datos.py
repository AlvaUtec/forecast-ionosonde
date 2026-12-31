"""Extrae de los resultados del repo las tablas pequeñas que usan las figuras y las deja en
figuras/datos/ como CSV. Cada CSV es reconstruible y dice de dónde sale (columna o comentario en
FUENTES). Las figuras leen solo de figuras/datos/ y de inference/results_v5/tablas/.

    python datos.py            # re-extrae todo (necesita pandas, pyarrow; ppigrf para el ecuador magnético)
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

FIG = Path(__file__).resolve().parent
REPO = FIG.parent                         # forecast-ionosonde/
INF = REPO / "inference"
V5 = INF / "results_v5"
TAB = V5 / "tablas"
DATOS = FIG / "datos"

FUENTES = {
    "particion_bloques.csv": "inference/results_v4/fase0/striping/asignacion_B81.csv (la que usa datos_v5.py)",
    "f107p_diario.csv": "Helio/indices_diarios_gfz_derivados.csv, columna F10.7P_c (la del striping)",
    "mill_tramos.csv": "inference/results_v5/preprocess/chunks.csv (MILL)",
    "estaciones21.csv": "inference/scripts/datos_v5.py COORD + results_v5/preprocess/estaciones.csv (anios)",
    "ecuador_magnetico.csv": "IGRF (ppigrf), inclinación nula a 300 km, época 2015",
    "pronostico_mill.csv": "results_v5/eval/TFT_v5_Helio_hmF2/predicciones.parquet, una ventana de MILL",
    "lgbm_fase_pruh.csv": "results_v5/baselines_ml/hmF2_helio/predicciones.parquet (PRUH, gbm_q50, hora local = UT + lon/15)",
    "mae_horizonte.csv": "results_v5/eval/TFT_v5_Helio_<target>/predicciones.parquet (q50, Pers, PersDiurna, IRI), Entrenamiento",
    "picp_horizonte.csv": "results_v5/tablas/por_horizonte.csv, TFT_v5_Helio_hmF2, Entrenamiento",
}

# ------------------------------------------------------------------ partición
def particion():
    bl = pd.read_csv(INF / "results_v4/fase0/striping/asignacion_B81.csv", parse_dates=["inicio", "fin"])
    bl.to_csv(DATOS / "particion_bloques.csv", index=False)
    g = pd.read_csv(REPO / "Helio/indices_diarios_gfz_derivados.csv", parse_dates=["date"])
    g = g[(g.date >= "2000-01-01") & (g.date <= "2025-12-31")][["date", "F10.7P_c", "F10.7obs_limpio"]]
    g.to_csv(DATOS / "f107p_diario.csv", index=False)
    ch = pd.read_csv(V5 / "preprocess/chunks.csv", parse_dates=["inicio", "fin"])
    ch[ch.station == "MILL"][["chunk", "inicio", "fin", "obs_hmF2_pct"]].to_csv(DATOS / "mill_tramos.csv", index=False)


# ------------------------------------------------------------------ estaciones
def estaciones():
    sys.path.insert(0, str(INF / "scripts"))
    from datos_v5 import COORD, ST_TRAIN
    est = pd.read_csv(V5 / "preprocess/estaciones.csv")[["station", "anios"]]
    df = pd.DataFrame([(s, *v) for s, v in COORD.items()], columns=["station", "lat", "lon", "qd"])
    df = df.merge(est, on="station", how="left")
    df["entrenada"] = df.station.isin(ST_TRAIN)
    df["regimen"] = np.where(df.qd.abs() < 25, "ecuatorial", np.where(df.qd > 0, "media_norte", "media_sur"))
    df.to_csv(DATOS / "estaciones21.csv", index=False)
    try:
        import ppigrf, datetime
        out = []
        lats = np.linspace(-30, 30, 1201)
        for lo in np.arange(-180, 181, 2.0):
            Be, Bn, Bu = ppigrf.igrf(np.full_like(lats, lo), lats, 300, datetime.datetime(2015, 1, 1))
            inc = np.degrees(np.arctan2(-Bu, np.hypot(Be, Bn))).ravel()
            out.append((lo, lats[np.argmin(np.abs(inc))]))
        pd.DataFrame(out, columns=["lon", "lat"]).to_csv(DATOS / "ecuador_magnetico.csv", index=False)
    except ImportError:
        print("ppigrf no instalado: se conserva ecuador_magnetico.csv anterior")


# ------------------------------------------------------------------ pronóstico de ejemplo (fig 6)
def pronostico_mill():
    """Una ventana de MILL (TFT Helio hmF2, prueba en bloques) con: 24 pasos observados, calma (Kp < 4 en
    toda la ventana), 2 a 4 observaciones fuera de la banda 0,1 a 0,9 y las dos ventanas previas contiguas
    (12 h de contexto observado para dibujar). Entre las candidatas, la de mediana de la penalización máxima,
    para que no sea un caso extremo. Determinista."""
    cols = ["station", "set", "origin", "time", "h", "y", "obs", "q10", "q50", "q90", "Kp", "regimen"]
    p = pd.read_parquet(V5 / "eval/TFT_v5_Helio_hmF2/predicciones.parquet", columns=cols,
                        filters=[("station", "==", "MILL"), ("set", "==", "test")])
    p = p.sort_values(["origin", "h"])
    g = p.groupby("origin")
    s = pd.DataFrame({
        "n_obs": g.obs.sum(),
        "kp_max": g.Kp.max(),
        "fuera": g.apply(lambda d: int(((d.y < d.q10) | (d.y > d.q90)).sum())),
        "pen_max": g.apply(lambda d: float(np.maximum(d.q10 - d.y, d.y - d.q90).clip(lower=0).max())),
    })
    origs = set(s.index)
    s["previas"] = [(o - pd.Timedelta(hours=6) in origs) and (o - pd.Timedelta(hours=12) in origs) for o in s.index]
    c = s[(s.n_obs == 24) & (s.kp_max < 4) & s.fuera.between(2, 4) & s.previas & (s.pen_max > 4)]
    for o in list(c.index):                         # contexto también observado
        prev = p[(p.origin == o - pd.Timedelta(hours=6)) | (p.origin == o - pd.Timedelta(hours=12))]
        if not prev.obs.all():
            c = c.drop(o)
    c = c.sort_values("pen_max")
    o = c.index[len(c) // 2]
    print(f"  ventana elegida: MILL origen {o}, {len(c)} candidatas")
    w = p[p.origin == o].assign(parte="horizonte")
    ctx = p[p.origin.isin([o - pd.Timedelta(hours=12), o - pd.Timedelta(hours=6)])].assign(parte="contexto")
    pd.concat([ctx, w]).to_csv(DATOS / "pronostico_mill.csv", index=False)


def picp_horizonte():
    ph = pd.read_csv(TAB / "por_horizonte.csv")
    ph = ph[ph.modelo.isin(["TFT_v5_Helio_hmF2", "TFT_v5_Base_hmF2"]) & (ph.grupo == "Entrenamiento")]
    ph.to_csv(DATOS / "picp_horizonte.csv", index=False)


# ------------------------------------------------------------------ fase de PRUH con LightGBM (fig 8)
def lgbm_fase_pruh():
    """Ciclo diario medio de hmF2 en PRUH por hora solar local (UT + lon/15), LightGBM (gbm_q50) de
    baselines_ml/hmF2_helio, solo pasos observados; misma agregación que tablas/fase_horaria.csv
    (se comprueba con obs_media)."""
    lon = 14.6
    p = pd.read_parquet(V5 / "baselines_ml/hmF2_helio/predicciones.parquet",
                        columns=["station", "set", "time", "y", "obs", "gbm_q50"],
                        filters=[("station", "==", "PRUH")])
    p = p[p.obs]
    hl = (p.time.dt.hour + p.time.dt.minute / 60 + lon / 15) % 24
    p["hora"] = np.floor(hl).astype(int)
    g = p.groupby(["set", "hora"]).agg(obs_media=("y", "mean"), lgbm_media=("gbm_q50", "mean"), n=("y", "size"))
    g = g.reset_index()
    g["MAE_lgbm"] = p.assign(e=(p.gbm_q50 - p.y).abs()).groupby(["set", "hora"]).e.mean().values
    g.to_csv(DATOS / "lgbm_fase_pruh.csv", index=False)


# ------------------------------------------------------------------ MAE por horizonte con referencias (fig 16)
def mae_horizonte():
    """MAE por paso del horizonte del TFT Helio y de las referencias guardadas en sus predicciones
    (persistencia, persistencia diurna, IRI), estaciones entrenadas, solo pasos observados."""
    out = []
    for t in ("hmF2", "hF2", "foF2"):
        cols = ["set", "grupo", "h", "y", "obs", "q50", "Pers", "PersDiurna"] + (["IRI"] if t != "hF2" else [])
        p = pd.read_parquet(V5 / f"eval/TFT_v5_Helio_{t}/predicciones.parquet", columns=cols,
                            filters=[("grupo", "==", "Entrenamiento")])
        p = p[p.obs]
        for m in [c for c in cols if c in ("q50", "Pers", "PersDiurna", "IRI")]:
            e = (p[m] - p.y).abs()
            g = e.groupby([p.set, p.h]).mean().rename("MAE").reset_index()
            g["metodo"] = {"q50": "TFT_Helio"}.get(m, m)
            g["target"] = t
            out.append(g)
    pd.concat(out).to_csv(DATOS / "mae_horizonte.csv", index=False)


def extraer_todo():
    DATOS.mkdir(exist_ok=True)
    for f in (particion, estaciones, pronostico_mill, picp_horizonte, lgbm_fase_pruh, mae_horizonte):
        print("->", f.__name__)
        f()
    with open(DATOS / "FUENTES.md", "w", encoding="utf-8") as fh:
        fh.write("# Origen de cada CSV de figuras/datos/\n\n")
        for k, v in FUENTES.items():
            fh.write(f"- `{k}`: {v}\n")


def leer(nombre, **kw):
    return pd.read_csv(DATOS / nombre, **kw)


def tabla(nombre, **kw):
    """Tabla consolidada de results_v5/tablas/."""
    return pd.read_csv(TAB / nombre, **kw)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--solo", nargs="*")
    a = ap.parse_args()
    if a.solo:
        DATOS.mkdir(exist_ok=True)
        for n in a.solo:
            globals()[n]()
    else:
        extraer_todo()
