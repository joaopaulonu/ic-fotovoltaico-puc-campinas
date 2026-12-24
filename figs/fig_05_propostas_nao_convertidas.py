"""Figura 5. Fonte: PECC [15], Fase 4 (gargalos)"""

from collections.abc import Callable, Sequence
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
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


def plot_figure_05() -> None:
    """Figura 5. Fonte: PECC [15], Fase 4 (gargalos)"""
    fig, ax = new_figure(2.6)
    lab = [
        "Financiamento: aprovação de crédito",
        "Financiamento: juros elevados",
        "Concorrência",
        "Preços elevados",
        "Receio da Lei 14.300",
        "Inviabilidade técnica",
        "Retorno muito longo",
    ]
    b = draw_bars(
        ax, lab, [35, 21, 20, 10, 8, 1, 1], lambda v: f"{v:.0f}%", LIGHT, horizontal=True, pad=1.12
    )
    for p in b[:2]:
        p.set_facecolor(YELLOW)
    ax.legend(
        handles=[
            Patch(fc=YELLOW, ec=INK, label="Financiamento (56% no total)"),
            Patch(fc=LIGHT, ec=INK, label="Outros motivos"),
        ],
        loc="lower right",
    )
    save_and_show(fig, 5)


if __name__ == "__main__":
    plot_figure_05()
