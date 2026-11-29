"""Compare damped least squares and two IRLS iterates for parabolic Radon.

Each column pairs a Radon model with the gather reconstructed after the same
curvature mute. The noise-free events lie on the curvature grid so the example
isolates the effect of the sparse penalty. No support selection or refit is
applied to the displayed iterates.
"""

import matplotlib.pyplot as plt
import numpy as np


DT, NT = 0.004, 650
X = np.arange(0.0, 2001.0, 20.0)  # offset in m
MOVEOUT = np.arange(-40.0, 121.0, 8.0)  # residual moveout at far offset, ms
FREQ = np.fft.rfftfreq(NT, DT)
BAND = (10.0 <= FREQ) & (FREQ <= 60.0)
MUTE = 12.0  # keep |far-offset moveout| <= 12 ms
DAMPING = 0.01
SIGMA_FRACTION = 0.05
SNAPSHOTS = (0, 4, 12)
M1_WINDOW = (0.82, 1.02)

# (intercept time in s, residual moveout at far offset in ms, amplitude)
PRIMARIES = [(0.55, -8, 1.0), (1.15, 0, 0.9), (1.80, 0, 0.8)]
MULTIPLES = [(0.90, 24, 0.8), (1.60, 48, 0.6)]


def synthetic_spectra(events):
    """Band-limited 20 Hz Ricker events along exact parabolas."""
    f = FREQ[BAND, None]
    ricker = (f / 20.0) ** 2 * np.exp(-(f / 20.0) ** 2)
    spectra = np.zeros((len(f), len(X)), dtype=complex)
    for tau, moveout, amp in events:
        t = tau + 1e-3 * moveout * (X / X[-1]) ** 2
        spectra += amp * ricker * np.exp(-2j * np.pi * f * t)
    return spectra


def to_time(spectra):
    """Pad the omitted frequencies with zeros before the inverse FFT."""
    full = np.zeros((len(FREQ), spectra.shape[1]), dtype=complex)
    full[BAND] = spectra
    return np.fft.irfft(full, n=NT, axis=0)


def radon_operator():
    """L[f, x, q] maps a curvature model to offset traces at each frequency."""
    qx2 = 1e-3 * (X[:, None] / X[-1]) ** 2 * MOVEOUT[None, :]
    return np.exp(-2j * np.pi * FREQ[BAND, None, None] * qx2)


def irls_snapshots(operator, data):
    """Start with damped LS, then downweight strong curvature bins in the penalty."""
    adjoint = operator.conj().swapaxes(1, 2)
    gram = adjoint @ operator
    rhs = adjoint @ data[..., None]
    damping = DAMPING * np.linalg.eigvalsh(gram)[:, -1, None, None]

    def solve(weights):
        return np.linalg.solve(gram + damping * np.diag(weights), rhs)[..., 0]

    model = solve(np.ones(len(MOVEOUT)))
    snaps = {0: model}
    # Use one weight per curvature, shared across frequencies. Hold sigma
    # and damping fixed: only the Cauchy weights change between iterates.
    sigma_squared = SIGMA_FRACTION ** 2 * np.sum(np.abs(model) ** 2, axis=0).max()
    for iteration in range(1, SNAPSHOTS[-1] + 1):
        energy = np.sum(np.abs(model) ** 2, axis=0)
        model = solve(1.0 / (1.0 + energy / sigma_squared))
        if iteration in SNAPSHOTS:
            snaps[iteration] = model
    return snaps


def plot_section(ax, section, coordinates, clip, xlabel):
    """Place samples at the pixel centers and let time increase downward."""
    half_step = (coordinates[1] - coordinates[0]) / 2
    ax.imshow(section, cmap="gray", vmin=-clip, vmax=clip, aspect="auto",
              interpolation="nearest",
              extent=(coordinates[0] - half_step, coordinates[-1] + half_step,
                      (NT - 0.5) * DT, -DT / 2))
    ax.set_ylim(1.94, 0.40)
    ax.set_yticks([0.5, 0.9, 1.3, 1.7])
    ax.set_xlabel(xlabel)
    ax.tick_params(labelsize=9)


def mark_m1_window(ax):
    """Mark the same measurement window in each offset gather."""
    ax.plot([1.02, 1.02], M1_WINDOW, transform=ax.get_yaxis_transform(),
            color="#0072B2", lw=2.5, solid_capstyle="butt", clip_on=False)


