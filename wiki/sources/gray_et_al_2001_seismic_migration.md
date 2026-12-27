---
title: "Gray et al. (2001) — Seismic migration problems and solutions"
status: draft
source_type: paper
authors: "Samuel H. Gray, John Etgen, Joe Dellinger, and Dan Whitmore"
year: 2001
source_file: "papers/migration/S. H. Gray, J. Etgen, J. Dellinger, D. Whitmore - Seismic migration problems and solutions.pdf"
lectures: [term02_lec05, term02_lec06]
tags: [migration, kirchhoff-migration, wavefield-extrapolation, reverse-time-migration, velocity-model]
---

# Gray et al. (2001) — Seismic migration problems and solutions

Tutorial review in *Geophysics*, 66(5), 1622–1640. References use **printed pages** (p. 1622 = PDF p. 1). The matching plain-text extraction is under `wiki/sources/_raw_text/`.

## Lecture 05: position, focus and Kirchhoff geometry

- **Time vs depth (pp. 1625–1627, Fig. 5):** Time migration uses a local focusing velocity, not necessarily a physical RMS velocity. Depth migration propagates through an interval-velocity model. Compare the sediments beneath high-velocity Gulf of Mexico salt in Fig. 5a (prestack time migration) and 5b (prestack depth migration): both placement and image quality change. Stretching a time section to depth cannot correct lateral misplacement. Conversely, depth migration can be displayed in time. Layered $v(z)$ phase shift honors ray bending, so “ignores bending” is not a universal definition of time migration.
- **The same summation viewed two ways (pp. 1627–1628, Figs. 6–7):** A sample at time $t$ can come from any point $P$ with $T_s(P)+T_r(P)=t$. At constant velocity this is a lower half-ellipse in 2-D (half-ellipsoid in 3-D); coincident source and receiver give a semicircle (Fig. 6). Hold $P$ fixed instead and vary the trace: its zero-offset response is a hyperbola, along which we sum to image $P$ (Fig. 7). Equation (1), p. 1630, is the 3-D constant-velocity **post-stack** form: the weighted surface integral samples the time derivative of the data at $t=r/c$, where $r$ is surface-to-image distance and $c=v/2$ is the exploding-reflector speed (their $v$). This far-field form omits a near-field term.
- **What can go wrong (pp. 1628–1630, Fig. 9):** The high-frequency approximation assumes large $\omega t$ and is least reliable within a few wavelengths of a source or receiver. A steep summation surface can skip too far in time between traces and undersample the wavelet, even on flat data. Compare the salt flank before and after operator anti-aliasing; reducing the frequencies used on steep parts of the operator costs computation and bandwidth.

**Post-stack modelling check (p. 1624, Fig. 1):** Set reflectors off simultaneously at $t=0$ and use $c=v/2$: the one-way trip then has the same time as the zero-offset round trip along the same path. The model omits returns that travel out and back along different paths. Fig. 1 compares the known overthrust model, the synthetic section and its migrated image; the authors attribute the small image artefacts to the modelling. For a fair test, generate the data with an independent forward modeller of adequate accuracy.

## Lecture 06: which paths does each method retain?

| Method | Physics and trade-off |
|---|---|
| Kirchhoff depth | Fig. 8a (p. 1629): direct surface-to-image summation, flexible aperture and targeted output; typically one or a few arrivals. A single-arrival table can miss a stronger later branch. Multi-arrival variants exist (pp. 1629–1630, 1636). |
| One-way depth continuation | Fig. 8b and Eq. (2) (pp. 1629–1631): propagate recursively from one level to the next, retaining multiple paths within the allowed directions. This solves a different problem from admitting a path that turns back in depth. Steep-dip accuracy also depends on the extrapolator. Fig. 12 (p. 1632) shows why even a spatially localized shot needs a wide computational grid. |
| Stolt, phase shift, PSPI | Pp. 1633–1634, Eq. (3): for a propagating component the depth-step factor is $e^{ik_z\Delta z}$ with $k_z^2=(\omega/c)^2-k_x^2-k_y^2$ in post-stack half-speed notation. Stolt remaps the spectrum at constant velocity; phase shift can change the velocity at each depth. PSPI uses several reference velocities per step and interpolates in space, trading more transforms for lateral variation. Fig. 14 is a **turning-wave phase-shift extension** showing overhung salt faces, not a result of a standard single-direction depth march. |
| Two-way RTM | Pp. 1632–1633: step in time, not depth, to keep all propagation directions. Fig. 13 shows backward reconstruction and the $t=0$ image for the **post-stack** exploding-reflector case; use [Robein (2016)](robein_2016_rtm.md) for prestack snapshot correlation. Finite-difference stability, numerical dispersion, large apertures and unwanted reflections at sharp contrasts still matter. The paper's 3-D operation count scales as $N_tN_xN_yN_zN_{\mathrm{fd}}$ per shot; its $f_{\max}^4$ estimate assumes a fixed physical domain, record length and stencil size, with grid and time increments shrinking as frequency rises. |

**Teaching comparison:** Use Fig. 8 to ask whether a missing event is a dropped arrival or an excluded direction. In Fig. 17 (p. 1637), compare the known 4,500 m subsalt depth slice with common-receiver wavefield and Kirchhoff results; the wavefield result is clearer in this example. The paper's 2001 production economics are historical, not a fixed modern cost ranking.

**Model QC (pp. 1626, 1635–1636, Fig. 16):** A wrong model can yield flat prestack image gathers. In multipathing, even the correct model need not yield uniformly flat gathers with migration alone. Residual moveout can come from velocity errors anywhere along the contributing paths, not just directly above the image point. Combine gather flatness and focus with independent geological or well constraints; neither a sharper image nor a more accurate propagator guarantees correct depth.
