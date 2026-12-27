"""Depth-migrate a horizontal reflection to three offset-domain image gathers."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BED_DEPTH = 400.0  # m
TRUE_VELOCITY = 2000.0  # m/s
MIGRATION_VELOCITIES = (1800.0, 2000.0, 2200.0)  # m/s
PEAK_FREQUENCY = 30.0  # Hz; sets the displayed wavelet width, not the event depth
INK, BLUE = "#233544", "#00689D"


def reflection_time(depth, offset, velocity):
    """Two straight ray legs, each spanning half the full offset."""
    return 2 * np.hypot(depth, offset / 2) / velocity


def image_depth(observed_time, offset, migration_velocity):
    """Depth at which the trial ray time equals the recorded reflection time."""
    return np.sqrt((migration_velocity * observed_time / 2)**2 - (offset / 2)**2)


def main():
    offsets = np.linspace(0, 600, 301)  # full source–receiver offset, in m
    depths = np.arange(310, 491, 0.5)
    observed_time = reflection_time(BED_DEPTH, offsets, TRUE_VELOCITY)

    plt.rcParams.update({
        "font.size": 13, "axes.labelsize": 14, "text.color": INK,
        "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
        "axes.edgecolor": "#76848D", "axes.spines.top": False, "axes.spines.right": False,
    })
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 4.65), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.105, right=0.964, bottom=0.25, top=0.69, wspace=0.20)
    fig.text(0.105, 0.958, "Migration velocity changes the image gather",
             fontsize=20, weight="bold", va="top")
    fig.text(0.105, 0.859, "Flat bed at 400 m  •  Physical velocity: 2,000 m/s", fontsize=13)

    for ax, velocity, label in zip(axes, MIGRATION_VELOCITIES, ("Too slow", "Correct", "Too fast")):
        # For a flat bed, the specular ray reflects below the midpoint. For each
        # offset image, sample its reflection wavelet at the predicted two-way
        # time for every trial depth. Collect the images at one lateral position.
        trial_time = reflection_time(depths[:, None], offsets[None, :], velocity)
        q = (np.pi * PEAK_FREQUENCY * (trial_time - observed_time))**2
        amplitude = (1 - 2 * q) * np.exp(-q)
        ax.pcolormesh(offsets, depths, amplitude, shading="nearest",
                      cmap="Greys", vmin=-0.5, vmax=1, rasterized=True)
        reference = ax.axhline(BED_DEPTH, color=BLUE, lw=1.6, ls=(0, (4, 3)))
        ax.set_title(f"{velocity:,.0f} m/s\n{label}", fontsize=14, weight="bold", pad=9)
        ax.set(xlim=(0, 600), ylim=(490, 310), xticks=[0, 200, 400, 600],
               yticks=[320, 360, 400, 440, 480])
        ax.tick_params(axis="both", length=3)
        if ax is not axes[0]:
            ax.tick_params(axis="y", left=False)
        near, far = image_depth(observed_time[[0, -1]], offsets[[0, -1]], velocity)
        print(f"{velocity:.0f} m/s: depth at 0 m = {near:.2f} m, at 600 m = {far:.2f} m.")

    axes[0].set_ylabel("Migrated depth (m)")
    fig.text(0.54, 0.13, "Full source–receiver offset $X$ (m)", ha="center", fontsize=14)
    fig.legend([reference], ["True bed depth"], loc="lower center", bbox_to_anchor=(0.54, 0.016),
               frameon=False, handlelength=2.4, fontsize=11.5)

    output = Path(__file__).resolve().parents[3] / "figures/term02_lec06/term02_lec06_image_gathers.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
