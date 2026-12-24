"""Figura 2. Fonte: PECC [4], Fases 3 e 4"""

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


def plot_figure_02() -> None:
    """Figura 2. Fonte: PECC [4], Fases 3 e 4"""
    fig, axes = plt.subplots(2, 2, figsize=(WIDTH, 4.4), layout="constrained")
    t = ["a-Si", "CdTe", "m-Si", "p-Si"]
    draw_bars(
        axes[0, 0],
        t,
        [259.69, 210.72, 629.44, 459.88],
        lambda v: br(v, 2),
        title="Potência instalada (kWp)",
    )
    draw_bars(
        axes[0, 1],
        t,
        [432.72, 339.56, 977.28, 714.02],
        lambda v: br(v, 2),
        AMBER,
        title="Geração anual (MWh/ano)",
    )
    draw_bars(
        axes[1, 0],
        t,
        [5.45, 5.72, 4.82, 4.38],
        lambda v: br(v, 2),
        LIGHT,
        title="Custo específico (R$/Wp)",
    )
    draw_bars(
        axes[1, 1],
        t,
        [8.16, 8.60, 19.62, 14.48],
        lambda v: br(v, 2) + "%",
        YELLOW,
        title="Eficiência do módulo (%)",
    )
    save_and_show(fig, 2)


if __name__ == "__main__":
    plot_figure_02()
