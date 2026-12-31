"""Regenera las figuras de la tesis (y del paper con --lang en).

    python hacer_figuras.py                  # todas, en español -> figuras/
    python hacer_figuras.py --lang en        # inglés -> figuras/en/
    python hacer_figuras.py --solo fig_particion fig_ionograma
    python hacer_figuras.py --extraer        # re-extrae figuras/datos/ desde el repo antes (datos.py)

Datos: figuras/datos/*.csv (datos.py) e inference/results_v5/tablas/*.csv. Solo v5.
Dependencias: matplotlib, pandas, numpy; pyshp (viene con cartopy) para el mapa; pyarrow y ppigrf solo para --extraer.
"""
import argparse
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch, Rectangle
from matplotlib.lines import Line2D

import estilo as E
import datos as D
import diagramas as G
import resultados as R
import p1 as P
import p2 as P2
import p3 as P3
import p4 as P4

CONTROL = {}          # cifras que cada figura reporta para verificar contra la síntesis


# ------------------------------------------------------------------ 5. partición
def fig_particion():
    tr = E.tr
    bl = D.leer("particion_bloques.csv", parse_dates=["inicio", "fin"])
    f = D.leer("f107p_diario.csv", parse_dates=["date"])
    ch = D.leer("mill_tramos.csv", parse_dates=["inicio", "fin"])
    fig = plt.figure(figsize=(E.ANCHO, 5.4))
    gs = fig.add_gridspec(4, 1, height_ratios=[0.8, 1.5, 0.45, 1.3], hspace=0.1)
    a0 = fig.add_subplot(gs[0]); a1 = fig.add_subplot(gs[1], sharex=a0); b = fig.add_subplot(gs[3])
    fin = pd.Timestamp("2025-12-31")
    filas = {"bloques": 1.0, "mill": 0.0}
    for _, r in bl.iterrows():
        a0.add_patch(Rectangle((mdates.date2num(r.inicio), 0.62), mdates.date2num(r.fin) - mdates.date2num(r.inicio),
                               0.7, fc=E.COLOR[r.split], ec="white", lw=0.4))
    fu0 = mdates.date2num(pd.Timestamp("2024-01-01"))
    a0.add_patch(Rectangle((fu0, 0.62), mdates.date2num(fin) - fu0, 0.7, fc=E.COLOR["test_futuro"], ec="white", lw=0.4))
    # tramos de MILL coloreados por el conjunto del bloque
    def conj(t):
        if t >= pd.Timestamp("2024-01-01"):
            return "test_futuro"
        k = bl[(bl.inicio <= t) & (bl.fin >= t)]
        return k.split.iloc[0] if len(k) else None
    for _, r in ch.iterrows():
        cortes = sorted({r.inicio, r.fin, *[x for x in bl.inicio if r.inicio < x < r.fin],
                         *([pd.Timestamp("2024-01-01")] if r.inicio < pd.Timestamp("2024-01-01") < r.fin else [])})
        for t0, t1 in zip(cortes[:-1], cortes[1:]):
            s = conj(t0 + (t1 - t0) / 2)
            if s:
                a0.add_patch(Rectangle((mdates.date2num(t0), -0.35), mdates.date2num(t1) - mdates.date2num(t0), 0.7,
                                       fc=E.COLOR[s], ec="none"))
    a0.set_ylim(-0.6, 1.5)
    a0.set_yticks([0, 0.97], [tr("Datos de MILL", "MILL data"), tr("Bloques de 81 días", "81 day blocks")])
    a0.tick_params(axis="y", length=0); a0.grid(False)
    a0.spines["left"].set_visible(False); a0.tick_params(axis="x", labelbottom=False)
    # F10.7P diario y media por bloque
    a1.plot(f.date, f["F10.7P_c"], color=E.COLOR["climatologia"], lw=0.6)
    for _, r in bl.iterrows():
        a1.plot([r.inicio, r.fin], [r.f107p_media] * 2, color=E.COLOR[r.split], lw=2.2, solid_capstyle="butt")
    for q in (80, 122):
        a1.axhline(q, color=E.COLOR["texto2"], lw=0.7, ls="--")
    a1.text(pd.Timestamp("2025-12-31"), 80, tr(" tercil 80", " tercile 80"), fontsize=7.5, va="center", color=E.COLOR["texto2"])
    a1.text(pd.Timestamp("2025-12-31"), 122, tr(" tercil 122", " tercile 122"), fontsize=7.5, va="center", color=E.COLOR["texto2"])
    a1.set_ylabel("F10.7P (sfu)")
    a1.set_xlim(pd.Timestamp("2000-01-01"), fin)
    a1.xaxis.set_major_locator(mdates.YearLocator(5)); a1.xaxis.set_minor_locator(mdates.YearLocator(1))
    a1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    h = [Patch(fc=E.COLOR[k], label=E.t(k)) for k in ("train", "val", "test", "test_futuro")]
    h.append(Line2D([], [], color=E.COLOR["climatologia"], lw=0.8, label=tr("F10.7P diario", "Daily F10.7P")))
    a0.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=5, fontsize=8, handlelength=1.2)
    E.letra(a0, "a", x=-0.21, y=0.95)

    # (b) zoom esquemático a un borde entrenamiento | prueba (en días respecto del borde)
    ctx, hor, emb = 3.0, 0.25, 3.0 + 0.25 + 5.0           # 72 h, 6 h, contexto + horizonte + 5 días
    b.add_patch(Rectangle((-22, 0), 22, 1, fc=E.COLOR["train"], alpha=0.18, ec="none"))
    b.add_patch(Rectangle((0, 0), 10, 1, fc=E.COLOR["test"], alpha=0.18, ec="none"))
    b.add_patch(Rectangle((-emb, 0), emb, 1, fc="white", ec="none"))
    b.add_patch(Rectangle((-emb, 0), emb, 1, fc="none", ec=E.COLOR["texto2"], hatch="////", lw=0.0))
    b.axvline(0, color=E.COLOR["texto"], lw=0.9)
    b.text(-15, 0.9, tr("bloque de entrenamiento", "training block"), ha="center", va="top", fontsize=8, color=E.COLOR["train"])
    b.text(5, 0.9, tr("bloque de prueba", "test block"), ha="center", va="top", fontsize=8, color="#b4471b")
    b.text(-emb / 2, 0.9, tr("purga y embargo\n" + E.num(emb, 2) + " días", "purge and embargo\n8.25 days"),
           ha="center", va="top", fontsize=8, color=E.COLOR["texto"], bbox=dict(fc="white", ec="none", pad=0.6))
    # última ventana de entrenamiento válida (termina en el borde del embargo)
    def ventana(x_fin, y, ok=True):
        c0 = x_fin - hor - ctx
        b.add_patch(Rectangle((c0, y), ctx, 0.13, fc=E.COLOR["train"] if ok else "white",
                              ec=E.COLOR["train"], lw=0.8))
        b.add_patch(Rectangle((c0 + ctx, y), hor, 0.13, fc=E.COLOR["helio"] if ok else "white",
                              ec=E.COLOR["helio"], lw=0.8))
    ventana(-emb, 0.42)
    b.annotate(tr("última ventana de entrenamiento:\n72 h de contexto + 6 h de horizonte",
                  "last training window:\n72 h context + 6 h horizon"),
               (-emb - 2.0, 0.42), xytext=(-21.5, 0.2), fontsize=7.8, va="center",
               arrowprops=dict(arrowstyle="-|>", color=E.COLOR["texto2"], lw=0.7, mutation_scale=7))
    ventana(1.2, 0.18, ok=False)
    b.text(1.5, 0.245, tr("ventana descartada:\ncruza el borde", "discarded window:\ncrosses the border"),
           fontsize=7.8, va="center")
    b.set_xlim(-22, 10); b.set_ylim(0, 1)
    b.set_yticks([]); b.spines["left"].set_visible(False); b.grid(False)
    b.set_xlabel(tr("Días respecto del inicio del bloque de prueba", "Days from the start of the test block"))
    E.coma(b, eje="x")
    E.letra(b, "b", x=-0.13, y=1.0)
    n = bl.split.value_counts(normalize=True)
    CONTROL["fig_particion"] = (f"{len(bl)} bloques; train {n.get('train', 0):.2f}, val {n.get('val', 0):.2f}, "
                                f"test {n.get('test', 0):.2f}; terciles 80 y 122 sfu")
    return fig


