"""Match one diffraction curve to three zero-offset Kirchhoff impulse responses."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main():
    v = 2000.0  # m/s
    x_point, z_point = 0.0, 400.0  # m
    stations = np.array([-300.0, 0.0, 300.0])  # m; coincident source and receiver
    picks_ms = 2000 * np.hypot(stations - x_point, z_point) / v
    colors = ["#0072B2", "#B14D0B", "#008166"]
    markers = ["o", "D", "s"]
    ink = "#253247"

    plt.rcParams.update({"font.size": 15, "axes.labelsize": 15, "text.color": ink})
    fig, (data, image) = plt.subplots(1, 2, figsize=(10, 5.2), dpi=150)
    fig.subplots_adjust(left=0.105, right=0.982, bottom=0.22, top=0.82, wspace=0.34)
    fig.suptitle("Kirchhoff migration: two views of the same sum", y=0.965,
                 fontsize=21, fontweight="bold")
    fig.text(0.5, 0.86, f"Zero offset  •  Constant velocity: {v:,.0f} m/s",
             ha="center", fontsize=15)

    m = np.linspace(-520, 520, 601)
    t_ms = 2000 * np.hypot(m - x_point, z_point) / v
    data.plot(m, t_ms, color=ink, lw=2.7)
    for t_pick in [400, 500]:
        data.axhline(t_pick, color="#A8B5C2", lw=1.2, ls=(0, (3, 3)), zorder=0)

    # A single recorded sample contributes to all points at distance vt/2.
    angles = np.linspace(0, np.pi, 721)
    for m_pick, t_pick, color, marker in zip(stations, picks_ms, colors, markers):
        data.scatter(m_pick, t_pick, color=color, marker=marker, s=90,
                     ec="white", lw=1.1, zorder=5)
        radius = v * (t_pick / 1000) / 2
        image.plot(m_pick + radius * np.cos(angles), radius * np.sin(angles),
                   color=color, lw=2.4, alpha=0.92)
        image.scatter(m_pick, 0, color=color, marker=marker, s=90,
                      ec="white", lw=1.1, zorder=5)

    data.set(xlim=(-520, 520), ylim=(673, 348), xticks=stations,
             yticks=[400, 500, 600], xlabel="Midpoint $m$ (m)",
             ylabel="Recording time $t$ (ms)")
    data.set_title("A   Gather along a diffraction", loc="left", fontsize=16,
                   fontweight="bold", pad=10)
    image.set(xlim=(-520, 520), ylim=(525, -30), xticks=stations,
              yticks=[0, 200, 400], xlabel="Image position $x$ (m)",
              ylabel="Depth $z$ (m)")
    image.set_title("B   Spread along semicircles", loc="left", fontsize=16,
                    fontweight="bold", pad=10)
    image.set_aspect("equal", adjustable="box")
    data.set_box_aspect(555 / 1040)
    image.axhline(0, color="#8593A3", lw=1.3, zorder=0)
    image.scatter(x_point, z_point, s=83, c=ink, ec="white", lw=1.2, zorder=6)
    image.annotate("Point $P$", xy=(x_point, z_point), xytext=(272, 395),
                   fontsize=15, fontweight="bold", ha="left", va="center",
                   arrowprops={"arrowstyle": "-", "color": ink, "lw": 1.15,
                               "shrinkA": 3, "shrinkB": 7})

    for ax in (data, image):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#8190A1")
        ax.tick_params(colors=ink)
        for label, color in zip(ax.get_xticklabels(), colors):
            label.set_color(color)
            label.set_fontweight("bold")

    fig.text(0.5, 0.081, "Each colour links a recorded sample to its image-space semicircle.",
             ha="center", fontsize=15)
    out = Path(__file__).resolve().parents[3] / "figures/term02_lec05"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "term02_lec05_kirchhoff_duality.png", dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
