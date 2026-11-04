"""Wavenumber illumination in FWI: which spatial scales does each wave type update?

At a scattering point x, the model update contains the wavenumber vector
k = p_s + p_r: the SUM of the slowness vectors pointing from the scattering
point back toward the source and the receiver. It lies on the bisector between
them, with magnitude k = (2 f / v) * cos(theta/2), where theta is the
illumination angle between p_s and p_r (Sirgue & Pratt, 2004, eq. 11:
k = k0 (s_hat + r_hat), both unit vectors pointing INTO the scatterer).

Equivalently, in diffraction tomography the same vector is written as the
DIFFERENCE of the two propagation directions (incident source->scatterer minus
scattered scatterer->receiver): the receiver-side vector flips direction
between the two conventions, which turns the sum into a difference.

Two end members:
  - Reflection (back-scattered): p_s, p_r nearly parallel, theta ~ 0
    -> large |k| -> SHORT wavelength updates (reflectivity scale).
  - Transmission / diving wave: p_s, p_r nearly anti-parallel, theta ~ 180 deg
    -> small |k| -> LONG wavelength updates (tomographic scale).

Panel (a): the geometry (after Metivier & Brossier 2026, Fig. 1).
Panel (b): the two end-member cases and the wavelength each injects.

Self-contained: numpy + matplotlib only.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = (
    Path(__file__).resolve().parents[3] / "figures" / "term03_lec07" / "term03_lec07_wavenumber_illumination.png"
)

V_WATER = 1500.0  # m/s, reference velocity for the wavelength bars
F_DOM = 10.0      # Hz, dominant frequency used for the numeric examples


def draw_earth(ax):
    """Surface line and simple layering ticks."""
    ax.axhline(0.0, color="k", lw=2.0)
    for depth in np.linspace(0.06, 0.94, 5):
        ax.axhline(-depth, color="0.85", lw=0.8, zorder=0)


def main() -> None:
    fig = plt.figure(figsize=(10.0, 6.0), dpi=150)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.15, 1.0], wspace=0.18)

    # ------------------------------------------------------------------
    # Panel (a): geometry
    # ------------------------------------------------------------------
    ax = fig.add_subplot(gs[0, 0])
    draw_earth(ax)
    ax.set_xlim(-0.62, 0.62)
    ax.set_ylim(-1.15, 0.28)
    ax.set_aspect("equal")
    ax.axis("off")

    # Surface positions and scattering point
    s_pos = np.array([-0.42, 0.0])
    r_pos = np.array([0.42, 0.0])
    x_pos = np.array([0.0, -0.62])

    # Ray directions from the scattering point toward S and R
    p_s = (s_pos - x_pos) / np.linalg.norm(s_pos - x_pos)
    p_r = (r_pos - x_pos) / np.linalg.norm(r_pos - x_pos)
    theta = np.degrees(np.arccos(np.clip(np.dot(p_s, p_r), -1.0, 1.0)))

    # Rays as straight dashed segments: in the homogeneous-background sketch
    # the rays coincide with the slowness vectors at the scattering point, so
    # the vectors below lie exactly on top of them.
    for end in (s_pos, r_pos):
        ax.plot(
            [x_pos[0], end[0]],
            [x_pos[1], end[1]],
            color="#0072B2",
            ls="--",
            lw=1.4,
            zorder=1,
        )

    # Source and receiver markers
    ax.plot(*s_pos, marker="*", ms=16, color="#D55E00", mec="k", mew=0.6, zorder=5)
    ax.plot(*r_pos, marker="v", ms=10, color="#009E73", mec="k", mew=0.6, zorder=5)
    ax.text(s_pos[0] - 0.02, 0.09, "S (source)", ha="center", fontsize=11)
    ax.text(r_pos[0] + 0.02, 0.09, "R (receiver)", ha="center", fontsize=11)
    ax.plot(*x_pos, marker="o", ms=9, color="k", zorder=5)
    ax.text(x_pos[0] + 0.06, x_pos[1] - 0.10, "scattering point", fontsize=10)

    # Slowness vectors p_s, p_r at the scattering point: each arrow runs
    # parallel to its ray, offset slightly perpendicular (away from the wedge
    # interior) so both the ray and the vector stay visible.
    off_s = 0.035 * np.array([-p_s[1], p_s[0]])  # rotate p_s by +90 deg
    off_r = 0.035 * np.array([p_r[1], -p_r[0]])  # rotate p_r by -90 deg
    for vec, name, color, shift in (
        (p_s, "$p_s$", "#D55E00", off_s),
        (p_r, "$p_r$", "#009E73", off_r),
    ):
        ax.annotate(
            "",
            xy=x_pos + shift + 0.36 * vec,
            xytext=x_pos + shift + 0.05 * vec,
            arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2, shrinkA=0, shrinkB=0),
        )
        ax.text(
            *(x_pos + shift + 0.44 * vec), name, color=color, fontsize=13, ha="center"
        )

    # Illumination angle arc between p_s and p_r, drawn in two segments with
    # a gap on the bisector where the wavenumber arrow passes through.
    ang_s = np.degrees(np.arctan2(p_s[1], p_s[0]))
    ang_r = np.degrees(np.arctan2(p_r[1], p_r[0]))
    ang_b = 0.5 * (ang_s + ang_r)  # bisector direction
    for arc in (
        np.linspace(np.radians(ang_s), np.radians(ang_b - 11.0), 40),
        np.linspace(np.radians(ang_b + 11.0), np.radians(ang_r), 40),
    ):
        ax.plot(
            0.20 * np.cos(arc) + x_pos[0],
            0.20 * np.sin(arc) + x_pos[1],
            color="0.3",
            lw=1.2,
        )
    bis_dir = (p_s + p_r) / np.linalg.norm(p_s + p_r)
    ax.text(
        *(x_pos + 0.105 * bis_dir), f"$\\theta = {theta:.0f}^\\circ$", fontsize=10, ha="center"
    )

    # Wavenumber vector k ∝ p_s + p_r: the sum of the two slowness vectors,
    # i.e. the bisector direction between them (Sirgue & Pratt 2004, eq. 11).
    # The tail starts just above the θ label so the label stays readable; the
    # arrow then passes through the gap between the two arc segments.
    k_vec = p_s + p_r
    k_vec = k_vec / np.linalg.norm(k_vec)
    ax.annotate(
        "",
        xy=x_pos + 0.60 * k_vec,
        xytext=x_pos + 0.17 * k_vec,
        arrowprops=dict(arrowstyle="-|>", color="k", lw=2.4),
    )
    ax.text(*(x_pos + 0.72 * k_vec), "$k \\propto p_s + p_r$", fontsize=12, ha="center")

    ax.set_title("(a) Illumination geometry", fontsize=12)
    ax.text(
        0.0,
        -1.12,
        "$|k| = \\dfrac{2 f}{v}\\,\\cos\\dfrac{\\theta}{2}$",
        ha="center",
        fontsize=13,
    )

    # ------------------------------------------------------------------
    # Panel (b): end members
    # ------------------------------------------------------------------
    axb = fig.add_subplot(gs[0, 1])
    axb.set_xlim(0, 1)
    axb.set_ylim(0, 1)
    axb.axis("off")
    axb.set_title("(b) What each wave type updates", fontsize=12)

    # Smallest model scale the reflection band can carry: 1/k_max with
    # k_max = 2f/v, i.e. half the seismic wavelength (Sirgue & Pratt 2004).
    lam_half = V_WATER / F_DOM / 2.0
    # Illustrative near-transmitted scale: at theta ~ 150 deg,
    # k ~ 0.5 f/v -> scale ~ 2*lambda; as theta -> 180 deg the scale grows
    # without bound and is set by the survey aperture.
    lam_long = 2.0 * V_WATER / F_DOM

    # --- top: reflection case (near-zero offset: narrow V, long |k| bar) ---
    y0 = 0.86
    axb.plot([0.04, 0.34], [y0, y0], color="k", lw=1.5)
    axb.plot(0.10, y0, marker="*", ms=11, color="#D55E00", mec="k", mew=0.5)
    axb.plot(0.26, y0, marker="v", ms=8, color="#009E73", mec="k", mew=0.5)
    xc = np.array([0.18, y0 - 0.42])
    # Propagation direction: source -> scatterer -> receiver.
    axb.annotate(
        "",
        xy=xc,
        xytext=np.array([0.10, y0]),
        arrowprops=dict(arrowstyle="->", color="#0072B2", lw=1.6),
    )
    axb.annotate(
        "",
        xy=np.array([0.26, y0]),
        xytext=xc,
        arrowprops=dict(arrowstyle="->", color="#0072B2", lw=1.6),
    )
    axb.plot(*xc, "o", ms=6, color="k")
    axb.annotate(
        "",
        xy=xc + np.array([0.13, 0.0]),
        xytext=xc + np.array([-0.13, 0.0]),
        arrowprops=dict(arrowstyle="<->", color="k", lw=1.6),
    )
    axb.text(
        0.52,
        y0 - 0.05,
        "reflection / back-scattering\n"
        r"$\theta \to 0^\circ$:  $\cos(\theta/2) \to 1$"
        "\n"
        rf"high $|k|$  $\Rightarrow$  scales down to $\lambda/2 \approx {lam_half:.0f}$ m",
        fontsize=10.5,
        va="center",
    )

    # --- bottom: diving-wave case ---
    # One smooth ray: leaves the source steeply, flattens at the turning
    # point, rises back to the receiver. For v increasing with depth the ray
    # is a circular arc concave toward the surface (concave up here).
    y1 = 0.36
    axb.plot([0.0, 0.42], [y1, y1], color="k", lw=1.5)
    axb.plot(0.04, y1, marker="*", ms=11, color="#D55E00", mec="k", mew=0.5)
    axb.plot(0.38, y1, marker="v", ms=8, color="#009E73", mec="k", mew=0.5)
    p0 = np.array([0.04, y1])   # source
    p2 = np.array([0.38, y1])   # receiver
    cc = np.array([0.21, y1 - 0.30])  # control point below -> arc concave up
    tt = np.linspace(0.0, 1.0, 100)
    bez = (
        (1 - tt)[:, None] ** 2 * p0
        + 2 * ((1 - tt) * tt)[:, None] * cc
        + tt[:, None] ** 2 * p2
    )
    axb.plot(bez[:, 0], bez[:, 1], color="#0072B2", lw=1.6)

    def bez_point(t_):
        return (1 - t_) ** 2 * p0 + 2 * (1 - t_) * t_ * cc + t_**2 * p2

    def bez_tan(t_):
        d = 2 * (1 - t_) * (cc - p0) + 2 * t_ * (p2 - cc)
        return d / np.linalg.norm(d)

    # Direction arrowheads on the downgoing and upgoing legs.
    for t_h in (0.30, 0.70):
        base, dvec = bez_point(t_h), bez_tan(t_h)
        axb.annotate(
            "",
            xy=base + 0.055 * dvec,
            xytext=base,
            arrowprops=dict(
                arrowstyle="-|>", color="#0072B2", lw=1.6, shrinkA=0, shrinkB=0
            ),
        )

    # Short |k| bar across the ray at the turning point (t = 0.5):
    # near-transmitted illumination -> small wavenumber. No dot: the diving
    # wave turns around smoothly, there is no scatterer.
    xd = bez_point(0.5)
    axb.annotate(
        "",
        xy=xd + np.array([0.05, 0.0]),
        xytext=xd + np.array([-0.05, 0.0]),
        arrowprops=dict(arrowstyle="<->", color="k", lw=1.6),
    )
    axb.text(
        0.52,
        y1 - 0.05,
        "diving / transmitted wave\n"
        r"$\theta \to 180^\circ$:  $\cos(\theta/2) \to 0$"
        "\n"
        rf"low $|k|$  $\Rightarrow$  scales from $2\lambda \approx {lam_long:.0f}$ m"
        "\n"
        "up to the aperture scale — tomographic background",
        fontsize=10.5,
        va="center",
    )

    # Footnote: define the seismic wavelength used in the labels above.
    axb.text(
        0.0,
        0.005,
        rf"$\lambda = v/f \approx {V_WATER / F_DOM:.0f}$ m  "
        "($v = 1500$ m/s, $f = 10$ Hz)",
        fontsize=9,
        color="0.35",
        va="bottom",
    )

    fig.suptitle(
        "Wavenumber illumination in FWI (after Sirgue & Pratt 2004; Métivier & Brossier 2026)",
        fontsize=12,
        y=0.99,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=150, bbox_inches="tight")
    print(f"saved {OUT}")


if __name__ == "__main__":
    main()
