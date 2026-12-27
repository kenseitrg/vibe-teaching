"""Show how refraction at a vertical velocity boundary skews one diffraction."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

POINT_DEPTH = 400.0  # m; the point lies at x = 0
INTERFACE_X = 450.0  # m; far enough from the point for a continuous direct branch
V_LEFT, V_RIGHT = 2000.0, 3000.0  # m/s
PAIR_DISTANCE = 800.0  # m from the apex, not source–receiver offset
BLUE, ORANGE, INK = "#00689D", "#A84B12", "#233544"


def direct_ray(midpoint):
    """Return the one-way time and the interface crossing depth (if any)."""
    if midpoint <= INTERFACE_X:
        return np.hypot(midpoint, POINT_DEPTH) / V_LEFT, None

    right_width = midpoint - INTERFACE_X

    def time_slope(depth):
        # Derivative of the sum of the two leg times with respect to depth.
        left_drop = depth - POINT_DEPTH
        return (
            left_drop / (V_LEFT * np.hypot(INTERFACE_X, left_drop))
            + depth / (V_RIGHT * np.hypot(right_width, depth))
        )

    # Fermat's principle: the minimum-time crossing has zero time slope.
    # Only the directly transmitted ray is modelled on the right.
    depth = brentq(time_slope, 0, POINT_DEPTH)
    time = (
        np.hypot(INTERFACE_X, POINT_DEPTH - depth) / V_LEFT
        + np.hypot(right_width, depth) / V_RIGHT
    )
    return time, depth


def main():
    midpoints = np.unique(np.r_[np.linspace(-850, 850, 851), INTERFACE_X])
    times = np.array([2 * direct_ray(m)[0] for m in midpoints])
    left_time, right_time = [2 * direct_ray(m)[0] for m in (-PAIR_DISTANCE, PAIR_DISTANCE)]
    apex_time = 2 * direct_ray(0)[0]
    # Give the symmetric trial curve both the correct apex and the right pick.
    trial_velocity = 2 * PAIR_DISTANCE / np.sqrt(right_time**2 - apex_time**2)
    trial_times = np.hypot(apex_time, 2 * midpoints / trial_velocity)

    plt.rcParams.update({
        "font.size": 13, "axes.labelsize": 14, "text.color": INK,
        "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
        "axes.edgecolor": "#76848D", "axes.spines.top": False, "axes.spines.right": False,
    })
    fig, (geometry, data) = plt.subplots(
        2, 1, figsize=(8, 7), sharex=True, gridspec_kw={"height_ratios": [1, 1.28]},
    )
    fig.subplots_adjust(left=0.15, right=0.98, bottom=0.105, top=0.835, hspace=0.24)
    fig.text(0.15, 0.961, "Lateral velocity skews a point diffraction",
             fontsize=20, weight="bold", va="top")
    fig.text(0.15, 0.901, "One diffractor, two velocities, zero source–receiver offset", fontsize=13)

    geometry.set_title("A   Velocity model and two example rays", loc="left", weight="bold", pad=8)
    geometry.fill_betweenx([0, 470], -900, INTERFACE_X, color="#E9F3F8")
    geometry.fill_betweenx([0, 470], INTERFACE_X, 900, color="#FFF1E3")
    geometry.axhline(0, color=INK, lw=1.2)
    geometry.vlines(INTERFACE_X, 0, 470, color="#606B72", ls="--", lw=1.3)
    for m in (-PAIR_DISTANCE, PAIR_DISTANCE):
        _, crossing_depth = direct_ray(m)
        xs, zs = [m, 0], [0, POINT_DEPTH]
        if crossing_depth is not None:
            xs.insert(1, INTERFACE_X)
            zs.insert(1, crossing_depth)
        geometry.plot(xs, zs, color=BLUE, lw=2.3)
        geometry.scatter(m, 0, marker="v", s=70, facecolor=BLUE, edgecolor="white", zorder=4)
    geometry.scatter(0, POINT_DEPTH, s=68, facecolor=INK, edgecolor="white", zorder=5)
    geometry.annotate("Point (0, 400 m)", (0, POINT_DEPTH), xytext=(-10, -5),
                      textcoords="offset points", ha="right", va="top", fontsize=12)
    geometry.text(-485, 330, "2,000 m/s", ha="center", weight="bold")
    geometry.text(675, 330, "3,000 m/s", ha="center", weight="bold")
    geometry.set(ylim=(470, -30), yticks=[0, 200, 400], ylabel="Depth (m)")
    geometry.tick_params(axis="x", bottom=False)
    geometry.spines["bottom"].set_visible(False)

    data.set_title("B   Modeled arrival times", loc="left", weight="bold", pad=8)
    data.plot(midpoints, 1000 * times, color=BLUE, lw=2.8, label="Direct-ray diffraction")
    data.plot(midpoints, 1000 * trial_times, color=ORANGE, lw=2, ls="--",
              label="Symmetric curve matched on the right")
    data.scatter([-PAIR_DISTANCE, PAIR_DISTANCE], 1000 * np.array([left_time, right_time]),
                 s=42, color=BLUE, edgecolor="white", zorder=5)
    data.annotate("", (-PAIR_DISTANCE, 1000 * left_time), (-PAIR_DISTANCE, 1000 * right_time),
                  arrowprops={"arrowstyle": "<->", "color": INK, "lw": 1.4, "shrinkA": 5, "shrinkB": 3})
    data.text(-747, 1000 * left_time, f"{1000 * (left_time - right_time):.0f} ms miss",
              va="center", fontsize=12)
    data.set(xlim=(-900, 900), ylim=(980, 365), xticks=[-800, -400, 0, 400, 800],
             yticks=[400, 600, 800], xlabel="Surface midpoint $m$ (m)", ylabel="Two-way time (ms)")
    data.set_axisbelow(True)
    data.grid(axis="y", color="#DEE5E9", lw=0.8)
    data.legend(loc="lower center", bbox_to_anchor=(0.61, 0.01), frameon=False, fontsize=11.5)

    output = Path(__file__).resolve().parents[3] / "figures/term02_lec05/term02_lec05_lateral_velocity.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, facecolor="white")
    plt.close(fig)
    print(f"At m = ±{PAIR_DISTANCE:g} m: left {1000 * left_time:.2f} ms, right {1000 * right_time:.2f} ms; "
          f"symmetric trial velocity {trial_velocity:.2f} m/s; "
          f"right crossing depth {direct_ray(PAIR_DISTANCE)[1]:.2f} m.")


if __name__ == "__main__":
    main()
