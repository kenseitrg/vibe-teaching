---
title: Kirchhoff migration and structural positioning
status: draft
sources:
  - margrave_2006_methods_of_seismic_data_processing
  - gerritsma_2020_migration
  - robein_2016_kirchhoff
  - gray_et_al_2001_seismic_migration
tags: [migration, diffraction, kirchhoff, traveltime, image-gathers]
---

# Kirchhoff migration and structural positioning

[Normal moveout](normal_moveout.md) corrects the time variation with offset. A stack leaves each trace at its midpoint. Migration tests a subsurface location against many traces, so it can also change the lateral position. In constant velocity, the normal to a dipping plane meets it updip of the observing station. The apparent slope after stretching zero-offset time to $vt/2$ equals the **sine** of true dip, not its tangent (Margrave 8-6).

## What stays fixed?

For trace $j$, let $T_j(P)=T_{s_j}(P)+T_{r_j}(P)$ and let $q_j$ be the appropriately filtered data. A Kirchhoff implementation evaluates

$$I(P)=\sum_j W_j(P)q_j(T_j(P)).$$

- Fix $P$: take one interpolated sample per trace along a diffraction curve or surface, weight and sum.
- Fix a sample: deposit its contributions over the isochron in the image. At constant velocity this is an ellipse in a 2-D section, or a circle for coincident source and receiver, restricted to the subsurface. Finite sampling broadens each locus. Matched interpolation, weights and aperture give the same sum in either order.

For zero offset and constant velocity $v$, $T^2=\tau^2+4(m-x_P)^2/v^2$ with $\tau=2z_P/v$. The factor four belongs to **midpoint distance**, not full source–receiver offset. The full pre-stack surface in midpoint, offset and time is the Cheops pyramid (Gerritsma I, pp. 127–128).

## Decisions and diagnostics

- **Time vs depth:** conventional time migration assumes locally 1-D propagation within an aperture. A lateral contrast can skew the true curve; a time-to-depth stretch cannot correct its lateral error. Depth migration follows the spatial interval-velocity model.
- **Aperture:** too narrow excludes steep energy; poorly sampled steep parts cause operator [aliasing](aliasing.md). A burst on one trace produces a visible arc rather than cancelling in the sum.
- **Pre-stack:** retain migrated offsets, inspect residual moveout and revisit the [velocity model](velocity_analysis.md) before stack. Flatness is not a depth tie. See Robein Ch. 02 pp. 56, 101 and Gray et al. Fig. 16.
- **Path selection:** one arrival per table entry can discard a stronger branch. Multi-arrival Kirchhoff exists. Compare [wavefield migration](wavefield_migration.md) for a different way to retain arrivals.

Teaching sequence: [Lecture 05](../lecture_ready/term02_lec05_migration_geometry_and_kirchhoff.md).
