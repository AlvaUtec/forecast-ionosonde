"""Figuras nuevas de P2 (pedido-graficos-P2-figuras-nuevas.md, 29-nov-2026).

Cada figura tiene dos versiones:
  documento    figuras/<nombre> y figuras/en/<nombre>, 16 cm, 9 pt
  diapositiva  figuras/slides/<nombre> (y figuras/en/slides/), 16:9, letra de 16 pt o más

Fuentes:
  fig_lift_v2             tablas/lift_por_banda.csv (TFT_v5_Helio_LST_H96_hmF2_zs18) y tablas/red_amplia_hmF2_H96.csv
  fig_mapa_habilidad      tablas/red_amplia_hmF2.csv (set = test, una fila por estación)
  fig_pruh_variantes      tablas/lineas_base.csv (PRUH, hmF2) y baselines_ml/hmF2_helio/metricas.csv
  fig_pronostico_ejemplo  eval/TFT_v5_Helio_LST_hmF2 y eval/TFT_v5_Helio_hmF2, predicciones.parquet
"""

import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import TwoSlopeNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import estilo as E
import datos as D
import resultados as R
from p1 import RED_AMPLIA

for _c in (E.RAIZ / "slides", E.RAIZ / "en" / "slides"):
    _c.mkdir(parents=True, exist_ok=True)

SLIDE = (13.3334, 7.5)                       # 16:9, el tamaño de una diapositiva de PowerPoint
RC_SLIDE = {"font.size": 18, "axes.titlesize": 20, "axes.labelsize": 18, "xtick.labelsize": 16,
            "ytick.labelsize": 16, "legend.fontsize": 16, "axes.linewidth": 1.0, "lines.linewidth": 2.4}
IRI_C = E.COLOR["iri"]
LIFT_C = E.COLOR["iri"]


def _fs(slide):
    """Tamaños de letra: documento (9 pt) o diapositiva (16 pt o más)."""
    if slide:
        return dict(base=18, chico=16, rot=16, titulo=20)
    return dict(base=9, chico=7.2, rot=6.9, titulo=8.5)


# ------------------------------------------------------------------ 1. LIFT por banda con la red amplia
def _lift_datos():
    l = D.tabla("lift_por_banda.csv")
    l = l[(l.set == "test") & (l.modelo == "TFT_v5_Helio_LST_H96_hmF2_zs18")].set_index("ambito")
    h = D.tabla("red_amplia_hmF2_H96.csv")
    h = h[h.set == "test"].set_index("ambito")
    filas = []
    for amb_l, amb_h in [("Zero-shot, media", "no_vistas_18_media"), ("Zero-shot, baja", "no_vistas_18_baja"),
                         ("Zero-shot, todas", "no_vistas_18")]:
        a, b = l.loc[amb_l], h.loc[amb_h]
        # mismas estaciones y ventanas: la IRI y el modelo de 3 estaciones tienen que coincidir entre tablas
        assert abs(a.RMSE_LIFT_IRI - b.RMSE_LIFT_IRI) < 1e-3 and abs(a.RMSE_LIFT_TFT - b.RMSE_LIFT_ref_3est) < 1e-3
        filas.append(dict(amb=amb_h, n=int(b.n_estaciones), iri=b.RMSE_LIFT_IRI, tres=a.RMSE_LIFT_TFT,
                          c14=b.RMSE_LIFT_TFT, hab=b.habilidad_RMSE_LIFT_pct, lo=b.hab_RMSE_LIFT_lo,
                          hi=b.hab_RMSE_LIFT_hi, lift=b.LIFT_RMSE))
    return pd.DataFrame(filas)


