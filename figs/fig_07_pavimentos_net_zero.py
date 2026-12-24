"""Figura 7. Fonte: PECC [21], Fase 4"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.axes import Axes
from matplotlib.figure import Figure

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


def br(value: float, decimals: int = 0) -> str:
    """Formata um número no padrão brasileiro."""
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def new_figure(height: float, columns: int = 1, **kwargs) -> tuple[Figure, Axes]:
    return plt.subplots(1, columns, figsize=(WIDTH, height), layout="constrained", **kwargs)


def save_and_show(fig: Figure, number: int) -> None:
    for extension in ("png", "pdf"):
        fig.savefig(OUTPUT_DIR / f"fig_{number:02d}.{extension}", dpi=300)
    plt.show()
    plt.close(fig)


def plot_figure_07() -> None:
    """Figura 7. Fonte: PECC [21], Fase 4"""
    fig, ax = new_figure(2.8)
    lab = [
        "Mediterrâneo\nAtenas",
        "Continental\nMilão",
        "Oceânico\nParis",
        "Nórdico\nHelsinque",
    ]
    x = np.arange(4)
    w = 0.38
    for off, v, c, h, n in [
        (-w / 2, [5.3, 4.8, 4.5, 3.0], YELLOW, None, "Cenário eficiente"),
        (w / 2, [3.0, 2.3, 2.1, 1.5], LIGHT, "///", "Cenário de referência EPBD"),
    ]:
        b = ax.bar(x + off, v, w, color=c, ec=INK, lw=0.7, hatch=h, label=n)
        ax.bar_label(b, labels=[br(i, 1) for i in v], padding=2, fontsize=9)
    ax.set_xticks(x, lab)
    ax.tick_params(length=0)
    ax.set_ylim(0, 6.5)
    ax.set_ylabel("Pavimentos atendidos (n)")
    ax.legend(ncols=2, loc="upper right")
    save_and_show(fig, 7)


if __name__ == "__main__":
    plot_figure_07()
