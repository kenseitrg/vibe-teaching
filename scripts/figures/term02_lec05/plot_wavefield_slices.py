"""Show the data and image faces of one zero-offset wavefield box."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main():
    v = 2000  # physical velocity, m/s
    c = v / 2  # exploding-reflector speed, m/s
    x_point, z_point = 0, 400  # m
    x = np.linspace(-600, 600, 401)
    t_ms = 1000 * np.hypot(x - x_point, z_point) / c
    apex_ms = 1000 * z_point / c

    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, 10), ylim=(0, 6), aspect="equal")
    ax.axis("off")

    ink, blue, orange = "#263444", "#00689D", "#A33F00"

    def project(x, z=0, t=0):
        """Oblique projection; both slices use the same horizontal scale."""
        h = (x + 600) / 1200
        depth, time = z / 600, t / 800
        return 1.12 + 6.05 * h + 0.55 * depth + 1.40 * time, 2.98 - 1.95 * depth + 1.84 * time

    def segment(start, end, **kwargs):
        ax.plot(*np.array([project(*start), project(*end)]).T, **kwargs)

    # The faces meet along z=t=0. Only the exposed edges of the far face
    # are shown, so the box outline does not compete with the events.
    corner = (600, 600, 800)
    for neighbor in [(600, 0, 800), (600, 600, 0)]:
        segment(neighbor, corner, color="#A2ACB6", ls="--", lw=1.2)

    for vertices, fill in [
        ([(-600, 0, 0), (600, 0, 0), (600, 0, 800), (-600, 0, 800)], "#EDF6FB"),
        ([(-600, 0, 0), (600, 0, 0), (600, 600, 0), (-600, 600, 0)], "#FFF2E8"),
    ]:
        ax.fill(*np.array([project(*vertex) for vertex in vertices]).T,
                color=fill, ec="#9EAAB5", lw=1.25)
    segment((-600, 0, 0), (600, 0, 0), color=ink, lw=1.8)

    for value in [-500, -250, 0, 250, 500]:
        px, py = project(value)
        ax.plot([px, px], [py - .045, py + .045], color=ink, lw=1.2)
        ax.text(px, py - .10, str(value).replace("-", "−"), ha="center", va="top", fontsize=12, color=ink)
    ax.text(8.13, 2.98, "$x$ (m)", va="center", fontsize=14, color=ink)

    for values, is_time in [([400, 800], True), ([400, 600], False)]:
        for value in values:
            px, py = project(-600, t=value) if is_time else project(-600, z=value)
            ax.plot([px - .06, px], [py, py], color=ink, lw=1.2)
            ax.text(px - .11, py, str(value), ha="right", va="center", fontsize=12, color=ink)
    ax.text(0.66, 4.44, "$t$ (ms)", fontsize=14, color=ink)
    ax.text(0.58, 1.37, "$z$ (m)", fontsize=14, color=ink)

    ax.plot(*project(x, t=t_ms), lw=3, color=blue)
    px, py = project(x_point, t=apex_ms)
    ax.scatter(px, py, s=48, color=blue, zorder=4)
    ax.text(px, py - .17, f"{apex_ms:.0f} ms apex", ha="center", va="top", fontsize=13, color=blue)

    px, py = project(x_point, z=z_point)
    ax.scatter(px, py, s=93, color=orange, zorder=4)
    ax.text(px + .19, py, f"Point: $x={x_point}$, $z={z_point}$ m",
            va="center", fontsize=13, color=orange)

    ax.text(5, 5.67, "One wavefield, two slices", ha="center", fontsize=20, weight="bold", color=ink)
    ax.text(5, 5.30, f"Zero offset  ·  Physical velocity {v:,} m/s  ·  Model speed $v/2$ = {c:,.0f} m/s",
            ha="center", fontsize=13, color=ink)
    ax.text(5.57, 4.51, "Data face: $z=0$", ha="center", fontsize=15, weight="bold", color=blue)
    ax.text(4.70, .52, "Image face: $t=0$", ha="center", fontsize=15, weight="bold", color=orange)

    root = Path(__file__).resolve().parents[3]
    output = root / "figures/term02_lec05/term02_lec05_wavefield_slices.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
