"""Show how two SRME corrections remove successive orders of surface multiples.

In this zero-offset example, x = x0 - x0*x0 + x0*x0*x0 - ... is the
recorded impulse response. The removal series x + x*x + x*x*x + ...
uses only x. A centered wavelet is added *after* the spike-domain
calculations, for display only.
"""

import numpy as np
import matplotlib.pyplot as plt

DT, TMAX = 0.002, 2.50
REFLECTORS = [(0.40, 0.35), (1.05, 0.20), (1.80, 0.15)]  # (time [s], amplitude)

# An odd-length, zero-phase Ricker wavelet peaks at the center sample.
wavelet_time = np.arange(-44, 45) * DT
phase = (np.pi * 28 * wavelet_time) ** 2
wavelet = (1 - 2 * phase) * np.exp(-phase)
# Pad past the plot so later events can still contribute their early sidelobes.
nt = int(round(TMAX / DT)) + 1
t = np.arange(nt) * DT
n = nt + len(wavelet) // 2


def conv(a, b):
    """Linear convolution of causal impulse responses, cropped to the record."""
    return np.convolve(a, b)[:n]


def display_trace(spikes):
    """Apply one wavelet without delay or panel-by-panel amplitude scaling."""
    return np.convolve(spikes, wavelet, mode="same")[:nt]


x0 = np.zeros(n)
for time, amplitude in REFLECTORS:
    x0[round(time / DT)] = amplitude

# Synthesize x, including every feedback order that arrives in the record.
# Each extra leg adds at least the time of the shallowest primary.
first_sample = np.flatnonzero(x0)[0]
x = x0.copy()
power = x0
for legs in range(2, (n - 1) // first_sample + 1):
    power = conv(power, x0)
    x += (-1) ** (legs - 1) * power

# Corrections are made from x alone, not from the known synthetic x0.
correction1 = conv(x, x)
correction2 = conv(correction1, x)
after1 = x + correction1
after2 = after1 + correction2


def relative_error(trace):
    """Residual norm relative to the known primaries, in the plotted window."""
    return np.linalg.norm((trace - x0)[:nt]) / np.linalg.norm(x0[:nt])


errors = [relative_error(trace) for trace in (x, after1, after2)]
print("Relative residual norm (input / after 1 / after 2):",
      " / ".join(f"{err:.1%}" for err in errors))

fig, axes = plt.subplots(1, 4, figsize=(12.5, 6.5), sharex=True, sharey=True)
fig.subplots_adjust(left=0.08, right=0.98, bottom=0.17, top=0.79, wspace=0.10)
fig.suptitle("1D SRME: adding corrections cancels surface multiples", fontsize=17, y=0.98)
fig.text(0.5, 0.91,
         "First-order examples disappear in panel 3; the second-order example disappears in panel 4.",
         ha="center", fontsize=11, color="0.25")

# Label selected multiples in the input at their actual event times.
t1, t2, _ = (time for time, _ in REFLECTORS)
examples = [
    (2 * t1, "1st order\n0.40 + 0.40 s"),
    (3 * t1, "2nd order\n3 × 0.40 s"),
    (t1 + t2, "Peg-leg (1st)\n0.40 + 1.05 s"),
]
multiple_color = "#a94a00"
panels = [
    (x, "1  Recorded input\n$x$", "0.15"),
    (correction1, "2  First correction\n$x*x$", multiple_color),
    (after1, "3  After first addition\n$x + x*x$", "#0069a6"),
    (after2, "4  Recovered trace\n$x + x*x + x*x*x$", "#0069a6"),
]
for ax, (spikes, title, color) in zip(axes, panels):
    ax.axvline(0, color="0.76", lw=0.75)
    for time, _ in REFLECTORS:
        ax.axhline(time, color="0.83", lw=0.85)
    for time, _ in examples:
        ax.axhline(time, color=multiple_color, lw=0.85, ls=":", alpha=0.65)
    trace = display_trace(spikes)
    ax.fill_betweenx(t, 0, trace, where=trace >= 0, interpolate=True, color=color, alpha=0.23)
    ax.plot(trace, t, color=color, lw=1.45)
    ax.set_title(title, fontsize=12, pad=10)
    ax.set_xticks([-0.2, 0, 0.2, 0.4])
    ax.set_xlim(-0.23, 0.41)
    ax.tick_params(labelsize=9)

axes[0].set_ylabel("Two-way time (s)", fontsize=11)
axes[0].set_yticks(np.arange(0, TMAX + 0.01, 0.5))
axes[0].set_ylim(TMAX, 0)
for time, label in examples:
    axes[0].text(0.62, time, label, transform=axes[0].get_yaxis_transform(),
                 ha="left", va="center", fontsize=9, color=multiple_color,
                 bbox=dict(fc="white", ec="none", pad=1.2))

# Overlay the known primary trace only near its events, not along the baseline.
reference = display_trace(x0)
axes[-1].plot(np.where(np.abs(reference) >= 0.002, reference, np.nan), t,
              color="#007358", lw=1.5, ls="--", label="True primaries", zorder=4)
axes[-1].legend(loc="upper right", fontsize=9)

fig.supxlabel("Amplitude (shared scale)", fontsize=11, y=0.11)
fig.text(0.5, 0.063,
         f"Relative residual vs. true primaries: {errors[0]:.0%} (input) → "
         f"{errors[1]:.0%} (first addition) → {errors[2]:.0%} (second addition)",
         ha="center", fontsize=11)
fig.text(0.5, 0.027,
         "Corrections are computed on spikes; one centered wavelet is applied to each trace for display.",
         ha="center", fontsize=10, color="0.35")
fig.savefig("figures/term02_lec04/term02_lec04_srme_1d_series.png", dpi=150)
