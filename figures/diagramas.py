"""Figuras esquemáticas y conceptuales (elaboración propia): flujo del proceso, ionograma sintético,
arquitectura del TFT y bloques LSTM / atención. No leen resultados del modelo."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Patch
import estilo as E

TX = E.COLOR["texto"]
TX2 = E.COLOR["texto2"]


# ------------------------------------------------------------------ utilidades de dibujo
def caja(ax, x, y, w, h, texto, fc="white", ec=TX2, fs=8, lw=0.8, peso="normal", r=0.6, ha="center", **kw):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, zorder=2))
    tx = x + w / 2 if ha == "center" else x + 1.2
    ax.text(tx, y + h / 2, texto, ha=ha, va="center", fontsize=fs, fontweight=peso, zorder=3,
            linespacing=1.25, **kw)
    return (x, y, w, h)


def flecha(ax, p0, p1, color=TX2, lw=0.9, estilo="-|>", ms=8, ls="-", **kw):
    ax.annotate("", xy=p1, xytext=p0, zorder=4,
                arrowprops=dict(arrowstyle=estilo, color=color, lw=lw, mutation_scale=ms,
                                shrinkA=0, shrinkB=0, linestyle=ls, **kw))


def lienzo(ancho_cm, alto_cm, xmax=100):
    fig = plt.figure(figsize=(ancho_cm / 2.54, alto_cm / 2.54))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, xmax * alto_cm / ancho_cm)
    ax.axis("off")
    ax.set_aspect("equal")
    return fig, ax


# ------------------------------------------------------------------ 1. flujo del proceso
def fig_flujo_proceso():
    tr = E.tr
    fig, ax = lienzo(16, 21.5)
    W = 100
    sp = E.SP

    def banda(y0, h, clave, titulo):
        fc, ec = sp[clave]
        ax.add_patch(FancyBboxPatch((1, y0), W - 2, h, boxstyle="round,pad=0,rounding_size=1.2",
                                    fc=fc, ec="none", alpha=0.55, zorder=0))
        ax.text(2.6, y0 + h - 1.6, f"{clave}  {titulo}", fontsize=8.5, color=ec, fontweight="bold",
                va="top", ha="left", zorder=3)

    def c(x, y, w, h, txt, clave, **kw):
        return caja(ax, x, y, w, h, txt, fc="white", ec=sp[clave][1], **kw)

    def abajo(b):  # punto medio inferior
        return (b[0] + b[2] / 2, b[1])

    def arriba(b):
        return (b[0] + b[2] / 2, b[1] + b[3])

    def der(b):
        return (b[0] + b[2], b[1] + b[3] / 2)

    def izq(b):
        return (b[0], b[1] + b[3] / 2)

    # --- SP1 Datos (dos filas en serpentina)
    y1 = 98.0
    banda(y1, 34.5, "SP1", tr("Datos", "Data"))
    w, h, gx = 28.5, 10.5, 4.25
    xs = [4.0, 4.0 + w + gx, 4.0 + 2 * (w + gx)]
    fa = y1 + 18.5
    b1 = c(xs[0], fa, w, h, tr("Descarga de DIDBase (GIRO)\n39 estaciones\nfoF2, hmF2, h'F2, yF2, scaleF2",
                                "DIDBase download (GIRO)\n39 stations\nfoF2, hmF2, h'F2, yF2, scaleF2"), "SP1")
    b2 = c(xs[1], fa, w, h, tr("Filtro de cobertura\n(30 % de la estación más larga)\n32 estaciones",
                                "Coverage filter\n(30 % of the longest station)\n32 stations"), "SP1")
    b3 = c(xs[2], fa, w, h, tr("Filtro de continuidad\n(un tramo de 14 días sin huecos\nde una semana) 21 estaciones",
                                "Continuity filter\n(one 14 day span without\none week gaps) 21 stations"), "SP1")
    fb = y1 + 3.0
    b4 = c(xs[2], fb, w, h + 2, tr("Control de calidad\nconfianza ARTIST $\\geq$ 50,\nletras URSI, bordes físicos,\npicos (Pignalberi)",
                                    "Quality control\nARTIST confidence $\\geq$ 50,\nURSI letters, physical bounds,\nspikes (Pignalberi)"), "SP1")
    b5 = c(xs[1], fb, w, h + 2, tr("Rejilla de 15 min\nrelleno causal con bandera,\ncortes > 6 h, tramos $\\geq$ 312 pasos\n2 971 tramos",
                                    "15 min grid\ncausal fill with flags,\ncuts > 6 h, spans $\\geq$ 312 steps\n2,971 spans"), "SP1")
    b6 = c(xs[0], fb, w, h + 2, tr("Forzantes causales\n(último valor publicado)\nKp, Dst, F10.7P, manchas",
                                    "Causal drivers\n(last published value)\nKp, Dst, F10.7P, sunspots"), "SP1")
    flecha(ax, der(b1), izq(b2)); flecha(ax, der(b2), izq(b3))
    flecha(ax, abajo(b3), arriba(b4)); flecha(ax, izq(b4), der(b5)); flecha(ax, izq(b5), der(b6))

    # --- SP2 Partición y entrenamiento
    y2 = 57.0
    banda(y2, 38.0, "SP2", tr("Partición y entrenamiento", "Split and training"))
    bp = c(9, y2 + 21.0, 84, 11.5, tr(
        "Partición por bloques de calendario de 81 días\n70 / 15 / 15, estratificada por terciles de F10.7P\n"
        "purga y embargo de contexto + horizonte + 5 días (0 fugas); prueba futura 2024 a 2025 aparte",
        "Calendar blocks of 81 days\n70 / 15 / 15, stratified by F10.7P terciles\n"
        "purge and embargo of context + horizon + 5 days (0 leaks); future test 2024 to 2025 apart"), "SP2")
    bt = c(4, y2 + 3.0, 44, 14.5, tr(
        "TFT, un modelo por parámetro (foF2, hmF2, h'F2)\ncontexto 72 h, horizonte 6 h, cuantiles 0,1 / 0,5 / 0,9\n"
        "configuraciones Base, Helio, SZA, LST\n3 semillas en hmF2",
        "TFT, one model per parameter (foF2, hmF2, h'F2)\ncontext 72 h, horizon 6 h, quantiles 0.1 / 0.5 / 0.9\n"
        "configurations Base, Helio, SZA, LST\n3 seeds for hmF2"), "SP2")
    bl = c(52, y2 + 3.0, 44, 14.5, tr(
        "Líneas base\npersistencia, persistencia diurna,\nclimatología, IRI (PyIRI),\nRidge y LightGBM (mismas entradas)",
        "Baselines\npersistence, diurnal persistence,\nclimatology, IRI (PyIRI),\nRidge and LightGBM (same inputs)"), "SP2")
    flecha(ax, abajo(b6), (b6[0] + b6[2] / 2, bp[1] + bp[3]))
    # de la rejilla y los forzantes a la partición
    flecha(ax, abajo(b5), arriba(bp))
    flecha(ax, (bp[0] + 18, bp[1]), arriba(bt)); flecha(ax, (bp[0] + bp[2] - 18, bp[1]), arriba(bl))

    # --- SP3 Evaluación
    y3 = 34.0
    banda(y3, 20.5, "SP3", tr("Evaluación", "Evaluation"))
    be = c(4, y3 + 3.0, 92, 12.0, tr(
        "MAE, RMSE y habilidad frente a las referencias; cobertura del intervalo del 80 % (PICP80) y puntaje de intervalo\n"
        "calma frente a tormenta (Kp $\\geq$ 5) y fase solar; 3 estaciones entrenadas y 18 zero-shot (PRUH y EGLI en detalle)\n"
        "error solo en pasos observados; IC del 95 % por bootstrap de días",
        "MAE, RMSE and skill against the references; 80 % interval coverage (PICP80) and interval score\n"
        "quiet against storm (Kp $\\geq$ 5) and solar phase; 3 trained stations and 18 zero-shot (PRUH and EGLI in detail)\n"
        "error only on observed steps; 95 % CI by day bootstrap"), "SP3", fs=7.2)
    flecha(ax, abajo(bt), (bt[0] + bt[2] / 2, be[1] + be[3])); flecha(ax, abajo(bl), (bl[0] + bl[2] / 2, be[1] + be[3]))

    # --- SP4 y SP5 lado a lado
    y4 = 4.0
    fc4, ec4 = sp["SP4"]; fc5, ec5 = sp["SP5"]
    for x0, clave, tit in [(1, "SP4", tr("Atribución", "Attribution")),
                           (50.5, "SP5", tr("Validación de la interpretabilidad", "Interpretability check"))]:
        fc, ec = sp[clave]
        ax.add_patch(FancyBboxPatch((x0, y4), 48.5, 27.0, boxstyle="round,pad=0,rounding_size=1.2",
                                    fc=fc, ec="none", alpha=0.55, zorder=0))
        ax.text(x0 + 1.6, y4 + 25.4, f"{clave}  {tit}", fontsize=8.5, color=ec, fontweight="bold", va="top")
    bs = c(4, y4 + 3.0, 42.5, 16.5, tr(
        "Shapley por grupos de entrada\npor barajado sobre el modelo entrenado\n(sin reentrenar), exacto sobre las coaliciones\n"
        "historia propia, otros parámetros,\nbanderas, forzantes, geografía",
        "Shapley values by input group\nby shuffling on the trained model\n(no retraining), exact over coalitions\n"
        "own history, other parameters,\nflags, drivers, geography"), "SP4", fs=7.8)
    bv = c(53.5, y4 + 3.0, 42.5, 16.5, tr(
        "Causalidad sobre los datos (Granger,\nentropía de transferencia)\natención contra autocorrelación\n"
        "pesos de selección contra Shapley",
        "Causality on the data (Granger,\ntransfer entropy)\nattention against autocorrelation\n"
        "selection weights against Shapley"), "SP5", fs=7.8)
    flecha(ax, (bs[0] + bs[2] / 2, be[1]), arriba(bs)); flecha(ax, (bv[0] + bv[2] / 2, be[1]), arriba(bv))
    flecha(ax, der(bs), izq(bv), ls="--")
    return fig


# ------------------------------------------------------------------ 2. ionograma sintético
def _perfil(h):
    """Ne (m^-3) de una capa E y una F2 de Chapman alfa. Valores típicos de latitud media diurna."""
    def chapman(h, Nm, hm, H):
        z = (h - hm) / H
        return Nm * np.exp(0.5 * (1 - z - np.exp(-z)))
    fN = lambda f_mhz: (f_mhz * 1e6 / 8.98) ** 2
    return chapman(h, fN(3.0), 110, 9) + chapman(h, fN(8.0), 300, 48)


def _alturas(f_mhz, h, fp):
    """Altura real de reflexión y altura virtual h'(f) = ∫ μ' dh, μ' = 1/sqrt(1 - (fp/f)^2), sin campo magnético."""
    f = f_mhz
    k = np.argmax(fp >= f)
    if fp[k] < f:
        return np.nan, np.nan
    dh = h[1] - h[0]
    hr = h[k - 1] + (f - fp[k - 1]) / (fp[k] - fp[k - 1]) * dh
    m = h < hr - 0.05
    integ = np.sum(1 / np.sqrt(1 - (fp[m] / f) ** 2)) * dh
    g = (fp[k] ** 2 - fp[k - 1] ** 2) / dh               # d(fp^2)/dh cerca de la reflexión
    integ += 2 * f * np.sqrt(0.05 / max(g, 1e-9))      # tramo final, singularidad integrable
    return hr, h[0] + integ - (h[0] - h[0])


