"""Show Kirchhoff's auxiliary mirror source and the observer's distance changes."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUTPUT = (Path(__file__).resolve().parents[3] / "figures" / "term02_lec05"
          / "term02_lec05_mirror_source.png")
INK = "#253247"
MUTED = "#4B5D70"
BLUE = "#006B9C"
ORANGE = "#A74900"


def draw_geometry(ax, x, depth, radius):
    """Draw an equal-scale cross-section through Q and the two sources."""
    ax.set(xlim=(-175, 760), ylim=(470, -470), aspect="equal")
    ax.set_axis_off()
    ax.axhspan(0, 470, color="#F1F6FA", zorder=0)
    ax.axhline(0, color=INK, linewidth=1.5)
    ax.text(730, -20, r"Plane $z=0$", ha="right", va="bottom", color=INK)
    ax.text(730, -94, r"Outside ($z<0$)", ha="right", va="bottom", color=MUTED)
    ax.text(730, 22, r"Model ($z>0$)", ha="right", va="top", color=MUTED)

    for z, color, line, label in (
        (depth, BLUE, "-", r"$+\quad P\;(300,\,400)$"),
        (-depth, ORANGE, (0, (5, 3)), r"$-\quad P^*\;(300,\,-400)$"),
    ):
        ax.plot([0, x], [0, z], color=color, linestyle=line, linewidth=2.6)
        ax.scatter(x, z, s=60, color=color, edgecolor="white", zorder=4)
        ax.annotate(label, (x, z), xytext=(9, 0), textcoords="offset points",
                    va="center", color=color)
        ax.text(x / 2 + 46, z / 2, rf"$R={radius:.0f}\,\mathrm{{m}}$",
                va="center", color=color)

    # The normal is outward; the depth coordinate increases the other way.
    for z_tip, label in ((-190, r"$\mathbf{n}$"), (190, r"$z$")):
        ax.annotate("", xy=(0, z_tip), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.65,
                                    mutation_scale=13, shrinkA=0, shrinkB=0))
        ax.annotate(label, (0, z_tip), xytext=(-9, 0), textcoords="offset points",
                    ha="right", va="center", color=INK)
    ax.scatter(0, 0, s=50, color=INK, zorder=5)
    ax.annotate(r"$Q\;(0,\,0)$", (0, 0), xytext=(-9, 7),
                textcoords="offset points", ha="right", va="bottom", color=INK)


def draw_distance_changes(ax, x, depth, radius):
    """Move Q to (0, -h), keeping both source coordinates fixed."""
    h = np.linspace(-10, 10, 301)
    slope = depth / radius
    ax.axhline(0, color="#A2AFBD", linewidth=1)
    ax.axvline(0, color="#A2AFBD", linewidth=1)
    for z, color, line, source, derivative in (
        (depth, BLUE, "-", r"$P$", slope),
        (-depth, ORANGE, (0, (5, 3)), r"$P^*$", -slope),
    ):
        distance = np.hypot(x, z + h)
        ax.plot(h, distance - radius, color=color, linestyle=line, linewidth=2.6)
        slope_label = f"{derivative:+.1f}".replace("-", "−")
        ax.text(9.5, np.copysign(8.65, derivative),
                f"To {source}: slope {slope_label} at 0", color=color,
                ha="right", va="bottom" if derivative > 0 else "top")
    ax.scatter(0, 0, s=36, color=INK, edgecolor="white", linewidth=0.7, zorder=4)

    ax.set(xlim=(-10.7, 10.7), ylim=(-11.2, 11.2),
           xticks=[-10, -5, 0, 5, 10], yticks=[-8, -4, 0, 4, 8],
           xlabel=r"Observer shift $h$ (m, positive upward)",
           ylabel="Change in geometric distance (m)")
    ax.set_axisbelow(True)
    ax.grid(color="#E3E9EF", linewidth=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    for side in ("bottom", "left"):
        ax.spines[side].set_color(MUTED)
    ax.tick_params(colors=INK, labelsize=11)


def main():
    x, depth = 300, 400  # metres, with positive depth downward
    radius = np.hypot(x, depth)
    plt.rcParams.update({"font.size": 12, "axes.labelcolor": INK})
    fig = plt.figure(figsize=(10, 5), dpi=150, facecolor="white")
    left = fig.add_axes((0.037, 0.145, 0.428, 0.707))
    right = fig.add_axes((0.565, 0.145, 0.400, 0.707))
    draw_geometry(left, x, depth, radius)
    draw_distance_changes(right, x, depth, radius)

    for xpos, title, subtitle in (
        (0.037, "A  |  Mirror geometry", "Auxiliary sources in the calculation"),
        (0.565, "B  |  Move the observer", r"$Q$ moves to $(0,-h)$; both sources stay fixed."),
    ):
        fig.text(xpos, 0.955, title, fontsize=15, color=INK, weight="bold", va="top")
        fig.text(xpos, 0.902, subtitle, color=MUTED, va="top")
    fig.text(0.037, 0.082, r"Coordinates in metres; $z$ increases downward.", color=MUTED)

    fig.savefig(OUTPUT, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