def _lift_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    t = _lift_datos()
    nombre = {"no_vistas_18_media": tr("Latitud media", "Mid latitude"),
              "no_vistas_18_baja": tr("Latitud baja", "Low latitude"),
              "no_vistas_18": tr("Todas", "All")}
    if slide:
        fig, ax = plt.subplots(figsize=SLIDE)
    else:
        fig, ax = E.figura(alto=3.6)
    h = 0.2
    xmax = 68 if slide else 70
    ms = 13 if slide else 6
    ctrl = []
    for gi, r in t.iterrows():
        y0 = gi
        series = [(r.iri, IRI_C, -1.5), (r.tres, E.COLOR["lst"], -0.5), (r.c14, RED_AMPLIA, 0.5)]
        for v, c, k in series:
            ax.barh(y0 + k * h, v, h * 0.9, color=c, zorder=2)
        for v, c, k in series[:2]:
            ax.text(v + 0.01 * xmax, y0 + k * h, E.num(v, 1), va="center", fontsize=f["rot"], color=E.COLOR["texto"])
        ax.text(r.c14 + 0.01 * xmax, y0 + 0.5 * h,
                f"{E.num(r.c14, 1)}   " + tr("habilidad ", "skill ") + f"{E.num(r.hab, 1, signo=True)} % "
                f"[{E.num(r.lo, 1)}; {E.num(r.hi, 1)}]", va="center", fontsize=f["rot"], color=E.COLOR["texto"])
        ax.plot([0, r.lift], [y0 + 1.5 * h] * 2, color=LIFT_C, lw=1.0 if slide else 0.8, ls=":", zorder=2)
        ax.plot(r.lift, y0 + 1.5 * h, "D", ms=ms, color=LIFT_C, zorder=3)
        extra = tr(", todo su conjunto", ", whole set") if r.amb == "no_vistas_18" else ""
        ax.text(r.lift + 0.022 * xmax, y0 + 1.5 * h, E.num(r.lift, 1) + extra, va="center", fontsize=f["rot"],
                color=E.COLOR["texto"])
        if gi:
            ax.axhline(gi - 0.5, color=E.COLOR["rejilla"] if gi < 2 else E.COLOR["texto2"], lw=0.8)
        ctrl.append(f"{r.amb} (n={r.n}): IRI {r.iri:.2f}, 3est {r.tres:.2f}, 14est {r.c14:.2f}, "
                    f"hab {r.hab:.2f} [{r.lo:.2f}; {r.hi:.2f}], LIFT {r.lift}")
    ax.set_yticks(range(len(t)), [nombre[a] + tr(f"\n{n} estaciones", f"\n{n} stations") for a, n in zip(t.amb, t.n)],
                  fontsize=f["base"])
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(len(t) - 0.5, -0.5)
    ax.set_xlim(0, xmax)
    ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); ax.grid(axis="y", visible=False)
    ax.set_xlabel(tr("RMSE medio por pronóstico de 24 h de hmF2 (km)", "Mean RMSE per 24 h hmF2 forecast (km)"),
                  fontsize=f["base"])
    E.coma(ax, eje="x")
    hdl = [Patch(fc=IRI_C, label=tr("IRI (PyIRI), la de este trabajo", "IRI (PyIRI), this work")),
           Patch(fc=E.COLOR["lst"], label=tr("TFT, 3 estaciones de entrenamiento", "TFT, 3 training stations")),
           Patch(fc=RED_AMPLIA, label=tr("TFT, red de 14 estaciones", "TFT, 14 station network")),
           Line2D([], [], marker="D", ms=ms, ls="", color=LIFT_C, label="LIFT (Alford-Lago et al.)")]
    nota = tr("hmF2 a 24 h, estaciones no vistas, bloques de prueba de 2000 a 2023. LIFT: cifras de su artículo, con "
              "otra red de entrenamiento\ny otra IRI de referencia; recibe la IRI como entrada.",
              "hmF2 at 24 h, unseen stations, test blocks from 2000 to 2023. LIFT: figures from its paper, with another "
              "training network\nand another reference IRI; it takes IRI as an input.")
    if slide:
        fig.legend(handles=hdl, loc="upper center", ncol=2, bbox_to_anchor=(0.55, 1.0), fontsize=f["chico"])
        fig.subplots_adjust(left=0.17, right=0.98, top=0.83, bottom=0.25)
        fig.text(0.01, 0.015, nota, ha="left", va="bottom", fontsize=f["chico"], color=E.COLOR["texto2"])
    else:
        fig.legend(handles=hdl, loc="upper center", ncol=2, bbox_to_anchor=(0.55, 1.0), fontsize=7.6)
        fig.subplots_adjust(left=0.17, right=0.99, top=0.86, bottom=0.26)
        fig.text(0.01, 0.01, nota, ha="left", va="bottom", fontsize=6.8, color=E.COLOR["texto2"], linespacing=1.4)
    return fig, ctrl


def fig_lift_v2():
    fig, ctrl = _lift_dibujar(False)
    R.CONTROL["fig_lift_v2"] = " | ".join(ctrl)
    return fig


