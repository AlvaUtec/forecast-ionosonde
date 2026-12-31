"""Figuras de resultados (Cap. IV), solo v5. Cada función lee de results_v5/tablas/ o de figuras/datos/
y deja en CONTROL las cifras que muestra, para verificarlas contra claude/resultados-v5-sintesis.md."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

import estilo as E
import datos as D

CONTROL = {}
V5 = D.V5
GRUPO_COLOR = {"geografia": "#b5b4ad", "historia": "#1c5cab", "otros_iono": "#86b6ef",
               "banderas": "#eda100", "forzantes": "#b4471b"}
REG_FONDO = {"media_norte": "#ffffff", "ecuatorial": "#f6f5f2", "media_sur": "#ffffff"}


def _grupo_txt(g):
    return {"geografia": E.tr("Geografía", "Geography"), "historia": E.tr("Historia propia", "Own history"),
            "otros_iono": E.tr("Otros parámetros", "Other parameters"), "banderas": E.tr("Banderas de relleno", "Fill flags"),
            "forzantes": E.tr("Forzantes", "Drivers")}[g]


def _regimen_txt(r):
    return {"media_norte": E.tr("latitud media norte", "northern mid latitude"),
            "ecuatorial": E.tr("ecuatorial y baja latitud", "equatorial and low latitude"),
            "media_sur": E.tr("latitud media sur", "southern mid latitude")}[r]


def _bandas_regimen(ax, est_orden, regs, y_texto=1.01):
    """Sombrea por régimen las estaciones ordenadas en el eje x y rotula cada tramo."""
    i = 0
    while i < len(est_orden):
        j = i
        while j + 1 < len(est_orden) and regs[j + 1] == regs[i]:
            j += 1
        if regs[i] == "ecuatorial":
            ax.axvspan(i - 0.5, j + 0.5, color=E.COLOR["banda"], zorder=0, lw=0)
        ax.text((i + j) / 2, y_texto, _regimen_txt(regs[i]), transform=ax.get_xaxis_transform(),
                ha="center", va="bottom", fontsize=7.3, color=E.COLOR["texto2"])
        if j + 1 < len(est_orden):
            ax.axvline(j + 0.5, color=E.COLOR["rejilla"], lw=0.8, zorder=0)
        i = j + 1


# ------------------------------------------------------------------ 8. fase de PRUH
def fig_fase_pruh():
    tr = E.tr
    fh = D.tabla("fase_horaria.csv")
    fh = fh[(fh.station == "PRUH") & (fh.target == "hmF2") & (fh.reloj == "hora_local")]
    lg = D.leer("lgbm_fase_pruh.csv")
    lb = D.tabla("lineas_base.csv")
    ml = pd.read_csv(V5 / "baselines_ml/hmF2_helio/metricas.csv")
    mods = [("TFT_v5_Helio_hmF2", "helio", "--", None), ("TFT_v5_Helio_SZA_hmF2", "sza", "-.", None),
            ("TFT_v5_Helio_LST_hmF2", "lst", "-", None)]
    fig, axs = E.figura(alto=3.4, columnas=2, sharey=True, gridspec_kw=dict(wspace=0.08))
    ctrl = []
    for ax, s, l in zip(axs, ["test", "test_futuro"], "ab"):
        base = fh[(fh.set == s) & (fh.modelo == "TFT_v5_Helio_hmF2")].sort_values("hora")
        ax.plot(base.hora, base.IRI_media, color=E.COLOR["iri"], lw=1.0, ls=":", label=E.t("iri"))
        g = lg[lg.set == s].sort_values("hora")
        ax.plot(g.hora, g.lgbm_media, color=E.COLOR["lgbm"], lw=1.2, marker="s", ms=2.6, label=E.t("lgbm"))
        for m, k, ls, _ in mods:
            q = fh[(fh.set == s) & (fh.modelo == m)].sort_values("hora")
            ax.plot(q.hora, q.TFT_media, color=E.COLOR[k], lw=1.9 if k == "lst" else 1.4, ls=ls, label=E.t(k))
        ax.plot(base.hora, base.obs_media, color=E.COLOR["obs"], lw=0, marker="o", ms=3.6, label=E.t("obs"), zorder=5)
        # MAE oficiales (tablas/lineas_base y baselines_ml/metricas)
        mae = {k: lb[(lb.station == "PRUH") & (lb.metodo == "TFT") & (lb.set == s) & (lb.modelo == m)].MAE.iloc[0]
               for m, k, _, _ in mods}
        mae["lgbm"] = ml[(ml.ambito == "PRUH") & (ml.metodo == "LightGBM") & (ml.set == s)].MAE.iloc[0]
        mae["iri"] = ml[(ml.ambito == "PRUH") & (ml.metodo == "IRI") & (ml.set == s)].MAE.iloc[0]
        txt = (tr("MAE (km): ", "MAE (km): ") + f"{tr('hora UT', 'UT clock')} {E.num(mae['helio'], 1)};  cos(SZA) {E.num(mae['sza'], 1)}\n"
               + f"{tr('hora local', 'local time')} {E.num(mae['lst'], 1)};  LightGBM {E.num(mae['lgbm'], 1)};  IRI {E.num(mae['iri'], 1)}")
        ax.text(0.5, 0.975, txt, transform=ax.transAxes, ha="center", va="top", fontsize=7.2,
                bbox=dict(fc="white", ec=E.COLOR["rejilla"], lw=0.6, pad=2.5))
        ax.set_title(f"({l}) " + (tr("Bloques de prueba 2000 a 2023", "Test blocks 2000 to 2023") if s == "test"
                     else tr("Prueba futura 2024 a 2025", "Future test 2024 to 2025")), fontsize=8.5, loc="left")
        ax.set_xlim(-0.5, 23.5); ax.set_xticks(range(0, 24, 3))
        ax.set_xlabel(tr("Hora solar local en PRUH (h)", "Local solar time at PRUH (h)"))
        ctrl.append(f"{s}: UT {mae['helio']:.1f}, SZA {mae['sza']:.1f}, LST {mae['lst']:.1f}, LightGBM {mae['lgbm']:.1f}")
    axs[0].set_ylabel(tr("hmF2 medio (km)", "Mean hmF2 (km)"))
    lo, hi = axs[0].get_ylim(); axs[0].set_ylim(lo, hi + 0.16 * (hi - lo))
    h, lab = axs[0].get_legend_handles_labels()
    orden = [5, 2, 3, 4, 1, 0]
    fig.legend([h[i] for i in orden], [lab[i] for i in orden], loc="lower center", ncol=3, bbox_to_anchor=(0.5, 0.0),
               fontsize=7.8, columnspacing=1.2, handlelength=2.2)
    fig.subplots_adjust(left=0.08, right=0.99, top=0.93, bottom=0.27, wspace=0.06)
    E.coma(*axs)
    CONTROL["fig_fase_pruh"] = "; ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 9. zero-shot en la red
def fig_zeroshot_red():
    tr = E.tr
    zs = D.tabla("zeroshot_distancia.csv")
    rg = D.tabla("zeroshot_regresion.csv")
    st = D.leer("estaciones21.csv").set_index("station")
    s = "test"
    z = zs[(zs.set == s) & (zs.target == "hmF2") & ~zs.entrenada]
    est = st.loc[z.ambito.unique()].sort_values("lat", ascending=False)
    # ordenar por régimen (norte, ecuatorial, sur) y dentro por latitud
    est["o"] = est.regimen.map({"media_norte": 0, "ecuatorial": 1, "media_sur": 2})
    est = est.sort_values(["o", "lat"], ascending=[True, False])
    orden = list(est.index)
    fig, ax = E.figura(alto=3.3)
    _bandas_regimen(ax, orden, list(est.regimen))
    x = np.arange(len(orden))
    ctrl = []
    for m, k, dx, mk in [("TFT_v5_Helio_hmF2_zs18", "helio", -0.15, "o"), ("TFT_v5_Helio_LST_hmF2_zs18", "lst", 0.15, "D")]:
        q = z[z.modelo == m].set_index("ambito").loc[orden]
        ax.errorbar(x + dx, q.hab_IRI, yerr=[q.hab_IRI - q.hab_IRI_lo, q.hab_IRI_hi - q.hab_IRI], fmt=mk,
                    color=E.COLOR[k], ms=4.2, mfc=E.COLOR[k] if k == "lst" else "white", mew=1.1, elinewidth=0.9,
                    capsize=0, label=E.t(k), zorder=3)
        r = rg[(rg.modelo == m) & (rg.set == s)].iloc[0]
        ctrl.append(f"{k}: " + ", ".join(f"{a} {v:+.0f}" for a, v in q.hab_IRI.items()))
        ctrl.append(f"{k} Spearman lon {r.spearman_lon:+.2f}, lat {r.spearman_lat:+.2f}")
    ax.axhline(0, color=E.COLOR["texto"], lw=0.8)
    ax.set_xticks(x, [o.rstrip("_") for o in orden], rotation=45, ha="right", rotation_mode="anchor", fontsize=7.6)
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.6, len(orden) - 0.4)
    ax.set_ylabel(tr("Habilidad frente a IRI (%)", "Skill against IRI (%)"))
    r_ut = rg[(rg.modelo == "TFT_v5_Helio_hmF2_zs18") & (rg.set == s)].iloc[0]
    r_lst = rg[(rg.modelo == "TFT_v5_Helio_LST_hmF2_zs18") & (rg.set == s)].iloc[0]
    ax.text(0.0, -0.36, tr("Spearman de la habilidad con la distancia en longitud a la entrenada más cercana: ",
                            "Spearman of skill with longitude distance to the nearest trained station: ")
            + f"{tr('hora UT', 'UT clock')} {E.num(r_ut.spearman_lon, 2)}; {tr('hora local', 'local time')} {E.num(r_lst.spearman_lon, 2)}",
            transform=ax.transAxes, fontsize=7.2, color=E.COLOR["texto2"])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, fontsize=8)
    ax.set_title(tr("hmF2, 18 estaciones no vistas, bloques de prueba; IC del 95 %",
                    "hmF2, 18 unseen stations, test blocks; 95 % CI"), fontsize=8.5, loc="left", pad=14)
    E.coma(ax, eje="y")
    CONTROL["fig_zeroshot_red"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 10. Shapley por grupos
FILAS_SHAP = [("hmF2", "Base", "TFT_v5_Base_hmF2"), ("hmF2", "Helio", "TFT_v5_Helio_hmF2"),
              ("hmF2", "SZA", "TFT_v5_Helio_SZA_hmF2"), ("hmF2", "LST", "TFT_v5_Helio_LST_hmF2"),
              ("hF2", "Base", "TFT_v5_Base_hF2"), ("hF2", "Helio", "TFT_v5_Helio_hF2"),
              ("foF2", "Base", "TFT_v5_Base_foF2"), ("foF2", "Helio", "TFT_v5_Helio_foF2"),
              ("foF2", "SZA", "TFT_v5_Helio_SZA_foF2"), ("foF2", "LST", "TFT_v5_Helio_LST_foF2")]
ORDEN_G = ["geografia", "historia", "otros_iono", "banderas", "forzantes"]


def _shap(horizonte="todos"):
    s = D.tabla("shapley.csv")
    return s[(s.fuente == "bloques") & (s.grupo == "Entrenamiento") & (s.station == "todas")
             & (s.actividad == "todas") & (s.horizonte == horizonte)]


def fig_shapley_grupos():
    tr = E.tr
    s = _shap()
    fig, ax = E.figura(alto=3.9)
    y = []
    pos = 0
    etiquetas = []
    for i, (t, cfg, m) in enumerate(FILAS_SHAP):
        if i and FILAS_SHAP[i - 1][0] != t:
            pos += 0.6
        y.append(pos); pos += 1
        etiquetas.append(f"{E.NOMBRE[t]} {cfg}")
    y = np.array(y)
    ctrl = []
    for yi, (t, cfg, m) in zip(y, FILAS_SHAP):
        q = s[s.corrida == m].set_index("grupo_entrada")
        izq = 0
        for g in ORDEN_G:
            if g not in q.index:
                continue
            v = max(q.loc[g, "pct_del_total"], 0)
            ax.barh(yi, v, left=izq, color=GRUPO_COLOR[g], height=0.72, edgecolor="white", lw=0.6)
            if v >= 6:
                ax.text(izq + v / 2, yi, E.num(q.loc[g, "pct_del_total"], 0), ha="center", va="center", fontsize=7.2,
                        color="white" if g == "historia" else E.COLOR["texto"])
            izq += v
        # semillas en hmF2 Base y Helio: rango (mín a máx) del borde acumulado tras geografía y tras historia
        if t == "hmF2" and cfg in ("Base", "Helio"):
            sem = [m, m.replace("_hmF2", "_hmF2_s43"), m.replace("_hmF2", "_hmF2_s44")]
            for corte in (["geografia"], ["geografia", "historia"]):
                vals = [s[(s.corrida == c) & s.grupo_entrada.isin(corte)].pct_del_total.clip(lower=0).sum() for c in sem]
                ax.plot([min(vals), max(vals)], [yi + 0.43] * 2, color=E.COLOR["texto"], lw=1.1)
                ax.plot([min(vals), max(vals)], [yi + 0.43] * 2, "|", color=E.COLOR["texto"], ms=4)
        ctrl.append(f"{t} {cfg}: " + ", ".join(f"{g} {q.loc[g, 'pct_del_total']:.1f}" for g in ORDEN_G if g in q.index))
    ax.set_yticks(y, etiquetas); ax.invert_yaxis()
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 101); ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); ax.grid(axis="y", visible=False)
    ax.set_xlabel(tr("Aporte de Shapley (% del total, por barajado)", "Shapley contribution (% of total, by shuffling)"))
    h = [Patch(fc=GRUPO_COLOR[g], label=_grupo_txt(g)) for g in ORDEN_G]
    h.append(Line2D([], [], color=E.COLOR["texto"], lw=1.1, marker="|", ms=5,
                    label=tr("Rango entre 3 semillas", "Range over 3 seeds")))
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.45, -0.13), ncol=6, fontsize=7.6, columnspacing=1.0,
              handlelength=1.2)
    E.coma(ax, eje="x")
    CONTROL["fig_shapley_grupos"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 11. intervalo y mediana en tormenta
def _grupo_semillas(ax, xt, xl, targets, sep=3.6, arriba=True):
    for j, t in enumerate(targets):
        if arriba:
            ax.text(j * sep + 1, 1.01, E.NOMBRE[t], transform=ax.get_xaxis_transform(), ha="center", va="bottom",
                    fontsize=8.8)
        if j:
            ax.axvline(j * sep - 0.8, color=E.COLOR["rejilla"], lw=0.8)
    ax.axhline(0, color=E.COLOR["texto"], lw=0.8)
    ax.set_xticks(xt, xl, fontsize=7.6); ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.6, 2 * sep + 2.6)


def fig_cobertura_tormenta():
    tr = E.tr
    p0 = D.tabla("pareado.csv")
    p0 = p0[(p0.grupo == "Entrenamiento") & p0.regimen.isin(["calma", "tormenta"])]
    if "station" in p0.columns:
        p0 = p0[p0.station == "todas"]
    p = p0[p0.set == "test"]
    comps = [("Helio vs Base", 42), ("Helio vs Base (semilla 43)", 43), ("Helio vs Base (semilla 44)", 44)]
    targets = ["hmF2", "hF2", "foF2"]
    fig = plt.figure(figsize=(E.ANCHO, 5.3))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.5, 1], wspace=0.32, hspace=0.42)
    a = fig.add_subplot(gs[0, 0]); m = fig.add_subplot(gs[1, 0]); b = fig.add_subplot(gs[:, 1])
    ctrl, xt, xl = [], [], []
    for j, t in enumerate(targets):
        for k, (c, sem) in enumerate(comps):
            xi = j * 3.6 + k
            xt.append(xi); xl.append(str(sem))
            for reg, dx, mfc in [("calma", -0.17, "white"), ("tormenta", 0.17, E.COLOR["helio"])]:
                q = p[(p.target == t) & (p.comparacion == c) & (p.regimen == reg)].iloc[0]
                v, lo, hi = q["mejora_interval_score_%"], q["mejora_interval_score_lo"], q["mejora_interval_score_hi"]
                a.errorbar(xi + dx, v, yerr=[[v - lo], [hi - v]], fmt="o", color=E.COLOR["helio"], mfc=mfc, mew=1.1,
                           ms=4.0, elinewidth=1.0, capsize=0)
            # (b) mejora del MAE en tormenta, bloques y futuro
            for s, dx, mk, mfc in [("test", -0.17, "o", E.COLOR["helio"]), ("test_futuro", 0.17, "D", "white")]:
                q = p0[(p0.set == s) & (p0.target == t) & (p0.comparacion == c) & (p0.regimen == "tormenta")].iloc[0]
                v, lo, hi = q["mejora_MAE_%"], q["mejora_MAE_lo"], q["mejora_MAE_hi"]
                m.errorbar(xi + dx, v, yerr=[[v - lo], [hi - v]], fmt=mk, color=E.COLOR["helio"], mfc=mfc, mew=1.1,
                           ms=3.8, elinewidth=1.0, capsize=0)
                ctrl.append(f"MAE tormenta {t} s{sem} {s} {v:+.1f} [{lo:+.1f}, {hi:+.1f}]")
    _grupo_semillas(a, xt, xl, targets)
    _grupo_semillas(m, xt, xl, targets)
    m.set_xlabel(tr("Semilla", "Seed"))
    a.set_ylabel(tr("Mejora del puntaje\nde intervalo 80 % (%)", "80 % interval score\nimprovement (%)"))
    m.set_ylabel(tr("Mejora del MAE\nen tormenta (%)", "Storm MAE\nimprovement (%)"))
    a.set_ylim(-2, 25)
    a.legend(handles=[Line2D([], [], marker="o", ls="", color=E.COLOR["helio"], mfc="white", mew=1.1, label=tr("Calma", "Quiet")),
                      Line2D([], [], marker="o", ls="", color=E.COLOR["helio"], label=tr("Tormenta (Kp $\\geq$ 5)", "Storm (Kp $\\geq$ 5)"))],
             loc="upper left", fontsize=7.4, ncol=2, columnspacing=1.0)
    m.legend(handles=[Line2D([], [], marker="o", ls="", color=E.COLOR["helio"], label=tr("Bloques 2000 a 2023", "Blocks 2000 to 2023")),
                      Line2D([], [], marker="D", ls="", color=E.COLOR["helio"], mfc="white", mew=1.1, label=tr("2024 a 2025", "2024 to 2025"))],
             loc="upper left", fontsize=7.4, ncol=2, columnspacing=1.0)
    lo_, hi_ = m.get_ylim(); m.set_ylim(lo_, hi_ + 0.3 * (hi_ - lo_))
    a.set_title(tr("Helio frente a Base, bloques de prueba", "Helio against Base, test blocks"), fontsize=8, loc="right",
                pad=14, color=E.COLOR["texto2"])
    E.letra(a, "a", x=-0.22, y=1.09); E.letra(m, "b", x=-0.22, y=1.03)
    for j, t in enumerate(targets):
        for reg, dx in [("calma", -0.18), ("tormenta", 0.18)]:
            q = p[(p.target == t) & (p.comparacion == "Helio vs Base") & (p.regimen == reg)].iloc[0]
            for col, key, d2 in [("PICP80_a", "base", -0.05), ("PICP80_b", "helio", 0.05)]:
                b.plot(j + dx + d2, q[col], "o", color=E.COLOR[key],
                       mfc=E.COLOR[key] if reg == "tormenta" else "white", mew=1.1, ms=4.5)
            b.plot([j + dx - 0.05, j + dx + 0.05], [q.PICP80_a, q.PICP80_b], color=E.COLOR["rejilla"], lw=1.0, zorder=0)
            b.text(j + dx, min(q.PICP80_a, q.PICP80_b) - 1.6, tr("calma", "quiet") if reg == "calma" else tr("tormenta", "storm"),
                   ha="center", va="top", fontsize=6.8, color=E.COLOR["texto2"])
    b.axhline(80, color=E.COLOR["texto"], lw=0.8, ls="--")
    b.text(2.55, 80.4, "nominal", fontsize=7, ha="right", va="bottom")
    b.set_xticks(range(3), [E.NOMBRE[t] for t in targets]); b.tick_params(axis="x", length=0)
    b.set_xlim(-0.5, 2.6); b.set_ylim(45, 85)
    b.set_ylabel(tr("Cobertura PICP80 (%)", "PICP80 coverage (%)"))
    b.set_title(tr("Semilla 42, bloques", "Seed 42, blocks"), fontsize=8, loc="right", color=E.COLOR["texto2"])
    b.legend(handles=[Line2D([], [], marker="o", ls="", color=E.COLOR["base"], label=E.t("base")),
                      Line2D([], [], marker="o", ls="", color=E.COLOR["helio"], label=E.t("helio_corto"))],
             loc="lower left", fontsize=7.8)
    E.letra(b, "c", x=-0.22, y=1.02)
    E.coma(a, m, b, eje="y")
    CONTROL["fig_cobertura_tormenta"] = "; ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 22. desfase artificial del reloj
def fig_desfase_artificial():
    tr = E.tr
    d = D.tabla("desfase_artificial.csv")
    d = d[d.fuente == "ambas"]
    f = D.tabla("desfase_artificial_fino.csv")
    f = f[(f.fuente == "ambas") & (f.ambito == "PRUH")]
    est = {"UT": ("helio", "o", "-"), "SZA": ("sza", "s", "-."), "LST": ("lst", "D", "-")}
    nom = {"UT": tr("Hora UT", "UT clock"), "SZA": "cos(SZA)", "LST": tr("Hora local (control)", "Local time (control)")}
    fig, axs = E.figura(alto=5.6, filas=2, columnas=2, gridspec_kw=dict(wspace=0.3, hspace=0.55))
    ctrl = []
    for ax, t, l in zip(axs[0], ["hmF2", "foF2"], "ab"):
        q = d[(d.target == t) & (d.ambito == "Entrenamiento")]
        for reloj in ["UT", "SZA", "LST"]:
            s = q[q.reloj == reloj].sort_values("k_h")
            if not len(s):
                continue
            k, mk, ls = est[reloj]
            ax.fill_between(s.k_h, s.degradacion_lo, s.degradacion_hi, color=E.COLOR[k], alpha=0.18, lw=0)
            ax.plot(s.k_h, s.degradacion_pct, ls=ls, marker=mk, ms=3, color=E.COLOR[k], lw=1.4, label=nom[reloj])
            v = s.set_index("k_h").degradacion_pct
            ctrl.append(f"{t} {reloj}: " + ", ".join(f"{int(kk):+d} h {v[kk]:+.1f}" for kk in (1, 2, 3, 4, 6)))
        ax.axhline(0, color=E.COLOR["texto"], lw=0.7)
        ax.axvline(0, color=E.COLOR["texto2"], lw=0.6, ls=":")
        ax.set_xticks(range(-6, 7, 2)); ax.set_xlim(-6.4, 6.4)
        ax.set_xlabel(tr("Desfase aplicado al reloj (h)", "Clock shift applied (h)"))
        ax.set_ylabel(tr(f"Aumento del MAE de {E.NOMBRE[t]} (%)", f"{E.NOMBRE[t]} MAE increase (%)"))
        ax.set_title(f"({l}) {E.NOMBRE[t]}, " + tr("estaciones entrenadas", "trained stations"), fontsize=8.3, loc="left")
        E.coma(ax, eje="y")
    axs[0, 0].legend(loc="upper center", fontsize=7.4, handlelength=1.8)
    dif = (14.6 - (-71.5)) / 15                      # diferencia de hora local PRUH menos MILL
    for c, t, l, ofs in [(axs[1, 0], "hmF2", "c", (0.6, 0.62)), (axs[1, 1], "foF2", "d", (0.6, 0.62))]:
        s = f[f.target == t].sort_values("k_h").set_index("k_h").MAE
        c.plot(s.index, s.values, color=E.COLOR["helio"], lw=1.5, marker="o", ms=1.8, label=nom["UT"])
        kmin = s.idxmin()
        c.plot([kmin], [s[kmin]], "o", ms=8, mfc="none", mec=E.COLOR["texto"], mew=1.0, zorder=5)
        c.axvline(dif, color=E.COLOR["texto"], lw=0.9, ls="--")
        c.text(dif - 0.25, 0.97, tr("diferencia de hora local\ncon Millstone Hill (5,7 h)",
                                    "local time difference\nwith Millstone Hill (5.7 h)"),
               transform=c.get_xaxis_transform(), ha="right", va="top", fontsize=7.2)
        c.axvline(0, color=E.COLOR["texto2"], lw=0.6, ls=":")
        u = "km" if t == "hmF2" else "MHz"
        dd = 1 if t == "hmF2" else 2
        c.annotate(tr(f"mínimo en {E.num(kmin, 2, signo=True)} h:\n{E.num(s[0], dd)} a {E.num(s[kmin], dd)} {u} "
                      f"({E.num(-100 * (1 - s[kmin] / s[0]), 0)} %)",
                      f"minimum at {kmin:+.2f} h:\n{s[0]:.{dd}f} to {s[kmin]:.{dd}f} {u} ({E.num(-100 * (1 - s[kmin] / s[0]), 0)} %)"),
                   (kmin, s[kmin]), xytext=(-7.6, s.min() + 0.08 * (s.max() - s.min())), fontsize=7.4, va="bottom",
                   arrowprops=dict(arrowstyle="-|>", color=E.COLOR["texto2"], lw=0.7, mutation_scale=7))
        c.set_xticks(range(-8, 9, 2)); c.set_xlim(-8.4, 8.4)
        c.set_xlabel(tr("Desfase aplicado al reloj (h)", "Clock shift applied (h)"))
        c.set_ylabel(E.eje_y(t))
        c.set_title(f"({l}) PRUH, zero-shot, {E.NOMBRE[t]}" + tr(", pasos de 15 min", ", 15 min steps"), fontsize=8.3, loc="left")
        lo_, hi_ = c.get_ylim(); c.set_ylim(lo_ - 0.12 * (hi_ - lo_), hi_)
        E.coma(c, eje="y")
        ctrl.append(f"PRUH {t} (fino): k0 {s[0]:.3f}, mínimo {kmin:+.2f} h {s[kmin]:.3f} ({100 * (1 - s[kmin] / s[0]):.1f} %)")
    CONTROL["fig_desfase_artificial"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 24. forzante que lleva el intervalo en tormenta
def fig_tormenta_forzante():
    tr = E.tr
    vars_ = [("forzantes", tr("Grupo\ncompleto", "Whole\ngroup")), ("Kp_prev", "Kp"), ("Dst_prev", "Dst"),
             ("F107P_prev", "F10.7P"), ("SN_prev", tr("Manchas", "Sunspots"))]
    tonos = {"hmF2": "#8a3412", "hF2": "#c9561f", "foF2": "#eea27a"}
    v = D.tabla("intervalo_por_forzante_semillas.csv")
    v = v[(v.station == "todas") & (v.fuente == "ambas") & (v.regimen == "tormenta") & (v.grupo == "todas")]
    fig, ax = E.figura(alto=2.9, ancho=E.MEDIO * 1.25)
    w = 0.26
    ctrl = []
    for j, t in enumerate(["hmF2", "hF2", "foF2"]):
        q = v[v.target == t].pivot_table(index="variable", columns="semilla", values="delta_IS_pct")
        q = q.loc[[k for k, _ in vars_]]
        x = np.arange(5) + (j - 1) * w
        ax.bar(x, q.mean(axis=1), w, color=tonos[t], label=E.NOMBRE[t], edgecolor="white", lw=0.4)
        for kk, sem in enumerate(q.columns):
            ax.plot(x, q[sem], ls="", marker="o", ms=2.6, mfc="white", mec=E.COLOR["texto"], mew=0.7, zorder=4)
        ctrl.append(f"{t}: " + "; ".join(f"{n.split(chr(10))[0]} " + "/".join(f"{q.loc[k, s]:.1f}" for s in q.columns)
                                         for k, n in vars_))
    ax.axhline(0, color=E.COLOR["texto"], lw=0.7)
    ax.axvline(0.5, color=E.COLOR["rejilla"], lw=0.8)
    ax.set_xticks(range(5), [n for _, n in vars_], fontsize=7.8); ax.tick_params(axis="x", length=0)
    ax.set_ylabel(tr("Aumento del puntaje de intervalo\nen tormenta al barajar (%)", "Storm interval score\nincrease when shuffled (%)"))
    h, l = ax.get_legend_handles_labels()
    h.append(Line2D([], [], ls="", marker="o", ms=3, mfc="white", mec=E.COLOR["texto"], mew=0.7))
    l.append(tr("Cada semilla (42, 43, 44)", "Each seed (42, 43, 44)"))
    ax.legend(h, l, loc="upper right", fontsize=7.4, title=tr("TFT Helio, media de 3 semillas", "TFT Helio, mean of 3 seeds"),
              title_fontsize=7.4)
    E.coma(ax, eje="y")
    CONTROL["fig_tormenta_forzante"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ G5. descomposición por reentrenamiento
def fig_reentrenamiento():
    tr = E.tr
    r = D.tabla("descomposicion_reentrenamiento.csv")
    r = r[(r.set == "test") & (r.regimen == "todos") & (r.station == "todas") & (r.target == "hmF2")]
    filas = [("solo_historia", tr("Solo la historia del parámetro", "Only the parameter history")),
             ("sin_estaticas", tr("Sin coordenadas", "Without coordinates")),
             ("sin_calendario", tr("Sin calendario", "Without calendar")),
             ("sin_forzantes", tr("Sin forzantes", "Without drivers")),
             ("sin_otros_iono", tr("Sin otros parámetros ionosféricos", "Without other ionospheric parameters")),
             ("sin_y24", tr("Sin el valor de 24 h antes", "Without the value 24 h before")),
             ("sin_rezagos_6h", tr("Sin los rezagos de 6 h", "Without the 6 h lags")),
             ("sin_medias_72h", tr("Sin las medias horarias de 7 a 72 h", "Without hourly means 7 to 72 h"))]
    mods = [("LightGBM", E.COLOR["lgbm"], -0.19), ("Ridge", E.COLOR["ridge"], 0.19)]
    fig = plt.figure(figsize=(E.ANCHO, 4.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[8, 1.5], hspace=0.18, wspace=0.08)
    ctrl = []
    for col, (g, tit) in enumerate([("Entrenamiento", tr("Estaciones entrenadas", "Trained stations")),
                                    ("Zero-shot", tr("PRUH y EGLI (no vistas)", "PRUH and EGLI (unseen)"))]):
        ax = fig.add_subplot(gs[0, col]); bx = fig.add_subplot(gs[1, col])
        y = np.arange(len(filas))
        for mdl, c, dy in mods:
            q = r[(r.grupo == g) & (r.modelo == mdl)].set_index("variante")
            v = q.loc[[f for f, _ in filas]]
            ax.barh(y + dy, v.cambio_pct, 0.36, color=c, label=mdl,
                    xerr=[v.cambio_pct - v.cambio_lo, v.cambio_hi - v.cambio_pct],
                    error_kw=dict(lw=0.7, ecolor=E.COLOR["texto"]))
            s = q.loc["solo_climatologia"]
            bx.barh(dy, s.cambio_pct, 0.36, color=c, xerr=[[s.cambio_pct - s.cambio_lo], [s.cambio_hi - s.cambio_pct]],
                    error_kw=dict(lw=0.7, ecolor=E.COLOR["texto"]))
            bx.text(s.cambio_hi + 8, dy, f"{E.num(s.cambio_pct, 0, signo=True)} % ({E.num(s.MAE, 1)} km)", va="center",
                    fontsize=7)
            ctrl.append(f"{mdl} {g}: " + ", ".join(f"{f} {v.loc[f, 'cambio_pct']:+.1f}" for f, _ in filas)
                        + f", solo_climatologia {s.cambio_pct:+.0f} ({s.MAE:.1f} km); completo {q.loc['completo', 'MAE']:.2f} km")
        ax.axvline(0, color=E.COLOR["texto"], lw=0.8); bx.axvline(0, color=E.COLOR["texto"], lw=0.8)
        ax.set_yticks(y, [n for _, n in filas] if col == 0 else []); ax.invert_yaxis()
        ax.tick_params(axis="y", length=0)
        ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); ax.grid(axis="y", visible=False)
        bx.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); bx.grid(axis="y", visible=False)
        ax.set_xlim(-6, 16 if g == "Entrenamiento" else 56)
        bx.set_xlim(0, 400)
        bx.set_yticks([0], [tr("Solo coordenadas y calendario", "Only coordinates and calendar")] if col == 0 else [])
        bx.set_ylim(-0.55, 0.55); bx.invert_yaxis(); bx.tick_params(axis="y", length=0)
        ax.set_title(f"({'ab'[col]}) {tit}", fontsize=8.5, loc="left")
        E.coma(ax, bx, eje="x")
    h = [Patch(fc=c, label=f"{mdl}") for mdl, c, _ in mods]
    fig.legend(handles=h, loc="upper right", bbox_to_anchor=(0.99, 1.0), ncol=2, fontsize=7.8)
    fig.supxlabel(tr("Cambio del MAE de hmF2 al reentrenar sin el grupo, respecto del modelo completo (%)",
                     "hmF2 MAE change when retrained without the group, relative to the full model (%)"), fontsize=9, x=0.63, y=0.0)
    fig.subplots_adjust(left=0.27, right=0.99, top=0.9, bottom=0.11)
    CONTROL["fig_reentrenamiento"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 25. riesgo y cobertura
REG_EST = {"MILL": "#256abf", "JICA": "#c98500", "GRAH": "#8e2f5c"}


def fig_riesgo_cobertura():
    tr = E.tr
    r = D.tabla("riesgo_cobertura_v5.csv")
    r = r[(r.senal == "entropia") & r.station.isin(E.ST_TRAIN)]
    fig, axs = E.figura(alto=2.9, columnas=3, sharey=True, gridspec_kw=dict(wspace=0.1))
    ctrl = []
    for ax, t, l in zip(axs, ["hmF2", "hF2", "foF2"], "abc"):
        q = r[r.modelo == f"TFT_v5_Helio_{t}"]
        for s in E.ST_TRAIN:
            z = q[q.station == s].sort_values("cobertura_pct")
            ax.plot(z.cobertura_pct, 100 * z.MAE_retenido / z.MAE_sin_filtro, color=REG_EST[s], lw=1.5, label=s)
            ax.plot(z.cobertura_pct, 100 * z.MAE_oraculo / z.MAE_sin_filtro, color=REG_EST[s], lw=1.0, ls=":")
            h = z.set_index("cobertura_pct")
            ctrl.append(f"{t} {s}: 50 % atención {100 * (1 - h.loc[50, 'MAE_retenido'] / h.loc[50, 'MAE_sin_filtro']):+.1f}, "
                        f"oráculo {100 * (1 - h.loc[50, 'MAE_oraculo'] / h.loc[50, 'MAE_sin_filtro']):+.1f}")
        ax.axhline(100, color=E.COLOR["texto"], lw=0.8, ls="--")
        ax.axvline(50, color=E.COLOR["rejilla"], lw=0.8)
        ax.set_xlim(100, 5); ax.set_xticks([100, 75, 50, 25])
        ax.set_xlabel(tr("Ventanas retenidas (%)", "Windows retained (%)"))
        ax.set_title(f"({l}) {E.NOMBRE[t]}, TFT Helio", fontsize=8.3, loc="left")
        E.coma(ax, eje="y")
    axs[0].set_ylabel(tr("MAE de las ventanas retenidas\n(% del MAE sin descartar)", "MAE of retained windows\n(% of MAE without discarding)"))
    axs[0].set_ylim(0, 130)
    hs = [Line2D([], [], color=REG_EST[s], lw=1.5, label=s) for s in E.ST_TRAIN]
    hm = [Line2D([], [], color=E.COLOR["texto2"], lw=1.5, label=tr("Descartando por dispersión de la atención", "Discarding by attention spread")),
          Line2D([], [], color=E.COLOR["texto2"], lw=1.0, ls=":", label=tr("Oráculo (descartando por el error real)", "Oracle (discarding by true error)")),
          Line2D([], [], color=E.COLOR["texto"], lw=0.8, ls="--", label=tr("Azar", "Random"))]
    h = [x for par in zip(hs, hm) for x in par]
    fig.legend(handles=h, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 0.0), fontsize=7.6, columnspacing=1.2)
    fig.subplots_adjust(left=0.1, right=0.99, top=0.9, bottom=0.36, wspace=0.1)
    CONTROL["fig_riesgo_cobertura"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 12. Shapley por horizonte
def fig_shapley_horizonte():
    tr = E.tr
    bandas = ["0-1 h", "1-3 h", "3-6 h"]
    s = D.tabla("shapley.csv")
    s = s[(s.fuente == "bloques") & (s.grupo == "Entrenamiento") & (s.station == "todas")
          & (s.actividad == "todas") & s.horizonte.isin(bandas)]
    fig, axs = E.figura(alto=2.6, columnas=3, sharey=True, gridspec_kw=dict(wspace=0.1))
    ctrl = []
    for ax, t, l in zip(axs, ["hmF2", "hF2", "foF2"], "abc"):
        for cfg, ls, mk in [("Base", "--", "o"), ("Helio", "-", "o")]:
            m = f"TFT_v5_{cfg}_{t}"
            for g in ["historia", "geografia"]:
                q = s[(s.corrida == m) & (s.grupo_entrada == g)].set_index("horizonte").loc[bandas]
                ax.plot(range(3), q.pct_del_total, ls=ls, marker=mk, color=GRUPO_COLOR[g] if g == "historia" else "#7d7c76",
                        mfc="white" if cfg == "Base" else None, ms=4, lw=1.4)
                if cfg == "Helio":
                    ctrl.append(f"{t} {g}: " + "/".join(f"{v:.0f}" for v in q.pct_del_total))
        ax.set_xticks(range(3), [b.replace("-", " a ") for b in bandas])
        ax.set_xlim(-0.3, 2.3)
        ax.set_title(f"({l}) {E.NOMBRE[t]}", fontsize=8.5, loc="left")
        ax.set_xlabel(tr("Banda de horizonte", "Horizon band"))
    axs[0].set_ylabel(tr("Aporte de Shapley (% del total)", "Shapley contribution (% of total)"))
    axs[0].set_ylim(0, 100)
    h = [Line2D([], [], color=GRUPO_COLOR["historia"], lw=1.4, label=_grupo_txt("historia")),
         Line2D([], [], color="#7d7c76", lw=1.4, label=_grupo_txt("geografia")),
         Line2D([], [], color=E.COLOR["texto2"], ls="-", marker="o", ms=4, label="Helio"),
         Line2D([], [], color=E.COLOR["texto2"], ls="--", marker="o", mfc="white", ms=4, label="Base")]
    fig.legend(handles=h, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.0), fontsize=7.8)
    fig.subplots_adjust(left=0.08, right=0.99, top=0.9, bottom=0.3, wspace=0.1)
    E.coma(*axs, eje="y")
    CONTROL["fig_shapley_horizonte"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 13. TFT LST contra LightGBM
def fig_tft_lightgbm():
    tr = E.tr
    m = pd.read_csv(V5 / "baselines_ml/hmF2_helio_lst21/metricas.csv")
    m = m[m.set == "test"]
    st = D.leer("estaciones21.csv").set_index("station")
    st["o"] = st.regimen.map({"media_norte": 0, "ecuatorial": 1, "media_sur": 2})
    st = st.sort_values(["entrenada", "o", "lat"], ascending=[False, True, False])
    orden = list(st.index)
    fig, axs = E.figura(alto=4.4, filas=2, sharex=True, gridspec_kw=dict(height_ratios=[1.1, 1], hspace=0.12))
    a, b = axs
    x = np.arange(len(orden))
    for ax in axs:
        ax.axvspan(-0.5, 2.5, color=E.COLOR["banda"], zorder=0, lw=0)
        for i, s_ in enumerate(orden):
            if st.loc[s_, "regimen"] == "ecuatorial" and not st.loc[s_, "entrenada"]:
                ax.axvspan(i - 0.5, i + 0.5, color="#fbf3e2", zorder=0, lw=0)
    a.text(1, 1.01, tr("entrenadas", "trained"), transform=a.get_xaxis_transform(), ha="center", va="bottom", fontsize=7.3,
           color=E.COLOR["texto2"])
    a.text(11.5, 1.01, tr("zero-shot (fondo ocre: ecuatorial y baja latitud)", "zero-shot (ochre: equatorial and low latitude)"),
           transform=a.get_xaxis_transform(), ha="center", va="bottom", fontsize=7.3, color=E.COLOR["texto2"])
    piv = m.pivot(index="ambito", columns="metodo", values="MAE").loc[orden]
    a.plot(x - 0.12, piv.TFT, "D", color=E.COLOR["lst"], ms=4.2, label=E.t("lst"))
    a.plot(x + 0.12, piv.LightGBM, "s", color=E.COLOR["lgbm"], ms=4.2, label=tr("LightGBM con hora local", "LightGBM with local time"))
    for xi, u, v in zip(x, piv.TFT, piv.LightGBM):
        a.plot([xi - 0.12, xi + 0.12], [u, v], color=E.COLOR["rejilla"], lw=1.0, zorder=0)
    a.set_ylabel(E.eje_y("hmF2"))
    a.legend(loc="upper left", fontsize=7.8, ncol=1)
    a.set_ylim(top=46)
    E.letra(a, "a", x=-0.09)
    d = m[m.metodo == "LightGBM"].set_index("ambito").loc[orden]
    b.errorbar(x, d.TFT_mejora_vs_metodo_pct, yerr=[d.TFT_mejora_vs_metodo_pct - d.TFT_mejora_lo,
                                                     d.TFT_mejora_hi - d.TFT_mejora_vs_metodo_pct],
               fmt="o", color=E.COLOR["lst"], ms=4, elinewidth=1.0, capsize=0)
    b.axhline(0, color=E.COLOR["texto"], lw=0.8)
    b.set_ylabel(tr("Mejora del TFT LST sobre\nLightGBM (%, IC 95 %)", "TFT LST improvement over\nLightGBM (%, 95 % CI)"))
    b.text(0.995, 0.04, tr("negativo: LightGBM mejor", "negative: LightGBM better"), transform=b.transAxes, ha="right",
           fontsize=7.2, color=E.COLOR["texto2"])
    b.set_xticks(x, [o.rstrip("_") for o in orden], fontsize=7.6, rotation=45, ha="right", rotation_mode="anchor")
    b.tick_params(axis="x", length=0)
    b.set_xlim(-0.6, len(orden) - 0.4)
    E.letra(b, "b", x=-0.09)
    E.coma(a, b, eje="y")
    g = m[m.ambito.isin(["Entrenamiento", "Zero-shot"])].pivot(index="ambito", columns="metodo", values="MAE")
    CONTROL["fig_tft_lightgbm"] = ("entrenamiento TFT {:.2f} / LGBM {:.2f}; zero-shot TFT {:.2f} / LGBM {:.2f}; "
                                   .format(g.loc["Entrenamiento", "TFT"], g.loc["Entrenamiento", "LightGBM"],
                                           g.loc["Zero-shot", "TFT"], g.loc["Zero-shot", "LightGBM"])
                                   + ", ".join(f"{a_} {v:+.0f}" for a_, v in d.TFT_mejora_vs_metodo_pct.items()))
    return fig


# ------------------------------------------------------------------ 14. atención contra ACF
def fig_atencion_acf():
    tr = E.tr
    p = pd.read_csv(V5 / "atencion_rezago/perfiles.csv")
    c = pd.read_csv(V5 / "atencion_rezago/correlaciones.csv")
    m = "TFT_v5_Helio_hmF2"
    fig, axs = E.figura(alto=4.2, filas=2, columnas=3, sharex=True, gridspec_kw=dict(hspace=0.12, wspace=0.12,
                                                                                    height_ratios=[1, 1.2]))
    ctrl = []
    for j, s in enumerate(E.ST_TRAIN):
        q = p[(p.modelo == m) & (p.station == s)].sort_values("rezago_h")
        a, b = axs[0, j], axs[1, j]
        a.plot(q.rezago_h, q.att_media * 100, color=E.COLOR["helio"], lw=1.2)
        a.axhline(100 / len(q), color=E.COLOR["texto2"], lw=0.7, ls=":")
        b.plot(q.rezago_h, q.acf.abs(), color=E.COLOR["obs"], lw=1.3, label="|ACF|")
        b.plot(q.rezago_h, q.pacf.abs(), color=E.COLOR["pers_diurna"], lw=1.0, label="|PACF|")
        for v, ls, lab in [("xc_Kp_prev", ":", "Kp"), ("xc_Dst_prev", "-.", "Dst"), ("xc_F107P_prev", "--", "F10.7P")]:
            b.plot(q.rezago_h, q[v].abs(), color=GRUPO_COLOR["forzantes"], lw=1.0, ls=ls,
                   label=tr(f"|corr. cruzada {lab}|", f"|cross corr. {lab}|"))
        r = c[(c.modelo == m) & (c.station == s) & (c.cabeza == "media")].set_index("perfil_datos")
        a.set_title(f"{s}\nSpearman " + tr("con", "with") + f" |ACF|: {E.num(r.loc['acf', 'spearman'], 2)}",
                    fontsize=8.3, loc="center")
        b.set_xlabel(tr("Rezago (h)", "Lag (h)"))
        b.set_xticks(range(0, 73, 12)); b.set_xlim(0, 72); b.set_ylim(0, 0.25)
        ctrl.append(f"{s}: rho ACF {r.loc['acf', 'spearman']:.2f}, PACF {r.loc['pacf', 'spearman']:.2f}, "
                    f"Kp {r.loc['xc_Kp_prev', 'spearman']:.2f}, Dst {r.loc['xc_Dst_prev', 'spearman']:.2f}, "
                    f"F107P {r.loc['xc_F107P_prev', 'spearman']:.2f}")
        if j:
            a.tick_params(labelleft=False); b.tick_params(labelleft=False)
    ymax = max(ax.get_ylim()[1] for ax in axs[0])
    for ax in axs[0]:
        ax.set_ylim(0, ymax)
    axs[0, 0].set_ylabel(tr("Atención media\n(% por paso)", "Mean attention\n(% per step)"))
    axs[1, 0].set_ylabel(tr("|Correlación| media\n(anomalía)", "Mean |correlation| over\nthe horizon (anomaly)"))
    E.letra(axs[0, 0], "a", x=-0.36, y=1.0); E.letra(axs[1, 0], "b", x=-0.36, y=1.0)
    h, l = axs[1, 0].get_legend_handles_labels()
    h = [Line2D([], [], color=E.COLOR["helio"], lw=1.2), Line2D([], [], color=E.COLOR["texto2"], lw=0.7, ls=":")] + h
    l = [tr("Atención TFT Helio (hmF2)", "TFT Helio attention (hmF2)"), tr("Atención uniforme", "Uniform attention")] + l
    fig.legend(h, l, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.0), fontsize=7.6, columnspacing=1.0)
    fig.subplots_adjust(left=0.12, right=0.99, top=0.88, bottom=0.25, hspace=0.12, wspace=0.08)
    for ax in axs.ravel():
        E.coma(ax, eje="y")
    CONTROL["fig_atencion_acf"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 15. MAE por estación
def fig_mae_estaciones():
    tr = E.tr
    lb = D.tabla("lineas_base.csv")
    ser = ["base", "helio", "lst", "lgbm", "ridge", "pers_diurna", "iri", "climatologia"]
    grupos = ["MILL", "JICA", "GRAH", "Entrenamiento", "PRUH", "EGLI", "Zero-shot"]
    fig, axs = E.figura(alto=7.6, filas=3)
    ctrl = []
    for ax, t, l in zip(axs, ["hmF2", "hF2", "foF2"], "abc"):
        ml = pd.read_csv(V5 / f"baselines_ml/{t}_helio/metricas.csv")
        ml = ml[ml.set == "test"]
        filas = []
        for g in grupos:
            if g in ("Entrenamiento", "Zero-shot"):
                sel = (lb.station == "todas") & (lb.grupo == g)
            else:
                sel = lb.station == g
            q = lb[sel & (lb.set == "test") & (lb.target == t)]
            hel = q[q.modelo == f"TFT_v5_Helio_{t}"].set_index("metodo").MAE
            bas = q[(q.modelo == f"TFT_v5_Base_{t}") & (q.metodo == "TFT")].MAE
            lstq = q[(q.modelo == f"TFT_v5_Helio_LST_{t}") & (q.metodo == "TFT")]
            n_hel = q[(q.modelo == f"TFT_v5_Helio_{t}") & (q.metodo == "TFT")].n.iloc[0]
            assert len(lstq) == 1 and lstq.n.iloc[0] == n_hel, (t, g, "n de hora local distinto al de Helio")
            r = ml[ml.ambito == g].set_index("metodo").MAE
            filas.append(dict(g=g, base=bas.iloc[0], helio=hel.get("TFT"), lst=lstq.MAE.iloc[0], lgbm=r.get("LightGBM"), ridge=r.get("Ridge"),
                              pers_diurna=hel.get("PersDiurna"), iri=hel.get("IRI", np.nan), climatologia=hel.get("Clim")))
        df = pd.DataFrame(filas).set_index("g")
        sers = [s_ for s_ in ser if df[s_].notna().any()]
        n = len(sers); w = 0.82 / n
        x = np.arange(len(grupos), dtype=float); x[3:] += 0.35; x[4:] += 0.35; x[6:] += 0.35
        ax.axvspan(x[4] - 0.55, x[6] + 0.55, color=E.COLOR["banda"], zorder=0, lw=0)
        for k, s_ in enumerate(sers):
            xs = x - 0.41 + w * (k + 0.5)
            kw = dict(hatch="////", edgecolor="#a3a29b", linewidth=0) if s_ == "climatologia" else dict(edgecolor="white", linewidth=0.4)
            if s_ == "lst":
                kw = dict(edgecolor=E.COLOR["texto"], linewidth=0.6)
            lab = {"helio": E.t("helio_corto"), "lst": tr("TFT Helio, hora local", "TFT Helio, local time")}.get(s_, E.t(s_))
            ax.bar(xs, df[s_].values, w, color=E.COLOR[s_], label=lab, zorder=2, **kw)
        ax.set_xticks(x, [{"Entrenamiento": tr("Entrenadas", "Trained"), "Zero-shot": "Zero-shot"}.get(g, g) for g in grupos],
                      fontsize=8)
        for i in (3, 6):
            ax.get_xticklabels()[i].set_fontweight("bold")
        ax.tick_params(axis="x", length=0)
        ax.set_ylabel(E.eje_y(t))
        ax.set_xlim(x[0] - 0.55, x[-1] + 0.55)
        if t == "hF2":
            ax.text(0.995, 0.97, E.t("sin_iri"), transform=ax.transAxes, ha="right", va="top", fontsize=7.2,
                    style="italic", color=E.COLOR["texto2"])
        E.letra(ax, l, x=-0.08)
        E.coma(ax, eje="y")
        e = df.loc["Entrenamiento"]
        ctrl.append(f"{t} Helio UT -> hora local: " + ", ".join(f"{g_} {df.loc[g_, 'helio']:.3f} -> {df.loc[g_, 'lst']:.3f}"
                                                                for g_ in ("PRUH", "EGLI", "Zero-shot", "Entrenamiento")))
        ctrl.append(f"{t} entrenadas: Base {e.base:.3f}, Helio {e.helio:.3f}, PD {e.pers_diurna:.3f}, "
                    f"Clim {e.climatologia:.3f}, IRI {e.iri:.3f}, LGBM {e.lgbm:.3f}, Ridge {e.ridge:.3f}")
    axs[0].text((x[4] + x[6]) / 2, 1.01, E.t("zeroshot"), transform=axs[0].get_xaxis_transform(), ha="center",
                va="bottom", fontsize=7.6, color=E.COLOR["texto2"])
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.01), fontsize=7.6, columnspacing=0.9,
               handlelength=1.2)
    fig.tight_layout(rect=(0, 0.06, 1, 1), h_pad=1.2)
    CONTROL["fig_mae_estaciones"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 16. MAE por horizonte
def fig_mae_horizonte():
    tr = E.tr
    d = D.leer("mae_horizonte.csv")
    d = d[d.set == "test"]
    fig, axs = E.figura(alto=2.7, columnas=3, gridspec_kw=dict(wspace=0.32))
    est = {"TFT_Helio": (E.COLOR["helio"], "-", 1.8, E.t("helio_corto")),
           "Pers": (E.COLOR["persistencia"], "-", 1.2, E.t("persistencia")),
           "PersDiurna": (E.COLOR["pers_diurna"], "--", 1.2, E.t("pers_diurna")),
           "IRI": (E.COLOR["iri"], ":", 1.3, E.t("iri"))}
    ctrl = []
    for ax, t, l in zip(axs, ["hmF2", "hF2", "foF2"], "abc"):
        for mtd, (c, ls, lw, lab) in est.items():
            q = d[(d.target == t) & (d.metodo == mtd)].sort_values("h")
            if len(q):
                ax.plot(q.h * 0.25, q.MAE, color=c, ls=ls, lw=lw, label=lab)
        q = d[(d.target == t) & (d.metodo == "TFT_Helio")].sort_values("h")
        ctrl.append(f"{t}: TFT h1 {q.MAE.iloc[0]:.3f}, h24 {q.MAE.iloc[-1]:.3f}")
        ax.set_title(f"({l}) {E.NOMBRE[t]}", fontsize=8.5, loc="left")
        ax.set_xlabel(tr("Horizonte (h)", "Horizon (h)")); ax.set_xlim(0, 6.1); ax.set_xticks(range(0, 7))
        ax.set_ylabel(E.eje_y(t)); ax.set_ylim(bottom=0)
        E.coma(ax, eje="y")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.0), fontsize=7.8)
    fig.subplots_adjust(left=0.08, right=0.99, top=0.9, bottom=0.3, wspace=0.35)
    CONTROL["fig_mae_horizonte"] = " | ".join(ctrl)
    return fig


# ------------------------------------------------------------------ 17. causalidad y Shapley lado a lado
FORZ = [("Kp_prev", "Kp"), ("Dst_prev", "Dst"), ("F107P_prev", "F10.7P"), ("SN_prev", "SN")]


def fig_causalidad():
    tr = E.tr
    sv = D.tabla("shapley_por_variable.csv")
    sv = sv[(sv.fuente == "bloques") & (sv.grupo == "Entrenamiento") & (sv.station == "todas") & (sv.actividad == "todas")]
    fig, axs = E.figura(alto=6.0, filas=3, columnas=2, gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.35, hspace=0.45))
    gris = {0: "#ffffff", 1: "#d3d2cb", 2: "#5f5e59"}
    ctrl = []
    for i, t in enumerate(["hmF2", "hF2", "foF2"]):
        c = pd.read_parquet(D.INF / f"results/causality_v5_test/{t}/causalidad.parquet")
        a, b = axs[i]
        ests = E.ESTACIONES
        for r, s in enumerate(ests):
            for k, (v, nom) in enumerate(FORZ):
                q = c[(c.station == s) & (c.driver == v)].iloc[0]
                g_ = q.granger_q_surr < 0.05
                te = q.te_q < 0.05
                n = int(g_) + int(te)
                a.add_patch(plt.Rectangle((k + 0.03, r + 0.04), 0.94, 0.92, fc=gris[n], ec=E.COLOR["rejilla"] if n == 0 else gris[n], lw=0.8))
                txt = " + ".join([x for x, f in [("G", g_), ("TE", te)] if f])
                a.text(k + 0.5, r + 0.5, txt, ha="center", va="center", fontsize=7,
                       color="white" if n == 2 else E.COLOR["texto"])
        a.set_xlim(0, 4); a.set_ylim(len(ests), 0)
        a.set_xticks(np.arange(4) + 0.5, [f[1] for f in FORZ]); a.set_yticks(np.arange(len(ests)) + 0.5, ests)
        a.tick_params(length=0); a.grid(False)
        for sp in a.spines.values():
            sp.set_visible(False)
        a.set_title(f"({'ace'[i]}) " + tr(f"{E.NOMBRE[t]}: causalidad en los datos (2024 a 2025)", f"{E.NOMBRE[t]}: causality in the data (2024 to 2025)"),
                    fontsize=8.3, loc="left")
        cnt = {nom: int(((c[c.driver == v].granger_q_surr < 0.05) | (c[c.driver == v].te_q < 0.05)).sum()) for v, nom in FORZ}
        ctrl.append(f"{t} causal (G o TE, q<0,05): " + ", ".join(f"{k} {n}/5" for k, n in cnt.items()))
        # Shapley por variable, TFT Helio
        q = sv[sv.corrida == f"TFT_v5_Helio_{t}"].set_index("variable")
        vals = [q.loc[v, "delta_MAE_pct"] if v in q.index else np.nan for v, _ in FORZ]
        err = [q.loc[v, "se_permutacion"] / q.loc[v, "MAE_completo"] * 100 * 1.96 if v in q.index else 0 for v, _ in FORZ]
        yb = np.arange(4)
        b.barh(yb, vals, xerr=err, color=GRUPO_COLOR["forzantes"], height=0.6, error_kw=dict(lw=0.8, ecolor=E.COLOR["texto"]))
        b.set_yticks(yb, [f[1] for f in FORZ]); b.invert_yaxis(); b.tick_params(axis="y", length=0)
        b.axvline(0, color=E.COLOR["texto"], lw=0.8)
        b.set_xlim(-0.5, 2.5)
        b.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); b.grid(axis="y", visible=False)
        b.set_title(f"({'bdf'[i]}) " + tr("Aumento del MAE al barajar (%), TFT Helio", "MAE increase when shuffled (%), TFT Helio"), fontsize=8.3, loc="left")
        E.coma(b, eje="x")
        ctrl.append(f"{t} Shapley var: " + ", ".join(f"{n} {v:.2f}" for (_, n), v in zip(FORZ, vals)))
    axs[2, 1].set_xlabel(tr("Modelo: % del MAE completo", "Model: % of full MAE"))
    h = [Patch(fc=gris[2], label=tr("Granger y entropía de transferencia", "Granger and transfer entropy")),
         Patch(fc=gris[1], label=tr("Solo una de las dos", "Only one of the two")),
         Patch(fc="white", ec=E.COLOR["rejilla"], label=tr("Ninguna (q ≥ 0,05)".replace("≥", "$\\geq$"), "Neither (q $\\geq$ 0.05)"))]
    fig.legend(handles=h, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02), fontsize=7.6,
               title=tr("Significancia tras Benjamini y Hochberg (G: Granger condicional; TE: entropía de transferencia)",
                        "Significance after Benjamini and Hochberg (G: conditional Granger; TE: transfer entropy)"),
               title_fontsize=7.6)
    fig.subplots_adjust(bottom=0.16)
    CONTROL["fig_causalidad"] = " | ".join(ctrl)
    return fig



# ------------------------------------------------------------------ 0b. comparación con LIFT a 24 h, por banda
def fig_lift():
    tr = E.tr
    d = D.tabla("lift_por_banda.csv")
    d = d[d.set == "test"]
    grupos = [("Zero-shot, media", tr("No vistas, latitud media", "Unseen, mid latitude")),
              ("Zero-shot, baja", tr("No vistas, latitud baja", "Unseen, low latitude")),
              ("Zero-shot, todas", tr("No vistas, todas", "Unseen, all")),
              ("Entrenamiento", tr("Entrenadas", "Trained"))]
    lift_c, iri_c = E.COLOR["iri"], "#b5b4ad"
    fig, axs = E.figura(alto=3.5, columnas=2, gridspec_kw=dict(wspace=0.22))
    ctrl = []
    h = 0.26
    for ax, t, l in zip(axs, ["hmF2", "foF2"], "ab"):
        q = d[d.target == t].set_index("ambito")
        xmax = 105 if t == "hmF2" else 3.6
        for gi, (amb, nom) in enumerate(grupos):
            r_ = q.loc[amb]
            y0 = gi
            ax.barh(y0 - h, r_.RMSE_LIFT_TFT, h * 0.92, color=E.COLOR["lst"])
            ax.barh(y0, r_.RMSE_LIFT_IRI, h * 0.92, color=iri_c)
            dd = 1 if t == "hmF2" else 2
            ax.text(r_.RMSE_LIFT_TFT + 0.012 * xmax, y0 - h,
                    f"{E.num(r_.RMSE_LIFT_TFT, dd)}   " + tr("habilidad ", "skill ") + f"{E.num(r_.habilidad_pct, 1, signo=True)} % "
                    f"[{E.num(r_.hab_lo, 1)}; {E.num(r_.hab_hi, 1)}]", va="center", fontsize=6.9)
            ax.text(r_.RMSE_LIFT_IRI + 0.012 * xmax, y0, E.num(r_.RMSE_LIFT_IRI, dd), va="center", fontsize=6.9,
                    color=E.COLOR["texto2"])
            lv = r_.LIFT_RMSE
            if pd.notna(lv):
                ax.plot([lv], [y0 + h], marker="D", ms=5.5, color=lift_c, ls="")
                ax.plot([0, lv], [y0 + h, y0 + h], color=lift_c, lw=0.8, ls=":")
                extra = tr(" (todo su test)", " (whole test)") if amb == "Zero-shot, todas" else ""
                ax.text(lv + 0.025 * xmax, y0 + h, E.num(lv, dd) + extra, va="center", fontsize=6.9, color=lift_c)
            ctrl.append(f"{t} {amb} (n={int(r_.n_estaciones)}): TFT {r_.RMSE_LIFT_TFT:.3f}, IRI {r_.RMSE_LIFT_IRI:.3f}, "
                        f"hab {r_.habilidad_pct:+.1f} [{r_.hab_lo:.1f}; {r_.hab_hi:.1f}], PICP80 {r_.PICP80_por_ventana:.0f}, "
                        f"LIFT {lv}")
            if gi:
                ax.axhline(gi - 0.5, color=E.COLOR["rejilla"], lw=0.7)
        ax.axhline(2.5, color=E.COLOR["texto2"], lw=0.8)
        ax.set_yticks(range(4), [g[1] for g in grupos] if l == "a" else [], fontsize=8)
        ax.set_ylim(3.5, -0.5); ax.tick_params(axis="y", length=0)
        ax.set_xlim(0, xmax)
        ax.grid(axis="x", color=E.COLOR["rejilla"], lw=0.6); ax.grid(axis="y", visible=False)
        ax.set_xlabel(tr(f"RMSE medio por pronóstico de 24 h ({E.UNIDAD[t]})", f"Mean RMSE per 24 h forecast ({E.UNIDAD[t]})"))
        ax.set_title(f"({l}) {E.NOMBRE[t]}", fontsize=8.5, loc="left")
        E.coma(ax, eje="x")
        z = d[(d.target == t) & (d.ambito == "Zero-shot, todas")].iloc[0]
        ctrl.append(f"LIFT {t} todo su test: RMSE {z.LIFT_RMSE}, su IRI {z.LIFT_IRI_todo}, habilidad {z.LIFT_habilidad_todo_pct:.1f}")
    hdl = [Patch(fc=E.COLOR["lst"], label=tr("TFT 24 h con hora local", "TFT 24 h with local time")),
           Patch(fc=iri_c, label=tr("IRI (PyIRI), la de este trabajo", "IRI (PyIRI), this work")),
           Line2D([], [], marker="D", ms=5.5, ls="", color=lift_c, label="LIFT (Alford-Lago et al.)")]
    fig.legend(handles=hdl, loc="upper center", ncol=3, bbox_to_anchor=(0.55, 1.03), fontsize=7.8)
    fig.subplots_adjust(left=0.19, right=0.99, top=0.88, bottom=0.3)
    fig.text(0.01, 0.02, tr("Bandas de latitud geomagnética de la Tabla 4 de LIFT (|lat| < 20°, 20 a 60°). No vistas: 18 estaciones (13 de latitud media, 5 de baja); bloques de prueba.\n"
                            "LIFT: estaciones retenidas de una red de unas 128, entrenado con muchas más estaciones; su IRI (PyIRI, SHU2015 en hmF2) no es la nuestra y no publica su valor por banda.",
                            "Geomagnetic latitude bands of LIFT Table 4 (|lat| < 20°, 20 to 60°). Unseen: 18 stations (13 mid latitude, 5 low); test blocks.\n"
                            "LIFT: held out stations of a network of about 128, trained on many more stations; its IRI (PyIRI, SHU2015 for hmF2) differs from ours and is not published by band."),
             ha="left", va="bottom", fontsize=6.8, color=E.COLOR["texto2"], linespacing=1.4)
    CONTROL["fig_lift"] = " | ".join(ctrl)
    return fig


FIGURAS = {
    "fig_fase_pruh": fig_fase_pruh,
    "fig_zeroshot_red": fig_zeroshot_red,
    "fig_shapley_grupos": fig_shapley_grupos,
    "fig_cobertura_tormenta": fig_cobertura_tormenta,
    "fig_tft_lightgbm": fig_tft_lightgbm,
    "fig_atencion_acf": fig_atencion_acf,
    "fig_shapley_horizonte": fig_shapley_horizonte,
    "fig_mae_estaciones": fig_mae_estaciones,
    "fig_mae_horizonte": fig_mae_horizonte,
    "fig_causalidad": fig_causalidad,
    "fig_desfase_artificial": fig_desfase_artificial,
    "fig_tormenta_forzante": fig_tormenta_forzante,
    "fig_riesgo_cobertura": fig_riesgo_cobertura,
    "fig_reentrenamiento": fig_reentrenamiento,
    "fig_lift": fig_lift,
}
