"""Draw the normal-ray and its projections for a dipping reflector."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main():
    m, R = 600.0, 500.0  # metres
    delta_deg = 30
    delta = np.deg2rad(delta_deg)
    dx = R * np.sin(delta)
    x_p, z_p = m - dx, R * np.cos(delta)
    b = z_p - x_p * np.tan(delta)
    S = np.array([m, 0.0])
    P = np.array([x_p, z_p])

    ink = "#263447"
    construction = "#4E6072"
    ray = "#00689D"
    bed = "#304252"
    apparent = "#A64900"

    plt.rcParams.update({"font.size": 17, "text.color": ink})
    fig, ax = plt.subplots(figsize=(8, 6.4), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.025, top=0.975)
    ax.set(xlim=(-150, 865), ylim=(680, -80), aspect="equal")
    ax.set_axis_off()

    def arrow(start, end, color, width, scale=15, zorder=2):
        ax.annotate("", xy=end, xytext=start, zorder=zorder, arrowprops={
            "arrowstyle": "-|>", "color": color, "lw": width,
            "mutation_scale": scale, "shrinkA": 0, "shrinkB": 0,
        })

    # The surface is the x-axis; depth increases down the page.
    arrow((-115, 0), (785, 0), ink, 1.5)
    arrow((0, -16), (0, 620), ink, 1.5)
    ax.text(800, 0, r"$x$", va="center")
    ax.text(0, 635, r"$z$", ha="center", va="top")
    ax.text(-12, -9, r"$0$", ha="right", va="bottom")
    ax.plot([x_p, x_p], [-9, 9], color=construction, lw=1.5)
    ax.text(x_p, -18, r"$x_P=m-R\sin\delta$", ha="center", va="bottom")
    ax.text(m, -18, r"$S=(m,0)$", ha="center", va="bottom")

    x_bed = np.array([-110, 715])
    ax.plot(x_bed, b + x_bed * np.tan(delta), color=bed, lw=2.4)
    ax.scatter(0, b, s=35, color=bed, zorder=5)
    ax.text(-11, b + 18, r"$(0,b)$", color=bed, ha="right", va="top")
    x_label = 468
    ax.text(x_label, b + x_label * np.tan(delta) + 52,
            r"$z=b+x\tan\delta$", color=bed, ha="center", va="center",
            rotation=-delta_deg)

    # Mark the dip from a horizontal and the same angle from the vertical.
    x_dip = 82
    z_dip = b + x_dip * np.tan(delta)
    theta = np.linspace(0, delta, 80)
    ax.plot([x_dip, x_dip + 168], [z_dip, z_dip], color=construction, lw=1.4)
    ax.plot(x_dip + 95 * np.cos(theta), z_dip + 95 * np.sin(theta),
            color=construction, lw=1.5)
    ax.text(x_dip + 106, z_dip + 32, rf"$\delta={delta_deg}^\circ$",
            color=construction, va="center")
    ax.plot(m - 111 * np.sin(theta), 111 * np.cos(theta),
            color=construction, lw=1.5)
    ax.text(m - 34, 138, r"$\delta$", color=construction,
            ha="center", va="center")

    # Project the ray onto the station vertical and point the horizontal
    # leg to the left: the shift is subtracted from the station coordinate.
    dashed = (0, (5, 4))
    ax.plot([m, m], [0, z_p], color=construction, lw=1.5, ls=dashed)
    ax.plot([m, x_p + 15], [z_p, z_p], color=construction, lw=1.5, ls=dashed)
    arrow((x_p + 36, z_p), (x_p + 12, z_p), construction, 1.4, scale=13, zorder=3)
    ax.text(m - 82, z_p - 54, r"$R\sin\delta$" + "\n" + rf"$={dx:.0f}\,\mathrm{{m}}$",
            color=construction, ha="center", va="center", linespacing=1.15)
    ax.text(m + 20, z_p / 2, rf"$R\cos\delta={z_p:.0f}\,\mathrm{{m}}$",
            color=construction, va="center")

    ax.plot([S[0], P[0]], [S[1], P[1]], color=ray, lw=3.3, zorder=4)
    ax.text(455, 205, rf"$R={R:.0f}\,\mathrm{{m}}$", color=ray,
            ha="right", va="center")
    ax.scatter(*S, s=59, color=ink, zorder=5)
    ax.scatter(*P, s=65, color=ray, edgecolor="white", linewidth=0.9, zorder=6)
    ax.text(x_p - 13, z_p + 26, r"$P=(x_P,z_P)$", color=ray,
            ha="right", va="top")

    # The small square uses unit directions along the ray and the bed.
    toward_station = (S - P) / R
    along_bed = np.array([np.cos(delta), np.sin(delta)])
    corner = P + 26 * np.array([toward_station, toward_station - along_bed, -along_bed])
    ax.plot(*corner.T, color=ink, lw=1.4, zorder=5)

    # Plotting the distance as vertical depth puts the pick at (m, R).
    ax.plot([m, m], [z_p, R], color=apparent, lw=1.8, ls=(0, (1, 2.4)))
    ax.scatter(m, R, s=65, facecolor="white", edgecolor=apparent, lw=1.8, zorder=5)
    ax.text(m + 20, R, "Apparent point\n" + r"$(m,R)$", color=apparent, va="center")

    out = Path(__file__).resolve().parents[3] / "figures/term02_lec05"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "term02_lec05_normal_ray_geometry.png", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
