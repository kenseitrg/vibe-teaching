---
title: Term 2 Lecture 05 — Migration geometry and Kirchhoff migration
status: draft
lecture: term02_lec05
sources:
  - margrave_2006_methods_of_seismic_data_processing
  - gerritsma_2020_migration
  - robein_2016_kirchhoff
  - gray_et_al_2001_seismic_migration
tags: [migration, dip, diffraction, kirchhoff, velocity]
---

# Lecture 05 — Where does a reflection belong?

English notes: `lecture_notes/en/term02_lec05_migration_geometry_and_kirchhoff.en.md`. Companion: `lecture_notes/derivations/term02_lec05/kirchhoff_migration_derivation.en.md`.

1. Hide the image below the synthetic bow tie. Ask for the number of beds before showing the model. For a 50 ms change over 100 m at 2,000 m/s, distinguish the plotted 26.6° from the geological 30° (Margrave 8-6).
2. Separate [NMO](../concepts/normal_moveout.md) from imaging. Use the exploding-reflector construction only for the zero-offset example. A time-to-depth conversion is not a lateral relocation. Show Robein's Browse Basin comparison at a common display coordinate (Ch. 03 pp. 13–17).
3. For [Kirchhoff migration](../concepts/kirchhoff_migration.md), mark the same samples in both domains. The 400 m point at 2,000 m/s gives 400 ms at zero lateral distance and 500 ms at 300 m. The two migration loops are equivalent when their discrete weights match; neither is an exact inverse of acquisition.
4. Demo: use `model_single_diffraction(0, 400)` and `migrate_kirchhoff` in `../experiments/migr_python/migr_demo/`. Use identical data for all three velocities. Its time-domain weights are illustrative, not the planar 3-D integral.

**Bridge to [Lecture 06](term02_lec06_wavefield_migration_and_rtm.md):** Gerritsma III pp. 48–49 compare first, strongest and multiple arrivals. What should the traveltime table store if the second arrival matters most?
