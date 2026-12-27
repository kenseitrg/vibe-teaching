"""Compare a hydrophone trace with pressure profiles along the outward normal."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


FREQUENCY_HZ = 20
PHASE_RAD = np.pi / 4
SPEED_M_S = 1000  # Exploding-reflector speed.

INK = "#243247"
SLATE = "#4a5d70"
BLUE = "#00689a"
ORANGE = "#a84a00"


def wavelet(t):
    """Return the pressure in pascals for time t in seconds."""
    return np.cos(2 * np.pi * FREQUENCY_HZ * t + PHASE_RAD)


def label_panel(ax, title, subtitle):
    ax.text(0, 1.13, title, transform=ax.transAxes, ha="left", va="bottom",
            fontsize=17, fontweight="bold", color=INK)
    ax.text(0, 1.045, subtitle, transform=ax.transAxes, ha="left", va="bottom",
            fontsize=13, color=SLATE)


def mark_sample(ax, pressure, text_position):
    """Use the same marker and pressure label in both views."""
    ax.axvline(0, color="#8594a2", lw=1.15, ls=(0, (3, 3)), zorder=1)
    ax.scatter(0, pressure, s=68, color=INK, edgecolor="white", lw=1.25, zorder=5)
    ax.annotate(f"{pressure:.3f} Pa", xy=(0, pressure), xytext=text_position,
                ha="center", va="top", fontsize=13, color=INK,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5),
                arrowprops=dict(arrowstyle="-", color=SLATE, lw=1.15,
                                shrinkA=4, shrinkB=6))


def main():
    t_ms = np.linspace(-25, 25, 501)
    h_m = np.linspace(-7, 7, 501)
    sample_pressure = wavelet(0)

    fig, (trace_ax, normal_ax) = plt.subplots(1, 2, figsize=(10, 5), facecolor="white")
    fig.subplots_adjust(left=0.105, right=0.973, bottom=0.20, top=0.79, wspace=0.29)

    for ax in (trace_ax, normal_ax):
        ax.set_ylim(-1.12, 1.16)
        ax.set_yticks([-1, -0.5, 0, 0.5, 1])
        ax.set_ylabel("Pressure (Pa)", fontsize=14, color=INK)
        ax.tick_params(labelsize=12, colors=INK, length=4, pad=5)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color(SLATE)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e4e9ee", lw=0.85)

    # At h = 0, both time shifts vanish: there is only one visible trace.
    label_panel(trace_ax, r"A   At hydrophone $Q$", "Both waves give exactly the same trace")
    trace_ax.plot(t_ms, wavelet(t_ms / 1000), color=INK, lw=2.6)
    trace_ax.set(xlim=(-25, 25), xticks=[-20, -10, 0, 10, 20])
    trace_ax.set_xlabel(r"Time $t$ (ms) at $z=0$", fontsize=14, color=INK, labelpad=9)
    mark_sample(trace_ax, sample_pressure, text_position=(8.5, 0.76))

    # At t = 0, the shifts have opposite signs as h increases upwards.
    label_panel(normal_ax, r"B   Along the normal at $t=0$", "Same pressure at Q, opposite slopes")
    normal_ax.plot(h_m, wavelet(-h_m / SPEED_M_S), color=BLUE, lw=2.6, label="Upgoing")
    normal_ax.plot(h_m, wavelet(h_m / SPEED_M_S), color=ORANGE, lw=2.6,
                   ls=(0, (5, 2.5)), label="Downgoing")
    normal_ax.set(xlim=(-7, 7), xticks=[-6, -3, 0, 3, 6])
    normal_ax.set_xlabel("Distance along normal, $h$ (m)\nPositive upward ($h=-z$)",
                         fontsize=14, color=INK, labelpad=9)
    mark_sample(normal_ax, sample_pressure, text_position=(0, 0.27))
    normal_ax.legend(loc="lower center", bbox_to_anchor=(0.5, 0.055), ncol=2,
                     facecolor="white", edgecolor="none", framealpha=1,
                     handlelength=2.1, columnspacing=1.35, fontsize=13, labelcolor=INK)

    root = Path(__file__).resolve().parents[3]
    output = root / "figures/term02_lec05/term02_lec05_pressure_and_normal.png"
    fig.savefig(output, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
