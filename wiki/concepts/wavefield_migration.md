---
title: Wavefield continuation and reverse-time migration
status: draft
sources:
  - margrave_2006_methods_of_seismic_data_processing
  - gerritsma_2020_migration
  - gray_et_al_2001_seismic_migration
  - robein_2016_rtm
tags: [migration, stolt, phase-shift, wave-equation, reverse-time-migration]
---

# Wavefield continuation and reverse-time migration

Separate **propagation** (reconstruct the wavefield somewhere else) from the **imaging condition** (choose what information to keep). [Kirchhoff migration](kirchhoff_migration.md) uses traveltimes and weights; wavefield methods propagate amplitudes and phase on a grid.

## Post-stack zero-offset approximation

Let reflector points emit simultaneously at speed $c=v/2$. This matches the time of a physical round trip along the same path. Continue surface observations $u(x,0,t)$ and record $u(x,z,0)$ at each depth. With $z$ down and inverse Fourier phase $k_x x+\omega t$, the upgoing positive-frequency branch has $k_z=\sqrt{(\omega/c)^2-k_x^2}$.

- **Stolt:** remap the [F–K spectrum](fk_transform.md) from frequency to vertical wavenumber at fixed horizontal wavenumber. One mapping needs constant $c$.
- **Phase shift:** apply $e^{ik_z\Delta z}$ successively with each layer's speed. The $\omega/c$ part advances time; the remainder focuses. For lateral variation, PSPI interpolates in space between fields extrapolated at reference speeds.
- **One-way finite differences:** approximate the square root and use local coefficients. Angular error, finite-grid dispersion and loss of turning paths have different causes. A two-way solver may also use finite differences.

## Pre-stack shot RTM

Use physical $v$. Propagate the known source forward, reconstruct receiver data backward, and at matching physical times accumulate $I_s(P)=\Delta t\sum_n u_s(P,t_n)u_r(P,t_n)$. Sum shot images. This condition rewards coincidence; it does not identify which branches collided. Model reflections can give same-direction correlations and long-wavelength artifacts. The source field must be available in reverse order, a storage versus recomputation trade-off.

See [Robein's marked snapshot and artifacts](../sources/robein_2016_rtm.md), [Gray et al. on path limitations](../sources/gray_et_al_2001_seismic_migration.md) and [Lecture 06](../lecture_ready/term02_lec06_wavefield_migration_and_rtm.md). Contrast with [FWI](full_waveform_inversion.md): RTM here back-propagates processed data for an image; FWI back-propagates a misfit-dependent residual to update model parameters.
