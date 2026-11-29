"""Compare L2 and L1 adaptive subtraction on the same synthetic trace.

A primary overlaps the first of two multiples. The other multiple gives
both fits an uncontaminated example of the same gain and timing error.
"""

import matplotlib.pyplot as plt
import numpy as np


DT = 0.004  # s
OUTPUT = "figures/term02_lec04/term02_lec04_l1_vs_l2.png"
BLUE = "#0072B2"
ORANGE = "#D55E00"


def ricker(time, arrival, frequency):
    z = (np.pi * frequency * (time - arrival)) ** 2
    return (1 - 2 * z) * np.exp(-z)


def design_matrix(model, half_length):
    """One column per lag: a shifted copy of the model, zero-filled at edges."""
    padded = np.pad(model, half_length)
    starts = half_length - np.arange(-half_length, half_length + 1)
    return np.column_stack([padded[i:i + model.size] for i in starts])


def fit_l1(matrix, data, initial, delta=1e-4):
    """IRLS for smooth L1: sum sqrt(residual**2 + delta**2)."""
    taps = initial
    for _ in range(4000):
        residual = data - matrix @ taps
        # Weight entire rows (all lagged samples for a given time),
        # not the model before constructing its shifted copies.
        root_weight = 1 / np.sqrt(np.hypot(residual, delta))
        updated = np.linalg.lstsq(
            root_weight[:, None] * matrix, root_weight * data, rcond=None
        )[0]
        if np.linalg.norm(updated - taps) < 1e-9:
            return updated
        taps = updated
    raise RuntimeError("L1 fit did not converge")


def example():
    time = DT * np.arange(275)
    primary = ricker(time, 0.624, 31)
    multiples = ricker(time, 0.640, 26) + 0.60 * ricker(time, 0.760, 26)
    # Both predicted events are 4 ms late and 25% too strong.
    model = 1.25 * (ricker(time, 0.644, 26) + 0.60 * ricker(time, 0.764, 26))
    data = primary + multiples
    return time, data, primary, multiples, model


def relative_error(estimate, truth):
    return np.linalg.norm(estimate - truth) / np.linalg.norm(truth)


def main():
    time, data, primary, _, model = example()
    matrix = design_matrix(model, half_length=1)  # lags −4, 0, +4 ms
    taps_l2 = np.linalg.lstsq(matrix, data, rcond=None)[0]
    taps_l1 = fit_l1(matrix, data, taps_l2)
    out_l2 = data - matrix @ taps_l2
    out_l1 = data - matrix @ taps_l1
    error_l2 = relative_error(out_l2, primary)
    error_l1 = relative_error(out_l1, primary)
    print(f"Relative RMS error vs true primary: L2 {error_l2:.3%}, L1 {error_l1:.3%}")

    fig = plt.figure(figsize=(10, 6), layout="constrained")
    grid = fig.add_gridspec(2, 2)
    ax_input = fig.add_subplot(grid[0, :])
    ax_l2 = fig.add_subplot(grid[1, 0], sharex=ax_input, sharey=ax_input)
    ax_l1 = fig.add_subplot(grid[1, 1], sharex=ax_input, sharey=ax_input)
    time_ms = 1000 * time
    fig.suptitle("Adaptive subtraction: L1 vs L2", fontsize=18, weight="bold")

    ax_input.set_title("Same input and same 3-tap filter support for both fits", fontsize=12)
    ax_input.plot(time_ms, data, color="0.15", lw=2, label="Input data")
    ax_input.plot(time_ms, model, color=ORANGE, lw=1.8, ls="--", label="Predicted multiples")
    ax_input.legend(loc="upper left", frameon=False)
    ax_input.text(631, 1.33, "Primary and multiple overlap", ha="center", fontsize=10)
    ax_input.text(760, 1.0, "Isolated multiple", ha="center", fontsize=10)

    for ax, title, out, color, error in (
        (ax_l2, "L2: minimize squared residuals", out_l2, ORANGE, error_l2),
        (ax_l1, "L1: minimize absolute residuals", out_l1, BLUE, error_l1),
    ):
        ax.set_title(title, fontsize=12, weight="bold")
        ax.plot(time_ms, out, color=color, lw=2.2, label="Subtraction output")
        ax.plot(time_ms, primary, color="0.15", lw=1.2, ls="--", label="True primary")
        ax.legend(loc="upper right", frameon=False)
        label = f"{error:.0%}" if error >= 0.01 else "<1%"
        ax.text(0.97, 0.54, f"Error vs true primary: {label}",
                transform=ax.transAxes, ha="right", va="center", color="0.2", fontsize=10)
        ax.set_xlabel("Time (ms)")

    for ax in (ax_input, ax_l2, ax_l1):
        ax.axhline(0, color="0.8", lw=0.8, zorder=0)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlim(555, 810)
        ax.set_ylim(-0.81, 1.55)
        ax.set_yticks([-0.5, 0, 0.5, 1])
    ax_input.set_ylabel("Amplitude")
    ax_l2.set_ylabel("Amplitude")
    ax_l1.tick_params(labelleft=False)

    fig.savefig(OUTPUT, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
