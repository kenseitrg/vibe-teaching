"""Show a zero-offset plane reflection tangent to the diffraction from P."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main():
    m_pick, radius = 600.0, 500.0  # m
    dip = np.deg2rad(30.0)
    v = 2000.0  # m/s, physical speed
    c = v / 2  # m/s, exploding-reflector speed
    x_p, z_p = m_pick - radius * np.sin(dip), radius * np.cos(dip)
    t_pick = 1000 * radius / c  # ms
    p = 1000 * np.sin(dip) / c  # ms/m

    def diffraction(m):
        return 1000 * np.hypot(m - x_p, z_p) / c

    def reflection(m):
        return t_pick + p * (m - m_pick)

    # Verify both the intersection and the local slope in plotting units.
    dm = 0.1  # m, central-difference half step
    slope = (diffraction(m_pick + dm) - diffraction(m_pick - dm)) / (2 * dm)
    np.testing.assert_allclose([x_p, diffraction(x_p)], [350, 250 * np.sqrt(3)])
    np.testing.assert_allclose([diffraction(m_pick), reflection(m_pick)], 500)
    np.testing.assert_allclose([slope, p], 0.5, atol=1e-8, rtol=0)
    stations = np.linspace(-50, 1150, 601)
    assert np.all(diffraction(stations) >= reflection(stations) - 1e-9)

    # Match the ink, blue, burnt orange, and construction lines of Figure 1.
    ink, blue, orange = "#263447", "#00689D", "#A64900"
    construction = "#4E6072"
    plt.rcParams.update({"font.size": 17, "text.color": ink,
                         "axes.labelcolor": ink, "axes.edgecolor": ink,
                         "xtick.color": ink, "ytick.color": ink})
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.16, top=0.96)
    ax.set(xlim=(-50, 1150), ylim=(940, 145),
           xlabel=r"Station midpoint $m$ (m)", ylabel=r"Recording time $t$ (ms)")
    ax.set_xticks(np.arange(0, 1101, 200))
    ax.set_yticks(np.arange(200, 901, 100))
    ax.tick_params(labelsize=15)
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", color="#E5EAF0", lw=0.85)
    ax.set_axisbelow(True)

    ax.plot(stations, diffraction(stations), color=blue, lw=3.1)
    ax.plot(stations, reflection(stations), color=orange, lw=2.5,
            ls=(0, (6, 3)))

    # The dashed legs and the reflection itself form the slope triangle.
    m_end = m_pick + 200
    t_end = reflection(m_end)
    ax.plot([m_pick, m_end, m_end], [t_pick, t_pick, t_end],
            color=construction, lw=1.5, ls=(0, (3, 3)))
    ax.text((m_pick + m_end) / 2, t_pick - 12, "200 m", color=construction,
            ha="center", va="bottom", fontsize=15)
    ax.text(m_end + 14, (t_pick + t_end) / 2, "100 ms", color=construction,
            va="center", fontsize=15)
    ax.text(750, 375, r"Common slope $p=0.5\,\mathrm{ms/m}$", ha="center")

    def label(text, point, position, color, ha="left"):
        ax.annotate(text, xy=point, xytext=position, ha=ha, va="top", color=color,
                    arrowprops={"arrowstyle": "-", "color": color, "lw": 1.15,
                                "shrinkA": 5, "shrinkB": 6})

    label(r"Plane reflection $t(m)$", (255, reflection(255)), (30, 165), orange)
    label(r"Diffraction from $P$: $T(m)$", (85, diffraction(85)), (25, 640), blue)
    apex = (x_p, diffraction(x_p))
    pick = (m_pick, t_pick)
    label("Apex\n(350 m, 433 ms)", apex, (350, 495), blue, ha="center")
    label("Tangent pick\n(600 m, 500 ms)", pick, (570, 625), ink, ha="center")
    ax.scatter(*apex, s=69, color=blue, edgecolor="white", lw=1, zorder=5)
    ax.scatter(*pick, s=88, facecolor="white", edgecolor=ink, lw=1.9, zorder=5)

    out = Path(__file__).resolve().parents[3] / "figures/term02_lec05"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "term02_lec05_diffraction_tangent.png", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
