"""Figura 8. Fonte: PECC [22], Fase 4 (somente os quatro meses informados)"""

from pathlib import Path

import matplotlib.pyplot as plt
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


def plot_figure_08() -> None:
    """Figura 8. Fonte: PECC [22], Fase 4 (somente os quatro meses informados)"""
    fig, ax = new_figure(2.6)
    v = [-25657.65, -4.92, 1161.12, 22149.71]
    b = ax.bar(range(4), v, color=[LIGHT, LIGHT, YELLOW, YELLOW], ec=INK, lw=0.7, width=0.6)
    ax.bar_label(
        b,
        labels=[("−" if i < 0 else "+") + "R$ " + br(abs(i), 2) for i in v],
        padding=3,
        fontsize=9,
    )
    ax.axhline(0, color=INK, lw=0.8)
    ax.set_ylim(-33000, 29000)
    ax.set_yticks([])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(length=0)
    ax.set_xticks(
        range(4),
        [
            "Mês 34\nfim do financiamento",
            "Mês 56\nquase equilíbrio",
            "Mês 57\npayback efetivo",
            "Mês 75",
        ],
    )
    save_and_show(fig, 8)


if __name__ == "__main__":
    plot_figure_08()
