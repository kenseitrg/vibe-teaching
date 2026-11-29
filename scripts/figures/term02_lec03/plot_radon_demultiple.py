"""Show a tapered parabolic Radon mute on a synthetic CMP gather.

Apply NMO to the hyperbolic events, estimate the Radon panel by damped
least squares, and mute positive residual moveout. Map the kept panel back
through inverse Radon and inverse NMO, then inspect input minus output.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline

DT, NT = 0.004, 768  # extra time padding keeps FFT wraparound off the plot
X = np.arange(0.0, 2001.0, 25.0)  # offset (m)
TIME = DT * np.arange(NT)
FREQ = np.fft.rfftfreq(NT, DT)
BAND = (0.0 < FREQ) & (FREQ < 105.0)  # includes the wavelet band after NMO stretch
VNMO = 2300.0
MOVEOUT = np.arange(-70.0, 161.0, 5.0)  # q * X[-1]**2, in ms
DAMPING = 1e-4  # fraction of the largest eigenvalue of LᴴL (noise-free demo)
MUTE_START, MUTE_END = 35.0, 65.0  # ms of positive moveout at the far offset

# (zero-offset time in s, stacking velocity in m/s, amplitude)
PRIMARIES = [(0.70, 2300, 1.0), (1.50, 2500, 0.9), (2.20, 2700, 0.85)]
MULTIPLES = [(2.00, 1900, 0.7), (1.35, 1950, 0.55), (1.00, 2000, 0.4)]


def cosine_ramp(values, start, end):
    """Smoothly increase from 0 at start to 1 at end."""
    u = np.clip((values - start) / (end - start), 0.0, 1.0)
    return 0.5 * (1.0 - np.cos(np.pi * u))


def synthetic_gather(events):
    """Place the wavelets on exact hyperbolas using Fourier time shifts."""
    t = DT * np.arange(-20, 21)
    w2 = (np.pi * 30.0 * t) ** 2
    wavelet = (1.0 - 2.0 * w2) * np.exp(-w2)
    f = FREQ[:, None]
    spectrum = np.fft.rfft(wavelet, n=NT)[:, None] * np.exp(2j * np.pi * f * 20 * DT)
    # Smooth band edges avoid ringing from a sharp spectral cut.
    spectrum *= cosine_ramp(f, 0, 5) * (1.0 - cosine_ramp(f, 80, 100))
    data_f = np.zeros((len(FREQ), len(X)), dtype=complex)
    for t0, velocity, amplitude in events:
        traveltime = np.hypot(t0, X / velocity)
        data_f += amplitude * spectrum * np.exp(-2j * np.pi * f * traveltime)
    return np.fft.irfft(data_f, n=NT, axis=0)


def nmo(data, inverse=False):
    """Resample each trace using the forward or inverse NMO time mapping.

    Cubic interpolation limits the amplitude loss of two resampling passes.
    Samples outside the mapped time range are zero, not extrapolated.
    """
    out = np.zeros_like(data)
    for j, xj in enumerate(X):
        delay = xj / VNMO
        sample = CubicSpline(TIME, data[:, j], extrapolate=False)
        if inverse:
            valid = TIME >= delay
            read_time = np.sqrt(TIME[valid] ** 2 - delay ** 2)
        else:
            read_time = np.hypot(TIME, delay)
            valid = read_time <= TIME[-1]
            read_time = read_time[valid]
        out[valid, j] = sample(read_time)
    return out


def radon_fit(data):
    """Estimate m for each frequency using (LᴴL + λ²I)m = Lᴴd."""
    delay = (X[:, None] / X[-1]) ** 2 * MOVEOUT[None, :] * 1e-3
    operator = np.exp(-2j * np.pi * FREQ[BAND, None, None] * delay)
    adjoint = operator.conj().swapaxes(1, 2)
    gram = adjoint @ operator
    damping = DAMPING * np.linalg.eigvalsh(gram)[:, -1, None, None]
    data_f = np.fft.rfft(data, axis=0)[BAND]
    model = np.linalg.solve(gram + damping * np.eye(len(MOVEOUT)),
                            adjoint @ data_f[..., None])
    return operator, model[..., 0]


def to_time(spectra):
    """Restore omitted frequencies as zeros before the inverse FFT."""
    full = np.zeros((len(FREQ), spectra.shape[1]), dtype=complex)
    full[BAND] = spectra
    return np.fft.irfft(full, n=NT, axis=0)


def synthesize(operator, model):
    """Map a Radon model to offset traces in the NMO-corrected domain."""
    return to_time((operator @ model[..., None])[..., 0])


def relative_rms(error, reference):
    return np.linalg.norm(error) / np.linalg.norm(reference)


def plot_section(ax, section, coordinates, clip):
    """Place data samples at pixel centers, with time increasing downwards."""
    half_step = (coordinates[1] - coordinates[0]) / 2
    ax.imshow(section, aspect="auto", cmap="gray", interpolation="bilinear",
              vmin=-clip, vmax=clip,
              extent=(coordinates[0] - half_step, coordinates[-1] + half_step,
                      (NT - 0.5) * DT, -DT / 2))
    ax.set_ylim(2.48, 0.48)
    ax.tick_params(labelsize=10)


def main():
    primary = synthetic_gather(PRIMARIES)
    multiples = synthetic_gather(MULTIPLES)
    data = primary + multiples
    corrected = nmo(data)
    operator, model = radon_fit(corrected)
    unmuted = synthesize(operator, model)

    # Undercorrected multiples have positive residual moveout here. Keep all
    # negative curvatures rather than cutting through overcorrected primaries.
    keep = 1.0 - cosine_ramp(MOVEOUT, MUTE_START, MUTE_END)
    output = nmo(synthesize(operator, model * keep), inverse=True)
    removed = data - output

    # Separate numerical round-trip error from the error after separation.
    print(f"Unmuted Radon data-fit residual: {relative_rms(unmuted - corrected, corrected):.2%}")
    print(f"Unmuted NMO + Radon round-trip error: "
          f"{relative_rms(nmo(unmuted, inverse=True) - data, data):.2%}")
    print(f"Output error relative to known primary RMS: {relative_rms(output - primary, primary):.2%}")

    fig, axes = plt.subplots(1, 5, figsize=(12, 5.4), sharey=True)
    fig.subplots_adjust(left=0.065, right=0.98, bottom=0.19, top=0.79, wspace=0.22)
    fig.suptitle("Parabolic Radon demultiple", fontsize=18, fontweight="bold", y=0.965)

    clip = np.percentile(np.abs(data), 99.5)
    for i, section in [(0, data), (1, corrected), (3, output), (4, removed)]:
        plot_section(axes[i], section, X / 1000, clip)
        axes[i].set(xlim=(0, 2), xticks=[0, 1, 2], xlabel="Offset (km)")

    radon = to_time(model)
    ax = axes[2]
    plot_section(ax, radon, MOVEOUT, np.percentile(np.abs(radon), 99))
    ax.set(xlim=(MOVEOUT[0], MOVEOUT[-1]), xticks=[-60, 0, 60, 120],
           xlabel="Far-offset moveout (ms)")
    ax.axvspan(MUTE_START, MUTE_END, color="#E69F00", alpha=0.24, lw=0)
    ax.axvspan(MUTE_END, MOVEOUT[-1], color="#E69F00", alpha=0.08, lw=0)
    for edge in (MUTE_START, MUTE_END):
        ax.axvline(edge, color="#E69F00", ls="--", lw=1.2)
    for label, moveout in [("Keep", -18), ("Mute", 112)]:
        ax.text(moveout, 0.58, label, ha="center", va="center", fontsize=10,
                bbox=dict(facecolor="white", edgecolor="none", pad=2))

    titles = ["1. Input CMP\nPrimaries + multiples", "2. After NMO\n2300 m/s",
              "3. LS Radon\n$\\tau$–$q$ panel + mute", "4. Estimated primaries\nUndo Radon and NMO",
              "5. Removed signal\nInput − output"]
    for ax, title in zip(axes, titles):
        ax.set_title(title, fontsize=11, pad=8)
    axes[0].set(ylabel="Time (s)", yticks=[0.5, 1.0, 1.5, 2.0, 2.4])
    fig.text(0.5, 0.064,
             f"Orange band: mute tapers from {MUTE_START:.0f} to {MUTE_END:.0f} ms at 2 km. "
             "All four offset gathers use the same display gain.",
             ha="center", fontsize=10)

    path = "figures/term02_lec03/term02_lec03_radon_demultiple.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"saved {path}")


if __name__ == "__main__":
    main()