def slide_lift_v2():
    return _lift_dibujar(True)[0]


# ------------------------------------------------------------------ 2. mapa de la habilidad, 3 contra 14 estaciones
OFF = {"MILL": (4, 3), "JICA": (-5, -9), "GRAH": (4, -7), "PRUH": (-6, 7), "EGLI": (-27, -4), "CHIL": (-22, 3),
       "HERM": (-23, -5), "LOUI": (-17, 3), "MADI": (4, -2), "NICO": (4, -6), "MOSC": (4, 2), "CACH": (3, -7),
       "BOA_": (3, 2), "FORT": (3, 2), "ASCE": (3, -6), "PORT": (3, -3), "JEJU": (3, 2), "GUAM": (3, 2),
       "LEAR": (3, -2), "LUAL": (3, 2), "KWAJ": (-12, -8)}
OFF_SLIDE = {"KWAJ": (2, -15, "right"), "GUAM": (0, 13, "right"), "PORT": (8, 0, "left")}
NORMA = TwoSlopeNorm(vmin=-25, vcenter=0, vmax=50)
CMAP = plt.get_cmap("RdBu")


def _mapa_base(ax, f, ejes=True):
    import hacer_figuras as H                     # base del mapa de fig_mapa_estaciones
    H._tierra(ax)
    eq = D.leer("ecuador_magnetico.csv")
    ax.plot(eq.lon, eq.lat, color=E.COLOR["texto"], lw=0.9, ls="--", zorder=1)
    ax.set_xlim(-180, 180); ax.set_ylim(-62, 72); ax.set_aspect("equal")
    ax.set_xticks(range(-180, 181, 60)); ax.set_yticks([-60, -30, 0, 30, 60])
    oeste = "O" if E.lang() == "es" else "W"
    ax.xaxis.set_major_formatter(plt.FuncFormatter(
        lambda v, p: f"{abs(int(v))}°{'' if v == 0 else ('E' if v > 0 else oeste)}"))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"{abs(int(v))}°{'' if v == 0 else ('N' if v > 0 else 'S')}"))
    ax.tick_params(labelsize=f["chico"] if ejes else 0, length=0 if not ejes else 3)
    if not ejes:
        ax.set_xticklabels([]); ax.set_yticklabels([])
    ax.grid(True, axis="both", color=E.COLOR["rejilla"], lw=0.5)
    for s_ in ax.spines.values():
        s_.set_visible(True); s_.set_color(E.COLOR["rejilla"])