def fig_ionograma():
    tr = E.tr
    h = np.arange(80, 700, 0.01)
    ne = _perfil(h)
    fp = 8.98 * np.sqrt(ne) / 1e6                        # MHz
    i_m = np.argmax(ne * (h > 200)); hm, nm = h[i_m], ne[i_m]
    fo = fp[i_m]
    fs = np.concatenate([np.linspace(1.0, 2.995, 120), np.linspace(3.02, fo - 0.002, 400)])
    res = np.array([_alturas(f, h, fp) for f in fs])
    hr, hv = res[:, 0], res[:, 1]
    hv = hv + 0 * hr
    # altura virtual: integral desde la base (80 km) + 80 km
    hv = hv  # ya incluye h[0]
    tramoE = fs < 3.0
    tramoF = ~tramoE
    jF = np.nanargmin(np.where(tramoF & (hv < 1e4), hv, np.nan))
    hpF2, fpF2 = hv[jF], fs[jF]

    fig, axs = E.figura(alto=3.6, columnas=2, sharey=True, gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.08))
    a, b = axs
    a.plot(ne / 1e11, h, color=TX, lw=1.6)
    a.axhline(hm, color=TX2, lw=0.7, ls=":")
    a.plot([nm / 1e11], [hm], "o", color=TX, ms=4)
    a.annotate(tr("NmF2 en hmF2\n(altura real del máximo)", "NmF2 at hmF2\n(true height of the peak)"),
               (nm / 1e11, hm), xytext=(4.0, hm + 170), fontsize=8,
               arrowprops=dict(arrowstyle="-|>", color=TX2, lw=0.7, mutation_scale=7))
    a.text(1.6, 100, tr("región E", "E region"), fontsize=8, color=TX2)
    a.text(3.3, 185, tr("región F2", "F2 region"), fontsize=8, color=TX2)
    a.set_xlabel(tr("Densidad electrónica $N_e$ ($10^{11}$ m$^{-3}$)", "Electron density $N_e$ ($10^{11}$ m$^{-3}$)"))
    a.set_ylabel(tr("Altura (km)", "Height (km)"))
    a.set_xlim(0, 9); a.set_ylim(80, 620)
    a.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6)

    ok = hv < 650
    b.plot(fs[tramoE & ok], hv[tramoE & ok], color=TX, lw=1.6, label=tr("Altura virtual h'(f) (ionograma)", "Virtual height h'(f) (ionogram)"))
    b.plot(fs[tramoF & ok], hv[tramoF & ok], color=TX, lw=1.6)
    b.plot(fs, hr, color=E.COLOR["pers_diurna"], lw=1.1, ls="--", label=tr("Altura real de reflexión", "True reflection height"))
    b.axhline(hm, color=TX2, lw=0.7, ls=":")
    b.axvline(fo, color=TX2, lw=0.7, ls="--")
    b.text(fo - 0.1, 600, "foF2", ha="right", va="top", fontsize=8.5)
    b.text(3.0 - 0.1, 600, "foE", ha="right", va="top", fontsize=8.5, color=TX2)
    b.axvline(3.0, color=E.COLOR["rejilla"], lw=0.7, ls="--")
    b.plot([fpF2], [hpF2], "o", color=TX, ms=4)
    b.annotate(tr("h'F2: altura virtual mínima\nde la traza F2", "h'F2: minimum virtual\nheight of the F2 trace"),
               (fpF2, hpF2), xytext=(6.1, 160), fontsize=8, ha="center",
               arrowprops=dict(arrowstyle="-|>", color=TX2, lw=0.7, mutation_scale=7))
    b.text(0.4, hm + 6, "hmF2", fontsize=8.5, va="bottom", color=TX2)
    fq = 7.0
    hr7, hv7 = _alturas(fq, h, fp)
    b.annotate("", xy=(fq, hv7), xytext=(fq, hr7),
               arrowprops=dict(arrowstyle="-|>", color=E.COLOR["helio"], lw=1.1, mutation_scale=8))
    b.text(fq - 0.15, hv7 + 50, tr("retardo del pulso:\nvirtual > real", "pulse delay:\nvirtual > true"),
           fontsize=8, ha="right", va="center", color=E.COLOR["helio"])
    b.set_xlabel(tr("Frecuencia (MHz)", "Frequency (MHz)"))
    b.set_xlim(0, 9.5)
    b.legend(loc="center left", bbox_to_anchor=(0.0, 0.72), fontsize=8)
    b.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6)
    E.letra(a, "a", x=-0.2); E.letra(b, "b", x=-0.04)
    E.coma(a, b)
    return fig, dict(hmF2=hm, foF2=fo, hpF2=hpF2)