# ------------------------------------------------------------------ 6. intervalo y cobertura
def fig_intervalo_cobertura():
    tr = E.tr
    p = D.leer("pronostico_mill.csv", parse_dates=["origin", "time"])
    ph = D.leer("picp_horizonte.csv")
    ctx = p[p.parte == "contexto"].sort_values("time")
    w = p[p.parte == "horizonte"].sort_values("time")
    o = w.origin.iloc[0]
    hrs = lambda t: (t - o).dt.total_seconds() / 3600
    fig, axs = E.figura(alto=3.0, columnas=2, gridspec_kw=dict(width_ratios=[1.45, 1], wspace=0.28))
    a, b = axs
    a.plot(hrs(ctx.time), ctx.y, "o-", color=E.COLOR["obs"], ms=2.2, lw=0.8, label=tr("Observado (contexto)", "Observed (context)"))
    x = hrs(w.time)
    a.fill_between(x, w.q10, w.q90, color=E.COLOR["helio"], alpha=0.22, lw=0, label=tr("Intervalo 0,1 a 0,9", "0.1 to 0.9 interval"))
    a.plot(x, w.q50, color=E.COLOR["helio"], lw=1.6, label=tr("Mediana TFT Helio", "TFT Helio median"))
    fuera = (w.y < w.q10) | (w.y > w.q90)
    a.plot(x[~fuera], w.y[~fuera], "o", color=E.COLOR["obs"], ms=3, mfc="white", mew=0.9, label=tr("Observado (horizonte)", "Observed (horizon)"))
    a.plot(x[fuera], w.y[fuera], "o", color=E.COLOR["obs"], ms=3.6, label=tr("Fuera del intervalo", "Outside the interval"))
    pen = []
    for xi, yi, lo, hi in zip(x[fuera], w.y[fuera], w.q10[fuera], w.q90[fuera]):
        borde = lo if yi < lo else hi
        a.plot([xi, xi], [yi, borde], color=E.COLOR["lgbm"], lw=1.4, solid_capstyle="butt")
        pen.append(abs(yi - borde) * 2 / 0.2)
    k = int(np.argmax(pen))
    xi, yi = x[fuera].iloc[k], w.y[fuera].iloc[k]
    a.annotate(tr(f"penalización = $(2/\\alpha)$ × distancia\n= 10 × {E.num(pen[k] / 10, 1)} km = {E.num(pen[k], 0)} km",
                  f"penalty = $(2/\\alpha)$ × distance\n= 10 × {pen[k] / 10:.1f} km = {pen[k]:.0f} km"),
               (xi, yi), xytext=(-11.5, 360), fontsize=7.8,
               arrowprops=dict(arrowstyle="-|>", color=E.COLOR["lgbm"], lw=0.7, mutation_scale=7))
    a.axvline(0, color=E.COLOR["texto2"], lw=0.7, ls=":")
    a.text(-0.2, 0.02, tr("origen", "origin"), transform=a.get_xaxis_transform(), ha="right", fontsize=7.5, color=E.COLOR["texto2"])
    a.set_xlabel(tr("Horas respecto del origen del pronóstico", "Hours from the forecast origin"))
    a.set_ylabel(tr("hmF2 (km)", "hmF2 (km)"))
    a.set_xticks(range(-12, 7, 3))
    a.legend(loc="upper left", fontsize=7.3, ncol=2, bbox_to_anchor=(0, -0.2), handlelength=1.3)
    a.set_title(tr(f"Millstone Hill, {o:%d/%m/%Y %H:%M} UT", f"Millstone Hill, {o:%Y-%m-%d %H:%M} UT"), fontsize=8.5, loc="left")
    E.coma(a); E.letra(a, "a", x=-0.16)

    q = ph[(ph.modelo == "TFT_v5_Helio_hmF2") & (ph.set == "test")].sort_values("h")
    hh = q.h * 0.25
    b.plot(hh, q.PICP80, "o-", color=E.COLOR["helio"], ms=2.8, lw=1.4, label=tr("TFT Helio, hmF2", "TFT Helio, hmF2"))
    b.axhline(80, color=E.COLOR["texto"], lw=0.9, ls="--")
    b.text(6.1, 80, tr("nominal 80 %", "nominal 80 %"), fontsize=7.5, va="bottom", ha="right")
    b.set_xlabel(tr("Horizonte (h)", "Horizon (h)")); b.set_ylabel(tr("Cobertura PICP80 (%)", "PICP80 coverage (%)"))
    b.set_xlim(0, 6.2); b.set_xticks(range(0, 7))
    lo = min(70, np.floor(q.PICP80.min() / 5) * 5); b.set_ylim(lo, max(90, q.PICP80.max() + 3))
    b.set_title(tr("Estaciones entrenadas, prueba en bloques", "Trained stations, block test"), fontsize=8.5, loc="left")
    E.coma(b); E.letra(b, "b", x=-0.2)
    CONTROL["fig_intervalo_cobertura"] = (f"ventana MILL {o}; {int(fuera.sum())} obs fuera; PICP80 por h de "
                                          f"{q.PICP80.min():.1f} a {q.PICP80.max():.1f} %")
    return fig