def _mapa_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    d = D.tabla("red_amplia_hmF2.csv")
    d = d[(d.set == "test") & (d.n_estaciones == 1)].set_index("ambito")
    st = D.leer("estaciones21.csv").set_index("station")
    assert set(d.index) == set(st.index) and len(d) == 21
    trio = set(E.ST_TRAIN)
    if slide:
        fig, axs = plt.subplots(1, 2, figsize=SLIDE)
    else:
        fig, axs = E.figura(alto=6.6, filas=2)
    paneles = [("habilidad_ref_3est_pct", tr("(a) Modelo de 3 estaciones de entrenamiento", "(a) 3 training station model")),
               ("habilidad_MAE_pct", tr("(b) Red de 14 estaciones", "(b) 14 station network"))]
    tam = 170 if slide else 42
    for k, (ax, (col, tit)) in enumerate(zip(axs, paneles)):
        _mapa_base(ax, f, ejes=not slide)
        for s, r in d.iterrows():
            lon, lat = st.loc[s, "lon"], st.loc[s, "lat"]
            v = r[col]
            if k == 0 and s in trio:
                ax.scatter(lon, lat, s=tam * 3.2, marker="*", c=[CMAP(NORMA(v))], ec=E.COLOR["texto"], lw=0.9, zorder=4)
            else:
                ax.scatter(lon, lat, s=tam, c=[CMAP(NORMA(v))], ec=E.COLOR["texto2"], lw=0.7, zorder=3)
            if not slide:
                dx, dy = OFF.get(s, (3, 2))
                ax.text(lon + dx, lat + dy, s.rstrip("_"), fontsize=6.3, zorder=5, color=E.COLOR["texto"])
            elif s in OFF_SLIDE:
                dx, dy, ha = OFF_SLIDE[s]
                ax.text(lon + dx, lat + dy, f"{s} {E.num(v, 0, signo=True)}", fontsize=f["chico"], ha=ha, va="center",
                        zorder=5, color=E.COLOR["texto"])
        ax.set_title(tit, fontsize=f["titulo"], loc="left")
        if k == 1 and slide:
            ax.text(0.5, -0.04, tr("Cada estación la evalúa el modelo que no la vio",
                                   "Each station is evaluated by the model that did not see it"),
                    transform=ax.transAxes, fontsize=f["chico"], ha="center", va="top", color=E.COLOR["texto"])
        elif k == 1:
            ax.text(-176, -55, tr("Cada estación la evalúa\nel modelo que no la vio",
                                  "Each station is evaluated\nby the model that did not see it"),
                    fontsize=f["chico"], ha="left", va="bottom", color=E.COLOR["texto"],
                    bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    sm = mpl.cm.ScalarMappable(norm=NORMA, cmap=CMAP)
    if slide:
        fig.subplots_adjust(left=0.015, right=0.985, top=0.86, bottom=0.42, wspace=0.04)
        cax = fig.add_axes([0.25, 0.28, 0.5, 0.04])
    else:
        fig.subplots_adjust(left=0.07, right=0.99, top=0.96, bottom=0.14, hspace=0.18)
        cax = fig.add_axes([0.25, 0.06, 0.5, 0.018])
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal", extend="both", ticks=[-25, 0, 25, 50])
    cb.set_label(tr("Habilidad frente a IRI en MAE (%); rojo, peor que IRI; azul, mejor",
                    "Skill over IRI in MAE (%); red, worse than IRI; blue, better"), fontsize=f["chico"])
    cb.ax.tick_params(labelsize=f["chico"])
    cb.ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: E.num(v, 0, signo=v != 0)))
    if slide:
        h = [Line2D([], [], marker="*", ls="", ms=22, mfc="white", mec=E.COLOR["texto"],
                    label=tr("Estación de entrenamiento del modelo de 3", "Training station of the 3 station model"))]
        fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 0.03), fontsize=f["chico"])
    else:
        h = [Line2D([], [], marker="*", ls="", ms=9, mfc="white", mec=E.COLOR["texto"],
                    label=tr("Estación de entrenamiento", "Training station"))]
        axs[0].legend(handles=h, loc="lower left", fontsize=f["chico"], frameon=True, framealpha=0.85,
                      edgecolor="none", borderpad=0.3, handletextpad=0.2)
    ctrl = [f"{s}: 3est {d.loc[s, 'habilidad_ref_3est_pct']:.2f} -> 14est {d.loc[s, 'habilidad_MAE_pct']:.2f}"
            for s in ("KWAJ", "GUAM", "PORT", "LOUI", "MILL")]
    ctrl.append(f"rango 3est [{d.habilidad_ref_3est_pct.min():.1f}; {d.habilidad_ref_3est_pct.max():.1f}], "
                f"14est [{d.habilidad_MAE_pct.min():.1f}; {d.habilidad_MAE_pct.max():.1f}]")
    return fig, ctrl


def fig_mapa_habilidad():
    fig, ctrl = _mapa_dibujar(False)
    R.CONTROL["fig_mapa_habilidad"] = " | ".join(ctrl)
    return fig


def slide_mapa_habilidad():
    return _mapa_dibujar(True)[0]


# ------------------------------------------------------------------ 3. qué arregla Pruhonice
def _pruh_datos():
    lb = D.tabla("lineas_base.csv")
    q = lb[(lb.set == "test") & (lb.station == "PRUH") & (lb.target == "hmF2")]

    def tft(m, g="Zero-shot", met="TFT"):
        r = q[(q.modelo == m) & (q.metodo == met) & (q.grupo == g)]
        assert len(r) == 1 and int(r.n.iloc[0]) == 68149, (m, met)
        return float(r.MAE.iloc[0])

    ml = pd.read_csv(D.V5 / "baselines_ml/hmF2_helio/metricas.csv")
    ml = ml[(ml.set == "test") & (ml.ambito == "PRUH") & (ml.metodo == "LightGBM")]
    assert int(ml.n.iloc[0]) == 68149
    v = dict(helio=tft("TFT_v5_Helio_hmF2"), egli=tft("TFT_v5_Helio_hmF2_rotEGLI"), e6=tft("TFT_v5_Helio_hmF2_E6"),
             sza=tft("TFT_v5_Helio_SZA_hmF2"), lst=tft("TFT_v5_Helio_LST_hmF2"),
             iri=tft("TFT_v5_Helio_hmF2", met="IRI"), pd=tft("TFT_v5_Helio_hmF2", met="PersDiurna"),
             lgbm=float(ml.MAE.iloc[0]), dentro=tft("TFT_v5_Helio_hmF2_rotPRUH", g="Entrenamiento"))
    return v


