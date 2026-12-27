"""Compare time-migration focus for three velocities on one point diffraction."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap


def model_diffraction(midpoints, time, point_x, point_z, velocity, frequency):
    """Place the same signed Ricker wavelet at each zero-offset arrival."""
    arrival = 2 * np.hypot(midpoints - point_x, point_z) / velocity
    u = np.pi * frequency * (time[None, :] - arrival[:, None])
    return (1 - 2 * u**2) * np.exp(-u**2)


def migrate_in_time(data, midpoints, time, positions, vertical_time, velocity, aperture):
    """Average signed, linearly interpolated samples along each trial hyperbola."""
    image = np.zeros((len(vertical_time), len(positions)))
    for i, x in enumerate(positions):
        indices = np.flatnonzero(np.abs(midpoints - x) <= aperture)
        for j in indices:
            predicted_time = np.hypot(vertical_time, 2 * (midpoints[j] - x) / velocity)
            image[:, i] += np.interp(predicted_time, time, data[j], left=0, right=0)
        image[:, i] /= len(indices)
    return image


def main():
    true_velocity = 2000.0  # m/s
    point_x, point_z = 0.0, 400.0  # m
    frequency = 30.0  # Hz
    half_aperture = 640.0  # m on either side of every trial image position
    velocities = [1800, 2000, 2200]  # m/s
    midpoints = np.arange(-1000, 1001, 4)  # m; all offsets are zero
    time = np.arange(1201) * 0.001  # recording time, s
    positions = np.arange(-300, 301, 4)  # migrated horizontal position, m
    vertical_time_ms = np.arange(310, 491)  # migrated vertical two-way time, ms

    data = model_diffraction(midpoints, time, point_x, point_z, true_velocity, frequency)
    images = [migrate_in_time(data, midpoints, time, positions, vertical_time_ms / 1000,
                              v, half_aperture) for v in velocities]

    ink = "#253247"
    cmap = LinearSegmentedColormap.from_list(
        "signed", [(0, "#19568C"), (0.39, "#B2C7D9"), (0.5, "#FFFFFF"),
                   (0.61, "#DFB9AE"), (1, "#A23C24")], N=257)
    plt.rcParams.update({"font.size": 15, "axes.labelsize": 15, "text.color": ink})
    fig, axes = plt.subplots(1, 3, figsize=(10, 5.2), dpi=150, sharex=True, sharey=True)
    fig.subplots_adjust(left=0.105, right=0.98, bottom=0.30, top=0.74, wspace=0.10)
    fig.suptitle("Migration velocity controls diffraction focus", fontsize=21,
                 fontweight="bold", y=0.975)
    fig.text(0.5, 0.87, "Same zero-offset data, aperture and amplitude scale",
             ha="center", fontsize=15)

    for ax, image, v, label in zip(axes, images, velocities,
                                    ["Too slow", "Correct", "Too fast"]):
        # Bounds are cell edges, so x=0 and tau=400 ms land at pixel centres.
        view = ax.imshow(image, cmap=cmap, vmin=-1, vmax=1, aspect="auto",
                         interpolation="nearest", extent=(-302, 302, 490.5, 309.5))
        ax.set_title(f"{v:,} m/s · {label}", fontweight="bold", fontsize=15, pad=10)
        ax.set(xlim=(-302, 302), ylim=(490.5, 309.5), xticks=[-200, 0, 200],
               yticks=[320, 360, 400, 440, 480])
        ax.tick_params(colors=ink)
        for spine in ax.spines.values():
            spine.set_color("#8190A1")

    axes[0].set_ylabel(r"Migrated time $\tau$ (ms)")
    axes[1].set_xlabel("Image position $x$ (m)")
    bar_ax = fig.add_axes([0.327, 0.126, 0.402, 0.027])
    bar = fig.colorbar(view, cax=bar_ax, orientation="horizontal", ticks=[-1, 0, 1])
    bar.outline.set_edgecolor("#8190A1")
    bar.ax.tick_params(colors=ink)
    bar.set_label("Signed stack amplitude", labelpad=1)

    out = Path(__file__).resolve().parents[3] / "figures/term02_lec05"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "term02_lec05_velocity_focus.png", dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
