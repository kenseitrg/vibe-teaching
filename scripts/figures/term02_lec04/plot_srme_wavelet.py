"""SRME wavelet bookkeeping for one first-order surface multiple.

Use two copies of the same primary p0 = x0 * s, not the full data p, to
isolate the first-order term. A primary at t0 with coefficient R produces
one multiple at 2*t0 with coefficient -R**2 (free-surface coefficient -1).
At that arrival the three pulses are -R**2 times s, s*s, and the effective
wavelet -a*s*s, respectively. The surface operator a includes the minus
sign; the corrected prediction is a*p0*p0, not -a*p0*p0.
"""

import numpy as np
import matplotlib.pyplot as plt

DT = 0.004                          # s
T0, R = 0.400, 0.35                 # primary time (s), reflection coefficient
F_DOM = 26                          # Hz
NFFT = 2049                         # odd grid: t=0 is the centre sample
REG_FRACTION = 0.001                # fraction of peak |S|^2


def to_spectrum(pulse):
    """Move the zero-lag sample to index zero before the FFT."""
    return np.fft.rfft(np.fft.ifftshift(pulse))


def to_centered_pulse(spectrum):
    """Return negative lags on the left and positive lags on the right."""
    return np.fft.fftshift(np.fft.irfft(spectrum, n=NFFT))


def wavelet_terms():
    lag = (np.arange(NFFT) - NFFT // 2) * DT
    u = np.pi * F_DOM * lag
    s = (1 - 2 * u**2) * np.exp(-u**2)
    s /= np.abs(to_spectrum(s)).max()  # use one source normalization throughout
    S = to_spectrum(s)

    # Stabilize the negative inverse where the source spectrum is weak.
    reg = REG_FRACTION * np.abs(S).max()**2
    A = -np.conj(S) / (np.abs(S)**2 + reg)
    # The grid is much longer than either pulse, so S*S gives the padded
    # linear self-convolution. Use the SAME A in the operator and prediction.
    S_squared = S * S
    S_corrected = -A * S_squared       # effective wavelet; sign applied below
    return lag, (s, to_centered_pulse(S_squared), to_centered_pulse(A)), (
        S, S_squared, S_corrected
    )


def main():
    lag, top_pulses, spectra = wavelet_terms()
    freq = np.fft.rfftfreq(NFFT, DT)
    # One spike convolved with itself: move all three pulses to 2*t0.
    time = 2 * T0 + lag
    traces = [-R**2 * to_centered_pulse(spec) for spec in spectra]
    true, naive, corrected = traces
    for name, trace in [("Uncorrected", naive), ("Corrected", corrected)]:
        error = np.linalg.norm(trace - true) / np.linalg.norm(true)
        print(f"{name} relative trace error (no amplitude matching): {error:.1%}")

    colors = ("#222222", "#D55E00", "#0072B2")
    fig, axes = plt.subplots(3, 3, figsize=(11, 7.5))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.13, top=0.82,
                        wspace=0.30, hspace=0.78)
    fig.suptitle("SRME wavelet bookkeeping: one surface bounce, one source wavelet",
                 fontsize=15, y=0.975)
    fig.text(0.5, 0.915,
             r"Isolate first order using two primary legs $p_0=x_0*s$: "
             r"$t_0=0.40$ s, $R=0.35$, and $r_0=-1$.", ha="center")

    # Top: the input wavelet, its self-convolution, and the signed inverse.
    titles = (r"Source wavelet $s$", r"Two wavelets: $s*s$",
              r"Surface operator $a\approx -[s]^{-1}$")
    for ax, pulse, color, title in zip(axes[0], top_pulses, colors, titles):
        ax.plot(lag * 1000, pulse, color=color, lw=1.6)
        ax.set(xlim=(-120, 120), xlabel="Lag (ms)", title=title)
        ax.set_xticks([-100, -50, 0, 50, 100])
    axes[0, 0].set_ylabel("Amplitude")

    # Middle: no independent rescaling; all three traces use the same axes.
    titles = (r"True: $-x_0*x_0*s$", r"Uncorrected: $-p_0*p_0$",
              r"Corrected: $a*p_0*p_0$")
    amp_limit = 1.1 * np.max(np.abs(traces))
    for j, (ax, trace, color, title) in enumerate(zip(axes[1], traces, colors, titles)):
        ax.axvline(2 * T0, color="0.85", lw=0.8)
        ax.plot(time, trace, color=color, lw=1.7)
        if j:
            ax.plot(time, true, color="0.35", lw=1.1, ls="--")
        ax.set(xlim=(0.74, 0.86), ylim=(-amp_limit, amp_limit),
               xlabel="Time (s)", title=title)
        ax.set_xticks([0.75, 0.80, 0.85])
    axes[1, 0].set_ylabel("Trace amplitude")

    # Bottom: the single arrival contributes only a time shift and R**2,
    # so the wavelet spectra are also the trace spectra divided by R**2.
    titles = (r"One wavelet: $|S|$", r"Squared magnitude: $|S|^2$",
              r"Near match: $|A|\,|S|^2$")
    for j, (ax, spec, color, title) in enumerate(zip(axes[2], spectra, colors, titles)):
        ax.plot(freq, np.abs(spec), color=color, lw=1.8)
        if j:
            ax.plot(freq, np.abs(spectra[0]), color="0.35", lw=1.1, ls="--")
        ax.set(xlim=(0, 80), ylim=(0, 1.08), xlabel="Frequency (Hz)", title=title)
    axes[2, 0].set_ylabel("Wavelet spectrum")

    fig.text(0.5, 0.015,
             "Dashed: true multiple (middle) and its wavelet spectrum (bottom). "
             r"Source scaling: $\max |S|=1$." "\n"
             r"Here $A=-\overline{S}/(|S|^2+0.001)$: it removes one wavelet "
             "where the source is strong, but does not recover spectral zeros.",
             ha="center", va="bottom", fontsize=10)
    path = "figures/term02_lec04/term02_lec04_srme_wavelet.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
