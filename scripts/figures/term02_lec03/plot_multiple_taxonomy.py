"""Classify multiples by bounce location and by repeat delay.

The left panels show first-order multiples on flat interfaces. The right
panels show a primary and its first repeat on the same time scale, with
identical wavelets and amplitudes in both panels.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

SURFACE, SEABED, DEEP = 0, 160, 460  # depth in m
SOURCE_X, RECEIVER_X = 95, 1065       # lateral position in m
RAY = "#0072B2"
BOUNCE = "#D55E00"
PRIMARY = "#56B4E9"
MULTIPLE = "#E69F00"
TRACE = "#262626"


def ray_positions(depths):
    """For equal velocities, each leg has the same angle to the vertical.

    With flat interfaces, horizontal distance is proportional to the
    vertical distance travelled on each leg. Equal velocities simplify the
    drawing (no refraction); density contrasts still allow reflections.
    """
    vertical_travel = np.r_[0, np.cumsum(np.abs(np.diff(depths)))]
    return SOURCE_X + (RECEIVER_X - SOURCE_X) * vertical_travel / vertical_travel[-1]


def draw_ray(ax, title, depths):
    x = ray_positions(depths)
    ax.set(xlim=(0, 1460), ylim=(520, -90), aspect="equal")
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold")
    ax.set_axis_off()

    ax.fill_between([0, 1145], SURFACE, SEABED, color="#EAF5FA")
    for depth, label in [(SURFACE, "Sea surface"), (SEABED, "Seabed"),
                         (DEEP, "Deep reflector")]:
        ax.hlines(depth, 0, 1145, color="0.55", linewidth=1.2)
        ax.text(1175, depth, label, va="center", fontsize=10, color="0.25")

    ax.plot(x, depths, color=RAY, lw=2.4, zorder=3)
    # At vertex 2 the ray arrives from below and leaves downward.
    ax.plot(x[2], depths[2], "o", ms=9, mfc="none", mec=BOUNCE, mew=2, zorder=5)
    ax.plot(x[0], SURFACE, "*", color=TRACE, ms=10, zorder=4)
    ax.plot(x[-1], SURFACE, "v", color=TRACE, ms=7, zorder=4)
    for endpoint, label in [(x[0], "S"), (x[-1], "R")]:
        ax.annotate(label, (endpoint, SURFACE), xytext=(0, 6),
                    textcoords="offset points", ha="center", fontsize=10)


def ricker(time_ms, center_ms, frequency_hz=18):
    phase = np.pi * frequency_hz * (time_ms - center_ms) / 1000
    return (1 - 2 * phase**2) * np.exp(-phase**2)


def draw_trace(ax, title, delay_ms):
    time = np.linspace(-55, 165, 1000)
    primary = ricker(time, 0)
    # A weaker, polarity-reversed repeat, as in a water-bottom reverberation.
    multiple = -0.55 * ricker(time, delay_ms)
    ax.set(xlim=(time[0], time[-1]), ylim=(-1.18, 1.72), yticks=[])
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold")
    ax.spines[["left", "right", "top"]].set_visible(False)
    ax.spines["bottom"].set_color("0.6")
    ax.axhline(0, color="0.8", lw=0.8, zorder=0)
    ax.fill_between(time, 0, primary, color=PRIMARY, alpha=0.5)
    ax.fill_between(time, 0, multiple, color=MULTIPLE, alpha=0.5)
    ax.plot(time, primary + multiple, color=TRACE, lw=1.7)

    # Mark the delay between the wavelet centres, not a peak of their sum.
    arrow_y = 1.40
    ax.vlines([0, delay_ms], 0, arrow_y, color="0.55", lw=0.8, ls=":", zorder=0)
    ax.annotate("", (0, arrow_y), (delay_ms, arrow_y),
                arrowprops=dict(arrowstyle="<->", color="0.35", shrinkA=0, shrinkB=0))
    ax.text(delay_ms / 2, arrow_y + 0.04, f"{delay_ms} ms", ha="center", va="bottom", fontsize=10)


def main():
    fig, axes = plt.subplots(2, 2, figsize=(10, 6))
    fig.subplots_adjust(left=0.055, right=0.96, top=0.79, bottom=0.17,
                        hspace=0.48, wspace=0.23)
    fig.suptitle("Two ways to classify multiples", fontsize=19, fontweight="bold", y=0.97)
    left_center, right_center = [ax.get_position().x0 + ax.get_position().width / 2
                                 for ax in axes[0]]
    fig.text(left_center, 0.87, "Where is the downward bounce?", ha="center", fontsize=14)
    fig.text(right_center, 0.87, "How far apart are the arrivals?", ha="center", fontsize=14)

    draw_ray(axes[0, 0], "Surface-related", [SURFACE, SEABED, SURFACE, SEABED, SURFACE])
    draw_ray(axes[1, 0], "Internal", [SURFACE, DEEP, SEABED, DEEP, SURFACE])
    draw_trace(axes[0, 1], "Long-period", delay_ms=120)
    draw_trace(axes[1, 1], "Short-period", delay_ms=25)
    for ax in axes[:, 1]:
        ax.set_xticks([-50, 0, 50, 100, 150])
        ax.tick_params(axis="x", labelsize=9, color="0.6")
    axes[0, 1].tick_params(axis="x", labelbottom=False)
    axes[1, 1].set_xlabel("Time relative to primary (ms)", fontsize=10)

    bounce_key = Line2D([], [], ls="none", marker="o", ms=8, mfc="none", mec=BOUNCE, mew=2)
    fig.legend([bounce_key], ["Downward reflection"], loc="lower center",
               bbox_to_anchor=(left_center, 0.03), frameon=False, fontsize=10)
    trace_keys = [Patch(color=PRIMARY, alpha=0.5, label="Primary"),
                  Patch(color=MULTIPLE, alpha=0.5, label="First multiple"),
                  Line2D([], [], color=TRACE, label="Recorded sum")]
    fig.legend(handles=trace_keys, loc="lower center", bbox_to_anchor=(right_center, 0.03),
               ncol=3, frameon=False, fontsize=10, columnspacing=1.2)

    output = "figures/term02_lec03/term02_lec03_multiple_taxonomy.png"
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"saved {output}")


if __name__ == "__main__":
    main()
