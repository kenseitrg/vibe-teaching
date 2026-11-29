"""Compare the gain-matched adjoint and damped LS estimates of a Radon panel.

Read down each column: the τ–q panel, then the input minus its reconstruction
using all curvatures. The adjoint uses one fitted scalar gain so its residual
shows what gain alone cannot fix. The orange line is a guide, not a mute.
"""

import matplotlib.pyplot as plt
import numpy as np

DT, NT = 0.004, 600
X = np.arange(0.0, 3001.0, 50.0)  # offset in m
MOVEOUT = np.arange(-40.0, 301.0, 5.0)  # residual moveout at far offset, ms
FREQ = np.fft.rfftfreq(NT, DT)
BAND = (5.0 <= FREQ) & (FREQ <= 90.0)
DAMPING = 1e-4  # fraction of the largest eigenvalue of LᴴL at each frequency
MUTE_GUIDE = 20.0  # ms at far offset (not applied)
BLUE = "#005A8D"

# (intercept time in s, residual moveout at far offset in ms, amplitude)
PRIMARIES = [(0.55, -10, 1.0), (1.15, -5, 0.9), (1.75, 0, 0.8)]
MULTIPLES = [(0.90, 60, 0.7), (1.60, 105, 0.55)]


def synthetic_spectra(events):
    """Generate Ricker events on exact parabolas without rounding the delays."""
    t = DT * np.arange(-20, 21)
    wt = (np.pi * 30.0 * t) ** 2
    wavelet = (1 - 2 * wt) * np.exp(-wt)
    f = FREQ[BAND, None]
    spectrum = np.fft.rfft(wavelet, n=NT)[BAND, None] * np.exp(2j * np.pi * f * 20 * DT)
    data = np.zeros((len(f), len(X)), dtype=complex)
    for tau, moveout, amplitude in events:
        t = tau + 1e-3 * moveout * (X / X[-1]) ** 2
        data += amplitude * spectrum * np.exp(-2j * np.pi * f * t)
    return data


def to_time(spectra):
    """Pad the omitted frequencies with zeros before the inverse FFT."""
    full = np.zeros((len(FREQ), spectra.shape[1]), dtype=complex)
    full[BAND] = spectra
    return np.fft.irfft(full, n=NT, axis=0)


def radon_operator():
    """L[f, x, q] maps a curvature model to offset traces at each frequency."""
    qx2 = 1e-3 * (X[:, None] / X[-1]) ** 2 * MOVEOUT[None, :]
    return np.exp(-2j * np.pi * FREQ[BAND, None, None] * qx2)


def compare_models(data_f, operator):
    """Return adjoint and damped LS models and their unmuted residual gathers."""
    adjoint = operator.conj().swapaxes(1, 2)
    backprojection = adjoint @ data_f[..., None]
    gram = adjoint @ operator
    damping = DAMPING * np.linalg.eigvalsh(gram)[:, -1, None, None]
    least_squares = np.linalg.solve(gram + damping * np.eye(len(MOVEOUT)), backprojection)

    data = to_time(data_f)
    adjoint_recon = to_time((operator @ backprojection)[..., 0])
    # Fit one scalar in data space, not one gain per trace, event or frequency.
    # This minimizes ||data − gain * adjoint_recon||₂ without changing its shape.
    gain = np.vdot(adjoint_recon, data) / np.vdot(adjoint_recon, adjoint_recon)
    models = [to_time(gain * backprojection[..., 0]), to_time(least_squares[..., 0])]
    residuals = [data - gain * adjoint_recon,
                 data - to_time((operator @ least_squares)[..., 0])]
    print(f"Fitted adjoint gain: {gain:.4g}")
    return models, residuals


def plot_section(ax, section, coordinates, clip, xlabel):
    """Place samples at pixel centers, with time increasing downward."""
    half_step = (coordinates[1] - coordinates[0]) / 2
    ax.imshow(section, cmap="gray", vmin=-clip, vmax=clip, aspect="auto",
              interpolation="nearest",
              extent=(coordinates[0] - half_step, coordinates[-1] + half_step,
                      (NT - 0.5) * DT, -DT / 2))
    ax.set(ylim=(1.94, 0.40), yticks=[0.5, 0.9, 1.3, 1.7], xlabel=xlabel)
    ax.tick_params(labelsize=9)


