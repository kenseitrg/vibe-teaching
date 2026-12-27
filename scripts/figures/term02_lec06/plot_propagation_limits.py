"""Contrast losing a later arrival with losing a turning path."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


INK = "#263444"
BLUE = "#00689D"
ORANGE = "#A33F00"


def draw_arrow(ax, x, z, index, color):
    """Point along the ray in its direction of travel."""
    ax.annotate("", xy=(x[index + 5], z[index + 5]),
                xytext=(x[index - 5], z[index - 5]),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2.3,
                                mutation_scale=18, shrinkA=0, shrinkB=0))


def endpoints(ax, x, z):
    ax.scatter(x[[0, -1]], z[[0, -1]], s=47, color=INK, zorder=4)
    ax.text(x[0], z[0] - .048, "Source", ha="center", va="bottom", fontsize=13, color=INK)
    ax.text(x[-1] + .033, z[-1], "Target", va="center", fontsize=13, color=INK)


def main():
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 6), dpi=150)
    fig.subplots_adjust(left=.085, right=.985, bottom=.22, top=.78, wspace=.15)
    fig.suptitle("Two different ways to lose a ray path", y=.96, fontsize=22, weight="bold", color=INK)

    for ax in (left, right):
        ax.set(xlim=(0, 1), ylim=(1, 0), xticks=[], yticks=[])
        ax.set_facecolor("#F5F7F9")
        for spine in ax.spines.values():
            spine.set_color("#D0D8DF")
    fig.text(.035, .52, "Depth", rotation=90, ha="center", va="center", fontsize=13, color=INK)
    fig.text(.035, .435, "↓", ha="center", va="center", fontsize=17, color=INK)

    # Schematic branches: use the same increasing depth coordinate for both.
    s = np.linspace(0, 1, 201)
    z = .15 + .72 * s
    x_base = .41 + .17 * s
    x_first = x_base + .20 * np.sin(np.pi * s)
    x_later = x_base - .31 * np.sin(np.pi * s)
    left.set_title("A  ·  First-arrival table", fontsize=17, weight="bold", color=INK, pad=12)
    left.plot(x_first, z, color=BLUE, lw=3)
    left.plot(x_later, z, color=ORANGE, lw=3, ls="--")
    draw_arrow(left, x_first, z, 126, BLUE)
    draw_arrow(left, x_later, z, 126, ORANGE)
    endpoints(left, x_base, z)
    left.text(.735, .55, "First arrival", va="center", fontsize=13, color=BLUE)
    left.text(.24, .45, "Later arrival", va="center", fontsize=13, color=ORANGE)

    # An entire turning path is shown, with the ascending leg dashed.
    x_turn = .14 + .66 * s
    z_turn = .17 + .16 * s + .65 * 4 * s * (1 - s)
    turn = np.argmax(z_turn)
    right.set_title("B  ·  One-way depth stepping", fontsize=17, weight="bold", color=INK, pad=12)
    right.plot(x_turn[:turn + 1], z_turn[:turn + 1], color=BLUE, lw=3)
    right.plot(x_turn[turn:], z_turn[turn:], color=ORANGE, lw=3, ls="--")
    draw_arrow(right, x_turn, z_turn, 57, BLUE)
    draw_arrow(right, x_turn, z_turn, 149, ORANGE)
    endpoints(right, x_turn, z_turn)
    right.text(.22, .39, "Deeper", fontsize=13, color=BLUE)
    right.text(.52, .43, "Shallower", fontsize=13, color=ORANGE)
    right.text(x_turn[turn], .955, "Turning point", ha="center", va="center", fontsize=13, color=INK)

    for ax, caption in [
        (left, "Both paths go deeper to the same target.\nThe table keeps only the first arrival."),
        (right, "The path goes deeper, then shallower.\nOne-way stepping misses the rising leg."),
    ]:
        ax.text(.5, -.11, caption, transform=ax.transAxes, ha="center", va="top",
                fontsize=13, color=INK, linespacing=1.35)

    root = Path(__file__).resolve().parents[3]
    output = root / "figures/term02_lec06/term02_lec06_propagation_limits.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
