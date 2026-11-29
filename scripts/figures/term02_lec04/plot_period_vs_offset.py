"""Compare water-layer round-trip time, recorded spacing, and tau-p spacing.

A slanted ray takes longer to make a round trip than a vertical ray.
At fixed offset, successive multiples arrive at different angles; the
spacing between the first two arrivals decreases with offset in this
example. At fixed ray parameter p, the intercept-time spacing is constant
along the trace, so each p-trace can use its own prediction gap.
"""

import numpy as np
import matplotlib.pyplot as plt

H, VW = 100.0, 1500.0
DT0 = 2 * H / VW                     # vertical round trip = 0.1333 s
DT = 0.002
TMAX = 2.2
F_DOM = 40.0


def ricker(f_dom, n, dt):
    t = (np.arange(n) - (n - 1) / 2) * dt
    return (1 - 2 * (np.pi * f_dom * t) ** 2) * np.exp(-(np.pi * f_dom * t) ** 2)


fig, (ax1, ax2, ax3) = plt.subplots(
    1, 3, figsize=(15, 6), gridspec_kw={"width_ratios": [1, 1.35, 1]}
)
# Reserve space below the axis labels for the three panel captions.
fig.subplots_adjust(left=0.06, right=0.98, bottom=0.25, top=0.85, wspace=0.35)

# --- left: raypaths ----------------------------------------------------------
ax1.axhspan(0, H, color="#cfe8ff", alpha=0.85)
ax1.axhspan(H, 150, color="#d9c9a8", alpha=0.9)
ax1.axhline(0, color="k", lw=2)
ax1.axhline(H, color="saddlebrown", lw=2)
angles = [5, 25, 45, 60]
colors = plt.cm.viridis(np.linspace(0.10, 0.65, len(angles)))
for color, angle in zip(colors, angles):
    xw = H * np.tan(np.radians(angle))
    ax1.plot([0, xw, 2 * xw], [0, H, 0], color=color, lw=2)
    # Put the label above the exit point, outside the raypaths.
    ax1.annotate(f"{angle}°", (2 * xw, 0), xytext=(0, 8),
                 textcoords="offset points", ha="center", va="bottom",
                 fontsize=11, fontweight="bold", color=color)
ax1.plot(0, 0, "*", ms=12, color="darkorange", zorder=5)
ax1.set_xlim(-25, 385)
ax1.set_ylim(135, -25)
ax1.set_yticks([0, 25, 50, 75, 100, 125])
ax1.set_xlabel("Source–receiver offset (m)", fontsize=12)
ax1.set_ylabel("Depth (m)", fontsize=12)
ax1.set_title("(a) Water-layer round trips", fontsize=13, pad=10)

# --- middle: reverberation train in a CMP -------------------------------------
t = np.arange(int(TMAX / DT)) * DT
offsets = [0, 900, 1800]             # m
colors = ["#222222", "#0072B2", "#B74B00"]
wav = ricker(F_DOM, 41, DT)
# A deeper primary and eight water reverberations, each on its own hyperbola.
zero_offset_times = 0.5 + np.arange(9) * DT0
for xoff, color in zip(offsets, colors):
    tr = np.zeros_like(t)
    arrival_times = np.hypot(zero_offset_times, xoff / VW)
    for n, arrival in enumerate(arrival_times):
        amp = 0.75 ** n
        i0 = int(round(arrival / DT)) - len(wav) // 2  # align peak with arrival time
        if i0 + len(wav) < len(t):
            tr[i0:i0 + len(wav)] += amp * wav
    # Limit wiggle width so each trace has clear space for its bracket and label.
    ax2.plot(xoff + 155 * tr / np.abs(tr).max(), t, color=color, lw=1.15)
    first, second = arrival_times[:2]
    spacing = second - first
    midpoint = (first + second) / 2
    ax2.errorbar(xoff + 210, midpoint, yerr=spacing / 2, fmt="none",
                 color=color, capsize=4, capthick=1.4, elinewidth=1.4)
    ax2.text(xoff + 270, midpoint, f"{spacing * 1e3:.0f} ms", va="center",
             fontsize=11, fontweight="bold", color=color)
ax2.set_xlim(-180, 2460)
ax2.set_ylim(2.1, 0.35)
ax2.set_ylabel("Arrival time (s)", fontsize=12)
ax2.set_xticks(offsets)
ax2.set_xlabel("Source–receiver offset (m)", fontsize=12)
ax2.set_title("(b) Arrival spacing at fixed offset", fontsize=13, pad=10)

# --- right: period in intercept time tau --------------------------------------
p = np.linspace(0, 1 / VW * 0.999, 400)          # s/m
dt_tau = DT0 * np.sqrt(1 - (p * VW) ** 2)
ax3.plot(p * 1e3, dt_tau * 1e3, lw=2.4, color="seagreen", zorder=3)
ax3.axhline(DT0 * 1e3, color="0.45", lw=1.4, ls=":")
ax3.set_ylim(0, 145)
ax3.set_xlabel(r"Ray parameter $p$ (ms/m)", fontsize=12)
ax3.set_ylabel(r"Intercept-time spacing $\Delta\tau$ (ms)", fontsize=12)
ax3.set_title(r"(c) Period on each $\tau$–$p$ trace", fontsize=13, pad=10)
ax3.grid(alpha=0.3)

fig.suptitle("Water-layer multiples: arrival spacing and the prediction gap",
             fontsize=17, fontweight="bold", y=0.97)
captions = [
    "Larger angles give longer round trips.\n"
    "Angles are measured from vertical.\n"
    "Depth scale is exaggerated.",
    "Brackets mark the first two arrivals.\n"
    "Their spacing shrinks as offset increases.",
    r"One prediction gap per $p$-trace:" "\n"
    r"$\Delta\tau(p) = \Delta t_0\sqrt{1 - p^2 v_w^2}$" "\n"
    f"Dotted line: vertical period ({DT0 * 1e3:.0f} ms).",
]
for ax, caption in zip((ax1, ax2, ax3), captions):
    panel = ax.get_position()
    fig.text((panel.x0 + panel.x1) / 2, 0.14, caption,
             ha="center", va="top", fontsize=11, color="0.25", linespacing=1.55)

fig.savefig("figures/term02_lec04/term02_lec04_period_vs_offset.png", dpi=150)
print("saved term02_lec04_period_vs_offset.png")
