"""Figuras para la presentación nueva (pedido-graficos-presentacion.md, 30-nov-2026).

Parte A, nuevas, en diapositiva (figuras/slides/) y documento (figuras/ y figuras/en/):
  fig_ranking_metodos       diapositiva 14
  fig_desglose_importancia  diapositiva 15
  fig_atencion_pesos        diapositiva 17
Parte B, versiones de diapositiva de figuras existentes (solo figuras/slides/):
  fig_mae_estaciones (9), fig_pronostico_ejemplo_a (5), fig_pronostico_ejemplo_b (10, media pantalla),
  fig_desfase_artificial (10, media pantalla), fig_cobertura_tormenta (16), fig_particion (7)
Parte C: fig_forzantes_series (4)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

import estilo as E
import datos as D
import resultados as R
from p2 import SLIDE, _slide, _tramo, MESES

MEDIA = (6.667, 7.5)                          # media pantalla, 2000 x 2250 px a 300 dpi
INF = D.INF
CAUS = INF / "results/causality_v5_test/hmF2/causalidad.parquet"
ATN = D.V5 / "atencion/TFT_v5_Helio_hmF2/importancia.parquet"
GC = R.GRUPO_COLOR
GRIS_EFECTO = "#52514e"
SECUENCIA = ["#0d3b7a", "#1c5cab", "#4a8fdc", "#9cc3ef", "#dbe9fa"]   # puesto 1 a 5, de oscuro a claro
NA_C = "#ecebe6"


def _fs(slide):
    return dict(base=18, chico=16, celda=22, sub=16) if slide else dict(base=9, chico=7.4, celda=9.5, sub=7)


def _fig(slide, alto_doc, ancho=None, **kw):
    if slide:
        return plt.subplots(figsize=ancho or SLIDE, **kw)
    return E.figura(alto=alto_doc, **kw)


# ================================================================== datos de la parte A
def _shapley(station="todas", actividad="todas"):
    s = D.tabla("shapley.csv")
    q = s[(s.corrida == "TFT_v5_Helio_hmF2") & (s.fuente == "bloques") & (s.horizonte == "todos") &
          (s.grupo == "Entrenamiento") & (s.station == station) & (s.actividad == actividad)]
    assert len(q) == 5, (station, actividad, len(q))
    return q.set_index("grupo_entrada").pct_del_total


def _reent():
    r = D.tabla("descomposicion_reentrenamiento.csv")
    r = r[(r.target == "hmF2") & (r.modelo == "LightGBM") & (r.set == "test") & (r.station == "todas") &
          (r.regimen == "todos")]
    return r.set_index(["variante", "grupo"])


def _causalidad():
    c = pd.read_parquet(CAUS)
    c["ve"] = 100 * (1 - np.exp(-2 * c.te_nats))
    c["sig"] = (c.granger_q < 0.05) | (c.te_q < 0.05)
    return c


def _atencion_var():
    a = pd.read_parquet(ATN, columns=["station", "fuente", "tipo", "variable", "importancia"])
    e = a[(a.fuente == "bloques") & (a.tipo == "encoder")]
    m = e.importancia.astype("float64").groupby(e.variable).mean()
    return 100 * m / m.sum()


GRUPOS_ATN = {"historia": ["hmF2"], "otros_iono": ["foF2", "hF2", "yF2"],
              "geografia": ["hour_sin", "hour_cos", "dayofyear_sin", "dayofyear_cos"],
              "forzantes": ["Kp_prev", "Dst_prev", "F107P_prev", "SN_prev"],
              "banderas": ["m_hmF2", "m_foF2", "m_hF2", "m_yF2"]}
FILAS = ["historia", "otros_iono", "geografia", "forzantes", "banderas"]


def _ranking_datos():
    """Devuelve, por columna, {grupo: (valor, texto principal, texto secundario)} y el control."""
    tr = E.tr
    sh = _shapley()
    re_ = _reent()
    ca = _causalidad()
    at = _atencion_var()
    col = {}
    col["shap"] = {g: (sh[g], f"{E.num(sh[g], 1)} %", "") for g in FILAS}
    cp = lambda v: re_.loc[(v, "Entrenamiento"), "cambio_pct"]
    est = cp("sin_estaticas") + cp("sin_calendario")
    col["reent"] = {"historia": (cp("solo_climatologia"), f"{E.num(cp('solo_climatologia'), 1, signo=True)} %",
                                 tr("sin historia ni\notros parámetros", "without history or\nother parameters")),
                    "otros_iono": (cp("sin_otros_iono"), f"{E.num(cp('sin_otros_iono'), 1, signo=True)} %", ""),
                    "geografia": (est, f"{E.num(est, 1, signo=True)} %", ""),
                    "forzantes": (cp("sin_forzantes"), f"{E.num(cp('sin_forzantes'), 1, signo=True)} %", "")}
    caus = {}
    for g, drv in [("otros_iono", ["foF2", "hF2", "yF2"]), ("forzantes", ["Kp_prev", "F107P_prev", "Dst_prev", "SN_prev"])]:
        mx = ca[ca.driver.isin(drv)].groupby("station").ve.max()
        caus[g] = (mx.median(), f"{E.num(mx.median(), 1)} %",
                   tr(f"{E.num(mx.min(), 1)} a {E.num(mx.max(), 1)}", f"{mx.min():.1f} to {mx.max():.1f}"))
    col["caus"] = caus
    col["atn"] = {g: (at[v].sum(), f"{E.num(at[v].sum(), 1)} %",
                      tr("solo calendario", "calendar only") if g == "geografia" else "") for g, v in GRUPOS_ATN.items()}
    por_drv = ca.groupby("driver").agg(med=("ve", "median"), sig=("sig", "sum"))
    ctrl = [f"shapley {g} {sh[g]:.2f}" for g in FILAS]
    ctrl += [f"reent {g} {v[0]:.3f}" for g, v in col["reent"].items()]
    ctrl += [f"caus {g} mediana del max {v[0]:.3f} ({v[2]})" for g, v in caus.items()]
    ctrl += [f"caus {d} mediana {r.med:.3f}, sig {int(r.sig)}/5" for d, r in por_drv.iterrows()]
    ctrl += [f"atn {g} {v[0]:.2f}" for g, v in col["atn"].items()]
    return col, ctrl


# ================================================================== 1. ranking de métodos
def _ranking_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    col, ctrl = _ranking_datos()
    cols = [("shap", tr("Ablación por Shapley", "Shapley ablation"), tr("qué usa el modelo", "what the model uses")),
            ("reent", tr("Reentrenamiento", "Retraining"), tr("qué información hace falta", "what information is needed")),
            ("caus", tr("Causalidad", "Causality"), tr("qué hay en los datos", "what is in the data")),
            ("atn", tr("Pesos de atención", "Attention weights"), tr("qué dice el modelo que mira", "what the model says it looks at"))]
    nom = {"historia": tr("Historia propia", "Own history"), "otros_iono": tr("Otros parámetros", "Other parameters"),
           "geografia": tr("Estación, coordenadas\ny calendario", "Station, coordinates\nand calendar"),
           "forzantes": tr("Forzantes", "Drivers"), "banderas": tr("Banderas de relleno", "Fill flags")}
    fig, ax = _fig(slide, 3.9)
    W, H = 1.0, 1.0
    for j, (k, titulo, preg) in enumerate(cols):
        d = col[k]
        orden = sorted(d, key=lambda g: -d[g][0])
        for i, g in enumerate(FILAS):
            x, y = j * W, i * H
            if g in d:
                pos = orden.index(g)
                c = SECUENCIA[pos]
                ax.add_patch(Rectangle((x + 0.02, y + 0.03), W - 0.04, H - 0.06, fc=c, ec="none"))
                tc = "white" if pos <= 1 else E.COLOR["texto"]
                sub = d[g][2]
                ax.text(x + W / 2, y + (0.42 if sub else 0.5), d[g][1], ha="center", va="center", fontsize=f["celda"],
                        color=tc, fontweight="bold")
                if sub:
                    ax.text(x + W / 2, y + 0.76, sub, ha="center", va="center", fontsize=f["sub"], color=tc,
                            linespacing=1.1)
                ax.text(x + 0.07, y + 0.13, f"{pos + 1}", ha="left", va="center", fontsize=f["sub"], color=tc)
            else:
                ax.add_patch(Rectangle((x + 0.02, y + 0.03), W - 0.04, H - 0.06, fc=NA_C, ec="none"))
                ax.text(x + W / 2, y + 0.5, tr("no aplica", "not applicable"), ha="center", va="center",
                        fontsize=f["sub"], color=E.COLOR["texto2"], style="italic")
        if slide and len(preg) > 18:
            pal = preg.split(" "); mitad = len(pal) // 2
            preg = " ".join(pal[:mitad]) + "\n" + " ".join(pal[mitad:])
        ax.text(j * W + W / 2, -0.55 if slide else -0.42, titulo, ha="center", va="bottom", fontsize=f["base"],
                fontweight="bold")
        ax.text(j * W + W / 2, -0.08, f"«{preg}»" if E.lang() == "es" else f"“{preg}”", ha="center", va="bottom",
                fontsize=f["sub"], color=E.COLOR["texto2"], style="italic", linespacing=1.1)
    for i, g in enumerate(FILAS):
        ax.text(-0.04, i * H + 0.5, nom[g], ha="right", va="center", fontsize=f["base"] if slide else 8.3, linespacing=1.1)
    ax.set_xlim(-0.02, 4 * W); ax.set_ylim(5 * H, -0.6 if slide else -0.5)
    ax.axis("off")
    nota = tr("hmF2, TFT con hora universal, estaciones de entrenamiento, bloques de prueba; la atención promedia las 5 "
              "estaciones evaluadas.\nColor y número de la esquina: posición dentro de cada columna. Causalidad: varianza "
              "explicada, mediana de 5 estaciones y rango.",
              "hmF2, TFT with universal time, training stations, test blocks; attention averages the 5 evaluated "
              "stations.\nColour and corner number: rank within each column. Causality: explained variance, median of "
              "5 stations and range.")
    if slide:
        fig.subplots_adjust(left=0.2, right=0.99, top=0.88, bottom=0.12)
        fig.text(0.01, 0.01, nota, fontsize=f["chico"], color=E.COLOR["texto2"], ha="left", va="bottom")
    else:
        fig.subplots_adjust(left=0.18, right=0.995, top=0.9, bottom=0.12)
        fig.text(0.01, 0.0, nota, fontsize=6.6, color=E.COLOR["texto2"], ha="left", va="bottom", linespacing=1.4)
    return fig, ctrl


def fig_ranking_metodos():
    fig, ctrl = _ranking_dibujar(False)
    R.CONTROL["fig_ranking_metodos"] = " | ".join(ctrl)
    return fig


# ================================================================== 2. desglose de la importancia
VARIANTES = [("sin_medias_72h", ("Sin medias de 7 a 72 h", "Without 7 to 72 h means")),
             ("sin_rezagos_6h", ("Sin rezagos de 6 h", "Without 6 h lags")),
             ("sin_otros_iono", ("Sin otros parámetros", "Without other parameters")),
             ("sin_forzantes", ("Sin forzantes", "Without drivers")),
             ("sin_estaticas", ("Sin coordenadas", "Without coordinates")),
             ("sin_calendario", ("Sin calendario", "Without calendar"))]


def _desglose_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    if slide:
        fig, (a, b) = plt.subplots(1, 2, figsize=SLIDE, gridspec_kw=dict(width_ratios=[1, 1], wspace=0.85))
    else:
        fig, (a, b) = E.figura(alto=3.4, columnas=2, gridspec_kw=dict(width_ratios=[1, 1], wspace=0.8))
    filas = [("todas", "baja", tr("Actividad baja", "Low activity")), ("todas", "moderada", tr("Actividad moderada", "Moderate activity")),
             ("todas", "alta", tr("Actividad alta", "High activity")), ("MILL", "todas", "Millstone Hill"),
             ("GRAH", "todas", "Grahamstown"), ("JICA", "todas", "Jicamarca")]
    ctrl = []
    for i, (st, act, nom) in enumerate(filas):
        y = i + (0.45 if i >= 3 else 0)
        v = _shapley(st, act)
        izq = 0.0
        for g in R.ORDEN_G:
            w = max(v[g], 0.0)                   # aportes negativos (todos de menos de 1,2 %) no se apilan
            a.barh(y, w, left=izq, height=0.72, color=GC[g], ec="white", lw=0.6)
            if g in ("geografia", "historia") and w > 7:
                a.text(izq + w / 2, y, E.num(v[g], 1), ha="center", va="center", fontsize=f["chico"] if slide else 7.4,
                       color="white" if g == "historia" else E.COLOR["texto"])
            izq += w
        ctrl.append(f"{st}/{act}: historia {v['historia']:.2f}, geografia {v['geografia']:.2f}, otros {v['otros_iono']:.2f}, "
                    f"forz {v['forzantes']:.2f}, band {v['banderas']:.2f}")
    yt = [i + (0.45 if i >= 3 else 0) for i in range(6)]
    a.set_yticks(yt, [x[2] for x in filas], fontsize=f["chico"] if slide else 8)
    a.tick_params(axis="y", length=0)
    a.set_ylim(max(yt) + 0.6, -0.6); a.set_xlim(0, 100)
    a.set_xlabel(tr("Parte del aporte total (%)", "Share of total contribution (%)"), fontsize=f["base"] if slide else 9)
    a.grid(axis="x", color=E.COLOR["rejilla"], lw=0.5); a.grid(axis="y", visible=False)
    a.set_title(tr("(a) Ablación por Shapley, por condición", "(a) Shapley ablation, by condition"),
                fontsize=f["base"] if slide else 8.5, loc="left")
    hg = [Patch(fc=GC[g], label=R._grupo_txt(g)) for g in R.ORDEN_G]
    # (b) reentrenamiento, dentro de estación frente a estaciones nuevas
    re_ = _reent()
    h = 0.36
    cols = [("Entrenamiento", "#8a8984", tr("Dentro de estación", "Within station")),
            ("Zero-shot", E.COLOR["lgbm"], tr("Estaciones nuevas", "New stations"))]
    for i, (v, (es, en)) in enumerate(VARIANTES):
        for k, (g, c, _) in enumerate(cols):
            r = re_.loc[(v, g)]
            y = i + (k - 0.5) * h
            b.barh(y, r.cambio_pct, h * 0.92, color=c, zorder=2)
            b.errorbar(r.cambio_pct, y, xerr=[[r.cambio_pct - r.cambio_lo], [r.cambio_hi - r.cambio_pct]], fmt="none",
                       ecolor=E.COLOR["texto"], elinewidth=0.9 if slide else 0.7, capsize=0, zorder=3)
            x_t = max(r.cambio_pct, r.cambio_hi, 0) + 1.0
            b.text(x_t, y, E.num(r.cambio_pct, 1 if abs(r.cambio_pct) >= 0.1 else 2, signo=True),
                   va="center", fontsize=f["sub"] if slide else 6.8)
            ctrl.append(f"{v} {g} {r.cambio_pct:.3f} [{r.cambio_lo:.3f}; {r.cambio_hi:.3f}]")
    b.set_yticks(range(len(VARIANTES)), [tr(es, en) for _, (es, en) in VARIANTES], fontsize=f["chico"] if slide else 8)
    b.tick_params(axis="y", length=0)
    b.set_ylim(len(VARIANTES) - 0.4, -0.6); b.set_xlim(-6, 62)
    b.axvline(0, color=E.COLOR["texto"], lw=0.8)
    b.grid(axis="x", color=E.COLOR["rejilla"], lw=0.5); b.grid(axis="y", visible=False)
    b.set_xlabel(tr("Cambio del MAE al reentrenar (%)", "MAE change on retraining (%)"),
                 fontsize=f["base"] if slide else 9)
    b.set_title(tr("(b) LightGBM sin cada grupo", "(b) LightGBM without each group"),
                fontsize=f["base"] if slide else 8.5, loc="left")
    hb = [Patch(fc=c, label=lab) for _, c, lab in cols]
    E.coma(a, b, eje="x")
    nota = tr("En estaciones nuevas, quitar las medias de 7 a 72 h sube el error un 51 %; quitar coordenadas o calendario lo baja.",
              "At new stations, removing the 7 to 72 h means raises the error by 51 %; removing coordinates or calendar lowers it.")
    if slide:
        a.legend(handles=hg, loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=3, fontsize=f["sub"],
                 columnspacing=0.8, handlelength=1.0)
        b.legend(handles=hb, loc="upper center", bbox_to_anchor=(0.4, -0.17), ncol=1, fontsize=f["sub"], handlelength=1.0)
        fig.subplots_adjust(left=0.19, right=0.97, top=0.93, bottom=0.3)
        fig.text(0.01, 0.01, nota, fontsize=f["chico"], color=E.COLOR["texto2"], ha="left", va="bottom")
    else:
        a.legend(handles=hg, loc="upper center", bbox_to_anchor=(0.4, -0.2), ncol=3, fontsize=7, columnspacing=0.8,
                 handlelength=1.0)
        b.legend(handles=hb, loc="upper center", bbox_to_anchor=(0.4, -0.2), ncol=1, fontsize=7, handlelength=1.0)
        fig.subplots_adjust(left=0.19, right=0.98, top=0.92, bottom=0.33)
        fig.text(0.01, 0.0, nota, fontsize=6.8, color=E.COLOR["texto2"], ha="left", va="bottom")
    return fig, ctrl


def fig_desglose_importancia():
    fig, ctrl = _desglose_dibujar(False)
    R.CONTROL["fig_desglose_importancia"] = " | ".join(ctrl)
    return fig


# ================================================================== 3. atención: cuándo sí, qué no
def _atencion_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    if slide:
        fig, (a, b) = plt.subplots(1, 2, figsize=SLIDE, gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.32))
    else:
        fig, (a, b) = E.figura(alto=3.2, columnas=2, gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.42))
    p = pd.read_csv(D.V5 / "atencion_rezago/perfiles.csv")
    p = p[(p.modelo == "TFT_v5_Helio_hmF2") & (p.station == "MILL") & (p.target == "hmF2")].sort_values("rezago_h")
    cr = pd.read_csv(D.V5 / "atencion_rezago/correlaciones.csv")
    rho = cr[(cr.modelo == "TFT_v5_Helio_hmF2") & (cr.station == "MILL") & (cr.target == "hmF2") &
             (cr.cabeza.astype(str) == "media") & (cr.perfil_datos == "acf")]
    assert len(rho) == 1
    rho, pb = float(rho.spearman.iloc[0]), float(rho.p_bloques.iloc[0])
    att = p.att_media / p.att_media.max()
    acf = p.acf / p.acf.max()
    lw = 2.4 if slide else 1.3
    a.plot(p.rezago_h, acf, color=GRIS_EFECTO, lw=lw * 0.8, label=tr("Autocorrelación de los datos", "Data autocorrelation"))
    a.plot(p.rezago_h, att, color=E.COLOR["helio"], lw=lw, label=tr("Atención media del modelo", "Mean model attention"))
    a.set_xlim(0, 72); a.set_xticks(range(0, 73, 12))
    a.set_xlabel(tr("Rezago (h)", "Lag (h)"), fontsize=f["base"] if slide else 9)
    a.set_ylabel(tr("Relativo a su máximo", "Relative to its maximum"), fontsize=f["base"] if slide else 9)
    a.set_title(tr("(a) Cuándo mira: Millstone Hill, hmF2", "(a) When it looks: Millstone Hill, hmF2"),
                fontsize=f["base"] if slide else 8.5, loc="left")
    a.text(0.97, 0.97, tr(f"Spearman {E.num(rho, 2)}", f"Spearman {rho:.2f}"), transform=a.transAxes, ha="right",
           va="top", fontsize=f["chico"] if slide else 7.6, bbox=dict(fc="white", ec=E.COLOR["rejilla"], pad=3))
    a.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17 if slide else -0.2), ncol=1, fontsize=f["sub"] if slide else 7.2)
    E.coma(a, eje="y")
    # (b) peso de atención frente a efecto real
    at = _atencion_var()
    v = D.tabla("shapley_por_variable.csv")
    v = v[(v.corrida == "TFT_v5_Helio_hmF2") & (v.fuente == "bloques") & (v.grupo == "Entrenamiento") &
          (v.station == "todas") & (v.actividad == "todas")].set_index("variable").delta_MAE_pct
    nombres = {"hmF2": tr("Historia", "History"), "foF2": "foF2", "yF2": "yF2", "Kp_prev": "Kp",
               "F107P_prev": "F10.7P", "Dst_prev": "Dst", "SN_prev": tr("Manchas", "Sunspots")}
    efecto_key = {"hmF2": "historia"}
    h = 0.38
    ctrl = [f"MILL rho media acf {rho:.3f} (p {pb:.4f}); picos atencion en " +
            ", ".join(f"{p.rezago_h.iloc[int(np.argmax(att.values * ((p.rezago_h > lo) & (p.rezago_h <= hi)).values))]:.2f} h"
                      for lo, hi in [(12, 36), (36, 60), (60, 72)])
            + "; picos acf en " +
            ", ".join(f"{p.rezago_h.iloc[int(np.argmax(acf.values * ((p.rezago_h > lo) & (p.rezago_h <= hi)).values))]:.2f} h"
                      for lo, hi in [(12, 36), (36, 60), (60, 72)])]
    for i, var in enumerate(nombres):
        w = at[var]; e = v[efecto_key.get(var, var)]
        b.barh(i - h / 2, w, h * 0.92, color=E.COLOR["helio"])
        b.barh(i + h / 2, e, h * 0.92, color=GRIS_EFECTO)
        for val, dy in [(w, -h / 2), (e, h / 2)]:
            dd = 2 if round(abs(val), 1) == 0 and val != 0 else 1
            b.text(max(val, 0) + 0.4, i + dy, E.num(val, dd, signo=val < 0), va="center", fontsize=f["sub"] if slide else 6.8)
        ctrl.append(f"{var}: atencion {w:.2f}, efecto {e:.3f}")
    b.set_yticks(range(len(nombres)), list(nombres.values()), fontsize=f["chico"] if slide else 8)
    b.tick_params(axis="y", length=0)
    b.set_ylim(len(nombres) - 0.45, -0.55); b.set_xlim(-1, 28)
    b.axvline(0, color=E.COLOR["texto"], lw=0.8)
    b.grid(axis="x", color=E.COLOR["rejilla"], lw=0.5); b.grid(axis="y", visible=False)
    b.set_xlabel("%", fontsize=f["base"] if slide else 9)
    b.set_title(tr("(b) Qué mira, frente a lo que usa", "(b) What it looks at, against what it uses"),
                fontsize=f["base"] if slide else 8.5, loc="left")
    b.legend(handles=[Patch(fc=E.COLOR["helio"], label=tr("Peso de atención", "Attention weight")),
                      Patch(fc=GRIS_EFECTO, label=tr("Aumento del MAE al barajarla", "MAE increase when shuffled"))],
             loc="upper center", bbox_to_anchor=(0.45, -0.17 if slide else -0.2), ncol=1, fontsize=f["sub"] if slide else 7.2)
    E.coma(b, eje="x")
    if slide:
        fig.subplots_adjust(left=0.07, right=0.98, top=0.93, bottom=0.3)
    else:
        fig.subplots_adjust(left=0.08, right=0.99, top=0.91, bottom=0.36)
    return fig, ctrl


def fig_atencion_pesos():
    fig, ctrl = _atencion_dibujar(False)
    R.CONTROL["fig_atencion_pesos"] = " | ".join(ctrl)
    return fig


# ================================================================== parte B
def _mae_estaciones_slide():
    tr = E.tr
    f = _fs(True)
    lb = D.tabla("lineas_base.csv")
    fig, axs = plt.subplots(1, 3, figsize=SLIDE, gridspec_kw=dict(wspace=0.3))
    ser = [("helio", tr("TFT, hora UT", "TFT, UT clock")), ("lgbm", "LightGBM"),
           ("pers_diurna", tr("Persistencia diurna", "Diurnal persistence")), ("climatologia", tr("Climatología", "Climatology")),
           ("iri", "IRI")]
    ctrl = []
    for ax, t in zip(axs, ["hmF2", "hF2", "foF2"]):
        q = lb[(lb.set == "test") & (lb.target == t) & (lb.station == "todas") & (lb.grupo == "Entrenamiento") &
               (lb.modelo == f"TFT_v5_Helio_{t}")].set_index("metodo").MAE
        ml = pd.read_csv(D.V5 / f"baselines_ml/{t}_helio/metricas.csv")
        ml = ml[(ml.set == "test") & (ml.ambito == "Entrenamiento")].set_index("metodo").MAE
        val = {"helio": q["TFT"], "lgbm": ml["LightGBM"], "pers_diurna": q["PersDiurna"], "climatologia": q["Clim"],
               "iri": q.get("IRI", np.nan)}
        dd = 2 if t == "foF2" else 1
        for i, (k, _) in enumerate(ser):
            v = val[k]
            if np.isnan(v):
                ax.text(i, 0.02, tr("no\nestima", "not\nprovided"), transform=ax.get_xaxis_transform(), ha="center",
                        va="bottom", fontsize=f["sub"], color=E.COLOR["texto2"], style="italic")
                continue
            kw = dict(hatch="////", edgecolor="#a3a29b", linewidth=0) if k == "climatologia" else {}
            ax.bar(i, v, 0.75, color=E.COLOR[k], **kw)
            ax.text(i, v, E.num(v, dd), ha="center", va="bottom", fontsize=f["sub"])
        ax.set_xticks([]); ax.set_xlim(-0.6, 4.6); ax.set_title(E.NOMBRE[t], fontsize=f["base"])
        ax.set_ylabel(E.eje_y(t), fontsize=f["chico"])
        ax.set_ylim(0, max(v for v in val.values() if not np.isnan(v)) * 1.15)
        E.coma(ax, eje="y")
        ctrl.append(f"{t}: " + ", ".join(f"{k} {val[k]:.3f}" for k, _ in ser))
    h = [Patch(fc=E.COLOR[k], hatch="////" if k == "climatologia" else None, ec="#a3a29b" if k == "climatologia" else "none",
               label=lab) for k, lab in ser]
    fig.legend(handles=h, loc="lower center", ncol=5, fontsize=f["chico"], bbox_to_anchor=(0.5, 0.01), handlelength=1.2,
               columnspacing=1.2)
    fig.text(0.5, 0.11, tr("Estaciones de entrenamiento, bloques de prueba, MAE a 6 h",
                           "Training stations, test blocks, 6 h MAE"), ha="center", fontsize=f["chico"], color=E.COLOR["texto2"])
    fig.subplots_adjust(left=0.07, right=0.99, top=0.92, bottom=0.2)
    R.CONTROL["slides/fig_mae_estaciones"] = " | ".join(ctrl)
    return fig


def _pronostico_slide(variante):
    tr = E.tr
    f = _fs(True)
    T = _tramo()
    d, sel = T["tramo"], T["sel"]
    media = variante == "b"
    fig, ax = plt.subplots(figsize=MEDIA if media else SLIDE)
    lw = 2.6
    for o in T["origenes"]:
        ax.axvline(o, color=E.COLOR["rejilla"], lw=0.9, zorder=0)
    for o, q in d.groupby("origin"):
        if variante == "a":
            ax.fill_between(q.time, q.q10, q.q90, color=E.COLOR["lst"], alpha=0.18, lw=0, zorder=1)
            ax.plot(q.time, q.IRI, color=E.COLOR["iri"], lw=lw * 0.7, ls=":", zorder=2)
        else:
            ax.plot(q.time, q.q50_ut, color=E.COLOR["helio"], lw=lw, zorder=2)
        ax.plot(q.time, q.q50, color=E.COLOR["lst"], lw=lw, zorder=3)
    ob = d[d.obs]
    ax.plot(ob.time, ob.y, "o", ms=3.6, color=E.COLOR["obs"], zorder=4)
    ax.set_ylabel("hmF2 (km)", fontsize=f["base"])
    t0 = T["origenes"][0]
    mes = MESES[E.lang()][t0.month - 1]
    ax.set_xlabel(tr(f"Hora UT, {mes} de {t0.year}", f"UT, {mes} {t0.year}"), fontsize=f["base"])
    ax.xaxis.set_major_locator(mdates.HourLocator(byhour=[0]) if media else mdates.HourLocator(byhour=[0, 12]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m" if media else "%d, %H:%M"))
    ax.set_xlim(d.time.min() - pd.Timedelta(minutes=15), d.time.max())
    ax.grid(axis="y", color=E.COLOR["rejilla"], lw=0.6)
    E.coma(ax, eje="y")
    hdl = [Line2D([], [], marker="o", ls="", ms=7, color=E.COLOR["obs"], label=tr("Observado", "Observed")),
           Line2D([], [], color=E.COLOR["lst"], lw=lw, label=tr("TFT, hora local", "TFT, local time"))]
    if variante == "a":
        hdl += [Patch(fc=E.COLOR["lst"], alpha=0.18, label=tr("Intervalo del 80 %", "80 % interval")),
                Line2D([], [], color=E.COLOR["iri"], lw=lw * 0.7, ls=":", label="IRI")]
        fig.legend(handles=hdl, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0), fontsize=f["chico"])
        fig.subplots_adjust(left=0.08, right=0.98, top=0.88, bottom=0.14)
    else:
        hdl.insert(1, Line2D([], [], color=E.COLOR["helio"], lw=lw, label=tr("TFT, hora UT", "TFT, UT clock")))
        fig.legend(handles=hdl, loc="upper center", ncol=1, bbox_to_anchor=(0.55, 1.0), fontsize=f["chico"])
        fig.subplots_adjust(left=0.17, right=0.96, top=0.84, bottom=0.12)
    R.CONTROL[f"slides/fig_pronostico_ejemplo_{variante}"] = (
        f"tramo {T['origenes'][0]} a {T['origenes'][-1]}; MAE hora local {sel.L:.3f}, UT {sel.U:.3f}, IRI {sel.I:.3f}")
    return fig


def _desfase_slide():
    tr = E.tr
    f = _fs(True)
    d = D.tabla("desfase_artificial.csv")
    q = d[(d.fuente == "ambas") & (d.target == "hmF2") & (d.ambito == "Entrenamiento")]
    est = {"UT": ("helio", "o", "-"), "SZA": ("sza", "s", "-."), "LST": ("lst", "D", "-")}
    nom = {"UT": tr("Hora UT", "UT clock"), "SZA": tr("Ángulo cenital", "Zenith angle"), "LST": tr("Hora local", "Local time")}
    fig, ax = plt.subplots(figsize=MEDIA)
    ctrl = []
    for reloj in ["UT", "LST"]:
        s = q[q.reloj == reloj].sort_values("k_h")
        k, mk, ls = est[reloj]
        ax.fill_between(s.k_h, s.degradacion_lo, s.degradacion_hi, color=E.COLOR[k], alpha=0.18, lw=0)
        ax.plot(s.k_h, s.degradacion_pct, ls=ls, marker=mk, ms=7, color=E.COLOR[k], lw=2.6, label=nom[reloj])
        vv = s.set_index("k_h").degradacion_pct
        ctrl.append(f"{reloj}: " + ", ".join(f"{int(kk):+d} h {vv[kk]:+.1f}" for kk in (-3, 3, 6)))
    ax.axhline(0, color=E.COLOR["texto"], lw=1.0)
    ax.set_xticks(range(-6, 7, 3)); ax.set_xlim(-6.4, 6.4)
    ax.set_xlabel(tr("Desfase del reloj (h)", "Clock shift (h)"), fontsize=f["base"])
    ax.set_ylabel(tr("Aumento del MAE de hmF2 (%)", "hmF2 MAE increase (%)"), fontsize=f["base"])
    E.coma(ax, eje="y")
    ax.legend(loc="upper center", fontsize=f["chico"], bbox_to_anchor=(0.5, 1.22), ncol=1, frameon=False)
    fig.subplots_adjust(left=0.2, right=0.96, top=0.8, bottom=0.12)
    R.CONTROL["slides/fig_desfase_artificial"] = " | ".join(ctrl)
    return fig


def _cobertura_slide():
    tr = E.tr
    f = _fs(True)
    p = D.tabla("pareado.csv")
    p = p[(p.grupo == "Entrenamiento") & (p.set == "test") & (p.regimen == "tormenta")]
    if "station" in p.columns:
        p = p[p.station == "todas"]
    comps = ["Helio vs Base", "Helio vs Base (semilla 43)", "Helio vs Base (semilla 44)"]
    fig, ax = plt.subplots(figsize=SLIDE)
    w = 0.36
    ctrl = []
    for j, t in enumerate(["hmF2", "hF2", "foF2"]):
        q = p[(p.target == t) & p.comparacion.isin(comps)]
        assert len(q) == 3
        for k, (col, c, hatch) in enumerate([("mejora_interval_score_%", E.COLOR["helio"], None),
                                             ("mejora_MAE_%", "#f4b393", None)]):
            vals = q[col].values
            x = j + (k - 0.5) * w
            ax.bar(x, vals.mean(), w * 0.9, color=c, zorder=2)
            ax.plot([x, x], [vals.min(), vals.max()], color=E.COLOR["texto"], lw=2.0, zorder=3)
            ax.plot([x] * 3, vals, "o", ms=8, mfc="white", mec=E.COLOR["texto"], mew=1.2, zorder=4)
            ax.text(x, vals.max() + 0.5, tr(f"{E.num(vals.min(), 1)} a {E.num(vals.max(), 1)}",
                                            f"{vals.min():.1f} to {vals.max():.1f}"),
                    ha="center", va="bottom", fontsize=f["sub"])
            ctrl.append(f"{t} {col}: " + ", ".join(f"{x_:+.2f}" for x_ in vals) + f" (media {vals.mean():.2f})")
    ax.axhline(0, color=E.COLOR["texto"], lw=1.0)
    ax.set_xticks(range(3), [E.NOMBRE[t] for t in ["hmF2", "hF2", "foF2"]], fontsize=f["base"])
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel(tr("Mejora al agregar los forzantes,\nen tormenta (%)", "Improvement from adding the drivers,\nduring storms (%)"),
                  fontsize=f["base"])
    ax.set_ylim(0, 19.5)
    ax.grid(axis="y", color=E.COLOR["rejilla"], lw=0.6)
    E.coma(ax, eje="y")
    h = [Patch(fc=E.COLOR["helio"], label=tr("Intervalo del 80 %, puntaje de intervalo", "80 % interval, interval score")),
         Patch(fc="#f4b393", label=tr("Mediana, MAE", "Median, MAE")),
         Line2D([], [], marker="o", ls="-", color=E.COLOR["texto"], mfc="white", ms=8,
                label=tr("Las tres semillas y su rango", "The three seeds and their range"))]
    fig.legend(handles=h, loc="upper center", ncol=3, fontsize=f["chico"], bbox_to_anchor=(0.5, 1.0))
    fig.text(0.5, 0.01, tr("Estaciones de entrenamiento, bloques de prueba, tormenta: Kp de 5 o más. La barra es la media "
                           "de las tres semillas.", "Training stations, test blocks, storm: Kp of 5 or more. The bar is "
                           "the mean of the three seeds."), ha="center", va="bottom", fontsize=f["chico"], color=E.COLOR["texto2"])
    fig.subplots_adjust(left=0.12, right=0.98, top=0.88, bottom=0.13)
    R.CONTROL["slides/fig_cobertura_tormenta"] = " | ".join(ctrl)
    return fig


def _particion_slide():
    tr = E.tr
    f = _fs(True)
    bl = D.leer("particion_bloques.csv", parse_dates=["inicio", "fin"])
    fd = D.leer("f107p_diario.csv", parse_dates=["date"])
    fig = plt.figure(figsize=SLIDE)
    gs = fig.add_gridspec(2, 1, height_ratios=[0.55, 2.2], hspace=0.08)
    a0 = fig.add_subplot(gs[0]); a1 = fig.add_subplot(gs[1], sharex=a0)
    fin = pd.Timestamp("2025-12-31")
    for _, r in bl.iterrows():
        a0.add_patch(Rectangle((mdates.date2num(r.inicio), 0), mdates.date2num(r.fin) - mdates.date2num(r.inicio), 1,
                               fc=E.COLOR[r.split], ec="white", lw=0.8))
    fu0 = mdates.date2num(pd.Timestamp("2024-01-01"))
    a0.add_patch(Rectangle((fu0, 0), mdates.date2num(fin) - fu0, 1, fc=E.COLOR["test_futuro"], ec="white", lw=0.8))
    a0.set_ylim(0, 1); a0.set_yticks([]); a0.grid(False)
    for s_ in ("left", "bottom"):
        a0.spines[s_].set_visible(False)
    a0.tick_params(axis="x", labelbottom=False, length=0)
    a0.set_ylabel(tr("Bloques\nde 81 días", "81 day\nblocks"), fontsize=f["chico"], rotation=0, ha="right", va="center")
    a1.plot(fd.date, fd["F10.7P_c"], color=E.COLOR["climatologia"], lw=1.0)
    for _, r in bl.iterrows():
        a1.plot([r.inicio, r.fin], [r.f107p_media] * 2, color=E.COLOR[r.split], lw=4.0, solid_capstyle="butt")
    a1.set_ylabel(tr("Flujo solar F10.7P (sfu)", "Solar flux F10.7P (sfu)"), fontsize=f["base"])
    a1.set_xlim(pd.Timestamp("2000-01-01"), fin)
    a1.xaxis.set_major_locator(mdates.YearLocator(5)); a1.xaxis.set_minor_locator(mdates.YearLocator(1))
    a1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    h = [Patch(fc=E.COLOR[k], label=E.t(k)) for k in ("train", "val", "test", "test_futuro")]
    h.append(Line2D([], [], color=E.COLOR["climatologia"], lw=1.5, label=tr("F10.7P diario", "Daily F10.7P")))
    fig.legend(handles=h, loc="upper center", ncol=5, fontsize=f["chico"], bbox_to_anchor=(0.5, 1.0), handlelength=1.2,
               columnspacing=1.0)
    fig.subplots_adjust(left=0.13, right=0.98, top=0.88, bottom=0.08)
    n = bl.split.value_counts(normalize=True)
    R.CONTROL["slides/fig_particion"] = (f"{len(bl)} bloques; train {n.get('train', 0):.2f}, val {n.get('val', 0):.2f}, "
                                         f"test {n.get('test', 0):.2f}")
    return fig


# ================================================================== parte C
def _helio():
    cols = (["Y", "M", "D", "dias", "dias_m", "Bsr", "dB"] + [f"Kp{i}" for i in range(1, 9)] + [f"ap{i}" for i in range(1, 9)]
            + ["Ap", "SN", "F107obs", "F107adj", "Dflag"])
    h = pd.read_csv(INF.parent / "Helio/HelioParams_2000_now.txt", comment="#", sep=r"\s+", header=None, names=cols)
    h["fecha"] = pd.to_datetime(dict(year=h.Y, month=h.M, day=h.D))
    return h


def _forzantes_dibujar(slide):
    tr = E.tr
    f = _fs(slide)
    h = _helio()
    for c in ("SN", "F107obs"):
        h.loc[h[c] < 0, c] = np.nan                     # -1 marca dato faltante en el archivo del GFZ
    h = h[(h.fecha >= "2000-01-01") & (h.fecha <= "2025-12-31")]
    lim = pd.read_csv(INF.parent / "Helio/indices_diarios_gfz_derivados.csv", parse_dates=["date"])
    h = h.merge(lim[["date", "F10.7obs_limpio"]].rename(columns={"date": "fecha"}), on="fecha", how="left")
    n_pico = int((h.F107obs.round(1) != h["F10.7obs_limpio"].round(1)).sum())
    h["F107obs"] = h["F10.7obs_limpio"]                 # sin los picos de ráfagas solares, como en datos_v5
    dst = pd.read_csv(INF.parent / "Helio/omni_dst_horario.csv.gz", parse_dates=["time"])
    t0, t1 = pd.Timestamp("2015-03-15"), pd.Timestamp("2015-03-21")
    dq = dst[(dst.time >= t0) & (dst.time < t1)]
    kq = h[(h.fecha >= t0) & (h.fecha < t1)]
    kp = pd.DataFrame([(r.fecha + pd.Timedelta(hours=3 * i), getattr(r, f"Kp{i + 1}")) for r in kq.itertuples() for i in range(8)],
                      columns=["t", "Kp"])
    if slide:
        fig = plt.figure(figsize=SLIDE)
    else:
        fig = plt.figure(figsize=(E.ANCHO, 4.2))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.6, 1], hspace=0.12, wspace=0.28)
    a1 = fig.add_subplot(gs[0, 0]); a2 = fig.add_subplot(gs[1, 0], sharex=a1)
    b1 = fig.add_subplot(gs[0, 1]); b2 = fig.add_subplot(gs[1, 1], sharex=b1)
    lw = 1.0 if slide else 0.5
    a1.plot(h.fecha, h.F107obs, color=E.COLOR["helio"], lw=lw)
    a1.plot(h.fecha, h.F107obs.rolling(81, center=True, min_periods=40).mean(), color=E.COLOR["texto"], lw=lw * 2.2)
    a2.plot(h.fecha, h.SN, color="#b4471b", lw=lw)
    a2.plot(h.fecha, h.SN.rolling(81, center=True, min_periods=40).mean(), color=E.COLOR["texto"], lw=lw * 2.2)
    a1.set_ylabel(tr("F10.7 (sfu)", "F10.7 (sfu)"), fontsize=f["chico"] if slide else 8.5)
    a2.set_ylabel(tr("Manchas solares", "Sunspot number"), fontsize=f["chico"] if slide else 8.5)
    a1.tick_params(axis="x", labelbottom=False)
    a2.xaxis.set_major_locator(mdates.YearLocator(5)); a2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    a1.set_xlim(pd.Timestamp("2000-01-01"), pd.Timestamp("2025-12-31"))
    a1.set_title(tr("Ciclo solar, valores diarios y media de 81 días", "Solar cycle, daily values and 81 day mean"),
                 fontsize=f["chico"] if slide else 8.5, loc="left")
    a1.axvspan(t0, t1, color=E.COLOR["rejilla"], zorder=0)
    a2.axvspan(t0, t1, color=E.COLOR["rejilla"], zorder=0)
    b1.bar(kp.t + pd.Timedelta(hours=1.5), kp.Kp, width=pd.Timedelta(hours=2.7),
           color=[E.COLOR["helio"] if k >= 5 else "#8a8984" for k in kp.Kp])
    b1.axhline(5, color=E.COLOR["texto"], lw=0.8, ls="--")
    b1.text(t1 - pd.Timedelta(hours=2), 5.2, tr("tormenta", "storm"), ha="right", va="bottom", fontsize=f["sub"] if slide else 7)
    b1.set_ylim(0, 9); b1.set_ylabel("Kp", fontsize=f["chico"] if slide else 8.5)
    b1.tick_params(axis="x", labelbottom=False)
    b2.plot(dq.time, dq.Dst, color="#1c5cab", lw=lw * 2)
    b2.axhline(0, color=E.COLOR["texto"], lw=0.6)
    b2.set_ylabel("Dst (nT)", fontsize=f["chico"] if slide else 8.5)
    b2.xaxis.set_major_locator(mdates.DayLocator()); b2.xaxis.set_major_formatter(mdates.DateFormatter("%d"))
    b2.set_xlim(t0, t1)
    b2.set_xlabel(tr("Días de marzo de 2015", "Days of March 2015"), fontsize=f["chico"] if slide else 8.5)
    b1.set_title(tr("Tormenta del 17 de marzo de 2015", "Storm of 17 March 2015"), fontsize=f["chico"] if slide else 8.5,
                 loc="left")
    for ax in (a1, a2, b1, b2):
        ax.grid(axis="y", color=E.COLOR["rejilla"], lw=0.5)
        E.coma(ax, eje="y")
    if slide:
        fig.subplots_adjust(left=0.08, right=0.98, top=0.93, bottom=0.12)
    else:
        fig.subplots_adjust(left=0.08, right=0.99, top=0.93, bottom=0.12)
    ctrl = [f"F10.7 limpia ({n_pico} días con pico reemplazados) max diario {h.F107obs.max():.0f} ({h.loc[h.F107obs.idxmax(), 'fecha'].date()}), "
            f"SN max {h.SN.max():.0f}; Kp max tormenta {kp.Kp.max():.3f} ({kp.loc[kp.Kp.idxmax(), 't']}), "
            f"Dst min {dq.Dst.min():.0f} ({dq.loc[dq.Dst.idxmin(), 'time']})"]
    return fig, ctrl


def fig_forzantes_series():
    fig, ctrl = _forzantes_dibujar(False)
    R.CONTROL["fig_forzantes_series"] = " | ".join(ctrl)
    return fig


def _guardar_ctrl(nombre, fn):
    def g():
        fig, ctrl = fn(True)
        R.CONTROL[nombre] = " | ".join(ctrl)
        return fig
    return g


FIGURAS = {
    "fig_ranking_metodos": fig_ranking_metodos,
    "slides/fig_ranking_metodos": _slide(_guardar_ctrl("slides/fig_ranking_metodos", _ranking_dibujar)),
    "fig_desglose_importancia": fig_desglose_importancia,
    "slides/fig_desglose_importancia": _slide(_guardar_ctrl("slides/fig_desglose_importancia", _desglose_dibujar)),
    "fig_atencion_pesos": fig_atencion_pesos,
    "slides/fig_atencion_pesos": _slide(_guardar_ctrl("slides/fig_atencion_pesos", _atencion_dibujar)),
    "slides/fig_mae_estaciones": _slide(_mae_estaciones_slide),
    "slides/fig_pronostico_ejemplo_a": _slide(lambda: _pronostico_slide("a")),
    "slides/fig_pronostico_ejemplo_b": _slide(lambda: _pronostico_slide("b")),
    "slides/fig_desfase_artificial": _slide(_desfase_slide),
    "slides/fig_cobertura_tormenta": _slide(_cobertura_slide),
    "slides/fig_particion": _slide(_particion_slide),
    "slides/fig_forzantes_series": _slide(_guardar_ctrl("slides/fig_forzantes_series", _forzantes_dibujar)),
}
