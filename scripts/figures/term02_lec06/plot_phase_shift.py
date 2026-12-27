"""Split one Fourier depth continuation into advance and focusing terms."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


C = 1000.0  # m/s, half the physical velocity
DEPTH = 400.0  # m, point at x = 0
DX, DT = 4.0, 0.002  # m, s
NX, NT = 2048, 2048  # padded periodic FFT grid, much larger than the plot
F_PEAK = 24.0  # Hz, peak of the Ricker spectrum before tapers


def rising_cosine(value, start, end):
    fraction = np.clip((value - start) / (end - start), 0, 1)
    return .5 * (1 - np.cos(np.pi * fraction))


def diffraction_panels():
    """Model a surface diffraction and return the four x-t windows."""
    x = DX * (np.arange(NX) - NX // 2)
    t = DT * (np.arange(NT) - NT // 2)
    kx = np.fft.fftfreq(NX, DX)[None, :]
    f = np.fft.fftfreq(NT, DT)[:, None]
    af = abs(f)
    k = af / C
    sin_dip = np.divide(abs(kx), k, out=np.full((NT, NX), np.inf), where=k > 0)

    # Smooth frequency and dip tapers limit bandwidth and exclude evanescence
    # and near-grazing waves. With the 0.95 dip cutoff, the largest group
    # delay is about 1.28 s and lateral travel about 1.22 km, well inside the
    # centered FFT box (±2.048 s, ±4.096 km). No event wraps into the display.
    band = rising_cosine(af, 8, 15) * (1 - rising_cosine(af, 45, 60))
    dip = 1 - rising_cosine(sin_dip, .75, .95)
    ricker = (af / F_PEAK)**2 * np.exp(-(af / F_PEAK)**2)
    point = ricker * band * dip  # spectrum of a band-limited point at x=t=0

    # np.fft.ifft2 uses exp(+2πi[f t + kx x]). Signed kz pairs positive and
    # negative frequencies so the result is real. Nonpropagating bins are zero.
    kz = np.sign(f) * np.sqrt(np.maximum(k**2 - kx**2, 0))
    advance = 2 * np.pi * DEPTH * (f / C)
    focus = 2 * np.pi * DEPTH * (kz - f / C)
    recorded = point * np.exp(-1j * (advance + focus))  # model upward to z=0

    x_view = np.flatnonzero(abs(x) <= 800)
    t_view = np.flatnonzero((t >= -.150) & (t <= .950))
    panels = []
    for phase in (0, advance, focus, advance + focus):
        wave = np.fft.fftshift(np.fft.ifft2(recorded * np.exp(1j * phase)).real)
        panels.append(wave[np.ix_(t_view, x_view)])
    return x[x_view], t[t_view], panels


def main():
    x, t, panels = diffraction_panels()
    ink = "#172b3a"
    plt.rcParams.update({"font.size": 13, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": ink, "ytick.color": ink})
    fig, axes = plt.subplots(2, 2, sharex=True, sharey=True, figsize=(10, 7.7))
    fig.subplots_adjust(left=.115, right=.97, top=.795, bottom=.19, hspace=.31, wspace=.12)
    fig.text(.115, .95, "Phase shift: advance and focus", fontsize=22, weight="bold")
    fig.text(.115, .893, r"Continue 400 m down at $c=v/2=1{,}000$ m/s. "
                         "Only the full step focuses at time zero.", fontsize=14)

    clip = .18 * np.max(abs(panels[-1]))  # same signed display scale in all panels
    extent = (x[0] - DX/2, x[-1] + DX/2, 1000*(t[-1] + DT/2), 1000*(t[0] - DT/2))
    titles = ("A   Recorded diffraction", "B   Advance only (−400 ms)",
              "C   Focusing only", "D   Advance + focusing")
    for ax, title, panel in zip(axes.flat, titles, panels):
        ax.imshow(panel, extent=extent, cmap="RdBu_r", vmin=-clip, vmax=clip,
                  aspect="auto", interpolation="bilinear", origin="upper")
        ax.axhline(0, color="#526e7f", ls=(0, (3, 3)), lw=1.0, alpha=.85)
        ax.set_title(title, loc="left", weight="bold", pad=9)
        ax.set(xlim=(-800, 800), ylim=(950, -150),
               xticks=[-600, -300, 0, 300, 600], yticks=[-100, 0, 200, 400, 600, 800])
        for spine in ax.spines.values():
            spine.set_color("#9baeb9")
    for ax in axes[:, 0]:
        ax.set_ylabel("Time $t$ (ms)")
    for ax in axes[1]:
        ax.set_xlabel("Horizontal position $x$ (m)")
    fig.text(.115, .049, "Advance shifts every trace equally. Focusing changes phase with dip,\n"
                        "collapsing the flanks without the uniform time shift.", fontsize=13)

    output = Path(__file__).resolve().parents[3] / "figures/term02_lec06/term02_lec06_phase_shift.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
