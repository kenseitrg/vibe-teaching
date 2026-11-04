---
title: "Sirgue & Pratt (2004) — Efficient waveform inversion and imaging: frequency selection"
status: draft
type: paper
source_file: wiki/sources/_raw_text/sirgue2003.txt
language: en
concepts:
  - full_waveform_inversion
tags: [fwi, wavenumber-illumination, frequency-selection, resolution, offsets, diffraction-tomography]
---

# Sirgue & Pratt (2004) — Efficient waveform inversion and imaging: a strategy for selecting temporal frequencies

GEOPHYSICS, VOL. 69, NO. 1 (JANUARY–FEBRUARY 2004); P. 231–248. DOI: 10.1190/1.1649391. (PDF stored as `papers/fwi/sirgue2003.pdf`.)

## Overview

The paper that (a) derives the **wavenumber illumination** picture used throughout FWI teaching — which spatial wavenumber a single source–receiver pair at a single frequency constrains — and (b) builds on it a practical **frequency-selection strategy**: in frequency-domain FWI, frequencies can be sampled much more sparsely than the depth-sampling theorem suggests, and the larger the available offset range, the fewer frequencies are needed.

## Key takeaways

- **Single pair → single wavenumber (eq. 11).** Under a homogeneous background + Born + far-field (plane-wave) assumptions, the gradient contribution of one source–receiver pair at one frequency oscillates at a single wavenumber vector

  $$\mathbf{k} \;=\; k_0\,(\hat{\mathbf{s}} + \hat{\mathbf{r}}), \qquad k_0 = \omega/c_0,$$

  where $\hat{\mathbf{s}}$ is the unit vector in the **incident propagation direction (source → scatterer)** and $\hat{\mathbf{r}}$ is the unit vector in the **inverse scattering direction (receiver → scatterer)**. Fig. 1 caption: "The wave vector illuminated is given by the **sum** of the source-to-scatterer wave vector $k_0\hat{\mathbf{s}}$ and the receiver-to-scatterer wave vector $k_0\hat{\mathbf{r}}$."

- **Sum vs difference is a convention, not a dispute.** Diffraction tomography (Devaney 1981; Wu & Toksöz 1987; ultimately Ewald 1921) writes the same scattering vector as a **difference** of the incident and scattered *propagation* directions. Identical vector: the receiver-side unit vector has opposite directions in the two conventions ($\hat{\mathbf{r}}$ points receiver → scatterer, the scattered propagation direction points scatterer → receiver), and flipping it turns the sum into a difference. ⚠️ When drawing *both* vectors pointing back from the scatterer toward source and receiver (the usual FWI-lecture sketch), the update wavenumber is their **sum**.

- **1D (CMP) case (eqs. 17–20).** With symmetric angles $\pm\theta$ from vertical: $k_x = 0$, $k_z = 2 k_0 \alpha$, with

  $$\alpha = \cos\theta = \frac{z}{\sqrt{h^2+z^2}} = \frac{1}{\sqrt{1+R^2}},$$

  $h$ = half offset, $z$ = target depth, $R = h/z$. In lecture notation (illumination angle $\theta_\text{open} = 2\theta$ between the two rays): $|\mathbf{k}|/2\pi = (2f/v)\cos(\theta_\text{open}/2)$.

- **Offset controls the wavenumber band (eqs. 21–23).** For offset range $[0, x_\max]$, one frequency covers vertical wavenumbers $[k_{z\min}, k_{z\max}] = [2k_0\alpha_{\min}, 2k_0]$, with $\alpha_{\min} = 1/\sqrt{1+R_\max^2}$. Near offsets → high wavenumbers (reflectivity scale, down to $\lambda/2$); far offsets → low wavenumbers (tomographic scale). **Large offsets make frequencies redundant** in wavenumber coverage — hence the fewer-frequencies strategy.

- **Frequency selection.** Successive inverted frequencies must abut in wavenumber coverage: choose $\Delta f$ so that the high-wavenumber edge of the lower frequency meets the low-wavenumber edge (set by $R_\max$) of the higher one — the multiscale strategy made cheap. In the 1D scatterer test, a near-offset survey [0, 3] km needs **nine** frequencies (2–8 Hz) where a far-offset survey [0, 10] km needs only **three** (2, 5, 8 Hz); relative to a 50-frequency "time-like" inversion that is ~5× fewer frequencies for the near-offset range and ~16× fewer for the far-offset range. The wide-angle Marmousi test (model truncated at 2 km, effective $x_\max$ = 4 km) inverts only **5, 7, 10 Hz** and still predicts all other data frequencies.

- Connection exploited: the coverage gap versus frequency is the same effect as **NMO/migration stretch** — long offsets overstretch low frequencies' coverage, which is usually a nuisance in imaging but here saves computation.

## Relation to lecture notes

Term 3 Lecture 07 §2.4 (wavenumber illumination, our Figure 7 after their Fig. 1), §2.7 workflow (refraction FWI first), §3.1 resolution and the long-offset / low-frequency requirements. The lecture's "Sum or difference?" aside follows this paper's definitions.

## Related sources

- [Pratt (1999)](pratt1999_frequency_domain_fwi.md) — frequency-domain FWI framework, resolution, starting-model criterion.
- [Jones (2019)](jones2019_fwi_mechanics_tutorial.md) — gradient anatomy and cycle skipping (lecture backbone).
- [Métivier & Brossier (2026)](metivier2026_fwi_nonconvexity_review.md) — where the illumination picture feeds non-linearity mitigations.