def main():
    data_f = synthetic_spectra(PRIMARIES + MULTIPLES)
    data = to_time(data_f)
    models, residuals = compare_models(data_f, radon_operator())

    fig, axes = plt.subplots(2, 3, figsize=(12, 7.1))
    fig.subplots_adjust(left=0.074, right=0.972, bottom=0.125, top=0.855,
                        hspace=0.42, wspace=0.29)
    fig.suptitle("Parabolic Radon: least squares fits the input better",
                 fontsize=17, fontweight="bold", y=0.975)
    fig.text(0.5, 0.922, "Same input, same mapping back to offset; only the Radon estimate changes.",
             ha="center", fontsize=11)

    guide, input_ax = axes[:, 0]
    guide.set_axis_off()
    guide.text(0.0, 0.93, "Read down each column", fontsize=12, fontweight="bold",
               va="top", transform=guide.transAxes)
    guide.text(0.0, 0.74, "1. Estimate the τ–q panel.\n"
                          "2. Map the full panel back to offset.\n"
                          "3. Subtract it from the input.",
               fontsize=10.5, linespacing=1.6, va="top", transform=guide.transAxes)
    guide.text(0.0, 0.24, "Orange: example mute boundary.\nNo mute is applied here.",
               color=BLUE, fontsize=11, va="top", transform=guide.transAxes)

    # Contrast is shared within each domain, never adjusted per panel.
    gather_clip = 0.75 * np.abs(data).max()
    visible = MOVEOUT <= 150
    radon_clip = 0.30 * max(np.abs(model[:, visible]).max() for model in models)
    plot_section(input_ax, data, X, gather_clip, "Offset (m)")
    input_ax.set(xlim=(0, X[-1]), xticks=[0, 1000, 2000, 3000], ylabel="Time (s)",
                 title="Input CMP gather (after NMO)")
    for label, (tau, moveout, _) in zip(("M₁", "M₂"), MULTIPLES):
        offset = 2200
        input_ax.annotate(label, xy=(offset, tau + 1e-3 * moveout * (offset / X[-1]) ** 2),
                          xytext=(offset, tau - 0.075), ha="center", va="bottom",
                          color="#00456D", fontsize=11, fontweight="bold",
                          bbox=dict(facecolor="white", edgecolor="none", pad=1.0),
                          arrowprops=dict(arrowstyle="->", color="#00456D"))

    names = ("Adjoint (gain-matched)", "Damped least squares")
    for col, (name, model, residual) in enumerate(zip(names, models, residuals), start=1):
        panel_ax, residual_ax = axes[:, col]
        plot_section(panel_ax, model[:, visible], MOVEOUT[visible], radon_clip,
                     "Far-offset moveout (ms)")
        panel_ax.set_title(name, fontweight="bold")
        panel_ax.set_xticks([-40, 0, 40, 80, 120])
        panel_ax.axvline(MUTE_GUIDE, color="#E69F00", ls="--", lw=1.5)
        if col == 1:
            panel_ax.set_ylabel("Intercept time τ (s)")
        else:
            panel_ax.tick_params(labelleft=False)

        rel_rms = np.linalg.norm(residual) / np.linalg.norm(data)
        print(f"{name}: residual RMS = {rel_rms:.2%} of input RMS")
        plot_section(residual_ax, residual, X, gather_clip, "Offset (m)")
        residual_ax.set(xlim=(0, X[-1]), xticks=[0, 1000, 2000, 3000])
        residual_ax.tick_params(labelleft=False)
        residual_ax.set_title(f"Residual · {rel_rms:.1%} of input RMS", color=BLUE)

    fig.text(0.5, 0.035,
             "Input and residuals share one gray scale; both Radon panels share another. "
             "One fitted gain for the entire adjoint model.", ha="center", fontsize=9.5)
    path = "figures/term02_lec03/term02_lec03_parabolic_radon_ls.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"saved {path}")


if __name__ == "__main__":
    main()
