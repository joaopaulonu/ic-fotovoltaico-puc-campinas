"""Figura 10. Fonte: PECC [6] e [19]; Seção 6 (introdução)"""

from collections.abc import Callable, Sequence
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


def draw_bars(
    ax: Axes,
    labels: Sequence[str],
    values: Sequence[float],
    formatter: Callable[[float], str],
    color: str = YELLOW,
    horizontal: bool = False,
    title: str | None = None,
    pad: float = 1.18,
    value_labels: Sequence[str] | None = None,
):
    """Barras rotuladas, sem o eixo de valores."""
    positions = np.arange(len(labels))
    style = {"color": color, "edgecolor": INK, "lw": 0.7}
    if horizontal:
        bars = ax.barh(positions, values, height=0.65, **style)
        ax.set_yticks(positions, labels)
        ax.invert_yaxis()
        ax.set_xlim(0, max(values) * pad)
        ax.set_xticks([])
        ax.spines["bottom"].set_visible(False)
    else:
        bars = ax.bar(positions, values, width=0.65, **style)
        ax.set_xticks(positions, labels)
        ax.set_ylim(0, max(values) * pad)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
    ax.bar_label(bars, labels=value_labels or [formatter(v) for v in values], padding=2, fontsize=9)
    ax.tick_params(length=0)
    if title:
        ax.set_title(title, fontsize=10, fontweight="bold")
    return bars


def save_and_show(fig: Figure, number: int) -> None:
    for extension in ("png", "pdf"):
        fig.savefig(OUTPUT_DIR / f"fig_{number:02d}.{extension}", dpi=300)
    plt.show()
    plt.close(fig)


def plot_figure_10() -> None:
    """Figura 10. Fonte: PECC [6] e [19]; Seção 6 (introdução)"""
    fig, ax = new_figure(2.6)
    lab = [
        "Ribeiro [6]\nSistema 1",
        "Ribeiro [6]\nSistema 2",
        "Ribeiro [6]\nSistema 3",
        "Ribeiro [6]\nSistema 4",
        "Santos [19]",
    ]
    draw_bars(ax, lab, [49.46, 29.37, 37.78, 39.99, 4.00], lambda v: br(v, 2) + "%")
    ax.patches[-1].set_facecolor(LIGHT)
    ax.plot([-0.4, 3.4], [10, 10], color=INK, ls="--", lw=1, label="TMA Ribeiro: 10% a.a.")
    ax.plot(
        [3.6, 4.4],
        [2.71, 2.71],
        color=INK,
        ls="-",
        lw=1.6,
        label="TMA Santos: 2,71% a.a. real",
    )
    ax.set_ylabel("TIR (% a.a.)")
    ax.legend(loc="upper right")
    save_and_show(fig, 10)


if __name__ == "__main__":
    plot_figure_10()
