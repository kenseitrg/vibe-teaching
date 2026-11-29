"""Show how missing SRME input traces remove columns from the MCG.

Isolate the first water-bottom multiple: each input leg carries a single
water-bottom primary. Their convolution, with ideal source-signature
correction, is one wavelet at the sum of the two travel times. This lets
us change only trace availability and compare to the complete-grid sum.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

DX = 12.5
COARSE_STRIDE = 4
X = np.arange(0.0, 1500.0 + DX, DX)
XS, XR = 600.0, 850.0  # same recorded target in all three cases
NEAR_GAP = 150.0
WATER_VELOCITY, WATER_DEPTH = 1500.0, 180.0
DT, FREQUENCY = 0.002, 30.0
TIME = np.arange(0.38, 1.20 + DT / 2, DT)
BOUNCE = (XS + XR) / 2

INK = "#263746"
AVAILABLE = "#8eb9ce"
MISSING = "#f8d8c7"
GAP_EDGE = "#a94c25"
HIGHLIGHT = "#f9e6ac"
MODEL = "#00796b"
EXTENT_X = (X[0] - DX / 2, X[-1] + DX / 2)


def water_bottom_time(offset):
    return np.hypot(2 * WATER_DEPTH, offset) / WATER_VELOCITY


def first_multiple_mcg():
    """One wavelet per candidate xk; the free-surface bounce flips polarity."""
    arrival = water_bottom_time(X - XS) + water_bottom_time(XR - X)
    arg = (np.pi * FREQUENCY * (TIME[:, None] - arrival))**2
    return -(1 - 2 * arg) * np.exp(-arg)


def stack_mcg(mcg, usable, spacing):
    """Integrate over the same aperture using the actual grid spacing."""
    weights = np.full(X.size, spacing / (X[-1] - X[0]))
    weights[[0, -1]] *= 0.5  # half weight at the ends of the aperture
    return mcg[:, usable] @ weights[usable]


def draw_legs(ax, name, shot_leg, receiver_leg):
    ax.set_title(name, loc="left", color=INK, fontsize=11, fontweight="bold", pad=4)
    cmap = ListedColormap([MISSING, AVAILABLE])
    for y, available, label, endpoint in [
        (0.68, shot_leg, r"Shot leg: source $x_s$ → receiver $x_k$", XS),
        (0.16, receiver_leg, r"Receiver leg: source $x_k$ → receiver $x_r$", XR),
    ]:
        ax.text(X[0], y + 0.19, label, ha="left", va="bottom", color=INK, fontsize=10)
        ax.imshow(available[None, :], extent=(*EXTENT_X, y, y + 0.15), aspect="auto",
                  interpolation="nearest", cmap=cmap, vmin=0, vmax=1)
        # Mark the fixed endpoint: short offsets cluster around this position.
        ax.plot(endpoint, y, "^", color=INK, ms=6, clip_on=False)
    ax.set(xlim=EXTENT_X, ylim=(0, 1.1), yticks=[])
    for spine in ax.spines.values():
        spine.set_visible(False)


def draw_mcg(ax, mcg, usable, main_time, scale):
    masked = np.ma.array(mcg, mask=np.broadcast_to(~usable, mcg.shape))
    cmap = plt.get_cmap("gray_r").with_extremes(bad=MISSING)
    ax.imshow(masked, extent=(*EXTENT_X, TIME[-1] + DT / 2, TIME[0] - DT / 2),
              aspect="auto", interpolation="nearest", cmap=cmap,
              vmin=-scale, vmax=scale)
    ax.axhspan(main_time - 0.025, main_time + 0.025, color=HIGHLIGHT, alpha=0.45)
    ax.set(xlim=EXTENT_X, ylim=(TIME[-1], TIME[0]), yticks=[0.5, 0.7, 0.9, 1.1],
           ylabel="Time (s)")


def draw_model(ax, model, reference, main_time, note, show_reference):
    ax.axhspan(main_time - 0.025, main_time + 0.025, color=HIGHLIGHT, alpha=0.75)
    ax.axvline(0, color="0.8", lw=0.7)
    if show_reference:
        ax.plot(reference, TIME, "--", color=INK, lw=1.05)
    ax.plot(model, TIME, color=MODEL, lw=1.55)
    ax.text(0.97, 0.96, note, transform=ax.transAxes, ha="right", va="top",
            color=MODEL, fontsize=9.5, fontweight="bold")
    ax.set(xlim=(-1.30, 1.30), ylim=(TIME[-1], TIME[0]), xticks=[-1, 0, 1],
           yticks=[0.5, 0.7, 0.9, 1.1])
    ax.tick_params(axis="y", left=False, labelleft=False)


def main():
    full = np.ones(X.size, dtype=bool)
    near_shot_leg = np.abs(X - XS) > NEAR_GAP
    near_receiver_leg = np.abs(XR - X) > NEAR_GAP
    # Decimation leaves the fixed target source (600 m) on the 50 m grid.
    # All receivers are still present, so only the receiver leg loses traces.
    coarse_shots = np.arange(X.size) % COARSE_STRIDE == 0
    assert coarse_shots[X == XS].item()
    cases = [
        (f"A   Complete grid ({DX:g} m)", full, full, DX, "Coherent main pulse"),
        (f"B   Near offsets missing (≤{NEAR_GAP:g} m)", near_shot_leg, near_receiver_leg,
         DX, "Main pulse lost"),
        (f"C   Only every {COARSE_STRIDE}th shot kept", full, coarse_shots, COARSE_STRIDE * DX,
         "Spurious later arrivals"),
    ]
    mcg = first_multiple_mcg()
    main_time = water_bottom_time(BOUNCE - XS) + water_bottom_time(XR - BOUNCE)
    reference = stack_mcg(mcg, full, DX)
    peak = np.abs(reference).max()

    fig, axes = plt.subplots(3, 3, figsize=(12.4, 8.3),
                             gridspec_kw={"width_ratios": [1.15, 1.16, 1.0]})
    fig.subplots_adjust(left=0.06, right=0.975, top=0.789, bottom=0.135,
                        hspace=0.35, wspace=0.29)
    fig.suptitle("SRME: how missing traces change the multiple prediction",
                 fontsize=18, fontweight="bold", color=INK, y=0.974)
    fig.text(0.5, 0.919,
             rf"One target: source $x_s$ = {XS:.0f} m, receiver $x_r$ = {XR:.0f} m. "
             "Follow the first water-bottom multiple.",
             ha="center", color=INK, fontsize=11)
    for ax, title, subtitle in zip(axes[0], [
        "1. Check both input legs", "2. Build the contribution gather", "3. Sum to predict one trace",
    ], [
        r"Each pair is indexed by the same $x_k$", "MCG: no column if either leg is missing",
        r"Sum across $x_k$ at each time sample",
    ]):
        center = (ax.get_position().x0 + ax.get_position().x1) / 2
        fig.text(center, 0.866, title, ha="center", fontweight="bold", color=INK, fontsize=11.5)
        fig.text(center, 0.838, subtitle, ha="center", color=INK, fontsize=10)

    for row, (name, leg1, leg2, spacing, note) in enumerate(cases):
        legs_ax, mcg_ax, model_ax = axes[row]
        usable = leg1 & leg2
        model = stack_mcg(mcg, usable, spacing)
        draw_legs(legs_ax, name, leg1, leg2)
        draw_mcg(mcg_ax, mcg, usable, main_time, scale=1.0)
        draw_model(model_ax, model / peak, reference / peak, main_time, note,
                   show_reference=row > 0)
        for ax in (legs_ax, mcg_ax):
            ax.set_xticks([0, 500, 1000, 1500])
            ax.tick_params(axis="x", labelbottom=row == len(cases) - 1, labelsize=9)
        model_ax.tick_params(axis="x", labelbottom=row == len(cases) - 1, labelsize=9)
        mcg_ax.tick_params(axis="y", labelsize=9)

        # Read each example left to right. The second arrow follows the main event time.
        left, middle, right = (ax.get_position() for ax in axes[row])
        for start, end, y in [
            (left.x1 + 0.01, middle.x0 - 0.047, (left.y0 + left.y1) / 2),
            (middle.x1 + 0.009, right.x0 - 0.009,
             mcg_ax.transData.transform((0, main_time))[1] / fig.bbox.height),
        ]:
            mcg_ax.annotate("", xy=(end, y), xytext=(start, y), xycoords=fig.transFigure,
                            annotation_clip=False,
                            arrowprops=dict(arrowstyle="->", color=INK, lw=1.25))
        print(f"{name}: {usable.sum()}/{X.size} MCG columns used")

    axes[0, 1].annotate("Apex", xy=(BOUNCE, main_time), xytext=(BOUNCE, 0.445),
                        ha="center", color=INK, fontsize=9.5,
                        arrowprops=dict(arrowstyle="-", color=INK, shrinkB=4))
    axes[1, 1].plot(BOUNCE, main_time, "x", color=GAP_EDGE, ms=7, mew=1.6)
    axes[1, 1].annotate("Apex removed", xy=(BOUNCE, main_time), xytext=(BOUNCE, 0.445),
                        ha="center", color=GAP_EDGE, fontsize=9.5,
                        arrowprops=dict(arrowstyle="-", color=GAP_EDGE, shrinkB=5))
    axes[-1, 0].set_xlabel(r"Surface position $x_k$ (m)")
    axes[-1, 1].set_xlabel(r"Candidate reflection point $x_k$ (m)")
    axes[-1, 2].set_xlabel("Amplitude / full-grid peak")

    # Combine the keys from the input, MCG and trace panels in one legend.
    fig.legend(handles=[
        Patch(facecolor=AVAILABLE, label="Available input"),
        Patch(facecolor=MISSING, label="Missing trace or column"),
        Line2D([], [], marker="^", linestyle="none", color=INK, label="Fixed endpoint"),
        Patch(facecolor=HIGHLIGHT, label="Main arrival window"),
        Line2D([], [], linestyle="--", color=INK, label="Full-grid reference"),
        Line2D([], [], color=MODEL, label="This row's prediction"),
    ], loc="lower center", bbox_to_anchor=(0.5, 0.051), ncol=6, frameon=False,
        fontsize=9, columnspacing=1.1)
    fig.text(0.5, 0.030,
             f"All MCGs use the same grayscale. Row C accounts for the {COARSE_STRIDE * DX:g} m shot spacing "
             "in the sum; the artifacts remain.",
             color=INK, fontsize=9.5, ha="center")
    path = "figures/term02_lec04/term02_lec04_srme_requirements.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"saved {path}")


if __name__ == "__main__":
    main()
