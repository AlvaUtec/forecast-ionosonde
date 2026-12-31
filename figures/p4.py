"""fig_forzantes_horizonte (pedido-graficos-forzantes-horizonte.md, 30-nov-2026).

Aporte de Shapley de los forzantes según el horizonte, con el modelo de 6 h y el de 24 h sobre las mismas 1 200 ventanas.
Fuente: inference/results_v5/tablas/shapley.csv, grupo_entrada = forzantes, fuente = ambas, grupo = Entrenamiento,
station = todas, actividad = todas. aporte, ic_lo e ic_hi están en km de MAE; pct_del_total solo va en el recuadro.
"""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import estilo as E
import datos as D
import resultados as R
from p2 import SLIDE, _slide

MODELOS = [("TFT_v5_Helio_hmF2_emparejado_bins4", 6, E.COLOR["helio"], "o"),
           ("TFT_v5_Helio_H96_hmF2_emparejado_bins4", 24, "#b4471b", "s")]


def _datos():
    s = D.tabla("shapley.csv")
    q = s[(s.grupo_entrada == "forzantes") & (s.fuente == "ambas") & (s.grupo == "Entrenamiento") &
          (s.station == "todas") & (s.actividad == "todas")]
    out = {}
    for corrida, H, _, _ in MODELOS:
        r = q[q.corrida == corrida].copy()
        assert (r.n_ventanas == 1200).all()
        todo = r[r.horizonte == "todos"].iloc[0]
        r = r[r.horizonte != "todos"].copy()
        r["h0"] = r.horizonte.str.split("-").str[0].astype(int)
        r = r.sort_values("h0")
        assert list(r.h0) == list(range(H)), (corrida, list(r.h0))
        r["x"] = r.h0 + 0.5
        out[H] = (r, todo)
    return out


def _dibujar(slide):
    tr = E.tr
    d = _datos()
    if slide:
        fig, ax = plt.subplots(figsize=SLIDE)
        fs, fch, lw, ms = 18, 16, 2.6, 8
    else:
        fig, ax = E.figura(alto=3.3)
        fs, fch, lw, ms = 9, 7.4, 1.4, 3.5
    ax.axvspan(9, 12, color=E.COLOR["banda"], zorder=0, lw=0)
    ax.text(10.5, 0.98, tr("máximo", "maximum"), transform=ax.get_xaxis_transform(), ha="center", va="top",
            fontsize=fch, color=E.COLOR["texto2"])
    ax.axhline(0, color=E.COLOR["texto"], lw=0.9 if slide else 0.7)
    ctrl = []
    for corrida, H, c, mk in MODELOS:
        r, todo = d[H]
        ax.fill_between(r.x, r.ic_lo, r.ic_hi, color=c, alpha=0.16, lw=0, zorder=1)
        ax.plot(r.x, r.aporte, color=c, lw=lw, marker=mk, ms=ms, zorder=3)
        mx = r.loc[r.aporte.idxmax()]; mn = r.loc[r.aporte.idxmin()]
        ctrl.append(f"{H} h todo {todo.aporte:+.3f} [{todo.ic_lo:.3f}; {todo.ic_hi:.3f}] ({todo.pct_del_total:+.3f} %); "
                    f"max {mx.horizonte} {mx.aporte:+.3f} [{mx.ic_lo:.3f}; {mx.ic_hi:.3f}] ({mx.pct_del_total:.3f} %); "
                    f"min {mn.horizonte} {mn.aporte:+.3f} [{mn.ic_lo:.3f}; {mn.ic_hi:.3f}] ({mn.pct_del_total:.3f} %); "
                    f"pct rango {r.pct_del_total.min():.3f} a {r.pct_del_total.max():.3f}")
    ax.set_xlim(0, 24); ax.set_xticks(range(0, 25, 3))
    ax.set_xlabel(tr("Horizonte del pronóstico (h)", "Forecast horizon (h)"), fontsize=fs)
    ax.set_ylabel(tr("Aporte de los forzantes (km de MAE)", "Driver contribution (km of MAE)"), fontsize=fs)
    ax.grid(axis="y", color=E.COLOR["rejilla"], lw=0.6)
    E.coma(ax, eje="y")
    # recuadro con el aporte en todo el horizonte
    lin = [tr("Aporte en todo el horizonte", "Contribution over the whole horizon")]
    for _, H, _, _ in MODELOS:
        todo = d[H][1]
        lin.append(tr(f"Modelo de {H} h: {E.num(todo.pct_del_total, 2, signo=True)} % del total, "
                      f"IC {E.num(todo.ic_lo, 2, signo=True)} a {E.num(todo.ic_hi, 2, signo=True)} km",
                      f"{H} h model: {todo.pct_del_total:+.2f} % of total, CI {todo.ic_lo:+.2f} to {todo.ic_hi:+.2f} km")
                   .replace("-", "−"))
    ax.text(0.99, 0.04, "\n".join(lin), transform=ax.transAxes, ha="right", va="bottom", fontsize=fch,
            linespacing=1.4, bbox=dict(fc="white", ec=E.COLOR["rejilla"], pad=4 if slide else 3))
    hdl = [Line2D([], [], color=c, marker=mk, ms=ms, lw=lw,
                  label=tr(f"TFT con forzantes, modelo de {H} h", f"TFT with drivers, {H} h model")) for _, H, c, mk in MODELOS]
    hdl.append(Patch(fc="#8a8984", alpha=0.3, label=tr("IC del 95 %", "95 % CI")))
    nota = tr("hmF2, estaciones de entrenamiento, bloques de prueba y 2024 a 2025, 1 200 ventanas idénticas para los dos "
              "modelos.\nAporte de Shapley de los forzantes, en km de MAE, con IC del 95 % por bootstrap de días.",
              "hmF2, training stations, test blocks and 2024 to 2025, 1 200 identical windows for both models.\n"
              "Shapley contribution of the drivers, in km of MAE, with 95 % CI by day bootstrap.")
    if slide:
        fig.legend(handles=hdl, loc="upper center", ncol=3, fontsize=fch, bbox_to_anchor=(0.5, 1.0))
        fig.subplots_adjust(left=0.1, right=0.98, top=0.88, bottom=0.2)
        fig.text(0.01, 0.01, nota, fontsize=fch, color=E.COLOR["texto2"], ha="left", va="bottom", linespacing=1.3)
    else:
        fig.legend(handles=hdl, loc="upper center", ncol=3, fontsize=7.6, bbox_to_anchor=(0.5, 1.0))
        fig.subplots_adjust(left=0.1, right=0.99, top=0.9, bottom=0.27)
        fig.text(0.01, 0.0, nota, fontsize=6.8, color=E.COLOR["texto2"], ha="left", va="bottom", linespacing=1.4)
    return fig, ctrl


def fig_forzantes_horizonte():
    fig, ctrl = _dibujar(False)
    R.CONTROL["fig_forzantes_horizonte"] = " | ".join(ctrl)
    return fig


def _slide_fh():
    fig, ctrl = _dibujar(True)
    R.CONTROL["slides/fig_forzantes_horizonte"] = " | ".join(ctrl)
    return fig


FIGURAS = {"fig_forzantes_horizonte": fig_forzantes_horizonte,
           "slides/fig_forzantes_horizonte": _slide(_slide_fh)}
