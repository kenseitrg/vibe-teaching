"""Show two 1D SRME passes as input minus predicted multiples equals result.

Both passes subtract from the original trace. Only the primary estimate
used to predict the multiples changes between passes.
"""

import matplotlib.pyplot as plt
import numpy as np

DT, TMAX = 0.004, 2.6
# A slightly stronger shallow reflector makes the second repeat visible.
REFL = [(0.36, 0.30), (0.95, 0.08), (1.55, 0.05), (2.05, 0.04)]
OUTPUT = "figures/term02_lec04/term02_lec04_srme_iterations.png"


def ricker(f_dom, n, dt):
    t = (np.arange(n) - (n - 1) / 2) * dt
    q = (np.pi * f_dom * t) ** 2
    return (1 - 2 * q) * np.exp(-q)


def make_traces(nt):
    """Return the data, the true primaries, and each prediction and result."""
    # Pad beyond the displayed window so late reverberations decay before
    # they can wrap around in the FFT convolutions.
    nfft = 4 * nt
    x0 = np.zeros(nfft)
    for t0, reflectivity in REFL:
        x0[round(t0 / DT)] += reflectivity

    # Source signature, centred on zero lag for FFT convolution.
    wavelet = ricker(26, 61, DT)
    s = np.zeros(nfft)
    lag = np.arange(len(wavelet)) - len(wavelet) // 2
    s[lag % nfft] = wavelet
    S = np.fft.rfft(s)
    smax = np.abs(S).max()
    A = -S.conj() / (np.abs(S) ** 2 + 1e-3 * smax**2)
    A *= np.clip(np.abs(S) / (0.1 * smax), 0, 1)

    # Feedback series: X = X0 / (1 + X0) includes all surface multiples.
    X0 = np.fft.rfft(x0)
    P = S * X0 / (1 + X0)
    p = np.fft.irfft(P, n=nfft)
    p0_true = np.fft.irfft(S * X0, n=nfft)

    estimate = p.copy()
    passes = []
    for _ in range(5):
        prediction = np.fft.irfft(A * np.fft.rfft(estimate) * P, n=nfft)
        estimate = p - prediction
        passes.append((prediction[:nt], estimate[:nt]))
    return p[:nt], p0_true[:nt], passes


def draw_trace(ax, trace, time, scale, color, repeats):
    """Use the same time and signed amplitude scales in every panel."""
    for arrival in repeats:
        ax.axhline(arrival, color="#AB7936", linestyle="--", lw=0.9, alpha=0.7)
    ax.axvline(0, color="0.85", lw=0.8)
    ax.plot(trace / scale, time, color=color, lw=1.2)
    ax.set(xlim=(-1.1, 1.1), ylim=(TMAX, 0), xticks=[-1, 0, 1],
           yticks=[0, *repeats, 1.5, 2, 2.5],
           yticklabels=["0", *(f"{arrival:.2f}" for arrival in repeats), "1.5", "2", "2.5"])
    ax.tick_params(labelsize=9, length=3)
    for spine in ax.spines.values():
        spine.set_color("0.72")


def main():
    t = np.arange(round(TMAX / DT)) * DT
    p, p0_true, passes = make_traces(len(t))
    estimates = [p, *(estimate for _, estimate in passes)]
    errors = [np.linalg.norm(estimate - p0_true) / np.linalg.norm(p0_true)
              for estimate in estimates]
    print("Relative error vs true primaries:", ", ".join(f"{err:.1%}" for err in errors))

    scale = np.abs(p0_true).max()
    water_bottom = round(REFL[0][0] / DT) * DT
    repeats = [2 * water_bottom, 3 * water_bottom]
    fig, axes = plt.subplots(2, 3, figsize=(10, 6), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.10, right=0.98, top=0.78, bottom=0.18,
                        wspace=0.25, hspace=0.55)
    fig.suptitle("Iterative SRME: predict, then subtract", y=0.982, fontsize=17,
                 fontweight="bold")
    fig.text(0.5, 0.920, "The recorded trace stays fixed; the multiple prediction is updated.",
             ha="center", fontsize=11)

    colors = ("#222222", "#D55E00", "#0072B2")
    for row, ((prediction, estimate), row_axes) in enumerate(zip(passes[:2], axes), start=1):
        seed = "p" if row == 1 else r"p_0^{(1)}"
        result = rf"p_0^{{({row})}}"
        labels = ("Recorded input", "Predicted multiples", "Subtraction result")
        equations = ("$p$", rf"$m^{{({row})}} = a * {seed} * p$",
                     rf"${result} = p - m^{{({row})}}$")
        for ax, trace, label, equation, color in zip(row_axes, (p, prediction, estimate),
                                                    labels, equations, colors):
            draw_trace(ax, trace, t, scale, color, repeats)
            box = ax.get_position()
            center = (box.x0 + box.x1) / 2
            fig.text(center, box.y1 + 0.054, label, ha="center", color=color, fontsize=11)
            fig.text(center, box.y1 + 0.012, equation, ha="center", color=color, fontsize=11)
        row_axes[0].set_ylabel("Two-way time (s)", fontsize=10)
        left, middle, right = (ax.get_position() for ax in row_axes)
        for x, sign in [((left.x1 + middle.x0) / 2, "−"), ((middle.x1 + right.x0) / 2, "=")]:
            fig.text(x, (middle.y0 + middle.y1) / 2, sign, ha="center", va="center",
                     fontsize=20, color="0.35")
        description = "start with the recorded trace" if row == 1 else "use the pass 1 result to predict"
        fig.text(left.x0, left.y1 + 0.097, f"Pass {row}  /  {description}",
                 fontsize=11, fontweight="bold", color="0.20")

    fig.text(0.54, 0.105, "Normalized amplitude (same scale in all panels)",
             ha="center", fontsize=10)
    fig.text(0.10, 0.060, "Dashed guides: first and second water-bottom multiples.",
             fontsize=10, color="#805B2A")
    trend = " → ".join(f"{err:.1%}" for err in errors)
    fig.text(0.10, 0.026, f"Error vs. true primaries (input → pass 5):  {trend}",
             fontsize=10, color="0.25")
    fig.savefig(OUTPUT, dpi=150)
    plt.close(fig)
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    main()
