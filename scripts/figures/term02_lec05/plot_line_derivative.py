"""Show how local slope and signed area connect a profile to its derivative."""

from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt


INK = "#233146"
BLUE = "#006b98"
ORANGE = "#a84b00"
GUIDE = "#8696a8"
GRID = "#dce3eb"
OUT = (
    Path(__file__).resolve().parents[3]
    / "figures/term02_lec05/term02_lec05_line_derivative.png"
)


def profile(s):
    return 1 + 4 * s - s**2


def derivative(s):
    return 4 - 2 * s


def main():
    plt.rcParams.update({
        "font.size": 15,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "mathtext.fontset": "dejavusans",
    })
    fig, (top, bottom) = plt.subplots(
        2, 1, sharex=True, figsize=(8.6, 5.6), dpi=150, facecolor="white"
    )
    fig.subplots_adjust(left=0.12, right=0.97, top=0.90, bottom=0.15, hspace=0.39)

    for ax in (top, bottom):
        ax.spines[["top", "right"]].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color("#64778c")
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, linewidth=0.9)
        ax.axvline(1, color=GUIDE, linewidth=1.2, linestyle=(0, (4, 4)))
        ax.set_xlim(-0.15, 3.15)

    s = np.linspace(0, 3, 301)
    top.set_title(r"A   Profile: $F(s)=1+4s-s^2$", loc="left", fontweight="bold")
    top.set_ylabel(r"$F(s)$")
    top.set_ylim(0, 5.95)
    top.set_yticks([1, 3, 5])
    top.plot(s, profile(s), color=INK, linewidth=2.8)
    top.scatter([0, 2, 3], profile(np.array([0, 2, 3])),
                color=INK, edgecolor="white", s=55, zorder=5)
    top.annotate(r"$F(a)=1$", (0, 1), xytext=(12, -9), textcoords="offset points",
                 va="center")
    top.annotate(r"$F(2)=5$", (2, 5), xytext=(0, 9), textcoords="offset points",
                 ha="center", va="bottom")
    top.annotate(r"$F(b)=4$", (3, 4), xytext=(-10, -8), textcoords="offset points",
                 ha="right", va="top")

    # The tangent touches the profile at s = 1 and has slope F'(1).
    tangent_s = np.array([0.65, 1.36])
    top.plot(tangent_s, profile(1) + derivative(1) * (tangent_s - 1),
             color=BLUE, linestyle=(0, (4, 2)), linewidth=2.6, zorder=4)
    top.scatter(1, profile(1), color=BLUE, edgecolor="white", s=80, zorder=5)
    top.annotate(r"Tangent slope $+2$", xy=(0.79, 3.58), xytext=(0.07, 4.9),
                 color=BLUE, va="center",
                 arrowprops={"arrowstyle": "-", "color": BLUE, "lw": 1.1})
    top.tick_params(axis="x", bottom=False)

    bottom.set_title(r"B   Derivative: $F'(s)=4-2s$", loc="left", fontweight="bold")
    bottom.set_ylabel(r"$F'(s)$")
    bottom.set_ylim(-2.35, 4.55)
    bottom.set_yticks([-2, 0, 2, 4])
    bottom.set_xticks([0, 1, 2, 3], [r"$a=0$", "1", "2", r"$b=3$"])
    bottom.set_xlabel(r"Position along the line, $s$ (arbitrary units)")
    bottom.fill_between(s, derivative(s), 0, where=s <= 2, color=BLUE, alpha=0.18)
    bottom.fill_between(s, derivative(s), 0, where=s >= 2, color=ORANGE, alpha=0.22)
    bottom.axhline(0, color="#64778c", linewidth=1.2)
    bottom.plot(s, derivative(s), color=INK, linewidth=2.8)
    bottom.scatter(1, derivative(1), color=BLUE, edgecolor="white", s=80, zorder=5)
    bottom.annotate(r"$F'(1)=+2$", (1, 2), xytext=(10, 9), textcoords="offset points",
                    color=BLUE, va="bottom")
    bottom.text(0.44, 1.16, r"$+4$", color=BLUE, ha="center", va="center", fontsize=18)
    bottom.text(2.80, -0.72, r"$-1$", color=ORANGE, ha="center", va="center", fontsize=18)
    bottom.text(3, 3.5, r"Net area: $+3=F(b)-F(a)$", ha="right", va="center")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