def _pruh_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    v = _pruh_datos()
    grupos = [
        (tr("Hora UT, 3 estaciones", "UT clock, 3 stations"),
         [(tr("TFT Helio", "TFT Helio"), v["helio"], E.COLOR["helio"], None),
          (tr("EGLI en lugar de MILL", "EGLI instead of MILL"), v["egli"], E.COLOR["helio"], "////")]),
        (tr("Hora UT, más estaciones", "UT clock, more stations"),
         [(tr("6 estaciones", "6 stations"), v["e6"], E.COLOR["helio"], "...")]),
        (tr("Reloj", "Clock"),
         [(tr("Ángulo cenital solar", "Solar zenith angle"), v["sza"], E.COLOR["sza"], None),
          (tr("Hora solar local", "Local solar time"), v["lst"], E.COLOR["lst"], None)]),
        (tr("Referencias", "References"),
         [("IRI", v["iri"], IRI_C, None),
          (tr("Persistencia diurna", "Diurnal persistence"), v["pd"], E.COLOR["pers_diurna"], None),
          ("LightGBM", v["lgbm"], E.COLOR["lgbm"], None)]),
    ]
    if slide:
        fig, ax = plt.subplots(figsize=SLIDE)
    else:
        fig, ax = E.figura(alto=3.9)
    y, yt, lab, cab = 0.0, [], [], []
    for gi, (gnom, items) in enumerate(grupos):
        if gi:
            y += 0.3
        cab.append((y, gnom)); y += 0.85
        for nom, val, c, hatch in items:
            ax.barh(y, val, 0.72, color=c, hatch=hatch, ec="white" if hatch else "none", lw=0, zorder=2)
            ax.text(val + 0.5, y, E.num(val, 1), va="center", fontsize=f["rot"])
            yt.append(y); lab.append(nom); y += 1
    xmax = 42
    ax.axvline(v["dentro"], color=E.COLOR["texto"], ls=":", lw=1.4 if slide else 1.0, zorder=3)
    ax.text(v["dentro"] + 0.4, -0.75, tr(f"Pruhonice dentro del entrenamiento, {E.num(v['dentro'], 1)} km",
                                        f"Pruhonice inside training, {E.num(v['dentro'], 1)} km"),
            fontsize=f["rot"], ha="left", va="bottom", color=E.COLOR["texto"])
    ax.set_yticks(yt, lab, fontsize=f["chico"] if slide else 8)
    for yy, g in cab:
        ax.text(-0.012, yy, g, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=f["base"] if slide else 8.3,
                fontweight="bold", color=E.COLOR["texto"])
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(y - 0.4, -1.0)
    ax.set_xlim(0, xmax)
    ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); ax.grid(axis="y", visible=False)
    ax.set_xlabel(tr("MAE de hmF2 en Pruhonice a 6 h (km)", "hmF2 MAE at Pruhonice, 6 h (km)"), fontsize=f["base"])
    E.coma(ax, eje="x")
    if slide:
        fig.subplots_adjust(left=0.3, right=0.97, top=0.93, bottom=0.13)
    else:
        fig.subplots_adjust(left=0.27, right=0.99, top=0.95, bottom=0.12)
    ctrl = [f"{k} {x:.3f}" for k, x in v.items()]
    return fig, ctrl


def fig_pruh_variantes():
    fig, ctrl = _pruh_dibujar(False)
    R.CONTROL["fig_pruh_variantes"] = " | ".join(ctrl)
    return fig


def slide_pruh_variantes():
    return _pruh_dibujar(True)[0]


# ------------------------------------------------------------------ 4. un pronóstico real en Pruhonice
K_ORIG = 12                    # 12 orígenes cada 6 h = 3 días
REF = ["Pers", "PersDiurna", "Clim", "IRI", "IRI81"]
_TRAMO = {}


