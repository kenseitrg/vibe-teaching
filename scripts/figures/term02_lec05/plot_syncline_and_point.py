"""A seismic bow tie is not a crossing of beds; a diffraction is not a curved bed.

Model a continuous reflector and a point by summing Huygens responses. Then
apply a constant-velocity zero-offset Kirchhoff stack to their combined data.
The model is kinematic: amplitudes are illustrative, not true-amplitude.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from scipy.fft import irfft, rfft, rfftfreq
from scipy.optimize import brentq


VELOCITY = 2000.0  # m/s, used for both modelling and migration
POINT_X, POINT_Z = 0.0, 400.0  # m
POINT_TAPER_START, POINT_TAPER_EDGE = 395.0, 565.0  # m from the point
BED_X, BED_BASE = -920.0, 400.0  # m
BED_RELIEF, BED_SIGMA = 230.0, 105.0  # m
BED_TAPER_START, BED_EDGE = 310.0, 490.0  # m from the syncline centre
FREQUENCY = 32.0  # Hz, peak frequency of the Ricker wavelet
DT, DX, DZ = 0.001, 4.0, 2.0  # s, m, m
APERTURE_START, APERTURE_EDGE = 740.0, 1050.0  # m from the image point


def bed_depth(x):
    """Gaussian depression of a flat reflector (depth increases downwards)."""
    return BED_BASE + BED_RELIEF * np.exp(-0.5 * ((x - BED_X) / BED_SIGMA) ** 2)


def cosine_taper(distance, start, stop):
    fraction = np.clip((distance - start) / (stop - start), 0.0, 1.0)
    return 0.5 * (1.0 + np.cos(np.pi * fraction))


def synthesize(midpoint, time):
    """Sum diffraction wavelets from densely spaced bed elements and one point."""
    bed_step = 2.0  # m; fine enough for a continuous bed at this bandwidth
    bed_x = BED_X + np.arange(-BED_EDGE, BED_EDGE + bed_step, bed_step)
    bed_z = bed_depth(bed_x)
    slope = -(bed_x - BED_X) / BED_SIGMA**2 * (bed_z - BED_BASE)
    # Use arc length along the bed and taper its ends to avoid edge diffractions.
    bed_strength = (bed_step * np.hypot(1.0, slope)
                    * cosine_taper(abs(bed_x - BED_X), BED_TAPER_START, BED_EDGE))
    source_x = np.r_[bed_x, POINT_X]
    source_z = np.r_[bed_z, POINT_Z]
    strength = np.r_[bed_strength, 82.0]  # point strength relative to the bed integral

    data = np.zeros((midpoint.size, time.size))
    for i, m in enumerate(midpoint):
        radius = np.hypot(m - source_x, source_z)
        arrival = 2.0 * radius / VELOCITY
        # A simple angular taper keeps very oblique paths from dominating.
        amplitude = strength * (source_z / radius) ** 2
        # Limit the point's illumination smoothly so its far limbs do not
        # obscure the bow tie. The bed still has its full illumination.
        amplitude[-1] *= cosine_taper(abs(m - POINT_X), POINT_TAPER_START,
                                      POINT_TAPER_EDGE)
        # Only evaluate the wavelet near each arrival (tails are negligible).
        centre = np.rint(arrival / DT).astype(int)
        samples = centre[:, None] + np.arange(-60, 61)[None, :]
        phase = (np.pi * FREQUENCY * (time[samples] - arrival[:, None])) ** 2
        wavelets = amplitude[:, None] * (1.0 - 2.0 * phase) * np.exp(-phase)
        np.add.at(data[i], samples, wavelets)
    return data


def migrate(data, midpoint, x, z):
    """Gather signed samples along each trial point's diffraction curve."""
    # Gentle zero-phase frequency weighting sharpens the simple stack.
    frequency = rfftfreq(data.shape[1], DT)
    weighted = irfft(rfft(data, axis=1) * np.sqrt(frequency / FREQUENCY),
                     n=data.shape[1], axis=1)
    time = DT * np.arange(data.shape[1])
    image = np.zeros((x.size, z.size))
    for j, m in enumerate(midpoint):
        distance = abs(x - m)
        use = distance < APERTURE_EDGE
        radius = np.hypot(distance[use, None], z[None, :])
        traveltime = 2.0 * radius / VELOCITY
        weight = (cosine_taper(distance[use, None], APERTURE_START, APERTURE_EDGE)
                  * z[None, :] / radius)
        image[use] += weight * np.interp(traveltime, time, weighted[j], left=0, right=0)
    return image


def bow_tie_crossing_ms():
    """The two flank normals reaching the station at the syncline centre."""
    def surface_position(x):
        z = bed_depth(x)
        slope = -(x - BED_X) / BED_SIGMA**2 * (z - BED_BASE)
        return x + z * slope

    flank = brentq(lambda x: surface_position(x) - BED_X,
                   BED_X + BED_SIGMA, BED_X + 4 * BED_SIGMA)
    return 2000.0 / VELOCITY * np.hypot(flank - BED_X, bed_depth(flank))