# ------------------------------------------------------------------ 7. mapa de estaciones
REGIMEN_COLOR = {"media_norte": "#256abf", "ecuatorial": "#c98500", "media_sur": "#8e2f5c"}


def _tierra(ax):
    import shapefile                                  # pyshp
    sf = shapefile.Reader(str(D.DATOS / "ne_110m_land" / "ne_110m_land.shp"))
    for shp in sf.shapes():
        pts = np.array(shp.points); partes = list(shp.parts) + [len(pts)]
        for i0, i1 in zip(partes[:-1], partes[1:]):
            ax.fill(pts[i0:i1, 0], pts[i0:i1, 1], fc="#ecebe6", ec="#c9c8c1", lw=0.3, zorder=0)


def fig_mapa_estaciones():
    tr = E.tr
    st = D.leer("estaciones21.csv")
    eq = D.leer("ecuador_magnetico.csv")
    fig, ax = E.figura(alto=3.55)
    _tierra(ax)
    ax.plot(eq.lon, eq.lat, color=E.COLOR["texto"], lw=1.0, ls="--", zorder=1)
    ax.text(-178, eq.lat.iloc[1] + 2.5, tr("ecuador magnético", "magnetic equator"), fontsize=7.5, color=E.COLOR["texto"])
    tam = lambda a: 6 + 2.0 * a
    for reg, col in REGIMEN_COLOR.items():
        s = st[(st.regimen == reg) & ~st.entrenada]
        ax.scatter(s.lon, s.lat, s=tam(s.anios), c=col, ec="white", lw=0.6, zorder=3)
    tr_ = st[st.entrenada]
    ax.scatter(tr_.lon, tr_.lat, s=tam(tr_.anios) * 2.2, marker="*", c=[REGIMEN_COLOR[r] for r in tr_.regimen],
               ec=E.COLOR["texto"], lw=0.8, zorder=4)
    det = st[st.station.isin(["PRUH", "EGLI"])]
    ax.scatter(det.lon, det.lat, s=tam(det.anios) + 70, facecolors="none", ec=E.COLOR["texto"], lw=0.9, zorder=4)
    off = {"MILL": (4, 3), "JICA": (-5, -9), "GRAH": (4, -7), "PRUH": (-6, 7), "EGLI": (-27, -4), "CHIL": (-22, 3),
           "HERM": (-23, -5), "LOUI": (-17, 3), "MADI": (4, -2), "NICO": (4, -6), "MOSC": (4, 2), "CACH": (3, -7),
           "BOA_": (3, 2), "FORT": (3, 2), "ASCE": (3, -6), "PORT": (3, -3), "JEJU": (3, 2), "GUAM": (3, 2),
           "LEAR": (3, -2), "LUAL": (3, 2), "KWAJ": (-12, -8)}
    for _, r in st.iterrows():
        dx, dy = off.get(r.station, (3, 2))
        ax.text(r.lon + dx, r.lat + dy, r.station.rstrip("_"), fontsize=7 if not r.entrenada else 8,
                fontweight="bold" if r.entrenada or r.station in ("PRUH", "EGLI") else "normal", zorder=5)
    ax.set_xlim(-180, 180); ax.set_ylim(-62, 72); ax.set_aspect("equal")
    ax.set_xticks(range(-180, 181, 60)); ax.set_yticks([-60, -30, 0, 30, 60])
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"{abs(int(v))}°{'' if v == 0 else ('E' if v > 0 else ('O' if E.lang() == 'es' else 'W'))}"))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"{abs(int(v))}°{'' if v == 0 else ('N' if v > 0 else 'S')}"))
    ax.grid(True, axis="both", color=E.COLOR["rejilla"], lw=0.5)
    for s_ in ax.spines.values():
        s_.set_visible(True); s_.set_color(E.COLOR["rejilla"])
    nombres = {"media_norte": tr("Latitud media norte", "Northern mid latitude"),
               "ecuatorial": tr("Ecuatorial y baja latitud (|lat. QD| < 25°)", "Equatorial and low latitude (|QD lat.| < 25°)"),
               "media_sur": tr("Latitud media sur", "Southern mid latitude")}
    h = [Line2D([], [], marker="o", ls="", mfc=c, mec="white", ms=6, label=nombres[k]) for k, c in REGIMEN_COLOR.items()]
    h += [Line2D([], [], marker="*", ls="", mfc="white", mec=E.COLOR["texto"], ms=9, label=tr("Entrenamiento (3)", "Training (3)")),
          Line2D([], [], marker="o", ls="", mfc="none", mec=E.COLOR["texto"], ms=9, label=tr("Casos de detalle zero-shot", "Zero-shot detail cases")),
          Line2D([], [], color=E.COLOR["texto"], ls="--", lw=1.0, label=tr("Ecuador magnético (IGRF)", "Magnetic equator (IGRF)"))]
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=3, fontsize=7.6, columnspacing=1.2)
    ax.text(-176, -46, tr("Tamaño del marcador: años de serie", "Marker size: years of data"),
            ha="left", va="center", fontsize=7, color=E.COLOR["texto2"])
    CONTROL["fig_mapa_estaciones"] = (f"{len(st)} estaciones, {int(st.entrenada.sum())} entrenadas; "
                                      + ", ".join(f"{k} {v}" for k, v in st.regimen.value_counts().items()))
    return fig


