"""Estilo único para todas las figuras de la tesis y del paper.

Uso:
    import estilo as E
    E.configurar("es")          # o "en" para el paper
    fig, ax = E.figura(alto=3.0)
    ...
    E.guardar(fig, "fig_fase_pruh")

Reglas:
- Cada configuración del TFT tiene SIEMPRE el mismo color (COLOR["base"], ["helio"], ["sza"], ["lst"]).
  LST es el hallazgo: verde, el que más destaca junto al naranja de Helio.
- Las referencias físicas y simples van en grises (IRI oscuro, persistencia diurna medio, climatología
  claro con rayado); LightGBM y Ridge en magenta (Ridge más claro).
- Colores de los subproblemas SP1 a SP5 para los diagramas (relleno claro + borde oscuro).
- Español: coma decimal (usar E.num() en textos y E.coma(ax) en los ejes). Sin rayas ni guiones largos.
- Ancho de página 16 cm; media página 7,8 cm.
"""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parent          # figures/
ANCHO = 16 / 2.54                               # pulgadas, ancho de página
MEDIO = 7.8 / 2.54                              # media página

# Paleta categórica validada (validate_palette.js, orden fijo). Base/Helio/LST/LightGBM pasan
# el umbral normal; LST y LightGBM quedan en la banda de aviso CVD, por eso siempre van además con
# marcador o tipo de línea distinto.
COLOR = {
    "base": "#2a78d6",        # TFT Base (azul)
    "helio": "#eb6834",       # TFT Helio, hora UT (naranja)
    "sza": "#6250d6",         # TFT Helio + cos(SZA) (violeta)
    "lst": "#12a36f",         # TFT Helio con hora solar local (verde): el hallazgo
    "lgbm": "#b8417a",        # LightGBM (magenta)
    "ridge": "#d98bb0",       # Ridge (magenta claro)
    "obs": "#0b0b0b",         # observado
    # referencias simples: grises
    "iri": "#3d3c39",
    "pers_diurna": "#8a8984",
    "persistencia": "#b5b4ad",
    "climatologia": "#d3d2cb",
    # conjuntos de la partición
    "train": "#2a78d6", "val": "#eda100", "test": "#eb6834", "test_futuro": "#b8417a",
    # tinta y fondos
    "texto": "#0b0b0b",
    "texto2": "#52514e",
    "rejilla": "#e4e3de",
    "banda": "#f6f5f2",        # fondo de las estaciones zero-shot
}

# Subproblemas (diagramas): (relleno, borde)
SP = {
    "SP1": ("#dbe9fa", "#1c5cab"),   # datos
    "SP2": ("#fde3d6", "#b4471b"),   # partición y entrenamiento
    "SP3": ("#d5f1e5", "#0b7a52"),   # evaluación
    "SP4": ("#e6e2f8", "#4a3aa7"),   # atribución
    "SP5": ("#f6dde8", "#8e2f5c"),   # validación de la interpretabilidad
}

TEXTOS = {
    "es": {
        "base": "TFT Base", "helio": "TFT Helio (hora UT)", "helio_corto": "TFT Helio",
        "sza": "TFT + cos(SZA)", "lst": "TFT con hora local (LST)",
        "lgbm": "LightGBM", "ridge": "Ridge",
        "iri": "IRI (PyIRI)", "pers_diurna": "Persistencia diurna",
        "persistencia": "Persistencia", "climatologia": "Climatología", "obs": "Observado",
        "mae": "MAE", "estacion": "Estación", "todas": "Media",
        "zeroshot": "No vistas (zero-shot)", "entrenamiento": "Entrenamiento",
        "sin_iri": "IRI no estima h'F2",
        "train": "Entrenamiento", "val": "Validación", "test": "Prueba (bloques)",
        "test_futuro": "Prueba futura 2024 a 2025",
    },
    "en": {
        "base": "TFT Base", "helio": "TFT Helio (UT clock)", "helio_corto": "TFT Helio",
        "sza": "TFT + cos(SZA)", "lst": "TFT with local time (LST)",
        "lgbm": "LightGBM", "ridge": "Ridge",
        "iri": "IRI (PyIRI)", "pers_diurna": "Diurnal persistence",
        "persistencia": "Persistence", "climatologia": "Climatology", "obs": "Observed",
        "mae": "MAE", "estacion": "Station", "todas": "Mean",
        "zeroshot": "Unseen (zero-shot)", "entrenamiento": "Training",
        "sin_iri": "IRI does not provide h'F2",
        "train": "Training", "val": "Validation", "test": "Test (blocks)",
        "test_futuro": "Future test 2024 to 2025",
    },
}