# ------------------------------------------------------------------ 3. arquitectura del TFT
def fig_tft_arquitectura():
    tr = E.tr
    fig, ax = lienzo(16, 17.2)
    gris = ("#f2f1ed", TX2)
    est = ("#e6e2f8", "#4a3aa7")      # estáticas
    pas = ("#dbe9fa", "#1c5cab")      # pasado
    fut = ("#d5f1e5", "#0b7a52")      # futuro
    marca = E.COLOR["helio"]

    def c(x, y, w, h, t, col, **kw):
        return caja(ax, x, y, w, h, t, fc=col[0], ec=col[1], **kw)

    # entradas
    y0 = 3
    s = c(2, y0, 24, 12, tr("Estáticas\nlatitud, longitud,\nlatitud QD", "Static\nlatitude, longitude,\nQD latitude"), est)
    p = c(30, y0, 34, 12, tr("Observadas en el pasado (72 h)\nobjetivo, otros parámetros,\nbanderas de relleno, forzantes (Helio)",
                              "Observed in the past (72 h)\ntarget, other parameters,\nfill flags, drivers (Helio)"), pas)
    f = c(68, y0, 30, 12, tr("Conocidas a futuro (6 h)\nhora y día del año cíclicos;\ncos SZA u hora local (LST)",
                              "Known future (6 h)\ncyclic hour and day of year;\ncos SZA or local time (LST)"), fut)
    # selección de variables y codificadores estáticos
    y1 = 22
    vs = c(2, y1, 24, 9, tr("Selección de variables\n+ codificadores estáticos", "Variable selection\n+ static encoders"), est, fs=7.8)
    vp = c(30, y1, 34, 9, tr("Selección de variables (pasado)", "Variable selection (past)"), pas, fs=7.8)
    vf = c(68, y1, 30, 9, tr("Selección de variables (futuro)", "Variable selection (future)"), fut, fs=7.8)
    for a_, b_ in [(s, vs), (p, vp), (f, vf)]:
        flecha(ax, (a_[0] + a_[2] / 2, a_[1] + a_[3]), (b_[0] + b_[2] / 2, b_[1]))
    # LSTM
    y2 = 38
    le = c(30, y2, 34, 9, tr("LSTM codificador\n288 pasos de 15 min", "LSTM encoder\n288 steps of 15 min"), gris)
    ld = c(68, y2, 30, 9, tr("LSTM decodificador\n24 pasos", "LSTM decoder\n24 steps"), gris)
    flecha(ax, (vp[0] + vp[2] / 2, vp[1] + vp[3]), (le[0] + le[2] / 2, le[1]))
    flecha(ax, (vf[0] + vf[2] / 2, vf[1] + vf[3]), (ld[0] + ld[2] / 2, ld[1]))
    flecha(ax, (le[0] + le[2], le[1] + le[3] / 2), (ld[0], ld[1] + ld[3] / 2))
    # contexto estático
    xs_ = vs[0] + vs[2] / 2
    ax.plot([xs_, xs_], [vs[1] + vs[3], 58.5], color=est[1], lw=0.9, ls="--", zorder=1)
    for yy, xx in [(y2 + 4.5, le[0]), (55 + 3.5, 30)]:
        flecha(ax, (xs_, yy), (xx, yy), color=est[1], ls="--")
    ax.text(xs_ - 1.2, 46, tr("contextos estáticos", "static contexts"), rotation=90, fontsize=7.8, color=est[1],
            ha="right", va="center")
    # enriquecimiento
    y3 = 55
    en = c(30, y3, 68, 7, tr("Enriquecimiento estático (GRN) y compuerta residual", "Static enrichment (GRN) and gated residual"), gris, fs=7.8)
    flecha(ax, (le[0] + le[2] / 2, le[1] + le[3]), (le[0] + le[2] / 2, en[1]))
    flecha(ax, (ld[0] + ld[2] / 2, ld[1] + ld[3]), (ld[0] + ld[2] / 2, en[1]))
    # atención
    y4 = 67
    at = c(30, y4, 68, 13, tr("Atención multicabeza interpretable (una sola capa)\n4 cabezas que comparten la proyección de valores\n"
                              "y se promedian; máscara causal",
                              "Interpretable multi head attention (a single layer)\n4 heads sharing the value projection\n"
                              "and averaged; causal mask"), ("#fde3d6", "#b4471b"), fs=7.8)
    flecha(ax, (64, en[1] + en[3]), (64, at[1]))
    # salida
    y5 = 85
    po = c(30, y5, 68, 6.5, tr("GRN posición a posición y conexiones residuales", "Position wise GRN and residual connections"), gris, fs=7.8)
    flecha(ax, (64, at[1] + at[3]), (64, po[1]))
    y6 = 96
    sa = c(46, y6, 36, 9, tr("Salida: cuantiles 0,1 / 0,5 / 0,9\npara cada uno de los 24 pasos", "Output: quantiles 0.1 / 0.5 / 0.9\nfor each of the 24 steps"),
           ("white", TX), fs=8, peso="bold")
    flecha(ax, (64, po[1] + po[3]), (64, sa[1]))

    # marcas de los dos mecanismos interpretables
    def marcar(xc, yc, n):
        ax.add_patch(Circle((xc, yc), 2.0, fc=marca, ec="white", lw=0.8, zorder=5))
        ax.text(xc, yc, n, color="white", ha="center", va="center", fontsize=8.5, fontweight="bold", zorder=6)
    for b_ in (vs, vp, vf):
        marcar(b_[0] + b_[2] - 1.0, b_[1] + b_[3], "1")
    marcar(at[0] + at[2] - 1.0, at[1] + at[3], "2")
    # leyenda de los mecanismos
    ly = 82
    ax.add_patch(FancyBboxPatch((2, 70), 25, 25, boxstyle="round,pad=0,rounding_size=0.8", fc="white", ec=marca, lw=0.8))
    marcar(5, ly + 6, "1")
    ax.text(8, ly + 6, tr("Pesos de selección:\n¿qué variables?", "Selection weights:\nwhich variables?"), fontsize=7.8, va="center")
    marcar(5, ly - 5, "2")
    ax.text(8, ly - 5, tr("Pesos de atención:\n¿qué instantes del\npasado?", "Attention weights:\nwhich past\ninstants?"), fontsize=7.8, va="center")
    return fig


