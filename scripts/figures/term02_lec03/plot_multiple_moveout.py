"""Compare two events at equal zero-offset time, before and after primary NMO."""
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2000, 201)  # full offset (m)
vw, vp = 1500, 2300  # water and effective primary NMO velocities (m/s)
t0 = 0.8  # 300 m of water: seabed at 0.4 s, first multiple at 0.8 s
fig, (raw, corrected) = plt.subplots(1, 2, figsize=(10, 6), layout='constrained')
for velocity, name, color in [(vw, 'First water-bottom multiple', '#D55E00'),
                              (vp, 'Deeper primary', '#0072B2')]:
    time = np.hypot(t0, x / velocity)
    after = np.sqrt(time**2 - (x / vp)**2)
    for ax, curve in [(raw, time), (corrected, after)]:
        ax.plot(x, curve, label=name, color=color, lw=3)
        ax.set(xlabel='Source–receiver offset (m)', ylim=(1.62, 0.74))
        ax.grid(alpha=0.25)
raw.set(title='Recorded arrivals', ylabel='Arrival time (s)')
corrected.set(title='After NMO at the primary velocity', ylabel='Corrected time (s)')
raw.legend(loc='lower left')
fig.suptitle('Same arrival time at zero offset, different moveout')
fig.savefig('figures/term02_lec03/term02_lec03_multiple_moveout.png', dpi=150)
