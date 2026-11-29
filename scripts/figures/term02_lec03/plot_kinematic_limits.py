"""Three limits of moveout demultiple: aperture, velocity inversion, and AVO."""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

DT = 0.002
XMAX = 3000.0
x = np.linspace(0, XMAX, 121)
t = np.arange(0, 3.4, DT)
BLUE, ORANGE = "#0072B2", "#D55E00"


def ricker(time_from_peak, frequency=30):
    phase_sq = (np.pi * frequency * time_from_peak)**2
    return (1 - 2 * phase_sq) * np.exp(-phase_sq)


def show_section(ax, data, horizontal, time, clip):
    dx = horizontal[1] - horizontal[0]
    dt = time[1] - time[0]
    ax.imshow(data, extent=(horizontal[0] - dx/2, horizontal[-1] + dx/2,
                            time[-1] + dt/2, time[0] - dt/2),
              aspect="auto", cmap="gray", vmin=-clip, vmax=clip)
    ax.set_xlim(horizontal[0], horizontal[-1])


def callout(ax, text, target, label):
    note = ax.annotate(text, xy=target, xytext=label, va="center", fontsize=9,
                       bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"),
                       arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    note.arrow_patch.set_path_effects([pe.withStroke(linewidth=3, foreground="white")])


fig = plt.figure(figsize=(12, 7.5), layout="constrained")
grid = fig.add_gridspec(2, 2, width_ratios=[1, 2.35], height_ratios=[1.3, 1])
ax_near = fig.add_subplot(grid[0, 0])

# (a) The curves start at the same two-way time within each example.
for t0, vp, vm, color in [(1.0, 2000, 1650, BLUE), (2.0, 2300, 1750, ORANGE)]:
    separation = 1e3 * (np.hypot(t0, x / vm) - np.hypot(t0, x / vp))
    ax_near.plot(x, separation, color=color, lw=2.2, label=fr"$t_0$ = {t0:g} s")
ax_near.axhspan(0, 15, color="0.88", label="< 15 ms (example)")
ax_near.set(title="(a) Near-offset overlap", xlabel="Offset (m)",
            ylabel="Primary–multiple time separation (ms)", xlim=(0, XMAX),
            xticks=[0, 1000, 2000, 3000], ylim=(0, 290))
ax_near.grid(alpha=0.25)
ax_near.legend(loc="upper left", fontsize=9)

# (b) Hyperbolic approximation: RMS velocity is weighted by the time spent
# in each layer. Both multiples overlap a primary at zero offset.
velocity = np.array([2200, 1500, 1520, 2900])
layer_time = np.array([0.4, 0.6, 0.6, 0.4])  # two-way vertical times (s)
depths = np.r_[0, np.cumsum(layer_time * velocity / 2)]
primary_times = np.cumsum(layer_time)
primary_rms = np.sqrt(np.cumsum(layer_time * velocity**2) / primary_times)


def hyperbola(travel_times):
    t0 = travel_times.sum()
    rms = np.sqrt(np.dot(travel_times, velocity**2) / t0)
    return np.hypot(t0, x / rms)


primary_arrivals = [np.hypot(t0, x / rms) for t0, rms in zip(primary_times, primary_rms)]
internal = hyperbola(np.array([0.4, 1.2, 0, 0]))  # repeat within the slow bed
surface = hyperbola(np.array([0.8, 1.2, 0, 0]))   # repeat from surface to its base
recorded = sum(0.8 * ricker(t[:, None] - arrival) for arrival in primary_arrivals)
recorded += 0.5 * ricker(t[:, None] - internal) + 0.65 * ricker(t[:, None] - surface)

# NMO pull-back: for each output time and offset, sample the recorded trace
# at its predicted input time. All events see the same primary velocity field.
slowness_sq = np.interp(t, primary_times, 1 / primary_rms**2)
input_time = np.sqrt(t[:, None]**2 + slowness_sq[:, None] * x**2)
corrected = np.column_stack([np.interp(sample_times, t, trace, left=0, right=0)
                             for sample_times, trace in zip(input_time.T, recorded.T)])

model, raw, nmo = grid[0, 1].subgridspec(1, 3, width_ratios=[0.62, 1, 1]).subplots()
for v, top, base, color in zip(velocity, depths[:-1], depths[1:],
                               ["#EACCA7", "#CBE5F3", "#EAF3F8", "#EACCA7"]):
    model.axhspan(top, base, color=color, ec="0.7")
    model.text(0.5, (top + base) / 2, f"{v} m/s", ha="center", va="center", fontsize=9)
model.set(title="(b) Fast over slow", ylabel="Depth (m)", xticks=[],
          yticks=np.arange(0, 2000, 500), ylim=(depths[-1], 0))
for ax, data, title in [(raw, recorded, "Before NMO"), (nmo, corrected, "After primary NMO")]:
    show_section(ax, data, x, t, clip=1.05)
    ax.set(title=title, xlabel="Offset (m)", xticks=[0, 1000, 2000, 3000],
           ylim=(2.9, 0.24), yticks=np.arange(0.5, 2.9, 0.5))
raw.set_ylabel("Time (s)")
nmo.tick_params(labelleft=False)

# The internal multiple is unresolved from the third primary on the raw gather.
for label, arrival, offset, position in [
    ("Primary 1", primary_arrivals[0], 1800, (1600, 0.45)),
    ("Primary 2", primary_arrivals[1], 900, (250, 0.80)),
    ("Primary 3 +\ninternal multiple", primary_arrivals[2], 1900, (210, 1.50)),
    ("Primary 4", primary_arrivals[3], 1800, (230, 1.83)),
    ("Surface multiple", surface, 2450, (580, 2.64)),
]:
    j = np.searchsorted(x, offset)
    callout(raw, label, (x[j], arrival[j]), position)

j = np.searchsorted(x, 2600)
internal_nmo = np.interp(internal[j], input_time[:, j], t)
surface_nmo = np.interp(surface[j], input_time[:, j], t)
callout(nmo, "Flat primary", (x[j], primary_times[1]), (450, 0.74))
callout(nmo, "Internal multiple\nnear the primary", (x[j], internal_nmo), (350, 1.28))
callout(nmo, "Surface multiple\nstill curved", (x[j], surface_nmo), (500, 2.57))

# (c) Same parabola in both cases; only the offset-dependent amplitudes change.
# Solve damped least squares on a curvature grid, one frequency at a time.
residual_ms = np.arange(-200, 201, 5)
freqs = np.fft.rfftfreq(len(t), DT)
radon_f = np.zeros((len(residual_ms), len(freqs), 2), dtype=complex)
moveout = np.outer(residual_ms * 1e-3, (x / XMAX)**2)
amp = 1 - 0.85 * x / XMAX
# Match input RMS amplitudes to isolate focusing from overall gain.
amplitudes = np.column_stack([np.full_like(x, np.sqrt(np.mean(amp**2))), amp])
for k in np.flatnonzero((freqs >= 5) & (freqs <= 90)):
    f = freqs[k]
    operator = np.exp(-2j * np.pi * f * moveout.T)
    gram = operator.conj().T @ operator
    damping = 0.01 * np.linalg.eigvalsh(gram)[-1]
    spectrum = (f / 30)**2 * np.exp(-(f / 30)**2 - 2j * np.pi * f * 0.9)
    radon_f[:, k, :] = np.linalg.solve(gram + damping * np.eye(len(residual_ms)),
                                     operator.conj().T @ (spectrum * amplitudes))
radon = np.fft.irfft(radon_f, n=len(t), axis=1)
radon_clip = 0.7 * np.abs(radon).max()
constant, variable = grid[1, :].subgridspec(1, 2).subplots()
for i, (ax, title) in enumerate([(constant, "(c) Radon: constant amplitude"),
                                 (variable, "Radon: amplitude decreases with offset")]):
    show_section(ax, radon[:, :, i].T, residual_ms, t, clip=radon_clip)
    ax.set(title=title, xlabel="Residual moveout at 3000 m (ms)",
           ylim=(1.02, 0.78), yticks=[0.8, 0.9, 1.0])
constant.set_ylabel(r"Intercept time $\tau$ (s)")
variable.tick_params(labelleft=False)

fig.suptitle("Limits of moveout-based demultiple", fontsize=15)
fig.savefig("figures/term02_lec03/term02_lec03_kinematic_limits.png", dpi=150)
