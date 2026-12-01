from math import pi, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


OUT = Path(__file__).resolve().parent
COLORS = {
    "blue": "#0072B2",
    "green": "#009E73",
    "orange": "#E69F00",
    "vermillion": "#D55E00",
    "ink": "#263238",
    "muted": "#5B6573",
    "grid": "#D9E0E5",
}

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelcolor": COLORS["ink"],
        "text.color": COLORS["ink"],
        "xtick.color": COLORS["muted"],
        "ytick.color": COLORS["ink"],
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def cascade_figure():
    fig, ax = plt.subplots(figsize=(8.0, 2.35))
    ax.set_xlim(0, 8.0)
    ax.set_ylim(0, 2.1)
    ax.axis("off")

    boxes = [
        (0.18, "Tail indices", "k = 2,...,20", "#EAF3F8", COLORS["blue"]),
        (2.18, "Stage 1", "pairs (1,k),(k,1);\nstabilize n = 1", "#EAF5F1", COLORS["green"]),
        (4.18, "Stage 0", "head-tail pairs;\nretain reserve d*", "#FBF4E5", COLORS["orange"]),
        (6.18, "Head pair", "(0,0); exact\n2 x 2 determinant", "#F9ECE8", COLORS["vermillion"]),
    ]
    width, y, height = 1.64, 0.48, 1.14
    for x, title, detail, face, edge in boxes:
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                width,
                height,
                boxstyle="round,pad=0.04,rounding_size=0.11",
                linewidth=1.4,
                edgecolor=edge,
                facecolor=face,
            )
        )
        ax.text(
            x + width / 2,
            y + 0.79,
            title,
            ha="center",
            va="center",
            fontsize=9.6,
            fontweight="bold",
            color=edge,
        )
        ax.text(
            x + width / 2,
            y + 0.39,
            detail,
            ha="center",
            va="center",
            fontsize=8.6,
            linespacing=1.15,
        )

    for left, right in ((1.83, 2.14), (3.83, 4.14), (5.83, 6.14)):
        ax.add_patch(
            FancyArrowPatch(
                (left, 1.05),
                (right, 1.05),
                arrowstyle="-|>",
                mutation_scale=12,
                linewidth=1.4,
                color=COLORS["muted"],
            )
        )

    fig.savefig(OUT / "cascade-schematic.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig(
        OUT / "cascade-schematic.png",
        dpi=160,
        bbox_inches="tight",
        pad_inches=0.06,
    )
    plt.close(fig)


def ceiling_figure():
    # Values from paper/main.tex, Table \ref{tab:constants}; exact formulas for
    # the two current ceilings are evaluated here, and the scalar value is the
    # decimal quoted in that table.
    rows = [
        ("Sharp scalar reference", 0.1827262478, COLORS["muted"]),
        ("Centered-class ceiling", sqrt(41 / 30) / (2 * pi), COLORS["blue"]),
        ("Causal Harnack ceiling", sqrt(45 / 32) / (2 * pi), COLORS["vermillion"]),
    ]
    fig, ax = plt.subplots(figsize=(8.2, 3.25))
    y_values = [2, 1, 0]
    x_min, x_max = 0.1815, 0.1902
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(-0.55, 2.55)

    scalar = rows[0][1]
    ax.axvline(scalar, color=COLORS["muted"], linewidth=1.2, linestyle=(0, (3, 3)), zorder=0)
    for (label, value, color), y_value in zip(rows, y_values):
        ax.plot([x_min, value], [y_value, y_value], color=color, linewidth=2.1, alpha=0.62, zorder=1)
        ax.scatter([value], [y_value], s=54, color=color, edgecolor="white", linewidth=0.8, zorder=2)
        ax.annotate(
            f"{value:.10f}",
            (value, y_value),
            xytext=(8, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=8.8,
            color=COLORS["ink"],
        )

    ax.set_yticks(y_values, [row[0] for row in rows])
    ax.set_xticks([0.182, 0.184, 0.186, 0.188, 0.190])
    ax.set_xlabel("Coefficient C in $k_B T_{\\mathrm{lin}} < C\\sqrt{\\rho}$")
    ax.grid(axis="x", color=COLORS["grid"], linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(COLORS["grid"])
    ax.tick_params(axis="y", length=0, pad=8)
    ax.tick_params(axis="x", length=0, pad=6)

    fig.tight_layout()
    fig.savefig(OUT / "ceiling-coefficients.pdf", bbox_inches="tight", pad_inches=0.08)
    fig.savefig(
        OUT / "ceiling-coefficients.png",
        dpi=160,
        bbox_inches="tight",
        pad_inches=0.08,
    )
    plt.close(fig)


if __name__ == "__main__":
    cascade_figure()
    ceiling_figure()
