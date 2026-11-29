"""Follow one 2D SRME prediction from raypaths to the subtraction result.

For a fixed source and receiver, each candidate downward reflection point
(DRP) supplies one MCG column: convolve the two recorded legs and apply
the surface operator. Sum the columns at each time to predict the target
multiple trace, then subtract that same trace from the recorded data.

The synthetic data use a flat water bottom and a deeper reflector. The
geometry panel follows just the first water-bottom multiple. No reflector
parameters are used in the prediction step.
"""

import numpy as np
import matplotlib.pyplot as plt

DX, NX = 25.0, 61
X = np.arange(NX) * DX
DT, TMAX = 0.004, 2.6
NT = int(TMAX / DT)
# Pad past the latest arrivals from convolution so late events do not wrap
# into the plotted interval. The zero-phase wavelet is centered at t = 0.
NFFT = 4 * NT
F_DOM = 26.0
T_WB, V_WB = 0.40, 1500.0
T_D, V_D = 1.20, 2100.0
R_WB, R_D = 0.30, 0.18
IXS, IXR = 30, 50
IXK = (IXS + IXR) // 2      # specular bounce for two identical water-bottom legs
C = 1.0 / NX                # discrete surface-integration weight in this toy model

INK = "#263746"
PREDICTION = "#926200"
CLEANED = "#00796b"
LEG_1, LEG_2 = "#0072b2", "#d55e00"
HIGHLIGHT = "#f2c05c"


def primary_arrival(t0, v, offset):
    return np.sqrt(t0**2 + (offset / v)**2)


def build_primary_matrix():
    """Impulse responses indexed by (sample, receiver, source)."""
    primaries = np.zeros((NT, NX, NX))
    offsets = X[:, None] - X[None, :]
    receiver, source = np.indices((NX, NX))
    for t0, v, reflection in [(T_WB, V_WB, R_WB), (T_D, V_D, R_D)]:
        samples = np.rint(primary_arrival(t0, v, offsets) / DT).astype(int)
        primaries[samples, receiver, source] += reflection
    return primaries


def synthetic_data():
    """Return recorded and primary spectra, plus the source spectrum."""
    tau = np.arange(-30, 31) * DT
    arg = (np.pi * F_DOM * tau)**2
    wavelet = np.zeros(NFFT)
    wavelet[np.arange(-30, 31)] = (1 - 2 * arg) * np.exp(-arg)
    source_f = np.fft.rfft(wavelet)

    primary_f = np.fft.rfft(build_primary_matrix(), n=NFFT, axis=0)
    first_order = -C * (primary_f @ primary_f)
    second_order = -C * (first_order @ primary_f)
    data_f = (primary_f + first_order + second_order) * source_f[:, None, None]
    return data_f, primary_f[:, IXR, IXS] * source_f, source_f


def predict_target(data_f, source_f):
    """Form one MCG for the selected source–receiver pair, then stack it."""
    peak = np.abs(source_f).max()
    surface_f = -source_f.conj() / (np.abs(source_f)**2 + 1e-3 * peak**2)
    surface_f *= np.clip(np.abs(source_f) / (0.1 * peak), 0, 1)
    shot_leg = data_f[:, :, IXS]        # source xs to each candidate xk
    receiver_leg = data_f[:, IXR, :]    # each candidate xk to receiver xr
    mcg_f = C * surface_f[:, None] * shot_leg * receiver_leg
    mcg = np.fft.irfft(mcg_f, n=NFFT, axis=0)[:NT]
    prediction = mcg.sum(axis=1)        # sum across xk, not across time
    return mcg, prediction


def panel_heading(ax, title, subtitle, color=INK):
    ax.set_title(title, fontsize=12, fontweight="bold", color=color, y=1.10, pad=0)
    ax.text(0.5, 1.028, subtitle, transform=ax.transAxes,
            ha="center", va="bottom", fontsize=10, color=INK)


def draw_geometry(ax):
    xs, xk, xr = X[[IXS, IXK, IXR]]
    depth = T_WB * V_WB / 2
    ax.axhspan(0, depth, color="#e2f0fa")
    ax.axhspan(depth, 375, color="#ede4d5")
    ax.axhline(0, color=INK, lw=1.2)
    ax.axhline(depth, color="#846b4e", lw=1.2)
    for start, end, color, style, label in [
        (xs, xk, LEG_1, "-", "Leg 1"), (xk, xr, LEG_2, "--", "Leg 2")
    ]:
        mid = (start + end) / 2
        ax.plot([start, mid, end], [0, depth, 0], ls=style, color=color, lw=2)
        ax.text(mid, 105, label, color=color, ha="center", fontsize=10,
                fontweight="bold")
    ax.plot(xs, 0, "*", color=LEG_1, ms=11)
    ax.plot(xk, 0, "o", mfc=HIGHLIGHT, mec=INK, ms=7)
    ax.plot(xr, 0, "v", color=LEG_2, ms=7)
    for x, role in [(xs, "Source"), (xk, "DRP"), (xr, "Receiver")]:
        ax.text(x, -21, role, ha="center", va="bottom", fontsize=10, color=INK)
    ax.text(xk, 339, "Water bottom", ha="center", va="center", fontsize=10)
    ax.set(xlim=(xs - 90, xr + 90), ylim=(375, -65),
           xticks=[xs, xk, xr], yticks=[0, 150, 300],
           xlabel="Surface position (m)", ylabel="Depth (m)")
    panel_heading(ax, "1. Split a multiple at the surface", "DRP = downward reflection point")