def main():
    primary_spectra = synthetic_spectra(PRIMARIES)
    data_spectra = primary_spectra + synthetic_spectra(MULTIPLES)
    data = to_time(data_spectra)
    primaries = to_time(primary_spectra)
    m1 = to_time(synthetic_spectra(MULTIPLES[:1]))
    time = DT * np.arange(NT)
    window = (M1_WINDOW[0] <= time) & (time <= M1_WINDOW[1])
    operator = radon_operator()
    snaps = irls_snapshots(operator, data_spectra)
    keep = np.abs(MOVEOUT) <= MUTE
    panels, outputs, residuals = {}, {}, {}
    for iteration, model in snaps.items():
        full = to_time((operator @ model[..., None])[..., 0])
        output = to_time((operator @ (model * keep)[..., None])[..., 0])
        panels[iteration] = to_time(model)
        outputs[iteration] = output
        residuals[iteration] = np.linalg.norm((output - primaries)[window]) / np.linalg.norm(m1[window])
        fit_error = np.linalg.norm(full - data) / np.linalg.norm(data)
        print(f"Iteration {iteration:2d}: pre-mute data misfit {fit_error:.2%}; "
              f"post-mute M1 residual {residuals[iteration]:.2%}")

    fig, axes = plt.subplots(2, 4, figsize=(12, 7.1))
    fig.subplots_adjust(left=0.074, right=0.972, bottom=0.125, top=0.855,
                        hspace=0.42, wspace=0.25)
    fig.suptitle("High-resolution Radon: a sharper panel leaks less multiple energy",
                 fontsize=17, fontweight="bold", y=0.975)
    fig.text(0.5, 0.922, "Same input, same mute; only the Radon inversion changes.",
             ha="center", fontsize=11)

    guide, input_ax = axes[:, 0]
    guide.set_axis_off()
    guide.text(0.0, 0.93, "Read down each column", fontsize=12, fontweight="bold",
               va="top", transform=guide.transAxes)
    guide.text(0.0, 0.74, "1. Estimate the τ–q panel.\n"
                          "2. Keep only between the\n    orange dashed lines.\n"
                          "3. Map back to offset.",
               fontsize=10.5, linespacing=1.6, va="top", transform=guide.transAxes)
    guide.text(0.0, 0.24, "Watch M₁: its LS tail\n"
                          "spills into the keep zone.", color="#005A8D",
               fontsize=11, va="top", transform=guide.transAxes)

    # Use one signed-amplitude scale per domain, never per panel.
    gather_clip = 0.75 * np.abs(data).max()
    radon_clip = 0.30 * max(np.abs(panel).max() for panel in panels.values())
    plot_section(input_ax, data, X, gather_clip, "Offset (m)")
    input_ax.set(xlim=(0, X[-1]), xticks=[0, 1000, 2000], ylabel="Time (s)",
                 title="Input CMP gather (after NMO)")
    for label, (tau, moveout, _) in zip(("M₁", "M₂"), MULTIPLES):
        input_ax.annotate(label, xy=(1490, tau + 1e-3 * moveout * (1490 / X[-1]) ** 2),
                          xytext=(1490, tau - 0.075), ha="center", va="bottom",
                          color="#00456D", fontsize=11, fontweight="bold",
                          bbox=dict(facecolor="white", edgecolor="none", pad=1.0),
                          arrowprops=dict(arrowstyle="->", color="#00456D"))
    mark_m1_window(input_ax)

    for col, iteration in enumerate(SNAPSHOTS, start=1):
        panel_ax, output_ax = axes[:, col]
        plot_section(panel_ax, panels[iteration], MOVEOUT, radon_clip,
                     "Far-offset moveout (ms)")
        panel_ax.set_xticks([-40, 0, 40, 80, 120])
        panel_ax.set_title("Damped least squares (start)" if iteration == 0
                           else f"High-res: iteration {iteration}", fontweight="bold")
        for edge in (-MUTE, MUTE):
            panel_ax.axvline(edge, color="#E69F00", ls="--", lw=1.5)
        if col == 1:
            panel_ax.set_ylabel("Intercept time τ (s)")
        else:
            panel_ax.tick_params(labelleft=False)

        plot_section(output_ax, outputs[iteration], X, gather_clip, "Offset (m)")
        output_ax.set(xlim=(0, X[-1]), xticks=[0, 1000, 2000])
        output_ax.tick_params(labelleft=False)
        output_ax.set_title(f"Output · M₁ residual: {residuals[iteration]:.0%}", color="#005A8D")
        mark_m1_window(output_ax)

    fig.text(0.5, 0.035,
             "Blue mark: M₁ measurement window. Residual = RMS error vs. true primaries, "
             "as a percentage of input M₁ RMS in that window.", ha="center", fontsize=9.5)
    path = "figures/term02_lec03/term02_lec03_highres_radon.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"saved {path}")


if __name__ == "__main__":
    main()
