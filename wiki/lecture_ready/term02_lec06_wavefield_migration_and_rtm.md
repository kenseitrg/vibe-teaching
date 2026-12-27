---
title: Term 2 Lecture 06 — Wavefield migration and RTM
status: draft
lecture: term02_lec06
sources:
  - margrave_2006_methods_of_seismic_data_processing
  - gray_et_al_2001_seismic_migration
  - gerritsma_2020_migration
  - robein_2016_kirchhoff
  - robein_2016_rtm
tags: [migration, stolt, phase-shift, reverse-time-migration, velocity-analysis]
---

# Lecture 06 — How do the wavefields meet?

English notes: `lecture_notes/en/term02_lec06_wavefield_migration_and_rtm.en.md`. Companion: `lecture_notes/derivations/term02_lec06/wavefield_migration_derivation.en.md`.

- Start with the 400 ms return from [Lecture 05](term02_lec05_migration_geometry_and_kirchhoff.md). Compare one Stolt remapping to repeated phase shifts; students should predict which operation changes the apex time. See [wavefield migration](../concepts/wavefield_migration.md).
- For a path that turns, ask whether adding more times to a table and adding a propagation direction solve the same problem. Use Gerritsma III pp. 48–49 and 85.
- Return to physical speed. Follow [Robein's RTM sequence](../sources/robein_2016_rtm.md): inject rows, retrieve the 1.0 s snapshot, predict the product at 0.75 s, compare the final shot image against the model and identify unwanted products on pp. 123–125. The toy 200 ms snapshot in the notes is a separate example.
- Slice the Cheops surface at constant offset. Compare a CMP gather and migrated common-image gather. Ask why true vertical velocity with neglected anisotropy can still give far-offset curvature (Robein Ch. 02 pp. 92–98).
- Finish with [sampling and regularization](../concepts/seismic_data_regularization.md), gather QC and production method choice. Compare flatness with well ties. Preview the distinction between imaging with a model and updating a model in [FWI](../concepts/full_waveform_inversion.md).