# ------------------------------------------------------------------ diagramas
def fig_ionograma():
    fig, d = G.fig_ionograma()
    CONTROL["fig_ionograma"] = f"hmF2 {d['hmF2']:.0f} km, foF2 {d['foF2']:.2f} MHz, h'F2 {d['hpF2']:.0f} km (h'F2 < hmF2)"
    return fig


FIGURAS = {
    "fig_flujo_proceso": G.fig_flujo_proceso,
    "fig_ionograma": fig_ionograma,
    "fig_tft_arquitectura": G.fig_tft_arquitectura,
    "fig_particion": fig_particion,
    "fig_intervalo_cobertura": fig_intervalo_cobertura,
    "fig_lstm_atencion": G.fig_lstm_atencion,
    "fig_mapa_estaciones": fig_mapa_estaciones,
    **R.FIGURAS,
    **P.FIGURAS,
    **P2.FIGURAS,
    **P3.FIGURAS,
    **P4.FIGURAS,
}
CONTROL_R = R.CONTROL


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lang", default="es", choices=["es", "en"])
    p.add_argument("--solo", nargs="*")
    p.add_argument("--extraer", action="store_true")
    a = p.parse_args()
    if a.extraer:
        D.extraer_todo()
    E.configurar(a.lang)
    for nombre, f in FIGURAS.items():
        if a.solo and nombre not in a.solo:
            continue
        print("->", E.guardar(f(), nombre).name, "|", CONTROL.get(nombre, "") or CONTROL_R.get(nombre, ""))


if __name__ == "__main__":
    main()
