"""Draw the data-space diffraction surface for one fixed subsurface point."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


V, XP, ZP = 2000.0, 0.0, 400.0  # m/s, m, m
M_MAX, X_MAX, X_CUT = 800.0, 1600.0, 1200.0  # m; X is full offset
BLUE, ORANGE, PURPLE = "#00689a", "#b54713", "#70448d"
INK = "#172b3a"


def travel_time(m, offset):
    """Sum source–point and point–receiver times, in milliseconds."""
    s = m - offset / 2
    r = m + offset / 2
    return 1000 * (np.hypot(s - XP, ZP) + np.hypot(r - XP, ZP)) / V


def main():
    plt.rcParams.update({"font.size": 13, "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK})
    fig = plt.figure(figsize=(10, 6.7))
    fig.text(.07, .947, "The pyramid of Cheops", fontsize=22, weight="bold")
    fig.text(.07, .886, r"Two-leg traveltime via one point at $(0,400)$ m, for $v=2{,}000$ m/s.", fontsize=14)

    surface = fig.add_axes([.017, .17, .465, .64], projection="3d", computed_zorder=False)
    common_offset = fig.add_axes([.62, .545, .343, .232])
    common_midpoint = fig.add_axes([.62, .155, .343, .232], sharey=common_offset)
    m = np.linspace(-M_MAX, M_MAX, 161)
    offset = np.linspace(0, X_MAX, 161)
    mg, xg = np.meshgrid(m, offset)
    # Use height = -time so later arrivals plot lower, as in the 2-D cuts.
    surface.plot_surface(mg, xg, -travel_time(mg, xg), rcount=21, ccount=21,
                         color="#c3d4df", shade=False, alpha=.50,
                         edgecolor="#adc1ce", linewidth=.24, zorder=1)
    t_zero = travel_time(m, 0)
    t_offset = travel_time(m, X_CUT)
    t_mid = travel_time(XP, offset)
    surface.plot(m, np.zeros_like(m), -t_zero, color=BLUE, lw=2.8, zorder=3)
    surface.plot(m, np.full_like(m, X_CUT), -t_offset, color=ORANGE, lw=2.8, zorder=3)
    surface.plot(np.full_like(offset, XP), offset, -t_mid, color=PURPLE, lw=2.8, zorder=4)
    surface.view_init(elev=35, azim=-78)
    surface.set_proj_type("ortho")
    surface.set_box_aspect((1, 1, .77), zoom=1.04)
    surface.set(xlim=(-M_MAX, M_MAX), ylim=(0, X_MAX), zlim=(-1300, -350),
                xticks=[-800, 0, 800], yticks=[800, 1600], zticks=[-1200, -800, -400],
                zticklabels=["1200", "800", "400"])
    surface.set_xlabel("Midpoint $m$ (m)", labelpad=5)
    surface.set_ylabel("Full offset $X$ (m)", labelpad=7)
    surface.set_zlabel("Time (ms)", labelpad=4)
    surface.tick_params(pad=0, labelsize=11)
    for axis in (surface.xaxis, surface.yaxis, surface.zaxis):
        axis.set_pane_color((.95, .97, .98, .65))
        axis.line.set_color("#a6b8c2")
    surface.grid(False)
    fig.text(.07, .806, "A   Diffraction surface in data space", fontsize=14, weight="bold")

    common_offset.plot(m, t_zero, color=BLUE, lw=2.6)
    common_offset.plot(m, t_offset, color=ORANGE, lw=2.6)
    common_offset.text(0, 469, r"$X=0\,\mathrm{m}$", va="top", ha="center", color=BLUE, weight="bold")
    common_offset.text(0, 776, r"$X=1{,}200\,\mathrm{m}$", va="top", ha="center", color=ORANGE, weight="bold")
    common_offset.set(xlim=(-M_MAX, M_MAX), xticks=[-800, -400, 0, 400, 800],
                      xlabel="Midpoint $m$ (m)")
    common_offset.set_title("B   Hold full offset fixed", loc="left", weight="bold", pad=9)

    common_midpoint.plot(offset, t_mid, color=PURPLE, lw=2.6)
    common_midpoint.text(925, 489, r"$m=0\,\mathrm{m}$", color=PURPLE, weight="bold")
    common_midpoint.set(xlim=(0, X_MAX), xticks=[0, 400, 800, 1200, 1600],
                        xlabel="Full offset $X$ (m)")
    common_midpoint.set_title("C   Hold midpoint fixed", loc="left", weight="bold", pad=9)
    for ax in (common_offset, common_midpoint):
        ax.set(ylim=(1250, 350), yticks=[400, 800, 1200], ylabel="Time (ms)")
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#d9e3ea", lw=.8)
        ax.set_axisbelow(True)

    fig.text(.07, .035, r"Source at $s=m-X/2$; receiver at $r=m+X/2$. Add the two path lengths and divide by $v$.",
             fontsize=13)
    output = Path(__file__).resolve().parents[3] / "figures/term02_lec06/term02_lec06_cheops.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
