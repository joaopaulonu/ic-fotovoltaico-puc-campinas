"""Figura 17. Fonte: PECCs [9], [11], [13], [20]; Seção 6.5"""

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


def new_figure(height: float, columns: int = 1, **kwargs) -> tuple[Figure, Axes]:
    return plt.subplots(1, columns, figsize=(WIDTH, height), layout="constrained", **kwargs)


def save_and_show(fig: Figure, number: int) -> None:
    for extension in ("png", "pdf"):
        fig.savefig(OUTPUT_DIR / f"fig_{number:02d}.{extension}", dpi=300)
    plt.show()
    plt.close(fig)


def plot_figure_17() -> None:
    """Figura 17. Fonte: PECCs [9], [11], [13], [20]; Seção 6.5"""
    fig, axes = new_figure(2.2, 2, gridspec_kw={"width_ratios": [2.2, 1]})
    ax = axes[0]
    for i, (lo, hi) in enumerate([(4, 6), (3, 7), (4, 5), (3, 5)]):
        ax.barh(i, hi - lo, left=lo, color=YELLOW, ec=INK, lw=0.7, height=0.55)
        ax.text(hi + 0.15, i, f"{lo} a {hi}", va="center", fontsize=9)
    ax.set_yticks(
        range(4),
        ["Silvestri e Takasaki [9]", "Fotus [13]", "Medeiros [11]", "Dias e Dworak [20]"],
    )
    ax.invert_yaxis()
    ax.set_xlim(0, 8.6)
    ax.set_title("Payback (anos)", fontsize=10, fontweight="bold")
    ax.tick_params(axis="y", length=0)
    ax = axes[1]
    ax.bar(0, 5, bottom=14, color=LIGHT, ec=INK, lw=0.7, width=0.5)
    for y in (14, 19):
        ax.text(0.32, y, f"{y}%", va="center", fontsize=9)
    ax.set_xlim(-0.6, 0.8)
    ax.set_ylim(0, 22)
    ax.set_xticks([0], ["Silvestri e\nTakasaki [9]"])
    ax.set_title("TIR (% a.a.)", fontsize=10, fontweight="bold")
    save_and_show(fig, 17)


if __name__ == "__main__":
    plot_figure_17()
