"""Two demultiple stages on a zero-offset synthetic, plus the field workflow.

Build the trace from a 1D free-surface feedback model. Suppress the water
reverberations with predictive deconvolution, then predict and adaptively
subtract the isolated first-order deep multiple. The other field steps
are shown for context, not applied to the synthetic.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import solve_toeplitz

DT = 0.004                              # sample interval (s)
DISPLAY_END = 2.32
T = np.arange(0, 2.44, DT)               # keep the modelling edge off the plot
H, VW = 51, 1500                         # water depth (m), velocity (m/s)
WATER_PERIOD = 2 * H / VW                # 68 ms, exactly 17 samples
REFLECTORS = [(WATER_PERIOD, 0.56), (1.024, 0.44), (1.480, -0.30)]
MULTIPLE_TIME = 2 * REFLECTORS[1][0]      # two trips to the first deep reflector


def synthetic_trace():
    """Return recorded data, known primaries, and the source wavelet."""
    primaries = np.zeros_like(T)
    for time, amplitude in REFLECTORS:
        primaries[round(time / DT)] = amplitude

    # x = x0 - x0*x for free-surface coefficient -1, before adding the wavelet.
    # Each bounce adds at least one water period, so the series ends at the
    # record length. This generates both seabed-only and mixed reverberations.
    response = primaries.copy()
    order = primaries.copy()
    for _ in range(len(T) // round(WATER_PERIOD / DT)):
        order = -np.convolve(primaries, order)[:len(T)]
        response += order

    tw = np.arange(-16, 17) * DT
    b = (np.pi * 24 * tw) ** 2
    wavelet = (1 - 2 * b) * np.exp(-b)
    return (np.convolve(response, wavelet, mode="same"),
            np.convolve(primaries, wavelet, mode="same"), wavelet)


def predictive_decon(trace, gap, taps=30, damping=0.01):
    """Fit a predictor to the data, then subtract its delayed prediction."""
    ac = np.correlate(trace, trace, mode="full")[len(trace) - 1:]
    column = ac[:taps].copy()
    column[0] *= 1 + damping
    weights = solve_toeplitz(column, ac[gap:gap + taps])
    delayed = np.r_[np.zeros(gap), weights]
    return trace - np.convolve(trace, delayed)[:len(trace)]


def cosine_ramp(x, start, end):
    """Rise smoothly from zero at start to one at end."""
    u = np.clip((x - start) / (end - start), 0, 1)
    return (1 - np.cos(np.pi * u)) / 2


def predict_surface_multiple(trace, wavelet):
    """Apply the 1D SRME first-order predictor with known source wavelet."""
    # Blank the early seabed package in the prediction input only. This keeps
    # SRME focused on the deeper events, not on re-predicting the water layer.
    muted = trace * cosine_ramp(T, 0.70, 0.85)

    # Pad for linear convolution; otherwise late events wrap to early times.
    # Move the wavelet centre to lag zero before taking its FFT.
    nfft = 4 * len(trace)
    w0 = np.roll(np.pad(wavelet, (0, nfft - len(wavelet))), -(len(wavelet) // 2))
    w = np.fft.rfft(w0)
    x = np.fft.rfft(muted, n=nfft)
    inverse = np.conj(w) / (np.abs(w) ** 2 + 1e-3 * np.max(np.abs(w)) ** 2)
    return np.fft.irfft(-inverse * x * x, n=nfft)[:len(trace)]


def subtract_matched(trace, prediction):
    """Fit a short, damped matching filter in the isolated late window."""
    # The window is chosen around the modeled arrival, not from the truth trace.
    peak = T[np.argmax(np.abs(prediction))]
    gate = cosine_ramp(T, peak - 0.10, peak - 0.04)
    gate *= 1 - cosine_ramp(T, peak + 0.16, peak + 0.24)
    padded = np.pad(prediction, 1)
    model = np.column_stack([padded[i:i + len(T)] for i in range(3)])
    weighted = np.sqrt(gate)[:, None] * model
    gram = weighted.T @ weighted
    damping = 0.02 * np.trace(gram) / len(gram)
    weights = np.linalg.solve(gram + damping * np.eye(3), model.T @ (gate * trace))
    removed = gate * (model @ weights)
    return trace - removed, gate


INK = "#253247"
BLUE = "#0072B2"
ORANGE = "#9B4900"
MUTED = "#48566A"


def draw_workflow(ax):
    """Evenly spaced, aligned field stages; highlight the two demonstrated."""
    stages = ["Clean traces,\nwavelet decon\n& deghosting", "F–K filter\npost-critical\nevents",
              "Predictive decon\nin τ–p", "Interpolate shots\n& reconstruct\nnear offsets",
              "SRME & adaptive\nsubtraction", "Radon for\nresiduals"]
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    ax.text(0, 1, "Field workflow (after EET 06)", va="top", fontsize=11,
            color=INK, fontweight="bold")
    ax.text(1, 1, "Blue boxes: stages illustrated above", ha="right", va="top",
            fontsize=9, color=MUTED)
    width, bottom, height = 0.148, 0.04, 0.63
    lefts = np.linspace(0, 1 - width, len(stages))
    mid = bottom + height / 2
    for i, (left, label) in enumerate(zip(lefts, stages)):
        active = i in (2, 4)
        face, edge = ("#E8F4FA", BLUE) if active else ("#F4F6F8", "#CDD3DB")
        ax.add_patch(plt.Rectangle((left, bottom), width, height, fc=face, ec=edge,
                                   linewidth=1, clip_on=False))
        ax.text(left + width / 2, mid, label, ha="center", va="center",
                fontsize=10, linespacing=1.1, color=INK)
        if i < len(stages) - 1:
            ax.annotate("", xy=(lefts[i + 1], mid), xytext=(left + width, mid),
                        arrowprops=dict(arrowstyle="->", lw=1, color=MUTED,
                                        shrinkA=2, shrinkB=2))


def make_figure():
    data, truth, wavelet = synthetic_trace()
    after_decon = predictive_decon(data, round(WATER_PERIOD / DT))
    prediction = predict_surface_multiple(after_decon, wavelet)
    final, gate = subtract_matched(after_decon, prediction)

    scale = np.max(np.abs(data))
    fig = plt.figure(figsize=(11, 7), dpi=150, facecolor="white")
    gs = fig.add_gridspec(3, 1, left=0.095, right=0.97, bottom=0.265, top=0.79,
                          hspace=0.49)
    axes = gs.subplots(sharex=True, sharey=True)
    stages = [(data, "Input"), (after_decon, "After predictive decon"),
              (final, "After matched SRME subtraction")]
    shown = T <= DISPLAY_END
    fig.text(0.095, 0.949, "Shallow water: two multiple families, two tools",
             fontsize=18, fontweight="bold", color=INK)
    fig.text(0.095, 0.906, f"One zero-offset synthetic trace  •  {H} m water depth"
             f"  •  {WATER_PERIOD * 1000:.0f} ms water-layer prediction gap",
             fontsize=11, color=MUTED)
    for ax, (trace, title) in zip(axes, stages):
        error = np.linalg.norm((trace - truth)[shown]) / np.linalg.norm(truth[shown])
        ax.set_title(title, loc="left", color=INK, fontsize=11, fontweight="bold", pad=6)
        ax.set_title(f"RMS error vs. primaries: {error:.0%}", loc="right", color=MUTED,
                     fontsize=9, pad=6)
        ax.axvspan(0.10, 0.46, color="#E8F4FA", zorder=0)
        ax.axvspan(T[gate > 0][0], T[gate > 0][-1], color="#FFF0DF", zorder=0)
        ax.axhline(0, color="#BEC6D1", lw=0.7)
        ax.plot(T, trace / scale, lw=1.35, color=INK, label="Stage output")
        ax.plot(T, truth / scale, lw=1.05, ls=(0, (3, 2)), color=BLUE,
                label="Known primaries")
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#CDD3DB")
        ax.tick_params(colors=MUTED, labelsize=9, length=3)
        ax.set(ylim=(-1.16, 1.16), yticks=[-1, 0, 1], xlim=(0, DISPLAY_END))
        print(f"{title}: RMS error vs. primaries {error:.1%}")

    for x, label, color in [(0.28, "Early water reverberation", BLUE),
                            (MULTIPLE_TIME + 0.07, f"Deep multiple · {MULTIPLE_TIME:.2f} s", ORANGE)]:
        axes[0].text(x, 1.13, label, color=color, fontsize=8.5, ha="center", va="top")
    axes[-1].set_xticks(np.arange(0, 2.21, 0.2))
    axes[-1].set_xlabel("Two-way time (s)", color=MUTED, fontsize=10)
    fig.text(0.043, 0.525, "Amplitude (same scale)", ha="center", va="center",
             rotation=90, fontsize=10, color=MUTED)
    axes[0].legend(loc="lower center", bbox_to_anchor=(0.5, 1.27), ncol=2,
                   frameon=False, fontsize=9, labelcolor=MUTED)

    workflow = fig.add_axes([0.095, 0.048, 0.875, 0.115])
    draw_workflow(workflow)
    path = "figures/term02_lec04/term02_lec04_shallow_water_strategy.png"
    fig.savefig(path)
    plt.close(fig)
    print(f"saved {path}")


if __name__ == "__main__":
    make_figure()
