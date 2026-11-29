"""Show why a flat seabed's reverberations are easier to predict in tau–p.

Slant-stack a synthetic water-bottom gather, then fit a delayed Wiener
predictor on each p-trace. No p-mute or inverse transform is applied: the
before/after comparison isolates the effect of predictive deconvolution.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve_toeplitz


DT, DX = 0.002, 5.0
H_W, V_W = 100.0, 1500.0
VERTICAL_PERIOD = 2 * H_W / V_W
BOUNCE = -0.72  # free-surface reflection times water-bottom reflection
# Continue the decaying train beyond the displayed window so the filter
# does not predict a visible extra echo at an artificial cutoff.
ORDERS = np.arange(1, 25)
TIME = np.arange(0.0, 3.6 + DT / 2, DT)
OFFSET = np.arange(-1300.0, 1300.0 + DX, DX)
P = np.linspace(0.0, 0.48e-3, 97)  # positive-p half, in s/m
OFFSET_INDEX = np.argmin(np.abs(OFFSET - 600.0))
P_INDEX = np.argmin(np.abs(P - 0.25e-3))
OFFSET_COLOR, P_COLOR = "#A54D00", "#0072B2"


def recorded_times(offset):
    """Each water-layer round trip adds 2 h to the unfolded vertical path."""
    return np.hypot(ORDERS * VERTICAL_PERIOD, offset / V_W)


def repeat_spacing(p):
    """Intercept-time spacing at fixed p = sin(theta) / v_w."""
    return VERTICAL_PERIOD * np.sqrt(1 - (p * V_W) ** 2)


def make_gather():
    data = np.zeros((len(TIME), len(OFFSET)))
    for j, x in enumerate(OFFSET):
        for order, arrival in zip(ORDERS, recorded_times(x)):
            phase = (np.pi * 35.0 * (TIME - arrival)) ** 2
            wavelet = (1 - 2 * phase) * np.exp(-phase)
            # Alternating polarity and simplified spreading by bounce order.
            data[:, j] += BOUNCE ** (order - 1) / np.sqrt(order) * wavelet
    return data


def slant_stack(data):
    """Average data(tau + p*x, x) along each line t = tau + p*x."""
    # Use both sides of the symmetric CMP and taper its aperture edges.
    weights = np.cos(np.pi / 2 * OFFSET / np.max(OFFSET)) ** 2
    weights /= weights.sum()
    panel = np.zeros((len(TIME), len(P)))
    for i, p in enumerate(P):
        for j, x in enumerate(OFFSET):
            panel[:, i] += weights[j] * np.interp(
                TIME + p * x, TIME, data[:, j], left=0.0, right=0.0
            )
    return panel


def autocorrelation(trace):
    return np.correlate(trace, trace, mode="full")[len(trace) - 1:]


def prediction_error(trace, gap, n_taps=9, prewhitening=0.01):
    """Subtract a prediction from samples at delays gap, gap+1, …"""
    acf = autocorrelation(trace)
    column = acf[:n_taps].copy()
    column[0] *= 1 + prewhitening  # diagonal loading, not scaling all lags
    taps = solve_toeplitz(column, acf[gap:gap + n_taps])
    delayed_filter = np.r_[np.zeros(gap), taps]
    return trace - np.convolve(trace, delayed_filter)[:len(trace)]


def plot_section(ax, section, coordinates, clip):
    half_bin = (coordinates[1] - coordinates[0]) / 2
    ax.imshow(section, aspect="auto", cmap="gray", vmin=-clip, vmax=clip,
              interpolation="bilinear",
              extent=(coordinates[0] - half_bin, coordinates[-1] + half_bin,
                      TIME[-1] + DT / 2, -DT / 2))
    ax.set(ylim=(1.04, 0.0), xlim=(coordinates[0], coordinates[-1]),
           yticks=np.arange(0.0, 1.01, 0.2))


def plot_acf(ax, trace, color):
    acf = autocorrelation(trace)
    ax.plot(TIME * 1000, acf / acf[0], color=color, lw=1.6)
    ax.axhline(0, color="0.75", lw=0.8, zorder=0)
    ax.set(xlim=(0, 410), ylim=(-0.82, 1.07), xticks=[0, 100, 200, 300, 400],
           xlabel="Lag (ms)")


def main():
    data = make_gather()
    before = slant_stack(data)
    gaps = np.rint(repeat_spacing(P) / DT).astype(int)
    after = np.column_stack([prediction_error(trace, gap)
                             for trace, gap in zip(before.T, gaps)])

    x_example = OFFSET[OFFSET_INDEX]
    p_example = P[P_INDEX]
    spacing = repeat_spacing(p_example)
    t_example = data[:, OFFSET_INDEX]
    p_before, p_after = before[:, P_INDEX], after[:, P_INDEX]

    fig, axs = plt.subplots(2, 3, figsize=(12.2, 7.2),
                            gridspec_kw={"height_ratios": [1.25, 1]},
                            layout="constrained")
    fig.suptitle(r"Attenuating water-layer multiples with $\tau$–$p$ deconvolution",
                 fontsize=16, fontweight="bold")
    gather, taup, filtered = axs[0]
    acf_x, acf_p, example = axs[1]

    # The positive-offset half is shown; the stack used the symmetric gather.
    positive = OFFSET >= 0
    plot_section(gather, data[:, positive], OFFSET[positive] / 1000, 0.6)
    gather.axvline(x_example / 1000, color=OFFSET_COLOR, ls="--", lw=1.4)
    gather.set(title="(a) Input gather", xlabel="Offset (km)", ylabel="Time (s)")

    # Use exactly the same input-derived clip for both tau–p panels.
    clip = np.percentile(np.abs(before), 98.5)
    for ax, panel, title in [(taup, before, r"(b) Slant stack: $\tau$–$p$ input"),
                             (filtered, after, "(c) After predictive deconvolution")]:
        plot_section(ax, panel, P * 1000, clip)
        ax.axvline(p_example * 1000, color=P_COLOR, ls="--", lw=1.4)
        ax.set(title=title, xlabel=r"Ray parameter $p$ (ms/m)",
               ylabel=r"Intercept time $\tau$ (s)")
    filtered.text(0.98, 0.04, "Same gain as (b)", transform=filtered.transAxes,
                  ha="right", color="white", fontsize=9)

    plot_acf(acf_x, t_example, OFFSET_COLOR)
    acf_x.set(title=f"(d) ACF at {x_example:.0f} m: uneven spacing",
              ylabel="Normalized ACF")
    spacings = np.diff(recorded_times(x_example)) * 1000
    acf_x.text(0.97, 0.94, "First three arrival spacings:\n"
               + ", ".join(f"{lag:.0f}" for lag in spacings[:3]) + " ms",
               transform=acf_x.transAxes, ha="right", va="top", fontsize=9)

    plot_acf(acf_p, p_before, P_COLOR)
    acf_p.set_title(f"(e) ACF at {p_example * 1000:.2f} ms/m: regular spacing")
    for order in range(1, 4):
        lag = order * spacing * 1000
        acf_p.axvline(lag, color=P_COLOR, alpha=0.65, ls=":", lw=1.2)
        acf_p.text(lag, 0.96, f"{lag:.0f}", ha="center", va="top", color=P_COLOR,
                   fontsize=9)
    acf_p.text(0.98, 0.77, r"Gap: $\Delta\tau(p) = (2h_w/v_w)\sqrt{1 - (p v_w)^2}$",
               transform=acf_p.transAxes, ha="right", fontsize=10,
               bbox=dict(facecolor="white", edgecolor="none", pad=2))

    # Scale both traces by the input peak so amplitude changes remain visible.
    scale = np.max(np.abs(p_before))
    first_repeat = 2 * spacing * 1000
    example.axvspan(first_repeat - 21, 800, color="0.94", lw=0)
    example.axhline(0, color="0.75", lw=0.8)
    example.plot(TIME * 1000, p_before / scale, color="0.35", ls="--", lw=1.3,
                 label="Before")
    example.plot(TIME * 1000, p_after / scale, color=P_COLOR, lw=1.45, label="After")
    example.text(spacing * 1000, 1.10, "Primary", ha="center", fontsize=9)
    example.text(520, 1.10, "Water-layer multiples", ha="center", fontsize=9)
    example.set(title="(f) Same $p$-trace: before and after", xlim=(40, 800),
                ylim=(-0.87, 1.28), xticks=[100, 300, 500, 700],
                xlabel=r"Intercept time $\tau$ (ms)", ylabel="Relative amplitude")
    example.legend(loc="lower right", ncols=2, frameon=False, fontsize=9)

    path = "figures/term02_lec04/term02_lec04_taup_decon.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"saved {path}")


if __name__ == "__main__":
    main()
