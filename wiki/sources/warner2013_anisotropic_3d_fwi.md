---
title: "Warner et al. (2013) — Anisotropic 3D full-waveform inversion"
status: draft
type: paper
source_file: wiki/sources/_raw_text/warner2013.txt
language: en
concepts:
  - full_waveform_inversion
  - fwi_cycle_skipping
tags: [fwi, cycle-skipping, starting-model, low-frequency, multiscale, anisotropy, tti, tomwelliten-alpha, quality-assurance]
---

# Warner et al. (2013) — Anisotropic 3D full-waveform inversion

Warner, M., Ratcliffe, A., Nangoo, T., Morgan, J., Umpleby, A., Shah, N., Vinje, V., Štekl, I., Guasch, L., Win, C., Conroy, G., & Bertrand, A. (2013). Anisotropic 3D full-waveform inversion. *Geophysics*, 78(2), R59–R80. DOI: 10.1190/geo2012-0338.1. (PDF stored as `papers/fwi/warner2013.pdf`.)

## Overview

The landmark demonstration of FWI on a **3D anisotropic field data set**: a 4C ocean-bottom survey over the Tommeliten Alpha gas-cloud field (North Sea), inverted in six narrow frequency bands (3.0–6.5 Hz) with a time-domain finite-difference TTI acoustic solver. Equally important for teaching, it codifies the **practical FWI workflow** — a generic 13-step recipe — and the **quality-assurance logic for cycle skipping**: because FWI is a local optimization, the starting model must predict data within **half a cycle** of the field data at the starting frequency, and this must be verified, not assumed.

⚠️ **Not the AWI paper.** This 2013 paper combats cycle skipping the "classical" way (starting-model QA + lowest usable frequency + multiscale bands). Adaptive waveform inversion is the follow-up theory paper, Warner & Guasch (2016) — a separate citation in our notes.

## Key takeaways

- **Half-cycle criterion (§ "Choosing the starting frequency").** FWI only solves a local inversion; it can reach the global minimum only if the starting model predicts data that "differ by no more than half a cycle from the field data, at least for the vast majority of dominant arrivals." Start the inversion at the **lowest usable frequency** (following Bunks et al. 1995 multiscale and Sirgue & Pratt 2004 frequency selection): too low wastes S/N, too high risks cycle skipping into an entirely wrong model.

- **Cycle-skipping QA (Shah et al. 2012 approach).** Extract the wrapped phase of the amplitude-normalized residual wavefield, trace by trace, windowed on dominant arrivals, at the lowest usable frequency; plot it in common-receiver gathers. **Coherent spatial structure = cycle skipping diagnostic**, both in the starting model and in its evolution during inversion. This is the paper's operational answer to "how do I know my starting model is good enough?"

- **Starting frequency from data, not habit.** Marine hydrophone data often contain much lower usable frequencies than assumed (provided analog/digital de filters did not remove them in the field). What matters is **low-frequency S/N**, not absolute amplitude; phase plots per source at candidate frequencies show coherent circles where source-generated signal survives (their Figure 6: usable at 3.6 Hz, marginal at 3.0 Hz).

- **Generic 13-step workflow (their list, p. R65–R66).** Physics simplification acceptable only if refracted arrivals cover the target → field data must contain low-frequency, long-offset, turning arrivals (else FWI degenerates into "iterated least-squares RTM") → determine starting frequency → build starting model (+ anisotropy) → build source wavelet → **verify half-cycle adequacy before inverting** → preprocess → modelling/inversion strategy → invert with continued QA → validate against wells/reflection geometry/CIG flattening → RTM with the recovered model.

- **Efficiency: sparse random sources.** Only 80 randomly chosen sources per iteration (1440 reciprocal sources total; reciprocity halves the modelling), 18 iterations per band → each source used once per band, ~**5–10× cheaper** than using all sources every iteration. For fixed compute, "more iterations and fewer sources per iteration" wins — a simple alternative to phase-encoded composite shots, with no cross-talk.

- **Multiscale bands.** Six data-adaptive low-pass bands: 3.0, 3.5, 4.1, 4.8, 5.6, 6.5 Hz, ~108 sparse iterations total. Top frequency chosen where macrovelocity and reflectivity resolutions coincide (~7 Hz effective in the PZ-summed reflection data) — pushing FWI higher costs more and adds little for subsequent RTM (risking acquisition footprint when the wavelength shortens below the cable separation).

- **Resolution (their § on resolution).** Local resolution ≈ **λ/2** — e.g. ~115 m at 6.5 Hz for v = 1500 m/s — consistent with the wavenumber-illumination bound of Sirgue & Pratt (2004); near the seafloor, evanescent/evanescent-like waves can beat λ/2, with resolution set by acquisition geometry instead.

- **Anisotropy is part of the starting model.** TTI acoustic solver (two coupled second-order equations, Alkhalifah/Duveneck style); starting ε up to 20% from reflection tomography. Anisotropy errors otherwise alias into isotropic-velocity errors.

- **Results.** FWI reveals shallow high-velocity channels, sharpens and intensifies the low-velocity gas-cloud region with fingers matching gas-filled faults seen in reflection data; better well match, flatter CIGs, and clear RTM image uplift. Multiples and ghosts were **retained** in the inverted (hydrophone) field data — the modelling absorbs them.

- **Pitfalls framing.** "FWI is not yet a particularly robust procedure, and it does not normally fail elegantly" — the reduction of the objective function is no proof of a correct model; rigorous QA before/during/after is what makes FWI practical.

## Relation to lecture notes

Term 3 Lecture 07:

- **§2.6 (non-linearity and cycle skipping)** — the half-cycle criterion, the local-minimum framing, and the citation "(Warner et al. 2013)".
- **§2.7 (work-arounds)** — the classical work-arounds this paper embodies: start at the lowest usable frequency, multiscale frequency continuation, long-offset/refraction-first; contrasts with the modified-misfit family (AWI belongs to Warner & Guasch 2016).
- **§3.1 / Figure 7** — the λ/2 resolution bound, and the Tommeliten Alpha story (FWI model + RTM uplift) used as the flagship field-data example.
- **§4.2** — "cycle skipping and the starting model" repeats the QA message.

## Related sources

- [Warner & Guasch (2016)](https://doi.org/10.1190/geo2015-0397.1) — adaptive waveform inversion theory (the AWI follow-up; no wiki page yet).
- [Sirgue & Pratt (2004)](sirgue2004_frequency_selection.md) — wavenumber illumination and the frequency-selection strategy Warner et al. follow.
- [Pratt (1999)](pratt1999_frequency_domain_fwi.md) — frequency-domain FWI foundations; starting-model criterion.
- [Jones (2019)](jones2019_fwi_mechanics_tutorial.md) — tutorial treatment of the same cycle-skipping logic.
- [Métivier & Brossier (2026)](metivier2026_fwi_nonconvexity_review.md) — taxonomy of non-linearity mitigations, situating this paper's approach.