def _tramo():
    """Regla fija: entre todos los tramos de 12 orígenes consecutivos (cada 6 h, 24 pasos cada uno) de PRUH en
    set = test, el de MAE del TFT con hora local más cercano a la mediana de los MAE de todos los tramos.
    Empate: el más temprano. El MAE se calcula en las mismas filas que lineas_base.csv: observadas y con todas
    las referencias disponibles."""
    if _TRAMO:
        return _TRAMO
    cols = ["station", "set", "origin", "time", "h", "y", "obs", "q10", "q50", "q90"] + REF
    L = pd.read_parquet(D.V5 / "eval/TFT_v5_Helio_LST_hmF2/predicciones.parquet", columns=cols)
    U = pd.read_parquet(D.V5 / "eval/TFT_v5_Helio_hmF2/predicciones.parquet",
                        columns=["station", "set", "origin", "time", "q50"])
    L = L[(L.station == "PRUH") & (L.set == "test")]
    U = U[(U.station == "PRUH") & (U.set == "test")].rename(columns={"q50": "q50_ut"})
    d = L.merge(U, on=["station", "set", "origin", "time"], how="inner", validate="1:1")
    assert len(d) == len(L) == len(U)
    d["ok"] = d.obs & d[REF].notna().all(axis=1)
    for c, p in (("eL", "q50"), ("eU", "q50_ut"), ("eI", "IRI")):
        d[c] = (d.y - d[p]).abs().where(d.ok)
    g = d.groupby("origin").agg(n=("h", "size"), nok=("ok", "sum"), sL=("eL", "sum"), sU=("eU", "sum"),
                                sI=("eI", "sum")).sort_index()
    tot = dict(L=g.sL.sum() / g.nok.sum(), U=g.sU.sum() / g.nok.sum(), I=g.sI.sum() / g.nok.sum(), n=int(g.nok.sum()))
    o = g.index.values
    seis = np.timedelta64(6, "h")
    cand = []
    for i in range(len(g) - K_ORIG + 1):
        w = g.iloc[i:i + K_ORIG]
        if (np.diff(o[i:i + K_ORIG]) == seis).all() and (w.n == 24).all() and w.nok.sum() > 0:
            n = w.nok.sum()
            cand.append((o[i], w.sL.sum() / n, w.sU.sum() / n, w.sI.sum() / n, int(n)))
    c = pd.DataFrame(cand, columns=["ini", "L", "U", "I", "nok"])
    med = c.L.median()
    j = (c.L - med).abs().idxmin()                 # idxmin devuelve el primero en caso de empate
    sel = c.loc[j]
    ini = sel.ini
    fin = ini + (K_ORIG - 1) * seis
    tramo = d[(d.origin >= ini) & (d.origin <= fin)].sort_values("time")
    _TRAMO.update(dict(tramo=tramo, sel=sel, med=med, ncand=len(c), tot=tot,
                       origenes=pd.date_range(ini, fin, freq="6h")))
    return _TRAMO


MESES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
                "noviembre", "diciembre"],
         "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
                "November", "December"]}


