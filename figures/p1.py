"""Figuras de P1 (29-nov-2026): red amplia de 14 estaciones (E25) y otras arquitecturas (E26).

Fuentes:
  fig_red_amplia     inference/results_v5/tablas/red_amplia_hmF2.csv (commit 3af83ac), set = test. hmF2 a 6 h.
  fig_arquitecturas  inference/results_v5/eval/<Arq>_v5_Helio_LST_hmF2/habilidad_iri.csv, set = test,
                     station = todas, actividad = todas, regimen = todos.
"""

import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import estilo as E
import datos as D
import resultados as R

# Color nuevo de la red amplia de 14 estaciones: azul marino, paso 600 de la rampa azul.
# Validado con validate_palette.js junto al verde de hora local (#12a36f) y el gris de IRI (#3d3c39).
RED_AMPLIA = "#184f95"
# Tonos neutros de las otras arquitecturas (E26), validados con el verde.
NEUTRO = {"Transformer": "#6b6a65", "TiDE": "#adaca5", "NHiTS": "#e3e2dc"}

BAJA_QD = 20.0   # |lat QD| < 20 grados: baja latitud (Tabla 4 de LIFT)


def fig_red_amplia():
    tr = E.tr
    d = D.tabla("red_amplia_hmF2.csv")
    d = d[d.set == "test"].set_index("ambito")
    est = D.leer("estaciones21.csv").set_index("station")
    est["aqd"] = est.qd.abs()
    baja = est[est.aqd < BAJA_QD].sort_values("aqd").index.tolist()
    media = est[est.aqd >= BAJA_QD].sort_values("aqd").index.tolist()
    trio = set(E.ST_TRAIN)
    verde = E.COLOR["lst"]

    # filas de arriba hacia abajo: estaciones de baja, agregado de baja, estaciones de media, agregado de media
    filas = [(s, "est") for s in baja] + [("baja", "agr")] + [(s, "est") for s in media] + [("media", "agr")]
    y = {}
    pos = 0.0
    for k, (s, tipo) in enumerate(filas):
        if tipo == "agr":
            pos += 0.25
        y[(s, tipo)] = pos
        pos += 1.0 if tipo == "est" else 1.6

    fig, axs = E.figura(alto=5.6, columnas=2, sharey=True, gridspec_kw=dict(wspace=0.08))
    ms = 4.2
    ctrl = []
    for ax, l in zip(axs, "ab"):
        for (s, tipo), yy in y.items():
            if tipo == "agr":
                ax.axhspan(yy - 0.55, yy + 0.55, color=E.COLOR["banda"], zorder=0, lw=0)
        ax.axvline(0, color=E.COLOR["texto2"], lw=0.8, zorder=1)
        ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6)
        ax.grid(axis="y", visible=False)

    # (a) habilidad frente a IRI
    ax = axs[0]
    for (s, tipo), yy in y.items():
        if tipo == "est":
            r = d.loc[s]
            h3, ha = r.habilidad_ref_3est_pct, r.habilidad_MAE_pct
            ax.plot([h3, ha], [yy, yy], color="#b5b4ad", lw=0.9, zorder=2)
            hueco = s in trio
            ax.plot(h3, yy, "o", ms=ms, mfc="white" if hueco else verde, mec=verde, mew=1.0, zorder=4)
            ax.errorbar(ha, yy, xerr=[[ha - r.hab_lo], [r.hab_hi - ha]], fmt="s", ms=ms - 0.4, color=RED_AMPLIA,
                        ecolor=RED_AMPLIA, elinewidth=0.9, capsize=1.6, capthick=0.8, zorder=5)
            ctrl.append(f"{s}: 3est {h3:.1f}, red {ha:.1f} [{r.hab_lo:.1f}; {r.hab_hi:.1f}], "
                        f"mejora {r.mejora_vs_3est_pct:.1f} [{r.mejora_lo:.1f}; {r.mejora_hi:.1f}]")
        else:
            r = d.loc[s]
            ha = r.habilidad_MAE_pct
            ax.errorbar(ha, yy, xerr=[[ha - r.hab_lo], [r.hab_hi - ha]], fmt="D", ms=ms + 0.8, color=RED_AMPLIA,
                        ecolor=RED_AMPLIA, elinewidth=1.0, capsize=2.0, capthick=0.9, zorder=5)
            n = int(r.n_estaciones)
            ax.text(r.hab_lo - 1.5, yy, tr(f"{n} estaciones, ", f"{n} stations, ") + f"{E.num(ha, 1, signo=True)} % "
                    f"[{E.num(r.hab_lo, 1)}; {E.num(r.hab_hi, 1)}]", ha="right", va="center", fontsize=6.9,
                    color=E.COLOR["texto"])
            ctrl.append(f"agregado {s} (n={n}): red {ha:.1f} [{r.hab_lo:.1f}; {r.hab_hi:.1f}]")
    ax.set_xlim(-30, 60)
    ax.set_xticks(np.arange(-20, 61, 20))
    ax.set_xlabel(tr("Habilidad frente a IRI en MAE (%)", "Skill over IRI in MAE (%)"))
    ax.set_title(tr("(a) Habilidad frente a IRI", "(a) Skill over IRI"), fontsize=8.5, loc="left")

    # (b) mejora pareada de la red amplia sobre el modelo de 3 estaciones
    ax = axs[1]
    for (s, tipo), yy in y.items():
        if tipo == "est":
            r = d.loc[s]
            m = r.mejora_vs_3est_pct
            hueco = s in trio
            ax.errorbar(m, yy, xerr=[[m - r.mejora_lo], [r.mejora_hi - m]], fmt="s", ms=ms - 0.4,
                        mfc="white" if hueco else RED_AMPLIA, mec=RED_AMPLIA, mew=1.0, color=RED_AMPLIA,
                        ecolor=RED_AMPLIA, elinewidth=0.9, capsize=1.6, capthick=0.8, zorder=5)
        else:
            amb = "no_vistas_18_" + s
            r = d.loc[amb]
            m = r.mejora_vs_3est_pct
            ax.errorbar(m, yy, xerr=[[m - r.mejora_lo], [r.mejora_hi - m]], fmt="D", ms=ms + 0.8, color=RED_AMPLIA,
                        ecolor=RED_AMPLIA, elinewidth=1.0, capsize=2.0, capthick=0.9, zorder=5)
            n = int(r.n_estaciones)
            ax.text(r.mejora_hi + 1.5, yy, f"{E.num(m, 1, signo=True)} % [{E.num(r.mejora_lo, 1)}; {E.num(r.mejora_hi, 1)}], "
                    + tr(f"{n} que ningún modelo vio", f"{n} seen by no model"), va="center", fontsize=6.9,
                    color=E.COLOR["texto"])
            ctrl.append(f"{amb} (n={n}): mejora {m:.1f} [{r.mejora_lo:.1f}; {r.mejora_hi:.1f}]")
    ax.set_xlim(-20, 90)
    ax.set_xticks(np.arange(-20, 81, 20))
    ax.set_xlabel(tr("Mejora del MAE sobre el modelo de 3 estaciones (%)", "MAE improvement over the 3 station model (%)"))
    ax.set_title(tr("(b) Mejora pareada de la red de 14 estaciones", "(b) Paired improvement of the 14 station network"),
                 fontsize=8.5, loc="left")

    # eje y compartido: estaciones, agregados y bandas
    yt = [yy for yy in y.values()]
    lab = []
    for (s, tipo) in y:
        if tipo == "est":
            lab.append(s.rstrip("_") + ("†" if s in trio else ""))
        else:
            lab.append(tr("Baja latitud" if s == "baja" else "Latitud media", "Low latitude" if s == "baja" else "Mid latitude"))
    axs[0].set_yticks(yt, lab, fontsize=7.6)
    axs[0].tick_params(axis="y", length=0)
    for t_ in axs[0].get_yticklabels():
        if t_.get_text() in ("Baja latitud", "Latitud media", "Low latitude", "Mid latitude"):
            t_.set_color(E.COLOR["texto"])
    axs[1].tick_params(axis="y", length=0)
    ymax = max(yt) + 0.8
    axs[0].set_ylim(ymax, -0.8)
    # separador entre bloques y rótulo de banda a la izquierda
    ysep = (y[("baja", "agr")] + y[(media[0], "est")]) / 2
    for ax in axs:
        ax.axhline(ysep, color=E.COLOR["texto2"], lw=0.8)
    for blq, (y0, y1) in {tr("|lat QD| < 20°", "|QD lat| < 20°"): (y[(baja[0], "est")], y[(baja[-1], "est")]),
                          tr(r"|lat QD| $\geq$ 20°", r"|QD lat| $\geq$ 20°"): (y[(media[0], "est")], y[(media[-1], "est")])}.items():
        axs[0].annotate("", xy=(-0.205, y0 - 0.4), xytext=(-0.205, y1 + 0.4), xycoords=("axes fraction", "data"),
                        arrowprops=dict(arrowstyle="-", color=E.COLOR["texto2"], lw=0.7))
        axs[0].text(-0.225, (y0 + y1) / 2, blq, rotation=90, ha="right", va="center", fontsize=7.6,
                    color=E.COLOR["texto2"], transform=axs[0].get_yaxis_transform())
    for ax in axs:
        E.coma(ax, eje="x")

    hdl = [Line2D([], [], marker="o", ls="", ms=ms, color=verde,
                  label=tr("TFT con 3 estaciones de entrenamiento", "TFT with 3 training stations")),
           Line2D([], [], marker="o", ls="", ms=ms, mfc="white", mec=verde,
                  label=tr("† Estación de entrenamiento del modelo de 3 estaciones", "† Training station of the 3 station model")),
           Line2D([], [], marker="s", ls="-", lw=0.9, ms=ms - 0.4, color=RED_AMPLIA,
                  label=tr("Red de 14 estaciones, IC del 95 %", "14 station network, 95 % CI")),
           Line2D([], [], marker="D", ls="", ms=ms + 0.8, color=RED_AMPLIA,
                  label=tr("Agregado de la banda", "Band aggregate"))]
    fig.legend(handles=hdl, loc="upper center", ncol=2, bbox_to_anchor=(0.55, 1.0), fontsize=7.6,
               columnspacing=1.6)
    fig.subplots_adjust(left=0.14, right=0.99, top=0.88, bottom=0.14)
    fig.text(0.01, 0.01, tr("hmF2 a 6 h, bloques de prueba de 2000 a 2023. Habilidad en MAE frente a IRI; IC del 95 % por "
                            "bootstrap de días. Cada estación la evalúa el modelo de 14 estaciones que no la vio.",
                            "hmF2 at 6 h, test blocks from 2000 to 2023. Skill in MAE over IRI; 95 % CI by day bootstrap. "
                            "Each station is evaluated by the 14 station model that did not see it."),
             ha="left", va="bottom", fontsize=6.8, color=E.COLOR["texto2"])
    R.CONTROL["fig_red_amplia"] = " | ".join(ctrl)
    return fig