# ------------------------------------------------------------------ 4. LSTM y atención
def fig_lstm_atencion():
    tr = E.tr
    fig = plt.figure(figsize=(16 / 2.54, 6.6 / 2.54))
    ax = fig.add_axes([0, 0, 0.52, 1]); ax.set_xlim(0, 52); ax.set_ylim(0, 66 * 0.52 / 0.52 * 0.5); ax.axis("off")
    ax.set_aspect("equal")
    # (a) celda LSTM
    gcol = ("#fde3d6", "#b4471b")
    ax.add_patch(FancyBboxPatch((6, 4), 40, 23, boxstyle="round,pad=0,rounding_size=1.5", fc="#f6f5f2", ec=TX2, lw=0.8))
    yc = 24   # línea de memoria
    ax.plot([1, 51], [yc, yc], color=TX, lw=1.3)
    ax.text(1, yc + 1, r"$c_{t-1}$", fontsize=9, va="bottom")
    ax.text(51, yc + 1, r"$c_t$", fontsize=9, va="bottom", ha="right")
    yh = 7
    ax.plot([1, 9], [yh, yh], color=TX, lw=1.1)
    ax.text(1, yh - 1, r"$h_{t-1}$", fontsize=9, va="top")
    ax.annotate("", xy=(9, yh), xytext=(9, -1), arrowprops=dict(arrowstyle="-", color=TX, lw=1.1))
    ax.text(9.6, 0.2, r"$x_t$", fontsize=9)
    ax.plot([9, 36], [yh, yh], color=TX, lw=1.1)
    gates = [(13, r"$\sigma$", r"$f_t$", tr("olvido", "forget")),
             (20, r"$\sigma$", r"$i_t$", tr("entrada", "input")),
             (27, "tanh", r"$\tilde c_t$", ""),
             (34, r"$\sigma$", r"$o_t$", tr("salida", "output"))]
    for x, s_, lab, nom in gates:
        ax.add_patch(Rectangle((x - 2.4, 10.5), 4.8, 3.4, fc=gcol[0], ec=gcol[1], lw=0.8))
        ax.text(x, 12.2, s_, ha="center", va="center", fontsize=8)
        ax.plot([x, x], [yh, 10.5], color=TX, lw=0.9)
        if nom:
            ax.text(x, 9.4, nom, ha="center", va="top", fontsize=7, color=gcol[1],
                    bbox=dict(fc="#f6f5f2", ec="none", pad=0.3))

    def op(x, y, s_):
        ax.add_patch(Circle((x, y), 1.3, fc="white", ec=TX, lw=0.9, zorder=3))
        ax.text(x, y, s_, ha="center", va="center", fontsize=8, zorder=4)
    op(13, yc, r"$\times$"); ax.plot([13, 13], [13.9, yc - 1.3], color=TX, lw=0.9)
    op(23.5, 18, r"$\times$"); ax.plot([20, 20, 22.2], [13.9, 18, 18], color=TX, lw=0.9); ax.plot([27, 27, 24.8], [13.9, 18, 18], color=TX, lw=0.9)
    op(23.5, yc, "+"); ax.plot([23.5, 23.5], [19.3, yc - 1.3], color=TX, lw=0.9)
    # salida h_t
    ax.add_patch(Rectangle((38.6, 17.2), 4.8, 3.0, fc="#f2f1ed", ec=TX2, lw=0.8)); ax.text(41, 18.7, "tanh", ha="center", va="center", fontsize=7.5)
    ax.plot([41, 41], [yc, 20.2], color=TX, lw=0.9)
    op(41, 12.2, r"$\times$"); ax.plot([41, 41], [17.2, 13.5], color=TX, lw=0.9); ax.plot([36.4, 39.7], [12.2, 12.2], color=TX, lw=0.9)
    ax.plot([41, 41, 51], [10.9, yh, yh], color=TX, lw=1.1)
    ax.text(51, yh - 1, r"$h_t$", fontsize=9, va="top", ha="right")
    ax.text(0.5, 32, "(a)", fontsize=9.5, va="top")

    # (b) atención de producto escalado
    bx = fig.add_axes([0.54, 0, 0.46, 1]); bx.set_xlim(0, 46); bx.set_ylim(0, 33); bx.axis("off"); bx.set_aspect("equal")
    bx.text(0.5, 32, "(b)", fontsize=9.5, va="top")

    def mat(x, y, w, h, lab, col):
        bx.add_patch(Rectangle((x, y), w, h, fc=col[0], ec=col[1], lw=0.8))
        bx.text(x + w / 2, y + h / 2, lab, ha="center", va="center", fontsize=9)
    qc = ("#dbe9fa", "#1c5cab")
    mat(1, 19, 4, 8, r"$Q$", qc); mat(7, 19, 4, 8, r"$K$", qc); mat(1, 3, 4, 8, r"$V$", qc)
    bx.text(6, 17.6, r"$QK^{\top}/\sqrt{d_k}$" + tr(" + máscara", " + mask"), ha="center", va="top", fontsize=8)
    # matriz A con máscara causal
    n = 8
    rng = np.random.default_rng(3)
    S = rng.normal(size=(n, n)) + np.linspace(0, 1.5, n)[None, :]
    M = np.tril(np.ones((n, n), bool))
    S[~M] = -np.inf
    A = np.exp(S - S.max(1, keepdims=True)); A /= A.sum(1, keepdims=True)
    x0, y0, cs = 17, 13, 1.6
    for i in range(n):
        for j in range(n):
            if M[i, j]:
                v = A[i, j]
                col = plt.cm.Blues(0.15 + 0.8 * v / A.max())
            else:
                col = "#f2f1ed"
            bx.add_patch(Rectangle((x0 + j * cs, y0 + (n - 1 - i) * cs), cs, cs, fc=col, ec="white", lw=0.4))
    bx.text(x0 + n * cs / 2, y0 + n * cs + 0.8, tr(r"$A = \mathrm{softmax}(\cdot)$", r"$A = \mathrm{softmax}(\cdot)$"), ha="center", fontsize=8.5)
    bx.text(x0 + cs * 5.6, y0 + cs * 6.6, tr("futuro\nenmascarado", "masked\nfuture"), ha="center", va="center", fontsize=6.5, color=TX2)
    bx.text(x0 + n * cs / 2, y0 - 0.6, tr("filas: consultas; columnas: claves", "rows: queries; columns: keys"),
            ha="center", va="top", fontsize=6.8, color=TX2)
    flecha(bx, (11.5, 23), (16.6, 23))
    mat(36.5, 6, 7, 8, tr("salida", "output"), ("#fde3d6", "#b4471b"))
    flecha(bx, (x0 + n * cs + 0.4, 18), (36.5, 12)); flecha(bx, (5.5, 7), (36.5, 8.5))
    bx.text(40, 15, r"$A\,V$", fontsize=9, ha="center", va="bottom")
    return fig