def _pronostico_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    T = _tramo()
    d, sel = T["tramo"], T["sel"]
    if slide:
        fig, ax = plt.subplots(figsize=SLIDE)
    else:
        fig, ax = E.figura(alto=3.3)
    lw = 2.2 if slide else 1.3
    for o in T["origenes"]:
        ax.axvline(o, color=E.COLOR["rejilla"], lw=0.8 if slide else 0.6, zorder=0)
    ax.axvline(T["origenes"][-1] + pd.Timedelta(hours=6), color=E.COLOR["rejilla"], lw=0.8 if slide else 0.6, zorder=0)
    # cada origen es un pronóstico aparte: se dibuja por separado para no unir el último paso con el siguiente origen
    for i, (o, q) in enumerate(d.groupby("origin")):
        ax.fill_between(q.time, q.q10, q.q90, color=E.COLOR["lst"], alpha=0.18, lw=0, zorder=1)
        ax.plot(q.time, q.q50, color=E.COLOR["lst"], lw=lw, zorder=3)
        ax.plot(q.time, q.q50_ut, color=E.COLOR["helio"], lw=lw * 0.85, zorder=2)
        ax.plot(q.time, q.IRI, color=IRI_C, lw=lw * 0.7, ls=":", zorder=2)
    ob = d[d.obs]
    ax.plot(ob.time, ob.y, "o", ms=3.2 if slide else 1.6, color=E.COLOR["obs"], zorder=4)
    ax.set_ylabel(tr("hmF2 (km)", "hmF2 (km)"), fontsize=f["base"])
    t0 = T["origenes"][0]
    mes = MESES[E.lang()][t0.month - 1]
    ax.set_xlabel(tr(f"Hora UT, días de {mes} de {t0.year}", f"UT, days of {mes} {t0.year}"), fontsize=f["base"])
    ax.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d, %H:%M"))
    ax.set_xlim(d.time.min() - pd.Timedelta(minutes=15), d.time.max())
    ax.grid(axis="y", color=E.COLOR["rejilla"], lw=0.6)
    E.coma(ax, eje="y")
    hdl = [Line2D([], [], marker="o", ls="", ms=6 if slide else 3, color=E.COLOR["obs"], label=tr("Observado", "Observed")),
           Line2D([], [], color=E.COLOR["lst"], lw=lw, label=tr("TFT, hora local", "TFT, local time")),
           Patch(fc=E.COLOR["lst"], alpha=0.18, label=tr("Intervalo del 80 %", "80 % interval")),
           Line2D([], [], color=E.COLOR["helio"], lw=lw, label=tr("TFT, hora UT", "TFT, UT clock")),
           Line2D([], [], color=IRI_C, lw=lw * 0.7, ls=":", label="IRI")]
    caja = (tr("MAE en el tramo", "MAE in this period") + f"\n"
            + tr("hora local ", "local time ") + f"{E.num(sel.L, 1)} km\n"
            + tr("hora UT ", "UT clock ") + f"{E.num(sel.U, 1)} km\n"
            + f"IRI {E.num(sel.I, 1)} km")
    if slide:
        fig.legend(handles=hdl, loc="upper center", ncol=5, bbox_to_anchor=(0.5, 1.0), fontsize=f["chico"],
                   columnspacing=1.2)
        fig.subplots_adjust(left=0.08, right=0.8, top=0.88, bottom=0.14)
        fig.text(0.815, 0.5, caja, ha="left", va="center", fontsize=f["chico"], linespacing=1.5)
    else:
        fig.legend(handles=hdl, loc="upper center", ncol=5, bbox_to_anchor=(0.5, 1.0), fontsize=7.6, columnspacing=1.2)
        fig.subplots_adjust(left=0.08, right=0.8, top=0.89, bottom=0.17)
        fig.text(0.815, 0.53, caja, ha="left", va="center", fontsize=7.6, linespacing=1.5)
    ctrl = [f"regla: {T['ncand']} tramos candidatos, mediana del MAE hora local {T['med']:.3f}",
            f"tramo elegido: origenes {T['origenes'][0]} a {T['origenes'][-1]}, traza {d.time.min()} a {d.time.max()}, "
            f"{int(sel.nok)} de {len(d)} pasos validos",
            f"MAE tramo: hora local {sel.L:.3f}, hora UT {sel.U:.3f}, IRI {sel.I:.3f}",
            f"MAE estacion: hora local {T['tot']['L']:.3f}, hora UT {T['tot']['U']:.3f}, IRI {T['tot']['I']:.3f}, n {T['tot']['n']}"]
    return fig, ctrl


def fig_pronostico_ejemplo():
    fig, ctrl = _pronostico_dibujar(False)
    R.CONTROL["fig_pronostico_ejemplo"] = " | ".join(ctrl)
    return fig


def slide_pronostico_ejemplo():
    return _pronostico_dibujar(True)[0]


def _slide(f):
    def g():
        with mpl.rc_context(RC_SLIDE):
            fig = f()
        fig.exacto = True                          # se guarda a 16:9 exacto, sin recorte (estilo.guardar)
        return fig
    return g


FIGURAS = {
    "fig_lift_v2": fig_lift_v2, "slides/fig_lift_v2": _slide(slide_lift_v2),
    "fig_mapa_habilidad": fig_mapa_habilidad, "slides/fig_mapa_habilidad": _slide(slide_mapa_habilidad),
    "fig_pruh_variantes": fig_pruh_variantes, "slides/fig_pruh_variantes": _slide(slide_pruh_variantes),
    "fig_pronostico_ejemplo": fig_pronostico_ejemplo, "slides/fig_pronostico_ejemplo": _slide(slide_pronostico_ejemplo),
}
