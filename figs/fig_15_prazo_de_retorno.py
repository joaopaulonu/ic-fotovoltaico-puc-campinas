"""Figura 15. Fonte: Tabela 2"""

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


def plot_figure_15() -> None:
    """Figura 15. Fonte: Tabela 2"""
    fig, ax = new_figure(3.0)
    lab = [
        "Ribeiro, Sistema 1 [6]",
        "Santos [19]",
        "Ribeiro, Sistema 2 [6]",
        "Defendi [23]",
        "Sousa e Franco [16]",
        "Júnior e Milan [22]",
        "Cappellesso Jr. et al. [3]",
    ]
    val = [3, 7 + 7 / 12 + 25 / 365, 6, 6, 4 + 2 / 12 + 19 / 365, 4.75, 18]
    txt = [
        "3 anos",
        "7a 7m 25d",
        "6 anos",
        "6º ano",
        "4a 2m 19d",
        "57 meses",
        "a partir do 18º ano",
    ]
    kind = [0, 0, 0, 3, 1, 2, 0]
    st = [(YELLOW, None), (LIGHT, "///"), (AMBER, "..."), (WHITE, None)]
    b = ax.barh(range(7), val, color=[st[k][0] for k in kind], ec=INK, lw=0.7, height=0.65)
    for p, k in zip(b, kind):
        p.set_hatch(st[k][1])
    ax.bar_label(b, labels=txt, padding=3, fontsize=9)
    ax.set_yticks(range(7), lab)
    ax.invert_yaxis()
    ax.set_xlim(0, 24)
    ax.set_xlabel("Anos")
    ax.tick_params(axis="y", length=0)
    ax.legend(
        handles=[
            Patch(fc=c, ec=INK, hatch=h, label=n)
            for (c, h), n in zip(
                st,
                ["Descontado", "Simples", "Efetivo (financiado)", "Tipo não especificado"],
            )
        ],
        loc="center right",
    )
    save_and_show(fig, 15)


if __name__ == "__main__":
    plot_figure_15()
