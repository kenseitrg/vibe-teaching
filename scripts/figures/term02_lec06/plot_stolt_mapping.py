"""Show Stolt's inverse lookup along one horizontal-wavenumber column."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


C = 1000.0  # m/s, half the physical velocity
KX = 0.03  # cycles/m
F_MARK = 50.0  # Hz
BLUE, ORANGE = "#00689a", "#b54713"
INK, MUTED = "#172b3a", "#405567"


def frequency(kz):
    """Positive-branch frequency to look up at a requested output kz."""
    return C * np.hypot(KX, kz)


def main():
    plt.rcParams.update({"font.size": 13, "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK})
    fig, (left, right) = plt.subplots(1, 2, sharey=True, figsize=(10, 5.8))
    fig.subplots_adjust(left=.095, right=.97, top=.75, bottom=.255, wspace=.23)
    fig.text(.095, .94, "Stolt migration: one spectral column", fontsize=22, weight="bold")
    fig.text(.095, .875, r"Keep $k_x$ fixed. Use $f=c\sqrt{k_x^2+k_z^2}$ with "
                        r"$c=v/2=1{,}000$ m/s (positive-frequency branch).", fontsize=14)

    kx = np.linspace(-.06, .06, 401)
    edge = C * np.abs(kx)
    left.fill_between(kx, edge, 75, color="#e4f0f5")
    left.plot(kx, edge, color="#778b99", lw=1.5)
    f_samples = np.arange(30, 71, 10)
    left.plot([KX, KX], [C*KX, 75], color=BLUE, lw=2)
    left.scatter(np.full_like(f_samples, KX, dtype=float), f_samples, s=31, color=BLUE, zorder=4)
    left.axhline(F_MARK, color=ORANGE, alpha=.5, ls="--", lw=1)
    left.scatter(KX, F_MARK, s=85, color=ORANGE, edgecolor="white", zorder=5)
    left.text(-.052, 64, "Propagating", color=MUTED)
    left.text(-.052, 18, "No real $k_z$", color=MUTED)
    left.text(KX + .005, 52.3, "50 Hz", color=ORANGE, weight="bold")
    left.set(xlabel=r"Horizontal wavenumber $k_x$ (cycles/m)", ylabel="Frequency $f$ (Hz)",
             xlim=(-.06, .06), ylim=(10, 75), xticks=[-.06, -.03, 0, .03, .06],
             xticklabels=["−0.06", "−0.03", "0", "0.03", "0.06"])
    left.set_title("A   Choose the input column", loc="left", weight="bold", pad=12)
    left.get_xticklabels()[3].set(color=BLUE, weight="bold")

    kz = np.linspace(0, .068, 501)
    kz_nodes = np.arange(.01, .061, .01)
    right.plot(kz, frequency(kz), color=BLUE, lw=2.2, zorder=3)
    for node in kz_nodes:
        right.vlines(node, 10, frequency(node), color="#8da9b7", lw=1, ls=":")
    right.scatter(kz_nodes, frequency(kz_nodes), s=33, color=BLUE, zorder=4)
    kz_mark = np.sqrt((F_MARK / C)**2 - KX**2)
    right.axhline(F_MARK, color=ORANGE, alpha=.5, ls="--", lw=1)
    right.vlines(kz_mark, 10, F_MARK, color=ORANGE, lw=1.5, ls="--")
    right.scatter(kz_mark, F_MARK, s=85, color=ORANGE, edgecolor="white", zorder=5)
    right.annotate("0.04 cycles/m", (kz_mark, F_MARK), (.035, 64), color=ORANGE,
                   ha="center", weight="bold", arrowprops={"arrowstyle": "-", "color": ORANGE})
    right.text(.003, 18, r"Regular $k_z$ grid", color=MUTED,
               bbox={"facecolor": "white", "edgecolor": "none", "pad": 2.5})
    right.set(xlabel=r"Vertical wavenumber $k_z$ (cycles/m)", xlim=(0, .068),
              xticks=[0, .02, .04, .06], xticklabels=["0", "0.02", "0.04", "0.06"])
    right.set_title("B   Find $f$ for each output $k_z$", loc="left", weight="bold", pad=12)

    for ax in (left, right):
        ax.set_yticks(np.arange(10, 71, 10))
        ax.grid(axis="y", color="#d9e3ea", lw=.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    right.tick_params(labelleft=True)
    fig.text(.095, .065, "Interpolate in the input column: for example, $k_z=0.03$ cycles/m needs\n"
                        "$f=42.4$ Hz, between the illustrated 40 and 50 Hz input samples.", fontsize=13)

    output = Path(__file__).resolve().parents[3] / "figures/term02_lec06/term02_lec06_stolt_mapping.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