UNIDAD = {"foF2": "MHz", "hmF2": "km", "hF2": "km", "TEC": "TECU"}
NOMBRE = {"foF2": "foF2", "hmF2": "hmF2", "hF2": "h'F2", "TEC": "TEC"}
ESTACIONES = ["MILL", "JICA", "GRAH", "PRUH", "EGLI"]
ST_TRAIN = ["MILL", "JICA", "GRAH"]
ZERO_SHOT = {"PRUH", "EGLI"}

_lang = "es"


def lang():
    return _lang


def configurar(idioma="es"):
    global _lang
    _lang = idioma
    mpl.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Latin Modern Roman", "DejaVu Serif"],
        "mathtext.fontset": "cm",
        "font.size": 9, "axes.titlesize": 9.5, "axes.labelsize": 9,
        "xtick.labelsize": 8.5, "ytick.labelsize": 8.5, "legend.fontsize": 8.5,
        "axes.edgecolor": COLOR["texto2"], "axes.linewidth": 0.6,
        "axes.labelcolor": COLOR["texto"], "text.color": COLOR["texto"],
        "xtick.color": COLOR["texto2"], "ytick.color": COLOR["texto2"],
        "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "xtick.major.size": 3, "ytick.major.size": 3,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "axes.grid.axis": "y", "grid.color": COLOR["rejilla"],
        "grid.linewidth": 0.6, "axes.axisbelow": True,
        "lines.linewidth": 1.6, "lines.markersize": 4.5,
        "legend.frameon": False, "legend.handlelength": 1.6,
        "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03, "hatch.color": "#8a8984", "hatch.linewidth": 0.5,
        "pdf.fonttype": 42, "axes.unicode_minus": True,
    })


def t(clave):
    return TEXTOS[_lang][clave]


def tr(es, en):
    """Texto suelto en el idioma activo."""
    return es if _lang == "es" else en


def num(x, d=1, signo=False):
    """Número con coma decimal en español: num(3.14, 1) -> '3,1'."""
    s = f"{x:+.{d}f}" if signo else f"{x:.{d}f}"
    s = s.replace("-", "−")                     # signo menos tipográfico, no guion largo
    return s.replace(".", ",") if _lang == "es" else s


def coma(*axs, eje="both"):
    """Coma decimal en las etiquetas de los ejes (solo en español)."""
    if _lang != "es":
        return
    def f(x, pos):
        s = f"{x:g}"
        return s.replace("-", "−").replace(".", ",")
    for ax in axs:
        if eje in ("both", "y"):
            ax.yaxis.set_major_formatter(FuncFormatter(f))
        if eje in ("both", "x"):
            ax.xaxis.set_major_formatter(FuncFormatter(f))


def eje_y(param, que="MAE"):
    """Rótulo del eje con unidad, p. ej. 'MAE de hmF2 (km)'."""
    if _lang == "es":
        return f"{que} de {NOMBRE[param]} ({UNIDAD[param]})"
    return f"{NOMBRE[param]} {que} ({UNIDAD[param]})"


def figura(alto=3.0, filas=1, columnas=1, ancho=ANCHO, **kw):
    return plt.subplots(filas, columnas, figsize=(ancho, alto), **kw)


def letra(ax, l, x=-0.08, y=1.03):
    ax.text(x, y, f"({l})", transform=ax.transAxes, fontsize=9.5, va="bottom", ha="left")


def guardar(fig, nombre):
    """PDF vectorial + PNG 300 dpi. Español en figuras/, inglés en figuras/en/."""
    carpeta = RAIZ if _lang == "es" else RAIZ / "en"
    carpeta.mkdir(parents=True, exist_ok=True)
    kw = {"bbox_inches": fig.bbox_inches} if getattr(fig, "exacto", False) else {}   # diapositivas: tamaño exacto
    for ext in ("pdf", "png"):
        fig.savefig(carpeta / f"{nombre}.{ext}", **kw)
    plt.close(fig)
    return carpeta / f"{nombre}.pdf"
