"""Adaptive subtraction: follow the matching and subtraction paths, then compare traces.

The synthetic example fits one short two-sided Wiener filter in a single
trace window. The primary and multiple are separated in time to show the
mechanics; preservation is not guaranteed when the events overlap.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.path import Path


DT = 0.004  # s
PRIMARY_TIME, MULTIPLE_TIME = 0.62, 0.80  # s
WINDOW = 0.56, 0.88  # s
LAGS = np.arange(-5, 6)  # 11 taps; can advance or delay the model

INK = "#172B3A"
MUTED = "#4B5E6D"
BLUE = "#0072B2"
ORANGE = "#B34B00"
TEAL = "#007C65"


def ricker(time, frequency, arrival):
    """Evaluate a wavelet at an exact arrival time, even between samples."""
    phase = np.pi * frequency * (time - arrival)
    return (1 - 2 * phase**2) * np.exp(-phase**2)


def match_model(data, model, window):
    """Fit shifted copies of the model to the data inside the window."""
    padded = np.pad(model, (max(LAGS), max(LAGS)))
    indices = np.arange(model.size) + max(LAGS)
    shifted = padded[indices[:, None] - LAGS]
    local = shifted[window]
    autocorr = local.T @ local
    crosscorr = local.T @ data[window]
    # Prewhiten: boost only the diagonal by 0.5% of the zero-lag energy.
    damping = 0.005 * autocorr[len(LAGS) // 2, len(LAGS) // 2]
    taps = np.linalg.solve(autocorr + damping * np.eye(len(LAGS)), crosscorr)
    return shifted @ taps


def draw_workflow(ax):
    """Show what estimates the filter, what it acts on, and what is subtracted."""
    ax.set_axis_off()

    def box(cx, cy, width, height, title, detail, edge, face):
        ax.add_patch(FancyBboxPatch(
            (cx - width / 2, cy - height / 2), width, height,
            boxstyle="round,pad=0,rounding_size=0.014", transform=ax.transAxes,
            facecolor=face, edgecolor=edge, linewidth=1.25, zorder=2,
        ))
        ax.text(cx, cy + 0.020, title, ha="center", va="center",
                transform=ax.transAxes, fontsize=11, weight="bold", color=edge)
        ax.text(cx, cy - 0.028, detail, ha="center", va="center",
                transform=ax.transAxes, fontsize=10, color=INK)

    def arrow(points, color=MUTED):
        ax.add_patch(FancyArrowPatch(
            path=Path(points), transform=ax.transAxes,
            arrowstyle="-|>", mutation_scale=12, linewidth=1.4,
            color=color, capstyle="round", joinstyle="round", zorder=1,
        ))

    box(0.28, 0.90, 0.37, 0.15, r"Data $d$", "Recorded trace", BLUE, "#EAF4FA")
    box(0.72, 0.90, 0.37, 0.15, r"Model $m$", "Predicted multiple", ORANGE, "#FFF2E7")
    box(0.50, 0.64, 0.60, 0.15, r"Fit filter $a$", "Wiener solve per local window", INK, "#F2F5F7")
    box(0.50, 0.40, 0.60, 0.15, "Match the model", r"Filter $m$ to get $a*m$", ORANGE, "#FFF2E7")
    box(0.50, 0.16, 0.60, 0.15, "Subtract from data", r"$d - a*m$", TEAL, "#E5F4EE")

    arrow([(0.28, 0.825), (0.28, 0.715)], BLUE)
    arrow([(0.72, 0.825), (0.72, 0.715)], ORANGE)
    arrow([(0.50, 0.565), (0.50, 0.475)])
    arrow([(0.50, 0.325), (0.50, 0.235)], ORANGE)
    # The original data bypass matching; only the model is filtered.
    arrow([(0.095, 0.90), (0.045, 0.90), (0.045, 0.16), (0.20, 0.16)], BLUE)
    arrow([(0.905, 0.90), (0.955, 0.90), (0.955, 0.40), (0.80, 0.40)], ORANGE)
    ax.text(0.50, 0.025, "Output: estimate of the primary signal", ha="center",
            va="center", transform=ax.transAxes, fontsize=10.5, color=TEAL)


def main():
    time = np.arange(251) * DT
    primary = ricker(time, 30, PRIMARY_TIME)
    multiple = 0.80 * ricker(time, 24, MULTIPLE_TIME)
    data = primary + multiple
    model = 1.4 * 0.80 * ricker(time, 22, MULTIPLE_TIME + 0.006)
    window = (time >= WINDOW[0]) & (time <= WINDOW[1])
    direct = data - model
    adaptive = data - match_model(data, model, window)

    def relative_error(output):
        """RMS difference from the true primary, relative to its own RMS."""
        return np.linalg.norm((output - primary)[window]) / np.linalg.norm(primary[window])

    fig = plt.figure(figsize=(10, 6), dpi=150)
    fig.text(0.045, 0.95, "Adaptive subtraction: match the multiple before subtracting",
             fontsize=18, weight="bold", color=INK)
    fig.text(0.045, 0.868, "Workflow", fontsize=13, weight="bold", color=INK)
    fig.text(0.46, 0.868, "Worked example: one trace window", fontsize=13, weight="bold", color=INK)
    fig.text(0.46, 0.826, "Prediction: 40% too strong, 6 ms late, different wavelet",
             fontsize=10, color=MUTED)
    draw_workflow(fig.add_axes((0.033, 0.13, 0.38, 0.69)))

    grid = fig.add_gridspec(3, 1, left=0.46, right=0.97, top=0.75, bottom=0.14, hspace=0.54)
    panels = [
        ("Inputs", data, BLUE, None),
        (r"Direct subtraction: $d-m$", direct, BLUE, relative_error(direct)),
        (r"Adaptive subtraction: $d-a*m$", adaptive, TEAL, relative_error(adaptive)),
    ]
    for i, (title, trace, color, error) in enumerate(panels):
        ax = fig.add_subplot(grid[i])
        ax.set_title(title, loc="left", fontsize=11, weight="bold", color=INK, pad=6)
        ax.axhline(0, color="#D6DFE5", lw=1, zorder=0)
        for arrival in (PRIMARY_TIME, MULTIPLE_TIME):
            ax.axvline(arrival, color="#CBD5DB", lw=1, linestyle=":", zorder=0)
        if i == 0:
            ax.plot(time, trace, color=color, lw=1.9, label=r"Data $d$")
            ax.plot(time, model, color=ORANGE, lw=1.8, linestyle="--", label=r"Model $m$")
            for arrival, label in [(PRIMARY_TIME, "Primary"), (MULTIPLE_TIME, "Multiple")]:
                ax.text(arrival, -0.93, label, ha="center", va="center", fontsize=9, color=MUTED)
            ax.legend(loc="upper right", bbox_to_anchor=(1, 1.32), frameon=False,
                      ncols=2, fontsize=9, columnspacing=1, borderaxespad=0)
        else:
            ax.plot(time, trace, color=color, lw=1.9)
            ax.plot(time, primary, color=MUTED, lw=1.2, linestyle=(0, (3, 3)),
                    label="True primary")
            ax.set_title(f"RMS error: {error:.0%}", loc="right", fontsize=10, color=color, pad=6)
            ax.legend(loc="upper right", frameon=False, fontsize=9, borderaxespad=0.2)

        ax.set(xlim=WINDOW, ylim=(-1.17, 1.26), yticks=[-1, 0, 1],
               xticks=np.arange(60, 86, 5) / 100)
        ax.tick_params(axis="both", labelsize=9, colors=MUTED, length=3)
        ax.spines[["right", "top"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#B8C6CF")
        if i == 2:
            ax.set_xlabel("Time (s)", fontsize=10, color=INK)
        else:
            ax.tick_params(axis="x", bottom=False, labelbottom=False)

    fig.text(0.426, 0.445, "Amplitude (relative units)", rotation=90,
             ha="center", va="center", fontsize=10, color=INK)
    fig.text(0.46, 0.034, "RMS error is measured against the true primary, relative to its RMS.",
             fontsize=9, color=MUTED)
    output = "figures/term02_lec04/term02_lec04_adaptive_subtraction.png"
    fig.savefig(output)
    plt.close(fig)
    print(f"Saved {output} (relative RMS error: {relative_error(direct):.1%} direct, "
          f"{relative_error(adaptive):.1%} adaptive)")


if __name__ == "__main__":
    main()