def draw(midpoint, time, data, x, z, image):
    ink, bed_color, point_color = '#172535', '#a04713', '#00656c'
    # Zero amplitude is white, positive peaks are dark and negative lobes gray.
    seismic = LinearSegmentedColormap.from_list('ink', ['#9ca8b6', 'white', '#172535'])
    plt.rcParams.update({'font.size': 13, 'axes.labelcolor': ink,
                         'text.color': ink, 'xtick.color': ink, 'ytick.color': ink})
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(9, 7.3), sharex=True)
    fig.subplots_adjust(left=0.135, right=0.975, top=0.885, bottom=0.105, hspace=0.25)
    fig.text(0.135, 0.967, 'Why migrate a seismic section?', fontsize=19,
             fontweight='bold', va='top')
    fig.text(0.975, 0.956, 'Constant velocity: 2,000 m/s', fontsize=12,
             ha='right', va='top')

    def section(ax, values, horizontal, vertical, dx, dy, clip):
        ax.imshow(values.T, cmap=seismic, vmin=-clip, vmax=clip, aspect='auto',
                  interpolation='bilinear',
                  extent=(horizontal[0] - dx/2, horizontal[-1] + dx/2,
                          vertical[-1] + dy/2, vertical[0] - dy/2))
        ax.set_ylim(870, 280)
        ax.set_yticks(np.arange(300, 801, 100))
        for spine in ax.spines.values():
            spine.set_color('#aab4bf')
        ax.tick_params(length=4, width=0.8)

    section(top, data, midpoint, 1000.0 * time, DX, 1000.0 * DT, clip=52.0)
    section(bottom, image, x, z, DX, DZ, clip=4400.0)
    top.set_xlim(-1630, 630)
    bottom.set_xticks(np.arange(-1500, 601, 300))
    top.set_title('A   Synthetic zero-offset data', loc='left', fontweight='bold', pad=9)
    bottom.set_title('B   Kirchhoff depth migration', loc='left', fontweight='bold', pad=9)
    top.set_ylabel('Two-way time (ms)')
    bottom.set_ylabel('Depth (m)')
    bottom.set_xlabel('Horizontal position (m)')

    def label(ax, text, xy, xytext, color):
        ax.annotate(text, xy, xytext, color=color, fontsize=14, fontweight='bold',
                    arrowprops={'arrowstyle': '->', 'color': color, 'lw': 1.45,
                                'shrinkA': 4, 'shrinkB': 4},
                    bbox={'facecolor': 'white', 'edgecolor': 'none', 'pad': 1.5})

    label(top, 'Bow-tie crossing', (BED_X, bow_tie_crossing_ms()),
          (-1190, 343), bed_color)
    label(top, 'Point diffraction', (POINT_X, 400), (-160, 343), point_color)

    overlay_x = np.linspace(BED_X - BED_EDGE, BED_X + BED_EDGE, 1000)
    bottom.plot(overlay_x, bed_depth(overlay_x), '--', lw=1.5, color=bed_color)
    bottom.plot(POINT_X, POINT_Z, 'o', ms=14, mfc='none', mec=point_color, mew=1.5)
    label(bottom, 'True bed', (BED_X, bed_depth(BED_X)), (-1250, 747), bed_color)
    label(bottom, 'True point', (POINT_X, POINT_Z), (110, 560), point_color)
    return fig


def main():
    midpoint = np.arange(-2320.0, 1400.0 + DX, DX)
    time = np.arange(4001) * DT
    x = np.arange(-1640.0, 640.0 + DX, DX)
    z = np.arange(270.0, 880.0 + DZ, DZ)
    data = synthesize(midpoint, time)
    image = migrate(data, midpoint, x, z)

    output = (Path(__file__).resolve().parents[3] / 'figures' / 'term02_lec05'
              / 'term02_lec05_syncline_and_point.png')
    output.parent.mkdir(parents=True, exist_ok=True)
    fig = draw(midpoint, time, data, x, z, image)
    fig.savefig(output, dpi=150, facecolor='white')
    plt.close(fig)

    # Report the strongest image sample in a window around the isolated point.
    ix = np.flatnonzero(abs(x - POINT_X) <= 100)
    iz = np.flatnonzero(abs(z - POINT_Z) <= 100)
    window = image[np.ix_(ix, iz)]
    a, b = np.unravel_index(np.argmax(window), window.shape)
    print(f'Bow-tie crossing: x = {BED_X:g} m, t = {bow_tie_crossing_ms():.1f} ms')
    print(f'Point image peak: x = {x[ix[a]]:g} m, z = {z[iz[b]]:g} m')
    print(output)


if __name__ == '__main__':
    main()
