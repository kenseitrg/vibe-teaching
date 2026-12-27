"""Illustrate the zero-lag RTM imaging condition for one shot and one point.

This is a constant-speed, traveltime-only model of the two wavefields, not
an acoustic finite-difference solver. Pulses move at the physical speed on
both legs. We omit spreading, Green's-function phase and free-surface effects.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import AsinhNorm


SPEED = 2000.0  # m/s
TARGET_X, TARGET_Z = 0.0, 400.0  # m
SHOT_X = 0.0  # m, at the surface
RECEIVER_X = np.arange(-600.0, 601.0, 20.0)  # m, all at z=0
TAPER_WIDTH = 100.0  # m, at each end of the array
FREQUENCY = 25.0  # Hz, Ricker peak frequency
SNAPSHOT = 0.200  # s, physical time from source pulse centre
DT = 0.002  # s
TIMES = np.arange(326) * DT  # 0 to 650 ms, inclusive
X = np.arange(-650.0, 651.0, 5.0)  # m
Z = np.arange(0.0, 651.0, 5.0)  # m

OUTPUT = (Path(__file__).resolve().parents[3] / "figures" / "term02_lec06"
          / "term02_lec06_rtm_snapshots.png")


def ricker(lag):
    """Signed pulse with its positive peak at zero lag."""
    a = (np.pi * FREQUENCY * lag) ** 2
    return (1.0 - 2.0 * a) * np.exp(-a)


def build_wavefields():
    """Return the matched snapshots, their product, and the shot image."""
    x, z = np.meshgrid(X.astype(np.float32), Z.astype(np.float32))
    source_time = np.hypot(x - SHOT_X, z) / SPEED
    source_to_target = np.hypot(TARGET_X - SHOT_X, TARGET_Z) / SPEED

    # Each synthetic trace contains one reflection: w(t - arrival).
    # The receiver over the target records it at 200 + 200 = 400 ms.
    arrivals = source_to_target + np.hypot(RECEIVER_X - TARGET_X, TARGET_Z) / SPEED
    assert np.isclose(arrivals[len(arrivals) // 2], 0.400)
    receiver_x = RECEIVER_X.astype(np.float32)[:, None, None]
    receiver_time = np.hypot(x - receiver_x, z) / SPEED

    # A pulse at a receiver at time 'arrival' is shifted to an earlier time
    # by its one-way travel time to the trial point. Sum all such pulses.
    backprop_peak_time = arrivals.astype(np.float32)[:, None, None] - receiver_time
    edge_distance = RECEIVER_X.max() - np.abs(RECEIVER_X)
    taper = 0.5 - 0.5 * np.cos(np.pi * np.minimum(edge_distance / TAPER_WIDTH, 1.0))
    taper = taper.astype(np.float32)[:, None, None]

    def fields_at(time):
        source = ricker(time - source_time)
        receiver = np.sum(taper * ricker(time - backprop_peak_time), axis=0)
        return source, receiver

    image = np.zeros(x.shape, dtype=np.float64)
    for time in TIMES:
        source, receiver = fields_at(time)
        image += DT * source * receiver

    source, receiver = fields_at(SNAPSHOT)
    return source, receiver, source * receiver, image


def draw_figure(panels):
    """Draw four equally scaled depth sections with a shared signed colour key."""
    ink = "#172b3b"
    muted = "#4a6271"
    plt.rcParams.update({"font.size": 13, "axes.labelcolor": ink,
                         "xtick.color": ink, "ytick.color": ink, "text.color": ink})
    fig, axes = plt.subplots(2, 2, figsize=(10, 7.15), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.105, right=0.975, top=0.810, bottom=0.200,
                        hspace=0.30, wspace=0.10)
    fig.text(0.105, 0.961, "Reverse-time migration: one shot, one point",
             fontsize=22, weight="bold", va="top")
    fig.text(0.105, 0.903,
             "Constant speed: 2,000 m/s  ·  A–C are at the same physical time: 200 ms",
             fontsize=14, color=muted, va="top")

    titles = ("Forward source", "Back-propagated receivers", "Pointwise signed product",
              "Sum of products over time")
    terms = (r"$u_s$", r"$u_r$", r"$u_s\,u_r$", r"$\sum_t u_s\,u_r\,\Delta t$")
    colour = "PuOr"
    # Boost weak fronts for print while keeping zero and the sign unchanged.
    norm = AsinhNorm(linear_width=0.16, vmin=-1, vmax=1)
    dx, dz = X[1] - X[0], Z[1] - Z[0]
    for index, (ax, panel, title, term) in enumerate(zip(axes.flat, panels, titles, terms)):
        ax.imshow(panel / np.max(np.abs(panel)), cmap=colour, norm=norm,
                  extent=(X[0] - dx / 2, X[-1] + dx / 2, Z[-1] + dz / 2, Z[0] - dz / 2),
                  interpolation="bilinear", aspect="equal")
        ax.set(xlim=(X[0], X[-1]), ylim=(Z[-1], Z[0]), xticks=[-600, -300, 0, 300, 600],
               yticks=[0, 200, 400, 600])
        ax.set_title(f"{'ABCD'[index]}   {title}", loc="left", weight="bold", fontsize=14, pad=10)
        ax.text(0.98, 0.92, term, transform=ax.transAxes, ha="right", va="top", fontsize=17,
                bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.87, "pad": 2})
        for spine in ax.spines.values():
            spine.set_color("#90a0aa")
        ax.tick_params(length=3, pad=4)
        # A thin ring leaves the computed amplitudes at the true point visible.
        for edge, width in [("white", 2.6), (ink, 1.15)]:
            ax.plot(TARGET_X, TARGET_Z, marker="o", markersize=12, mfc="none", mec=edge,
                    mew=width, linestyle="none")

    axes[0, 0].plot(SHOT_X, 0, marker="v", markersize=9, color=ink, clip_on=False, zorder=5)
    axes[0, 0].text(SHOT_X, 48, "Shot", ha="center", va="top", color=ink)
    axes[0, 1].plot(RECEIVER_X, np.zeros_like(RECEIVER_X), "|", markersize=7,
                    color=ink, clip_on=False, zorder=5)
    axes[0, 1].text(0, 48, "61 surface receivers", ha="center", va="top", color=ink)
    axes[1, 1].annotate("True point\n(0 m, 400 m)", xy=(31, 400), xytext=(195, 445),
                        ha="left", va="top", fontsize=13,
                        arrowprops={"arrowstyle": "-", "color": ink, "shrinkB": 0},
                        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.88, "pad": 2})
    for ax in axes[:, 0]:
        ax.set_ylabel("Depth (m)", labelpad=5)
    for ax in axes[1]:
        ax.set_xlabel("Horizontal position (m)")

    bar_ax = fig.add_axes((0.105, 0.067, 0.29, 0.017))
    bar = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=colour), cax=bar_ax,
                       orientation="horizontal", ticks=[-1, 0, 1])
    bar.ax.set_xticklabels(["Negative", "0", "Positive"])
    bar.ax.minorticks_off()
    bar.ax.tick_params(length=0, pad=4, labelsize=12)
    bar.outline.set_visible(False)
    fig.text(0.460, 0.077, "Idealized pulses; each panel scaled to its own peak.",
             fontsize=12, color=muted, va="center")
    fig.text(0.460, 0.044, "Weak amplitudes enhanced for display.",
             fontsize=12, color=muted, va="center")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=150, facecolor="white")
    plt.close(fig)


def main():
    panels = build_wavefields()
    image = panels[-1]
    iz, ix = np.unravel_index(np.argmax(np.abs(image)), image.shape)
    peak = (X[ix], Z[iz])
    assert peak == (TARGET_X, TARGET_Z) and image[iz, ix] > 0, peak
    draw_figure(panels)
    print(f"Peak |image| at x={peak[0]:g} m, z={peak[1]:g} m. Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
