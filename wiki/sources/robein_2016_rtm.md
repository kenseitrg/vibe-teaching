---
title: "Robein (2016) — Reverse-time migration: wavefield reconstruction and imaging"
status: draft
source_type: course slides
authors: "Étienne Robein"
year: 2016
source_files:
  - slides/raw/migration/RTM_WEM.pdf
  - slides/raw/migration/rtm.pdf
lectures: [term02_lec06]
tags: [migration, reverse-time-migration, wavefield-extrapolation, imaging-condition, artefacts]
---

# Robein (2016) — Reverse-time migration

Étienne Robein, *Seismic Depth Imaging and Anisotropic Velocity Model Building: a review*, EAGE 2016 training. References below are **PDF pages**. `RTM_WEM.pdf` (127 pp.) includes receiver back-propagation and artefacts; `rtm.pdf` (43 pp.) replays the correlation sequence (long pp. 80–122). Text extracts: `wiki/sources/_raw_text/RTM_WEM.txt` and `wiki/sources/_raw_text/rtm.txt`. Timing labels and some equations are embedded in figures; the visual references below were checked against rendered pages.

## Follow one shot through the image

1. **Forward model the source.** Fire the known wavelet at the shot point and propagate in the velocity model with the two-way wave equation. Save or reconstruct the source field $u_s(P,t)$ for use during the reverse pass. Long p. 78 explicitly retrieves the stored source snapshot at **1.0 s**. Use physical velocity, not the half velocity of the post-stack exploding-reflector model.
2. **Reconstruct the receiver field.** Starting at late recording time, inject successive rows of the shot gather at the receivers in reverse order. Long pp. 2–5 show the direct-arrival mute and illustrate the boundary input with the **1.4 s** row of Shot 1500; pp. 45 and 63 show the reconstructed field at **0.63 s** and **0.30 s**. The labels “Down” and “Up” name the source and receiver fields but do not restrict either field to one propagation direction.
3. **Multiply at the same physical time.** On long pp. 78–82 (short pp. 1–3), match the red source snapshot with the blue receiver snapshot at 1.0 s. Multiply corresponding grid samples (green panel) and add the signed result to the running shot image (grey panel). With uniform time step $\Delta t$, the zero-lag cross-correlation is, up to scale,

   $$I_{\mathrm{shot}}(P)=\Delta t\sum_n u_s(P,t_n)\,u_r(P,t_n).$$

   Long p. 82 says the example computes every millisecond and shows only one step in twenty. Long p. 86 (short p. 7) gives the clearest marked overlap, at **0.75 s**. Ask students to locate the overlap before revealing the product. Long pp. 121–122 (short pp. 42–43) show the finished single-shot image, the original shot gather, and the velocity model/aperture. A survey image combines many shot contributions.

**Amplitude caveat (long pp. 79, 86):** Dividing by the source field is unstable where it vanishes. Use p. 79 for that motivation and p. 80 for the product rule, not p. 79 as a normalization recipe. Unnormalized correlation depends on illumination; the displayed product is an image contribution, not a calibrated reflection coefficient.

## What else correlates?

- **Long p. 48:** The back-propagated field does not stop at the reflector that generated the recorded arrival. It continues through the model, and a model interface can also generate a reflected branch.
- **Long pp. 123–125:** Contrast the intended coincidence on p. 86 with two unwanted same-direction products: an unwanted upgoing source-field branch with a true reconstructed upgoing branch (p. 124), and a true downgoing source branch with an unwanted downgoing receiver-field branch (p. 125). As these contributions accumulate, the shot image develops near-vertical, long-wavelength noise.
- **Long pp. 126–127:** The real-data comparison credited to Whitmore (2013, EAGE abstract Tu 11 06) shows correlation on p. 126 and an inverse-scattering imaging condition on p. 127. Use it as an example of artefact reduction, not a guarantee or a derivation.

## Board example for Lecture 06

For a point at 400 m with coincident source and receiver directly above it and $v=2{,}000$ m/s, the source arrives at 200 ms. Back-propagate the 400 ms return by 200 ms: at physical time 200 ms both fields reach the point. This course example (not a slide measurement) connects the snapshot product to the Kirchhoff condition $T_s+T_r=400$ ms. For propagation and cost trade-offs, see [Gray et al. (2001)](gray_et_al_2001_seismic_migration.md).
