"""Show how a longer matching filter can subtract a primary by mistake.

The synthetic multiple prediction has only gain and timing errors. A
short filter can correct both. A longer filter can additionally shift the
model as far back as the primary, even though that is not a multiple.
"""

import matplotlib.pyplot as plt
import numpy as np


DT = 0.004  # s
DAMPING = 0.01  # shared ridge penalty, scaled by the energy of the model
OUTPUT = "figures/term02_lec04/term02_lec04_filter_length.png"
BLUE = "#0072B2"
ORANGE = "#D55E00"
PRIMARY_TIME = 0.592
MULTIPLE_TIME = 0.640


def ricker(time, arrival, frequency):
    z = (np.pi * frequency * (time - arrival)) ** 2
    return (1 - 2 * z) * np.exp(-z)


def example():
    time = DT * np.arange(275)
    primary = ricker(time, PRIMARY_TIME, 30)
    multiple = 0.85 * ricker(time, MULTIPLE_TIME, 26)
    model = 1.10 * ricker(time, MULTIPLE_TIME + DT, 26)
    return time, primary, multiple, model


def match_multiple(data, model, half_length):
    """Fit a centered matching filter by damped least squares."""
    padded = np.pad(model, half_length)
    starts = half_length - np.arange(-half_length, half_length + 1)
    matrix = np.column_stack([padded[i:i + model.size] for i in starts])
    n_taps = matrix.shape[1]
    # Penalize large coefficients equally for both choices of length.
    penalty = np.sqrt(DAMPING * (model @ model))
    taps = np.linalg.lstsq(
        np.vstack([matrix, penalty * np.eye(n_taps)]),
        np.r_[data, np.zeros(n_taps)],
        rcond=None,
    )[0]
    return matrix @ taps


def main():
    time, primary, multiple, model = example()
    data = primary + multiple
    time_ms = 1000 * time
    fig, axes = plt.subplots(2, 2, figsize=(10, 6), sharex=True, sharey=True,
                             layout="constrained")
    fig.suptitle("Adaptive subtraction: when the matching filter is too long",
                 fontsize=16, weight="bold")
    fig.supxlabel("Time (ms)")
    fig.supylabel("Amplitude")

    for col, (half_length, description) in enumerate([(1, "Short"), (14, "Long")]):
        removed = match_multiple(data, model, half_length)
        retained = data - removed
        duration_ms = half_length * DT * 1000
        n_taps = 2 * half_length + 1
        rms_error = np.linalg.norm(retained - primary) / np.linalg.norm(primary)
        print(f"{n_taps} taps, relative RMS error vs true primary: {rms_error:.3%}")

        ax = axes[0, col]
        ax.set_title(f"{description}: {n_taps} taps (lags ±{duration_ms:.0f} ms)",
                     fontsize=13, weight="bold")
        ax.plot(time_ms, removed, color=ORANGE, lw=2.1, label="Removed trace")
        ax.plot(time_ms, multiple, color="0.15", lw=1.2, ls="--", label="True multiple")
        ax.legend(loc="upper right", frameon=False)
        if col == 1:
            ax.annotate("Primary also\nremoved", xy=(592, removed[np.argmax(primary)]),
                        xytext=(556, 1.11), ha="left", va="bottom", fontsize=10,
                        arrowprops=dict(arrowstyle="->", color="0.25"))

        ax = axes[1, col]
        ax.plot(time_ms, retained, color=BLUE, lw=2.1, label="Subtraction output")
        ax.plot(time_ms, primary, color="0.15", lw=1.2, ls="--", label="True primary")
        ax.legend(loc="upper right", frameon=False)

    for ax in axes.flat:
        ax.axhline(0, color="0.8", lw=0.8, zorder=0)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlim(550, 722)
        ax.set_ylim(-0.66, 1.52)
        ax.set_xticks([560, 600, 640, 680, 720])
        ax.set_yticks([-0.5, 0, 0.5, 1])

    fig.savefig(OUTPUT, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
