---
title: "Gerritsma (2020) — Migration and Velocity Model Building: Migration, Parts I–III"
status: draft
source_type: course
authors: "Piet Gerritsma"
year: 2020
lectures: [term02_lec05, term02_lec06]
tags: [migration, kirchhoff, time-imaging, depth-imaging, multipathing, image-gathers]
---

# Gerritsma — Migration and Velocity Model Building

EAGE short course, 1–3 July 2020 (Part I p. 1). References are **1-based PDF pages within each part**, not continuous slide numbers. Local PDFs: `papers/migration/Gerritsma - 01-migration_1 [Compatibiliteitsmodus].pdf`, `Gerritsma - 02-migration_2 [Compatibiliteitsmodus].pdf`, and `Gerritsma - 03-migration_3 [Compatibiliteitsmodus].pdf`. Extracts: `_raw_text/gerritsma_2020_migration_part{1,2,3}.txt`.

## Geometry and the two Kirchhoff views

- **Dips and bow ties (I pp. 21–24, 43–46, 56; III p. 168).** The dipping-bed example replaces the same segment with 6, 11, 21 and 101 point diffractors (100, 50, 25 and 5 m spacing); the reflection emerges as the envelope of their diffraction curves. For constant velocity, zero offset and a line along dip, the relation between true dip $\delta$ and apparent dip $\alpha$ on an equally scaled apparent-depth section is $\sin\delta=\tan\alpha$. On I p. 56 (Bednar’s Fig. 5), **one reflector with two synclines** makes two bow ties; the isochron envelopes reconstruct its shape even without correct amplitudes. Show the top panel first and ask students how many beds they see.
- **What stays fixed? (III pp. 32–40, 168–175; I p. 133).** For fixed source $s$, receiver $r$ and sample time $t$, spread the sample over the image-space locus $T_s(P)+T_r(P)=t$. In 2-D constant velocity this is a lower half-ellipse with foci $s,r$ (a semicircle at zero offset). For fixed image point $P$, vary the trace $j$ and gather its data at $T_j(P)=T_{s_j}(P)+T_{r_j}(P)$. A discrete form of the weighted diffraction stack is $I(P)=\sum_j W_j(P)q_j(T_j(P))$, with filtered data $q_j$ and the sum limited to the aperture. Scatter and gather implement the same migration if weights, interpolation and aperture match. III pp. 171–175 also call an **output-oriented modelling** sum an *isochron stack*; this is not the same operation as spreading data into the image along isochrons, and migration is not an exact inverse.
- **Where the weights enter (III pp. 4–10, 15–16, 40–42).** The planar Rayleigh II back-propagation example (p. 10) applies a normal derivative to a kernel sampling surface pressure at $t+R/c$ with geometric factor $1/R$; its far-field frequency-domain form has a factor proportional to $i\omega z/(cR^2)$, up to convention and constants. This illustrates differentiation, spreading and obliquity, not a universal 2-D amplitude filter. In ray-based depth migration the eikonal controls travel time and the transport equation controls amplitude; stored tables generally need interpolation.

## Cheops, time versus depth, and gathers

**I pp. 124–135.** In a constant physical velocity $v$, for $L=m-x_P$, half-offset $h=X/2$ and $\tau=2z_P/v$, the double-square-root time is

$$T(m,X;P)=\sqrt{(\tau/2)^2+(L-h)^2/v^2}+\sqrt{(\tau/2)^2+(L+h)^2/v^2}.$$

At fixed $P$ this gives the **data-space** pyramid of Cheops (p. 128): slice at $X=0$ for the zero-offset hyperbola, at fixed nonzero $X$ for a common-offset curve, or at $m=x_P$ for the NMO-like hyperbola $T^2=\tau^2+X^2/v^2$. Depth migration uses one-way times through a spatial interval-velocity model. Conventional time migration uses local “multi-1D” columns: parameters change between image locations, but not laterally within an operator aperture. A local layered ray-traced operator is also possible (p. 124); time migration does not necessarily mean straight rays.

**Position versus focus (I pp. 129–132, 140, 147–155).** Biondi’s above-/below-salt wavefield panels show why a symmetric hyperbola is a poor match below salt; p. 132 overlays a numerical eikonal time for comparison. The point and triangular-target examples (pp. 153–154) mark true lateral positions and show offset-dependent displacement beneath a dipping interface. Vertical time-to-depth conversion cannot repair lateral mispositioning. I pp. 60, 147–148 show the common-offset image-gather construction and distinguish residual moveout from a shifted zero-offset depth: align events across offsets, but check placement independently. The 15°/60° aperture and ±10%/±20% velocity-error comparison (I p. 91) is a focusing test at the extrapolation depth, not a depth-accuracy test.

## Multipathing and wavefield cross-checks

**III pp. 27–28, 41–49, 56–61, 84–90.** Marmousi ray fans and wavefronts show triplications; p. 48 compares minimum-time and maximum-amplitude operators at two points, and p. 49 shows an all-arrival ray-Born image and its differences from first- and strongest-arrival results. A single time per surface–image pair drops branches; Kirchhoff can use multiple arrivals if they are traced, identified and carried with suitable weights and phase. A turning ray is a distinct issue: the salt-overhang example (p. 85) is accessible to Kirchhoff if turning paths are included, but not to a conventional single-direction depth march along the entire path.

**II pp. 63–67, 104–106, 116–123; III pp. 148–152.** The exploding reflector uses $c=v/2$ and coincident source–receiver paths to match zero-offset two-way times, not true amplitudes or all zero-offset paths. Part II contrasts constant-velocity Stolt mapping, phase shift for $v(z)$, and PSPI for lateral variation. III pp. 148–152 switch to physical shot RTM: forward source, backward receiver, same-time cross-correlation; model-generated reflections can produce low-wavenumber artifacts.

**Companion:** [Robein (2016)](robein_2016_kirchhoff.md), Ch. 02 pp. 56–101 for common-offset migration and residual moveout; Ch. 03 pp. 13–20 for the field-data test of the multi-1D assumption.