ARQ = [("TFT", "TFT"), ("Transformer", "Transformer"), ("TiDE", "TiDE"), ("NHiTS", "N-HiTS")]
SIN_COORD = {"Transformer", "NHiTS"}


def _ic(s):
    lo, hi = s.strip("[]").split(",")
    return float(lo), float(hi)


def fig_arquitecturas():
    tr = E.tr
    filas = []
    for k, _ in ARQ:
        q = pd.read_csv(D.V5 / "eval" / f"{k}_v5_Helio_LST_hmF2" / "habilidad_iri.csv")
        q = q[(q.set == "test") & (q.station == "todas") & (q.actividad == "todas") & (q.regimen == "todos")]
        for g in ("Entrenamiento", "Zero-shot"):
            r = q[q.grupo == g].iloc[0]
            lo, hi = _ic(r.IC_MAE)
            filas.append(dict(arq=k, grupo=g, hab=r["habilidad_MAE_%"], lo=lo, hi=hi, mae=r.TFT_MAE, n=r.n,
                              iri=r.IRI_MAE))
    t = pd.DataFrame(filas)

    fig, axs = E.figura(alto=2.4, columnas=2, sharey=True, gridspec_kw=dict(wspace=0.1))
    h = 0.62
    ctrl = []
    for ax, (g, tit) in zip(axs, [("Entrenamiento", tr("(a) Estaciones de entrenamiento", "(a) Training stations")),
                                  ("Zero-shot", tr("(b) Zero-shot, PRUH y EGLI", "(b) Zero-shot, PRUH and EGLI"))]):
        q = t[t.grupo == g].set_index("arq")
        for i, (k, nom) in enumerate(ARQ):
            r = q.loc[k]
            c = E.COLOR["lst"] if k == "TFT" else NEUTRO[k]
            ax.barh(i, r.hab, h, color=c, ec=E.COLOR["texto2"] if k == "NHiTS" else "none", lw=0.5, zorder=2)
            ax.errorbar(r.hab, i, xerr=[[r.hab - r.lo], [r.hi - r.hab]], fmt="none", ecolor=E.COLOR["texto"],
                        elinewidth=0.8, capsize=2.0, capthick=0.8, zorder=3)
            ax.text(r.hi + 0.8, i, f"{E.num(r.hab, 1, signo=True)} % [{E.num(r.lo, 1)}; {E.num(r.hi, 1)}]   "
                    f"{E.num(r.mae, 2)} km", va="center", fontsize=6.9)
            ctrl.append(f"{g} {k}: MAE {r.mae:.2f}, hab {r.hab:.1f} [{r.lo:.1f}; {r.hi:.1f}], n {r.n}, IRI {r.iri:.2f}")
        ax.set_xlim(0, 74)
        ax.set_xticks(np.arange(0, 41, 10))
        ax.axvline(0, color=E.COLOR["texto2"], lw=0.8)
        ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); ax.grid(axis="y", visible=False)
        ax.set_xlabel(tr("Habilidad frente a IRI en MAE (%)", "Skill over IRI in MAE (%)"))
        ax.set_title(tit, fontsize=8.5, loc="left")
        E.coma(ax, eje="x")
    ax = axs[0]
    ax.set_yticks(range(len(ARQ)), [""] * len(ARQ))
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(len(ARQ) - 0.5, -0.5)
    for i, (k, nom) in enumerate(ARQ):
        ax.text(-0.29, i, nom, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=8.5,
                color=E.COLOR["texto2"])
        if k in SIN_COORD:
            ax.plot([-0.325], [i], marker="o", ms=3.4, mfc="white", mec=E.COLOR["texto2"], mew=0.9, ls="",
                    transform=ax.get_yaxis_transform(), clip_on=False)
    axs[1].tick_params(axis="y", length=0)
    fig.subplots_adjust(left=0.155, right=0.99, top=0.9, bottom=0.32)
    fig.text(0.01, 0.01, tr("hmF2 a 6 h, 3 estaciones de entrenamiento, hora local, bloques de prueba. Una semilla por "
                            "arquitectura. El Transformer y N-HiTS, marcados con un círculo, no reciben coordenadas ni\n"
                            "covariables futuras. Al lado de cada barra, la habilidad con su IC del 95 % y el MAE.",
                            "hmF2 at 6 h, 3 training stations, local time, test blocks. One seed per architecture. "
                            "The Transformer and N-HiTS, marked with a circle, receive no coordinates\nor future covariates. "
                            "Next to each bar, the skill with its 95 % CI and the MAE."),
             ha="left", va="bottom", fontsize=6.8, color=E.COLOR["texto2"], linespacing=1.4)
    R.CONTROL["fig_arquitecturas"] = " | ".join(ctrl)
    return fig


FIGURAS = {"fig_red_amplia": fig_red_amplia, "fig_arquitecturas": fig_arquitecturas}
