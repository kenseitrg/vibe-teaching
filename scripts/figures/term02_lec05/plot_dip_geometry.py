"""Show why a zero-offset dipping reflection moves updip after migration."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from matplotlib.path import Path as PlotPath


def main():
    v = 2000.0  # m/s
    delta = np.deg2rad(30.0)
    z_at_zero = 400.0  # m; the true bed passes through (0, 400)
    true_color = "#0072B2"
    apparent_color = "#B14D0B"
    ink = "#253247"

    plt.rcParams.update({"font.size": 15, "axes.labelsize": 16, "text.color": ink})
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    fig.subplots_adjust(left=0.105, right=0.978, bottom=0.13, top=0.856)
    fig.suptitle("Migration moves a dipping reflection updip", fontsize=21,
                 fontweight="bold", y=0.985)
    ax.set_title(f"Zero offset  •  Constant velocity: {v:,.0f} m/s", fontsize=15, pad=12)

    x_bed = np.array([-575, 225])
    m_apparent = np.array([-390, 425])
    ax.plot(x_bed, z_at_zero + x_bed * np.tan(delta), color=true_color, lw=3)
    ax.plot(m_apparent, z_at_zero * np.cos(delta) + m_apparent * np.sin(delta),
            color=apparent_color, lw=2.7, ls="--")
    ax.axhline(0, color=ink, lw=1.5)
    ax.text(-550, 20, "Surface", va="top", color=ink)

    # The normal distance to the bed is both vt/2 and the radius of the swing.
    # The second station is chosen so its true reflection point is (0, 400).
    for i, m in enumerate([-120.0, z_at_zero * np.tan(delta)]):
        radius = z_at_zero * np.cos(delta) + m * np.sin(delta)
        x_true = m - radius * np.sin(delta)
        z_true = radius * np.cos(delta)
        width = 2.2 if i else 1.5
        ax.plot([m, x_true], [0, z_true], color=true_color, lw=width, alpha=0.78)
        ax.plot([m, m], [0, radius], color=apparent_color, lw=width,
                ls=(0, (1.2, 2.4)), alpha=0.85)
        ax.scatter(m, 0, s=56, marker="v", c=ink, zorder=5)
        ax.scatter(x_true, z_true, s=68, c=true_color, ec="white", lw=0.9, zorder=6)
        ax.scatter(m, radius, s=68, fc="white", ec=apparent_color, lw=1.8, zorder=6)

        if i:
            theta = np.linspace(0, delta * 0.96, 100)
            swing = np.column_stack((m - radius * np.sin(theta), radius * np.cos(theta)))
            ax.add_patch(FancyArrowPatch(path=PlotPath(swing), arrowstyle="-|>",
                                         mutation_scale=17, color=ink, lw=2.0, zorder=4))
            ax.text(m + 21, 233, "Plot directly\nbelow station", color=apparent_color,
                    va="center")
            ax.text(66, 500, "Swing updip", ha="center", va="top")
            ax.text(112, 171, "Normal ray", color=true_color, ha="right", va="center")

    ax.text(-559, 113, "True bed: 30°", color=true_color, rotation=-30,
            rotation_mode="anchor", va="top", fontweight="bold")
    ax.annotate("Apparent bed:\nslope 0.5", xy=(376, 376 * np.sin(delta) + z_at_zero * np.cos(delta)),
                xytext=(376, 453), ha="center", va="bottom", color=apparent_color,
                arrowprops={"arrowstyle": "-", "color": apparent_color, "lw": 1.2,
                            "shrinkA": 4, "shrinkB": 4})

    ax.set(xlim=(-579, 544), ylim=(563, -22), xticks=[-400, -200, 0, 200, 400],
           yticks=[0, 100, 200, 300, 400, 500], xlabel="Horizontal position (m)",
           ylabel=r"True depth $z$ or apparent depth $z'=vt/2$ (m)")
    ax.set_aspect("equal", adjustable="box")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color("#8190A1")
    ax.tick_params(colors=ink)
    out = Path(__file__).resolve().parents[3] / "figures/term02_lec05"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "term02_lec05_dip_geometry.png", dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