def plot_figure(mcg, prediction, recorded):
    cleaned = recorded - prediction
    time = np.arange(NT) * DT
    # Use the same rounded travel-time samples as in the synthetic traces.
    leg_times = primary_arrival(T_WB, V_WB, X[IXK] - X[[IXS, IXR]])
    bounce_time = DT * np.rint(leg_times / DT).sum()

    fig, axes = plt.subplots(2, 3, figsize=(12.4, 8.3))
    fig.subplots_adjust(left=0.085, right=0.975, top=0.825, bottom=0.105,
                        hspace=0.63, wspace=0.25)
    fig.suptitle("2D SRME: from reflection points to one cleaned trace",
                 fontsize=19, fontweight="bold", y=0.968, color=INK)
    fig.text(0.5, 0.911,
             rf"Source $x_s$ = {X[IXS]:.0f} m, receiver $x_r$ = {X[IXR]:.0f} m  "
             rf"|  Shading follows the first water-bottom multiple near {bounce_time:.2f} s",
             ha="center", fontsize=11, color=INK)

    geometry, gather, model = axes[0]
    input_ax, minus_ax, output_ax = axes[1]
    draw_geometry(geometry)

    vm = np.percentile(np.abs(mcg), 99.5)
    gather.imshow(mcg, extent=(X[0] - DX / 2, X[-1] + DX / 2,
                               time[-1] + DT / 2, -DT / 2),
                  interpolation="nearest", aspect="auto", cmap="gray_r", vmin=-vm, vmax=vm)
    gather.set(xlabel=r"Candidate DRP position $x_k$ (m)",
               xticks=[0, 500, 1000, 1500], ylabel="Time (s)")
    panel_heading(gather, "2. Multiple contribution gather (MCG)", "One convolved trace per candidate DRP")

    # The same asinh axis on each trace expands small amplitudes near zero
    # so the multiples are visible without normalizing the traces separately.
    amp_limit = 1.1 * max(np.abs(trace).max() for trace in (recorded, prediction, cleaned))
    for ax, trace, color in [
        (model, prediction, PREDICTION), (input_ax, recorded, INK),
        (minus_ax, prediction, PREDICTION), (output_ax, cleaned, CLEANED),
    ]:
        ax.axvline(0, color="0.74", lw=0.7)
        ax.plot(trace, time, color=color, lw=1.25)
        ax.set_xscale("asinh", linear_width=0.012)
        ax.set(xlim=(-amp_limit, amp_limit), xticks=[-0.2, -0.02, 0, 0.02, 0.2],
               xticklabels=["−0.2", "−0.02", "0", "0.02", "0.2"], xlabel="Amplitude (a.u.)")
        ax.minorticks_off()
    input_ax.set_ylabel("Time (s)")
    panel_heading(model, "3. Predict the multiple trace", r"Sum across $x_k$ at each time", PREDICTION)
    panel_heading(input_ax, "Recorded trace", "Primaries + multiples")
    panel_heading(minus_ax, "Predicted multiple trace", "Same trace as panel 3", PREDICTION)
    panel_heading(output_ax, "4. Subtraction result", "Primaries remain; multiples are weaker", CLEANED)

    for ax in [gather, model, input_ax, minus_ax, output_ax]:
        ax.axhspan(bounce_time - 0.034, bounce_time + 0.034,
                   color=HIGHLIGHT, alpha=0.39, lw=0, zorder=1)
        ax.set(ylim=(TMAX, 0), yticks=np.arange(0, 2.6, 0.5))
    for ax in [model, minus_ax, output_ax]:
        ax.tick_params(axis="y", length=0, labelleft=False)

    gather.plot(X[IXK], bounce_time, "o", mfc=HIGHLIGHT, mec=INK, ms=6)
    gather.annotate("DRP from panel 1", xy=(X[IXK], bounce_time), xytext=(X[IXK], 0.51),
                    ha="center", va="bottom", color=INK, fontsize=10,
                    arrowprops=dict(arrowstyle="-", color=INK, shrinkB=5))

    # Connect the same time sample across the top row; read the bottom row
    # left to right as recorded minus predicted equals cleaned.
    arrow_y = gather.get_position().y1 - bounce_time / TMAX * gather.get_position().height
    gather.annotate("", xy=(model.get_position().x0 - 0.007, arrow_y),
                    xytext=(gather.get_position().x1 + 0.007, arrow_y),
                    xycoords=fig.transFigure, annotation_clip=False,
                    arrowprops=dict(arrowstyle="->", lw=1.6, color=PREDICTION))
    for left, right, op in [(input_ax, minus_ax, "−"), (minus_ax, output_ax, "=")]:
        gap_center = (left.get_position().x1 + right.get_position().x0) / 2
        fig.text(gap_center, left.get_position().y0 + left.get_position().height / 2,
                 op, ha="center", va="center", fontsize=22, color=INK)

    fig.text(0.5, 0.027,
             "All trace axes expand amplitudes near zero. This demo subtracts directly; in practice, match the prediction first.",
             ha="center", fontsize=10, color=INK)
    path = "figures/term02_lec04/term02_lec04_srme_2d_drp.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"saved {path}")


def main():
    data_f, true_primary_f, source_f = synthetic_data()
    mcg, prediction = predict_target(data_f, source_f)
    recorded = np.fft.irfft(data_f[:, IXR, IXS], n=NFFT)[:NT]
    true_primary = np.fft.irfft(true_primary_f, n=NFFT)[:NT]
    true_multiple = recorded - true_primary
    mismatch = np.linalg.norm(true_multiple - prediction) / np.linalg.norm(true_multiple)
    plot_figure(mcg, prediction, recorded)
    print(f"target-trace prediction mismatch: {mismatch:.1%}")


if __name__ == "__main__":
    main()
