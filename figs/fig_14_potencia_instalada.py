"""Figura 14. Fonte: Tabela 1 (somente itens com potência em kWp/MWp)"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import Patch

OUTPUT_DIR = Path("figs")
OUTPUT_DIR.mkdir(exist_ok=True)

YELLOW, AMBER, LIGHT, WHITE, INK = "#EAB308", "#F59E0B", "#FEF08A", "#FFFFFF", "#1F2937"
WIDTH = 454 / 72  # largura do texto do relatório (pol.)

for font_file in font_manager.findSystemFonts():
    if "Carlito" in font_file:
        font_manager.fontManager.addfont(font_file)
has_carlito = any(f.name == "Carlito" for f in font_manager.fontManager.ttflist)

plt.rcParams.update({
    "font.family": "Carlito" if has_carlito else "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": INK, "text.color": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
    "hatch.color": INK, "hatch.linewidth": 0.5,
    "pdf.fonttype": 42, "legend.frameon": False,
    "figure.facecolor": WHITE, "figure.dpi": 130,
})


def new_figure(height: float, columns: int = 1, **kwargs) -> tuple[Figure, Axes]:
    return plt.subplots(1, columns, figsize=(WIDTH, height), layout="constrained", **kwargs)


def save_and_show(fig: Figure, number: int) -> None:
    for extension in ("png", "pdf"):
        fig.savefig(OUTPUT_DIR / f"fig_{number:02d}.{extension}", dpi=300)
    plt.show()
    plt.close(fig)


def plot_figure_14() -> None:
    """Figura 14. Fonte: Tabela 1 (somente itens com potência em kWp/MWp)"""
    fig, ax = new_figure(3.1)
    rows = [
        ("Residência, Santa Terezinha/PE [19]", 0.795, 0.795, "0,795"),
        ("4 residências, Barretos/SP [6]", 1.47, 5.40, "1,47 a 5,40"),
        ("Residência, Loanda/PR [16]", 4.62, 4.62, "4,62"),
        ("Concessionária, Ariquemes/RO [22]", 13.4, 13.4, "13,4"),
        ("Padaria, Tucuruí/PA [18]", 45, 45, "45"),
        ("Shopping, Fortaleza/CE [4] (até)", 629.44, 629.44, "629,44"),
        ("Shoppings, Curitiba/PR [9] (até)", 1200, 1200, "1.200"),
        ("Shopping, Brasília/DF [3]", 3222, 3222, "3.222"),
    ]
    for i, (n, lo, hi, s) in enumerate(rows):
        c = LIGHT if i < 3 else (YELLOW if i < 5 else AMBER)
        if hi > lo:
             ax.plot([lo, hi], [i, i], color=INK, lw=2, zorder=1)
        ax.scatter([lo, hi], [i, i], s=55, c=c, ec=INK, lw=0.8, zorder=2)
        ax.annotate(s, (hi, i), (7, 0), textcoords="offset points", va="center", fontsize=9)
    ax.set_xscale("log")
    ax.set_xlim(0.5, 9000)
    ax.set_yticks(range(8), [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1.000"])
    ax.set_xlabel("Potência instalada (kWp, escala logarítmica)")
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#E5E7EB", lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(
        handles=[
             Patch(fc=c, ec=INK, label=n)
             for c, n in [(LIGHT, "Residencial"), (YELLOW, "Comercial"), (AMBER, "Shopping/grande porte")]
        ],
        loc="upper right",
    )
    save_and_show(fig, 14)


if __name__ == "__main__":
    plot_figure_14()
