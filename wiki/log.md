# Wiki Log

Chronological record of ingests, queries, and lint passes.

## [2026-07-25] ingest | MBWP materials for Term 3 Lecture 5

Ingested Model-Based Wavelet Processing (MBWP) materials from converted PPTX files:

**Source pages created (6):**
- `wiki/sources/brown_et_al_mbwp_update_2008.md` — Hart & Hootman (2008): MBWP Update 2008 (theoretical foundation, VSP validation, mixed-source surveys)
- `wiki/sources/hootman_abitbol_mbwp_model_equations.md` — Hootman & Abitbol (2008): MBWP Model Equations (mathematical foundation, wavelet components)
- `wiki/sources/mbwp_step1_initial_operator.md` — Abitbol & Hootman (2009): MBWP Step 1 (initial operator creation workflow)
- `wiki/sources/mbwp_step2_estimating_parameters.md` — Hootman & Abitbol (2009): MBWP Step 2 (Q and S/N parameter estimation)
- `wiki/sources/mbwp_step3_final_operator.md` — Abitbol & Hootman (2009): MBWP Step 3 (final operator creation and export)
- `wiki/sources/brown_dp3_mbwp_module.md` — David Brown: DP3 MBWP Module (deconvolution training, coloured deconvolution)

**Concept page created (1):**
- `wiki/concepts/model_based_wavelet_processing.md` — Comprehensive MBWP concept page covering theory, workflow, advantages over SCD

**Raw texts extracted to `wiki/sources/_raw_text/`:**
- David Brown - DP3 MBWP Module.pptx
- MBWP Model Equations.pptx
- MBWP Step 1 - Initial Operator.pptx
- MBWP Step 2 - Estimating Parameters.pptx
- MBWP Step 3 - Final Operator.pptx
- MBWP Update 2008.pptx

**Lecture-ready page updated:**
- `wiki/lecture_ready/term03_lec05_broadband_deconvolution.md` — expanded Section 4 (Land Data Processing — MBWP) with:
  - New subsections 4.5 (MBWP Theory) and 4.6 (MBWP Workflow)
  - References to all 6 new MBWP source pages
  - Links to new MBWP concept page
  - Comparison table: SCD vs MBWP

**Materials covered:**
- MBWP theoretical foundation: wavelet modeling from physical components (source, Q, detector, instrument)
- MBWP workflow: 3-step process (initial operator → parameter estimation → final operator)
- Advantages over SCD: non-minimum-phase correction, explicit Q modeling, noise modeling
- Validation methods: VSP measurements, mixed-source survey consistency
- Practical considerations: when to use MBWP, integration with other processes

**Next steps for lecture:**
- Create lecture outline and notes
- Create figures (MBWP workflow diagram, SCD vs MBWP comparison)
- Russian translation

## [2026-07-25] ingest | Term 3 Lecture 5 — broadband deconvolution sources

Ingested materials for Term 3 Lecture 05 (Broadband Deconvolution):

**Source pages created (8):**
- `wiki/sources/cgg_odt04_deconvolution_part2_signature.md` — CGG ODT04 Part 2: Signature Deconvolution (designature, de-bubble, zero-phasing, bootstrap deghosting)
- `wiki/sources/cgg_odt04_deconvolution_part3_demultiple.md` — CGG ODT04 Part 3: Deconvolution as De-multiple (predictive decon for water-layer reverberations)
- `wiki/sources/amundsen_zhou_2013_deghosting.md` — Amundsen & Zhou (2013): Low-frequency seismic deghosting
- `wiki/sources/li_et_al_2020_sparse_deghosting.md` — Li et al. (2020): Simultaneous receiver-side deghosting and denoising
- `wiki/sources/ghosh_2000_ghost_deconvolution.md` — Ghosh (2000): Deconvolving the ghost effect of the water surface
- `wiki/sources/lindsey_1960_ghost_elimination.md` — Lindsey (1960): Elimination of seismic ghost reflections
- `wiki/sources/monk_2020_broadband_seismic.md` — Monk (2020): Broadband Seismic chapter from SEG Distinguished Instructor Short Course
- `wiki/sources/zhang_yuan_2019_robust_deconvolution.md` — Zhang & Yuan (2019): Robust surface-consistent deconvolution

**Concept pages created (3):**
- `wiki/concepts/broadband_seismic.md` — Broadband concept, benefits, ghost notches, resolution and bandwidth
- `wiki/concepts/marine_deghosting.md` — Ghost physics, notch frequencies, and deghosting methods (bootstrap, PZ, sparse, variable-depth)
- `wiki/concepts/source_signature_designature.md` — Airgun signature, bubble oscillation, de-bubble, designature workflow

**Raw texts extracted to `wiki/sources/_raw_text/`:**
- ODT04 Part 2 and Part 3
- Amundsen & Zhou (2013)
- Li et al. (2020)
- Ghosh (2000)
- Lindsey (1960)
- Monk (2020) Chapter 2
- Zhang & Yuan (2019)

**Materials covered:**
- Marine processing: de-bubble, designature, deghosting (classical and modern methods)
- Land processing: MBWP (from ODT04 and MBWP presentations), receiver effects, absorption recap, blueness correction, noise effects
- Broadband concept: bandwidth, resolution, octaves, benefits for interpretation
- Robust surface-consistent deconvolution: L1/L2 optimization for foothill data

**Still needed for lecture:**
- Extract and summarize MBWP presentations (legacy .ppt format, need catppt tool)
- Create lecture outline and notes
- Create figures
- Russian translation

## [2026-07-22] derivation | SVD primer for seismic noise attenuation

Created `lecture_notes/derivations/svd_primer_derivation.en.md` — a short, self-contained primer on the singular value decomposition for students who need it for rank-reduction noise attenuation.

- Follows Strang, *Introduction to Linear Algebra*, Chapter 7 (Sections 7.1 and 7.2), with Strang's worked Example 3 (`A = [3 0; 4 5]`) carried through in full.
- Covers: rank-one decomposition, the full theorem `A = U Σ V^T`, connection to `A^T A` and `A A^T`, low-rank approximation, geometric interpretation, and application to SVD-based noise attenuation of a CMP gather.
- Notation aligned with project glossary: bold matrices `U`, `V`, `Σ`, bold vectors `u_i`, `v_i`, italic singular values `σ_i`.
- Added `Σ` (diagonal matrix of singular values) to the notation glossary in `AGENTS.md`.
- PDF rendering will be done once the document is reviewed.

## [2026-07-19] notes | Term 3 Lecture 4 — English lecture notes drafted

- Created `lecture_notes/_drafts/term03_lec04_noise_attenuation_outline.md` — full outline with 90-min timing, 8 sections, 10 figures, 1 derivation doc.
- Created `lecture_notes/en/term03_lec04_noise_attenuation.en.md` — full English lecture notes (8 sections, 10 figure placeholders, 10 comprehension questions).
- Added 7 new symbols to `AGENTS.md` notation glossary: $X_n(f)$, $p_x$/$p_y$, $\sigma_i$, $\mathbf{U}$/$\mathbf{V}$, $\mathbf{H}(f)$, $K$.
- Outline decisions: LIFT brief mention in Section 2, multichannel spectral editing integrated into Section 5 (AAA), sorting trick integrated into Section 5 (AAA).
- Next steps: FX-deconvolution derivation doc, figure scripts, Russian translation.

## [2026-07-19] ingest | Term 3 Lecture 4 — noise attenuation sources

Created 6 source summary pages for Term 3 Lecture 04 (Noise Attenuation):

- `wiki/sources/nucns.md` — Schlumberger NUCNS SFM technical documentation (f-x fan filters, LS coherent noise estimation, signal protection)
- `wiki/sources/nucns_best_practice.md` — NUCNS best practice guide for land data (velocity iteration, AGC, adaptive subtraction)
- `wiki/sources/cadzow_best_practice.md` — Cadzow SFM best practice (rank-reduction/SVD in f-x domain)
- `wiki/sources/kneppers_basic_geophysics.md` — Kneppers training slides on noise attenuation fundamentals (signal vs noise, FK filtering, muting, deconvolution)
- `wiki/sources/bormann_wielandt_seismic_signals_noise.md` — Bormann & Wielandt Ch.4 textbook chapter (spectral analysis, seismic/instrumental noise classification, PSDs)
- `wiki/sources/cgg_odt02_denoise.md` — Combined CGG ODT02 course covering intro, mean/median filters, swell noise, K-filter, linear noise removal (Lift), Tau-P plane wave decomposition

Updated `wiki/index.md` with new source entries.

## [2026-07-19] ingest | Term 3 Lecture 4 — curvelet and f-x deconvolution sources

Created 11 source summary pages for curvelet and f-x deconvolution papers:

**Curvelet papers:**
- `wiki/sources/hennenfent2006_curvelet_intro.md` — Hennenfent & Herrmann (2006), NFDCT denoising with nonuniform curvelets
- `wiki/sources/hennenfent2011_interpretative_noise.md` — Hennenfent, Cole & Kustowski (2011), interpreter-guided curvelet attenuation
- `wiki/sources/herrmann2007_curvelet_multiple_separation.md` — Herrmann et al. (2007), curvelet primary-multiple separation
- `wiki/sources/kustowski2013_curvelet_model_guided.md` — Kustowski et al. (2013), model-guided curvelet denoising
- `wiki/sources/demanet_ying_mirror_extended.md` — Demanet & Ying (2007), ME-curvelets for boundary handling

**F-X deconvolution papers:**
- `wiki/sources/canales1984_fx_decon.md` — Canales (1984), original f-x noise reduction concept
- `wiki/sources/gulunay1986_fxdecon.md` — Gulunay (1986), FXDECON practical implementation
- `wiki/sources/abma1995_lateral_prediction.md` — Abma & Claerbout (1995), f-x vs t-x comparison
- `wiki/sources/treitel1974_complex_wiener.md` — Treitel (1974), complex Wiener filter theory

**Russian-language papers:**
- `wiki/sources/denisov_finikov_2009.md` — Денисов & Фиников (2009), f-x deconvolution paradoxes (language: ru)
- `wiki/sources/denisov_finikov_2010.md` — Денисов & Фиников (2010), f-x algorithm features (language: ru)

Updated concept pages:
- `wiki/concepts/curvelet_transform.md` — added Demanet & Ying to sources
- `wiki/concepts/fx_deconvolution.md` — added Treitel (1974) and Denisov & Finikov (2009) to sources
- `wiki/concepts/wiener_filter.md` — added Treitel (1974) to sources

Fixed concept references in source frontmatters (`noise_attenuation` → `seismic_noise`).

Updated `wiki/index.md` with all 11 new source entries. Ran `uv run python scripts/lint_wiki.py`; no new errors.

## [2026-07-19] derivation | FK-MUSIC beamforming derivation — Russian translation

Translated `lecture_notes/derivations/fk_music_beamforming_derivation.en.md` to Russian as `lecture_notes/derivations/fk_music_beamforming_derivation.ru.md`.

- All LaTeX formulas preserved verbatim
- MUSIC acronym kept in Latin (standard in Russian geophysics literature)
- Terminology aligned with AGENTS.md glossary (направляющий вектор, шумовое подпространство, собственные значения/векторы)
- Cross-references point to English notes (term03_lec03.ru.md does not yet exist)

## [2026-07-18] derivation | FK-MUSIC beamforming derivation

Created `lecture_notes/derivations/fk_music_beamforming_derivation.en.md` — full mathematical derivation of the FK-MUSIC method following Datta (2018).

Ten sections:
1. The beamforming idea (plane-wave model, steering)
2. Spatial correlation matrix $\mathbf{R} = \mathbf{Y}\mathbf{Y}^\dagger$
3. Conventional beamformer: $P = \mathbf{e}^\dagger \mathbf{R}\, \mathbf{e}$
4. Minimum variance (Capon) beamformer: $P_\text{MV} = (\mathbf{e}^\dagger \mathbf{R}^{-1} \mathbf{e})^{-1}$
5. Eigenanalysis of $\mathbf{R}$
6. Signal and noise subspaces ($N_s$ signal eigenvectors, $M - N_s$ noise)
7. From MV to MUSIC: dropping signal subspace, whitening noise eigenvalues
8. SVD-based implementation (following Datta §2.3.2)
9. Slant-stack as special case of conventional beamforming
10. Link to lecture notes

Added reference from `lecture_notes/en/term03_lec03_surface_waves.en.md` §6.4.

## [2026-07-18] lecture-notes | Term 3 Lecture 3 — FK-MUSIC section revised

Revised Section 6 of `lecture_notes/en/term03_lec03_surface_waves.en.md` to follow Datta (2018) more closely.

Changes:
- Renamed section from "FK-MUSIC" to "Surface-wave analysis" (now covers slant-stack, beamforming, and MUSIC)
- Added §6.1: shared beamforming idea (cancel propagation phase, stack, sweep)
- Added §6.2: frequency-domain slant-stack with equation (Datta eq. 1)
- Added §6.3: correlation matrix framework and conventional beamformer output (Datta §2.3)
- Rewrote §6.4: MUSIC as adaptive beamforming using noise subspace; signal/noise split from eigenanalysis of $\mathbf{R}$; pseudo-spectrum as inverse noise-subspace projection with "leakage test" intuition
- Added §6.5: picking with group-velocity windowing for overtone extraction (Datta §3.1, §4.2)
- Updated §6.6: practical requirements from Datta (array aperture 3-4× wavelength, aliasing, combining events)
- Added reference to forthcoming `fk_music_beamforming_derivation.en.md`

## [2026-07-18] lecture-notes | Term 3 Lecture 3 — English lecture notes drafted

Created `lecture_notes/en/term03_lec03_surface_waves.en.md` (English lecture notes).

Nine sections following the outline in `lecture_notes/_drafts/term03_lec03_surface_waves_outline.md`:

1. What surface waves are (Rayleigh and Love, particle motion, energy trapping)
2. Surface waves as noise and as signal (ground roll vs. MASW/SWI)
3. Dispersion (phase/group velocity, two-layer model, dispersion curve)
4. Multimodality (modes, depth sensitivity, LVL effects from Mi et al. 2016)
5. Why conventional attenuation fails
6. FK-MUSIC analysis (eigenvector decomposition, pseudo-spectrum)
7. Inversion for near-surface $V_s$ (MASW/SWI workflow, regularization, InterPACIFIC guidelines)
8. Modeling and adaptive subtraction (Wiener–Hopf normal equations for adaptive filter)
9. Summary and 10 comprehension questions

Key decisions:
- Combined derivation file kept as single document (`surface_wave_dispersion_and_multimodality_derivation.en.md`)
- FK-MUSIC pseudo-spectrum uses normalized form $P = 1 / \| \mathbf{E}_n^H \mathbf{e} \|^2$
- Adaptive subtraction section includes Wiener–Hopf equation with LHS/RHS explanation
- Incorporated Foti et al. (2018) InterPACIFIC guidelines and Mi et al. (2016) LVL effects

Added 4 new symbols to `AGENTS.md` notation glossary: steering vector $\mathbf{e}(f, c)$, noise subspace $\mathbf{E}_n$, model autocorrelation matrix $\mathbf{R}_{mm}$, data-model cross-correlation vector $\mathbf{r}_{dm}$.

## [2026-07-17] ingest | Term 3 Lecture 3 — surface-wave sources

Extracted raw text from `papers/surface_waves/` into `wiki/sources/_raw_text/`:

- `Foti - Surface Wave Methods.txt`
- `Sebastiano Foti - Guidelines for the good practice of surface wave analysis - a product of the InterPACIFIC project.txt`
- `Julian Ivanov - Benefits of using the high-resolution linear Radon transform with the multichannel analysis of....txt`
- `Novotny-SeismicSurfaceWaves-ocr.txt`
- `SEDI Surface Waves.txt`
- `seismology_lectures.txt`
- `datta2018.txt`
- `surface_waves_practical.txt`
- `surface_waves_dispersion_energy_analysis.txt`

Created source summary pages:

- `wiki/sources/foti_surface_wave_methods.md`
- `wiki/sources/foti_interpacific_guidelines.md`
- `wiki/sources/ivanov_hrlrt_masw.md`
- `wiki/sources/novotny_seismic_surface_waves.md`
- `wiki/sources/sedi_surface_waves.md`
- `wiki/sources/rawlinson_surface_waves_dispersion.md`
- `wiki/sources/datta_2018.md`
- `wiki/sources/priestley_surface_wave_practical.md`
- `wiki/sources/mi_surface_waves_dispersion_energy.md`

Created concept pages:

- `wiki/concepts/surface_waves.md`
- `wiki/concepts/surface_wave_dispersion.md`
- `wiki/concepts/surface_wave_multimodality.md`
- `wiki/concepts/surface_wave_inversion.md`
- `wiki/concepts/fk_music_surface_waves.md`
- `wiki/concepts/adaptive_subtraction.md`

Created lecture-ready page:

- `wiki/lecture_ready/term03_lec03_surface_waves.md`

Updated `wiki/index.md` with new source, concept, and lecture-ready entries. Ran `uv run python scripts/lint_wiki.py` to validate.

## [2026-07-16] ingest | Term 3 Lecture 2 — statics and kinematics sources

Extracted raw text from `wiki/sources/_raw_text/` for Term 3 Lecture 2 (statics and velocity modeling):

- `Bernard Law and Daniel Trad - Comparison of refraction inversion methods.txt`
- `Davletkhanov_NSM_and_Velocity.txt`
- `FBPicking.txt`
- `Steve J Hill - Introduction to Seismic Processing.txt` (Chapter 22 only)
- `Sysoev_Statics.txt` (Chapters 4 and 5)
- `velocity_artefacts.txt`
- `term03_lecture02_statics_and_kinematics.txt`

Created source summary pages:

- `wiki/sources/law_trad_comparison_of_refraction_inversion_methods.md`
- `wiki/sources/davletkhanov_nsm_and_velocity.md`
- `wiki/sources/fbpicking.md`
- `wiki/sources/hill_introduction_to_seismic_processing_ch22.md`
- `wiki/sources/sysoev_statics.md`
- `wiki/sources/velocity_artefacts.md`
- `wiki/sources/term03_lecture02_statics_and_kinematics_presentation.md`

Updated existing source pages:

- `wiki/sources/jones_2012_incorporating_near_surface_velocity_anomalies.md` — added `term03_lec02` to `lectures`; added `near_surface_velocity_model` and `migration_datum` to `related_concepts`.
- `wiki/sources/noble_2020_whats_the_datum.md` — added `term03_lec02` to `lectures`; added `migration_datum` to `related_concepts`.

Created concept pages for concepts referenced by the new sources:

- `wiki/concepts/first_break_picking.md`
- `wiki/concepts/diving_wave_tomography.md`
- `wiki/concepts/effective_velocity.md`
- `wiki/concepts/migration_datum.md`
- `wiki/concepts/near_surface_velocity_model.md`

Updated `wiki/index.md` with new concept and source entries. Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-13] figures | Term 3 Lecture 1 — figure-list cleanup

- Generated `figures/term03_lec01/term03_lec01_input_vs_processing_qc.png` with a Russian graphviz flowchart.
- Reused existing raw images:
  - `slides/raw/field_layout_3d.png` as `figures/term03_lec01/term03_lec01_3d_geometry_elements.png`.
  - `slides/raw/unit_cell.png` as `figures/term03_lec01/term03_lec01_unit_cell.png`.
  - `slides/raw/cross-spread.png` as `figures/term03_lec01/term03_lec01_cross_spread_gather.png`.
  - `slides/raw/ovt_construction.png` as `figures/term03_lec01/term03_lec01_ovt_panel.png`.
  - `slides/raw/binning.png` as `figures/term03_lec01/term03_lec01_binning_midpoint_distribution.png`.
- Removed the following planned figures from the lecture notes and slide outline; the instructor will show real-data examples in class instead:
  - `term03_lec01_attribute_maps.png`
  - `term03_lec01_residual_nmo_qc.png`
  - `term03_lec01_noise_attenuation_difference.png`
  - `term03_lec01_wavelet_stability_map.png`
  - `term03_lec01_seismic_well_tie.png`
  - `term03_lec01_avo_qc.png`
  - `term03_lec01_3d_fold_map.png`
  - `term03_lec01_ovt_offset_distribution.png`
  - `term03_lec01_iso_workflow.png`
- Renumbered the remaining Term 3 Lecture 1 figures in the lecture notes (Figure 1–Figure 6).
- Translated lecture notes to Russian: `lecture_notes/ru/term03_lec01_processing_qc_and_3d_introduction.ru.md`.
- Updated the generated-figures table on `wiki/lecture_ready/term03_lec01_processing_qc_and_3d_introduction.md`.
- Built starter slide deck: `slides/term03/lec01_processing_qc_and_3d_introduction/lec01_processing_qc_and_3d_introduction.pptx`.
- Fixed slide outline formatting: added `---` separators so `build_slides.py` parses the outline correctly. Rebuilt deck with content and embedded figures.

## [2026-07-12] concept | Term 3 Lecture 1 — QC and 3D introduction

Started work on Term 3 Lecture 1 (quality control of seismic processing and introduction to 3D seismic data):

- Created slide outline: `slides/term03/lec01_processing_qc_and_3d_introduction/slide_outline.md`.
- Drafted English lecture notes: `lecture_notes/en/term03_lec01_processing_qc_and_3d_introduction.en.md`.
- Created wiki concept pages:
  - `wiki/concepts/seismic_processing_qc.md` — processing-stage QC.
  - `wiki/concepts/seismic_well_tie.md` — synthetic seismograms and wavelet estimation.
  - `wiki/concepts/avo_analysis.md` — AVO/AVAz as a QC tool.
  - `wiki/concepts/3d_seismic_acquisition.md` — 3D geometry basics, unit cell, fold.
  - `wiki/concepts/cross_spread_gather.md` — cross-spread gathers.
  - `wiki/concepts/ovt_cov_panels.md` — OVT/COV panels.
  - `wiki/concepts/grid_binning.md` — CMP grid binning.
- Created lecture-ready page: `wiki/lecture_ready/term03_lec01_processing_qc_and_3d_introduction.md`.
- Updated `wiki/index.md` with new pages and lecture-ready entry.

## [2026-07-12] ingest | Vermeer ch.2 and AVO/well-tie references

Expanded wiki with sourced details:

- Extracted Vermeer (2012), Chapter 2 (pages 42–72) to `/tmp/opencode/vermeer_ch2/chapter2.txt`.
- Updated `wiki/sources/vermeer_2012_3d_seismic_survey_design.md` to reference new 3D concept pages and Term 3 Lecture 1.
- Expanded `wiki/concepts/3d_seismic_acquisition.md` with geometry classes (areal, parallel, orthogonal, slanted, zigzag), 3D subsets, minimal data sets, unit cell, fold formulas, aspect ratios, spatial continuity, and symmetric sampling.
- Expanded `wiki/concepts/cross_spread_gather.md` with properties, extraction from orthogonal geometry, comparison with template, and limitations.
- Expanded `wiki/concepts/ovt_cov_panels.md` with pseudo-COV construction, OVT parameters, reciprocal OVTs, and coverage/fold notes.
- Expanded `wiki/concepts/grid_binning.md` with natural bin size, offset distribution in the unit cell, and midpoint smear discussion.
- Expanded `wiki/concepts/seismic_processing_qc.md` with multi-attribute assessment and detailed QC workflows.
- Expanded `wiki/concepts/seismic_well_tie.md` with time-depth conversion, Roy-White method, and common pitfalls.
- Expanded `wiki/concepts/avo_analysis.md` with AVO classes, intercept-gradient crossplots, Ruger equation, and AVO QC workflow.
- Created source pages for cited papers not in the local library:
  - `wiki/sources/white_1998_properties_of_the_statistical_wavelet.md`
  - `wiki/sources/shuey_1985_simplification_of_zoeppritz_equations.md`
  - `wiki/sources/ruger_1997_azimuthal_avo_analysis.md`
- Updated `wiki/index.md` with new source pages.
- Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-12] refine | Slide outline aligned with refined lecture notes

Updated `slides/term03/lec01_processing_qc_and_3d_introduction/slide_outline.md` to match the refined lecture notes:

- **Slide 13 (Seismic well tie):** added time-depth conversion, Roy-White frequency-domain method, PEP vs NMSE accuracy metrics, White (1997) phase-error tolerances, and the need to repeat ties after conditioning.
- **Slide 14 (AVO analysis):** added the two-term Shuey approximation, intercept-gradient crossplot, and the Rüger (1996) HTI/orthorhombic azimuthal AVO equation.
- **Slide 16 (3D acquisition):** added 3D symmetric sampling and minimal data sets.
- **Slide 20 (Fold):** added inline/crossline fold formulas and the Vermeer midpoint-area / unit-cell-area interpretation.
- **Slide 22 (OVT/COV):** added unit-cell-sized tiles and pseudo-COV gathers.
- **Slide 23 (OVT construction):** added reciprocal OVTs and their role in reducing edge effects.
- **Slide 26 (Comprehension questions):** added questions on PEP/NMSE, AVO mismatch, and reciprocal OVTs / symmetric sampling.

## [2026-07-12] refine | Term 3 Lecture 1 English notes refined with ingested sources

Refined `lecture_notes/en/term03_lec01_processing_qc_and_3d_introduction.en.md` using the papers extracted from `papers/qc/` and Vermeer Chapter 2:

- **Seismic well tie (§1.10):**
  - Added time-depth conversion equation and the role of checkshots.
  - Added the Roy-White frequency-domain wavelet estimation method (Walden & White, 1998) as a noisy input-output problem with multiple coherence analysis.
  - Added White (1997) phase-error tolerances for different applications (correlation, AVO, zero-phasing, absolute-impedance inversion).
  - Added the distinction between goodness-of-fit (PEP) and true accuracy (NMSE), and the rule of keeping analysis bandwidth well below data bandwidth.
  - Noted that the best match location for time-migrated data is often up-dip from the well.
  - Added Carvajal et al. (2023) note that well ties should be repeated after seismic conditioning.

- **AVO QC (§1.11):**
  - Added the two-term Shuey approximation and the intercept-gradient crossplot.
  - Added the Rüger (1996) HTI azimuthal AVO equation and noted the orthorhombic extension.
  - Clarified that AVAz inversion targets symmetry-plane directions and fracture parameters.

- **3D acquisition (§2.1–2.7):**
  - Added the concept of 3D symmetric sampling and minimal data sets.
  - Expanded the fold section with inline/crossline fold formulas and the Vermeer midpoint-area / unit-cell-area interpretation.
  - Expanded the OVT section to describe pseudo-COV gathers, unit-cell-sized tiles, and reciprocal OVTs for spatial continuity.

- **Suggested reading:** updated to use the correct local source citations.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-12] ingest | Corrected AVO/well-tie sources and ingested actual papers from `papers/qc/`

The previous White (1998) and Rüger (1997) source pages were hallucinated; they have been removed. The actual papers supplied by the instructor in `papers/qc/` have been ingested:

- `papers/qc/10.1190@1.1826488.pdf` — Rüger (1996), SEG Expanded Abstracts, "Variation of P-wave reflectivity with offset and azimuth in anisotropic media."
- `papers/qc/white1997.pdf` — White (1997), "The accuracy of well ties: practical procedures and examples."
- `papers/qc/walden1998.pdf` — Walden & White (1998), IEEE TGRS, "Seismic wavelet estimation: a frequency domain solution to a geophysical noisy input-output problem."
- `papers/qc/shuey1985.pdf` — Shuey (1985), *Geophysics*.
- `papers/qc/93120-well-tie-tutorial-and-its-importan.pdf` — Carvajal et al. (2023), GeoConvention, "Well tie tutorial..."
- `papers/qc/longbottom1988.pdf` — Longbottom et al. (1988), *Geophysical Prospecting*, "Principles and application of maximum kurtosis phase estimation."

Actions taken:

- Removed `wiki/sources/white_1998_properties_of_the_statistical_wavelet.md` and `wiki/sources/ruger_1997_azimuthal_avo_analysis.md`.
- Created accurate source pages:
  - `wiki/sources/ruger_1996_p_wave_reflectivity_offset_azimuth.md`
  - `wiki/sources/white_1997_accuracy_of_well_ties.md`
  - `wiki/sources/walden_white_1998_seismic_wavelet_estimation.md`
  - `wiki/sources/carvajal_2023_well_tie_tutorial.md`
  - `wiki/sources/longbottom_1988_maximum_kurtosis_phase_estimation.md`
- Updated `wiki/sources/shuey_1985_simplification_of_zoeppritz_equations.md` to point to the actual PDF and removed the "not in library" note.
- Updated frontmatter sources and in-text references in `wiki/concepts/seismic_well_tie.md` and `wiki/concepts/avo_analysis.md`.
- Updated frontmatter sources and suggested reading in `wiki/lecture_ready/term03_lec01_processing_qc_and_3d_introduction.md`.
- Updated frontmatter sources and suggested reading in `lecture_notes/en/term03_lec01_processing_qc_and_3d_introduction.en.md`.
- Updated `wiki/index.md` with the corrected source entries.
- Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-11] lecture-ready | Term 1 Lectures 6 and 7

Updated `wiki/lecture_ready/term01_lec06_single_channel_deconvolution.md` and `wiki/lecture_ready/term01_lec07_surface_consistent_deconvolution.md` from `draft` to `lecture-ready`:

- Changed frontmatter status to `lecture-ready` and removed redundant `lecture-ready` tag.
- Added one-line summary, key concepts covered, generated-figures table, lecture-materials list, related concept pages, and instructor notes to match the lecture-ready format.
- Fixed the Lecture 6 dipole Z-transform to match the lecture notes ($W(z) = a + bz^{-1}$, minimum phase when the zero is inside the unit circle).
- Aligned the Lecture 7 surface-consistent equations with the notation used in the lecture notes and glossary.
- Referenced all generated artifacts: English and Russian notes, rendered PDFs, derivations, exercises, slide outlines, starter PowerPoint decks, and figure scripts.
- Added a note that the Lecture 6 slide outline still contains the old dipole formula and should be aligned before presentation.

Updated `wiki/index.md` to reflect the new status.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-06-22] init | Wiki structure and deconvolution pilot

- Created `wiki/` structure: `concepts/`, `techniques/`, `sources/`, `comparisons/`, `lecture_ready/`.
- Added `index.md` and this `log.md`.
- Installed local Python environment with `uv` and packages `python-pptx`, `pymupdf`.
- Created `scripts/extract_source_text.py` for local PDF/PPT text extraction.

## [2026-06-22] ingest | Deconvolution sources

Extracted and summarized deconvolution sources:

- Hutchinson & Link (1984) — surface-consistent deconvolution.
- Verschuur (2006) EAGE EET 03 — predictive deconvolution.
- CGG ODT04 Part 1 — the seismic wavelet.

Created initial concept pages:

- `concepts/deconvolution.md`
- `concepts/seismic_wavelet.md`
- `concepts/predictive_deconvolution.md`
- `concepts/surface_consistent_deconvolution.md`
- `concepts/wiener_filter.md`

## [2026-06-24] ingest | Hatton, Margrave, Yilmaz deconvolution sources

- Installed `djvulibre` and extracted text from the Russian DJVU edition of Hatton, Worthington & Makin (1986).
- Extracted pages 125–205 from Margrave (2006) *Methods of Seismic Data Processing*.
- Extracted pages 145–215 from Yilmaz (2001) *Seismic Data Analysis* Vol. 1.
- Created/updated source pages:
  - `wiki/sources/hatton_worthington_makin_1986_seismic_data_processing.md`
  - `wiki/sources/margrave_2006_methods_of_seismic_data_processing.md`
  - `wiki/sources/yilmaz_2001_seismic_data_analysis_deconvolution.md`

## [2026-06-24] concept | Phase and deconvolution concept pages

- Added `wiki/concepts/minimum_phase.md` with the dipole-based front-loading proof from Hatton.
- Added `wiki/concepts/deterministic_deconvolution.md`.
- Added `wiki/concepts/statistical_deconvolution.md`.
- Updated existing concept pages (`deconvolution.md`, `wiener_filter.md`, `predictive_deconvolution.md`, `surface_consistent_deconvolution.md`) with new sources and cross-links.

## [2026-06-24] lecture-ready | Two-session deconvolution outline

- Confirmed lecture numbering with instructor: split into `term01_lec06` (single-channel) and `term01_lec07` (surface-consistent + practical).
- Drafted outline at `lecture_notes/_drafts/term01_deconvolution_two_session_outline.md`.
- Created lecture-ready pages:
  - `wiki/lecture_ready/term01_lec06_single_channel_deconvolution.md`
  - `wiki/lecture_ready/term01_lec07_surface_consistent_deconvolution.md`
- Updated `wiki/index.md`.

## [2026-06-24] review | Fixes to Lecture 6 notes and figures

- Removed duplicate figure captions in `lecture_notes/en/term01_lec06_single_channel_deconvolution.en.md` and `lecture_notes/en/term01_lec07_surface_consistent_deconvolution.en.md` by emptying image alt text (Pandoc was auto-generating captions from alt text).
- Rewrote `scripts/figures/term01_lec06/plot_deterministic_decon.py` to use a true minimum-phase wavelet from spectral factorization; the convolution output now shows a clear compressed spike.
- Updated the instrument-response example in Lecture 6 to describe a known geophone + recording-system response and its deterministic inverse operator.
- Updated `scripts/figures/term01_lec06/plot_spiking_decon.py` to include input and output amplitude spectra; switched to a true minimum-phase wavelet.
- Updated `scripts/figures/term01_lec06/plot_predictive_decon.py` to include the input reflectivity series as the top panel and to use a true minimum-phase wavelet.
- Regenerated all affected PNGs and re-rendered the Lecture 6 PDF.

## [2026-06-24] lecture | English notes, figures, and slide outlines for term01_lec06 and term01_lec07

- Wrote English lecture notes:
  - `lecture_notes/en/term01_lec06_single_channel_deconvolution.en.md`
  - `lecture_notes/en/term01_lec07_surface_consistent_deconvolution.en.md`
- Rendered both to PDF successfully.
- Generated figures:
  - `figures/term01_lec06/` — convolutional model, dipoles, phase wavelets, deterministic decon, prewhitening, spiking, predictive.
  - `figures/term01_lec07/` — surface-consistent model, synthetic example, parameter scan, deterministic demo, Wiener matrix demo.
- Added self-contained Python scripts:
  - `scripts/figures/term01_lec06/`
  - `scripts/figures/term01_lec07/` (includes practical demos)
- Created exercises:
  - `exercises/term01_lec06_single_channel_deconvolution.md`
  - `exercises/term01_lec07_surface_consistent_deconvolution.md`
- Created slide outlines:
  - `slides/term01/lec06_single_channel_deconvolution/slide_outline.md`
  - `slides/term01/lec07_surface_consistent_deconvolution/slide_outline.md`
- Added `scipy` to `pyproject.toml` for minimum-phase spectral factorization and matrix demos.
- Updated notation glossary in `AGENTS.md`.

## [2026-06-24] fix | Predictive deconvolution figure — simplified wavelet, proper alignment

- Replaced the spectral-factorization minimum-phase wavelet with a clean causal
  one-sided `exp(-αt)·cos(2πf₀t)` wavelet (peak at t=0, no rolling artifacts).
- Simplified reverberation model to a single delayed scaled copy.
- Reduced spiking operator length (n_op=12) so reverberations remain visible.
- Reduced gapped operator length (n_op=20) to avoid cross-correlation between
  the first reverberation and the second primary.
- Applied filters with `np.convolve(mode="full")[:n]` for correct time alignment.
- Verified numerically: spiking preserves reverb at 91%; gapped suppresses
  reverb to 8–12% while preserving primary wavelets at >99.7%.

## [2026-06-24] fix | Spiking deconvolution figure — causal wavelet, full-conv alignment

- Replaced `design_minimum_phase_wavelet` with the same causal `exp(-αt)·cos()`
  wavelet used in the predictive-decon figure.
- Changed `np.convolve(mode="same")` → `mode="full")[:n]` for exact alignment
  (0-sample error at all 6 spike locations).
- Set operator length to match wavelet length (n_op=32).
- Recovered wavelet: peak at sample 0, 98.3% energy in first 5 samples,
  sidelobes at 5.5% of peak.

## [2026-06-24] docs | Expanded Wiener filter derivation

- Rewrote `lecture_notes/derivations/wiener_deconvolution_derivation.en.md`.
- Added full worked numerical example (3×3 matrix, 5-sample trace).
- Added prewhitening intuition (eigenvalue shift, condition number).
- Added filter-length trade-off discussion (short vs long filter table).
- Added §13 mapping derivation steps to the Python implementation.
- Added figure reference to `demo_wiener_matrix.py`.

## [2026-06-24] docs | PEF Z-transform derivation

- Wrote `lecture_notes/derivations/pef_ztransform_derivation.en.md`.
- Shows how the PEF arises from predictive deconvolution:
  `F(z) = 1 - z^{-α} H(z)`.
- Single-multiple example: `F(z) = 1 + cz^{-α}` cancels `1/(1+cz^{-α})`.
- Expanded §4.2: explicit link from α=1 PEF to spiking deconvolution,
  including the innovation-filter argument and a dipole worked example.
- Summary table mapping Z-domain forms to time-domain effects.

## [2026-06-24] fix | Zero-location error in dipole section

- Switched from non-standard `W(z) = a + bz` (positive powers) to standard
  signal-processing convention `W(z) = a + b z^{-1}`.
- Fixed: minimum-phase zeros are INSIDE the unit circle (was: outside).
- Fixed: causal inverse expands in negative powers z^{-k} (was: positive).
- Fixed the non-causal inverse expansion accordingly.
- Updated equation labels and added explicit mixed-phase converse.

## [2026-06-24] translate | Russian versions of all 4 documents

- `lecture_notes/ru/term01_lec06_single_channel_deconvolution.ru.md`
- `lecture_notes/ru/term01_lec07_surface_consistent_deconvolution.ru.md`
- `lecture_notes/derivations/wiener_deconvolution_derivation.ru.md`
- `lecture_notes/derivations/pef_ztransform_derivation.ru.md`
- All 4 rendered to PDF successfully.
- Code comments kept in English (XeLaTeX monospace font lacks Cyrillic).

## [2026-06-27] ingest | Term 1 Lecture 1 — introduction sources

Extracted raw text to `wiki/sources/_raw_text/`:

- `ODT01A_DATA_ANALYSIS_PART1_v8.2.txt`
- `ODT01A_DATA_ANALYSIS_PART2_v8.3.txt`
- `Methods of Seismic Data Processing.txt` (pages 1–40, Chapter 1)
- `Geometry Land.txt` (minimal content — 6 kB single slide)
- `SEG-Yrev2Release.txt`
- `SEG SPS Format rev 2.1.txt`
- `Steve J Hill - Introduction to Seismic Processing.txt`

Created source summaries:

- `wiki/sources/hill_ruger_2020_illustrated_seismic_processing_preimaging.md`
- `wiki/sources/cgg_odt01_data_analysis_part1.md`
- `wiki/sources/cgg_odt01_data_analysis_part2.md`
- `wiki/sources/seg_y_rev2_format.md`
- `wiki/sources/seg_sps_format_rev21.md`
- `wiki/sources/vermeer_2012_3d_seismic_survey_design.md`

Updated source summary:

- `wiki/sources/margrave_2006_methods_of_seismic_data_processing.md` (added Chapter 1 big-picture relevance)

Created concept pages:

- `wiki/concepts/seismic_data_processing.md`
- `wiki/concepts/seismic_acquisition.md`
- `wiki/concepts/common_midpoint.md`
- `wiki/concepts/seismic_data_sorts.md`
- `wiki/concepts/seismic_data_formats.md`

Updated `wiki/index.md` with new pages. Ready to draft lecture outline for `term01_lec01`.

## [2026-06-27] lecture | Term 1 Lecture 1 — English notes, Russian translation, figures, outline, exercises

- Finalized outline: `lecture_notes/_drafts/term01_lec01_introduction_to_seismic_processing_outline.md`.
- Dispatched worker subagents to create 9 self-contained Python figure scripts in `scripts/figures/term01_lec01/`:
  - `plot_exploration_workflow.py`
  - `plot_idealized_vs_recorded_trace.py`
  - `plot_distortions_overview.py`
  - `plot_kinematic_vs_dynamic.py`
  - `plot_processing_flow.py` (rewritten for clean layout)
  - `plot_2d_acquisition_geometry.py`
  - `plot_cmp_gather_stack.py`
  - `plot_data_sorts.py`
  - `plot_segy_structure.py` (contrast fixed)
- Generated PNGs in `figures/term01_lec01/`.
- Wrote English lecture notes: `lecture_notes/en/term01_lec01_introduction_to_seismic_processing.en.md`.
- Rendered English PDF successfully.
- Dispatched worker subagent to translate notes to Russian: `lecture_notes/ru/term01_lec01_introduction_to_seismic_processing.ru.md`.
- Rendered Russian PDF successfully.
- Created slide outline: `slides/term01/lec01_introduction_to_seismic_processing/slide_outline.md`.
- Created exercises: `exercises/term01_lec01_introduction_to_seismic_processing.md`.
- Updated lecture-ready page status to `lecture-ready` and refreshed `wiki/index.md`.

## [2026-06-29] lecture | Term 1 Lecture 03 — Kinematics, Velocities and Field Statics

- Confirmed split of original kinematics/statics lecture into Lecture 03 (velocities, NMO, field statics, refraction) and Lecture 04 (layer replacement, residual statics, floating datum).
- Extracted text from existing materials: `slides/raw/term01_lecture02_kinematics.pptx` and `slides/raw/plan_term01_lecture02_kinematics.docx`.
- Drafted outline: `lecture_notes/_drafts/term01_lec03_kinematics_and_field_statics_outline.md`.
- Generated 7 self-contained Python figure scripts in `scripts/figures/term01_lec03/` and PNGs in `figures/term01_lec03/`.
- Wrote English lecture notes: `lecture_notes/en/term01_lec03_kinematics_and_field_statics.en.md`.
- Rendered PDF successfully.
- Created exercises: `exercises/term01_lec03_kinematics_and_field_statics.md`.
- Created slide outline and starter PowerPoint deck in `slides/term01/lec02_kinematics_and_field_statics/`.
- Updated `wiki/index.md` and `AGENTS.md` notation glossary.
- Wiki lint passes with only stub warnings.

## [2026-06-29] wiki | Populated sources and concepts for Lectures 02 and 03

- Extracted and summarized:
  - `papers/statics/What's the Datum.pdf` → `wiki/sources/noble_2020_whats_the_datum.md`
  - `papers/statics/Jones - Near Surface.pdf` → `wiki/sources/jones_2012_incorporating_near_surface_velocity_anomalies.md`
  - `papers/statics/Refraction_Seismic.pdf` → `wiki/sources/refraction_seismic_university_notes.md`
- Updated `wiki/sources/hatton_worthington_makin_1986_seismic_data_processing.md` with Section 5.10 (residual statics, Gauss–Seidel) and Section 3.7.1 (datum/floating datum).
- Updated `wiki/sources/cgg_odt01_data_analysis_part1.md` to link to `normal_moveout`.
- Created/upgraded concept pages:
  - `wiki/concepts/normal_moveout.md` — draft
  - `wiki/concepts/velocity_analysis.md` — draft
  - `wiki/concepts/seismic_velocities.md` — draft
  - `wiki/concepts/static_corrections.md` — draft
  - `wiki/concepts/residual_statics.md` — draft
  - `wiki/concepts/floating_datum.md` — draft
  - `wiki/concepts/layer_replacement.md` — draft
- Wiki lint now passes cleanly.

## [2026-06-29] lecture | Term 1 Lecture 04 — Advanced Statics and the Link to Velocity Analysis

- Drafted outline: `lecture_notes/_drafts/term01_lec04_advanced_statics_and_velocity_link_outline.md`.
- Wrote English lecture notes: `lecture_notes/en/term01_lec04_advanced_statics_and_velocity_link.en.md`.
- Rendered PDF successfully.
- Dispatched a worker subagent to create 6 self-contained Python figure scripts in `scripts/figures/term01_lec04/` and PNGs in `figures/term01_lec04/`.
- Regenerated the statics-velocity-bias figure after identifying that it did not show a velocity bias; corrected the script so the semblance peak and $t^2$ vs $x^2$ slope both shift.
- Created exercises: `exercises/term01_lec04_advanced_statics_and_velocity_link.md`.
- Created slide outline and starter PowerPoint deck in `slides/term01/lec03_advanced_statics_and_velocity_link/`.
- Created lecture-ready page: `wiki/lecture_ready/term01_lec04_advanced_statics_and_velocity_link.md`.
- Updated `wiki/index.md` and linked `wiki/concepts/static_corrections.md` to the new lecture-ready page.
- Wiki lint passes cleanly.

## [2026-06-29] todo | Remaining work

- Add FX-deconvolution, robust deconvolution, and MBWP source summaries.
- Build comparison page: predictive vs. surface-consistent deconvolution.
- Review English notes for term01_lec06/lec07 with instructor and adjust content/timing as needed.
- Optionally build final PowerPoint slides for term01_lec06/lec07 from outlines.
- Translate exercises and slide outlines for term01_lec06/lec07 to Russian.
- Optionally assemble the PowerPoint deck for term01_lec01 from the slide outline.
- Translate Lecture 03 and Lecture 04 notes, exercises, and slide outlines to Russian once English versions are approved.
- Renumber remaining Term 1 lectures after the split is finalized.

## [2026-06-27] todo | Remaining work

- Add FX-deconvolution, robust deconvolution, and MBWP source summaries.
- Build comparison page: predictive vs. surface-consistent deconvolution.
- Review English notes for term01_lec06/lec07 with instructor and adjust content/timing as needed.
- Optionally build final PowerPoint slides for term01_lec06/lec07 from outlines.
- Translate exercises and slide outlines for term01_lec06/lec07 to Russian.
- Optionally assemble the PowerPoint deck for term01_lec01 from the slide outline.
- Draft Lecture 04 (advanced statics, layer replacement, floating datum) after Lecture 03 is approved.
- Renumber remaining Term 1 lectures after the split is finalized.

## [2026-07-01] ingest | OCR extraction of Margrave Chapters 5–7 for Lectures 2 and 3

- Used the new Unlimited-OCR pipeline (`scripts/extract_source_text_ocr.py`) to extract pages 206–298 of Margrave (2006) *Methods of Seismic Data Processing*.
- Covered:
  - Chapter 5: Surface-consistent methods, statics and datums, residual statics, refraction statics.
  - Chapter 6: Velocity definitions (instantaneous, average, RMS, interval), Dix formula, Snell's law, ray parameter, raytracing in v(z).
  - Chapter 7: Normal moveout, stacking velocity, dipping-reflector NMO, NMO in v(z) medium, CMP stacking, ZOS model, Fresnel zones.
- Saved raw OCR text to `wiki/sources/_raw_text/Methods of Seismic Data Processing.txt`.
- Updated `wiki/sources/margrave_2006_methods_of_seismic_data_processing.md` with the new chapters and added concepts to the frontmatter.
- Updated concept pages:
  - `concepts/static_corrections.md`
  - `concepts/residual_statics.md`
  - `concepts/floating_datum.md`
  - `concepts/layer_replacement.md`
  - `concepts/seismic_velocities.md`
  - `concepts/normal_moveout.md`
  - `concepts/velocity_analysis.md`
- Updated lecture-ready pages:
  - `lecture_ready/term01_lec03_kinematics_and_field_statics.md`
  - `lecture_ready/term01_lec04_advanced_statics_and_velocity_link.md`
- Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-04] docs | Gauss–Seidel derivation for residual statics

Created a new step-by-step derivation document:
- `lecture_notes/derivations/gauss_seidel_residual_statics_derivation.en.md`
- Rendered PDF: `lecture_notes/derivations/gauss_seidel_residual_statics_derivation.en.pdf`

Content:
- 4-component model and construction of the sparse design matrix.
- Least-squares objective and why direct inversion of $G^\top G$ is impractical.
- Gauss–Seidel update formulas for source, receiver, offset-class, and CMP components.
- The specific sweep order requested: initialise source/receiver statics to zero, estimate CMP terms as averages of measured shifts, update source and receiver statics, then feed the updated values back into the CMP estimate at the start of the next sweep.
- Worked numerical example with 2 sources, 2 receivers, 1 offset class, and 2 CMPs (4 traces).
- Discussion of the under-constrained nature and the zero-mean constraint.

Linked the derivation from `lecture_notes/en/term01_lec04_advanced_statics_and_velocity_link.en.md` §3.3 and listed it in `wiki/lecture_ready/term01_lec04_advanced_statics_and_velocity_link.md`.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-04] lecture | Lecture 4 notes — three-step workflow, NMO-stretch windowing, and expanded exercises

Further polished `lecture_notes/en/term01_lec04_advanced_statics_and_velocity_link.en.md`:

- Added an explicit **three-step workflow** at the start of §2: form reference traces → estimate time shifts by cross-correlation → decompose into surface-consistent source and receiver statics.
- Noted in §2.2 that reference traces can be internal (selected from the same data set) or external (e.g., stacked or filtered data).
- Added the **NMO-stretch** point to the correlation-window QC: after NMO correction, shallow parts of traces are stretched and distorted, so they are a poor choice for the correlation window.

Re-rendered the English PDF successfully.

Expanded `exercises/term01_lec04_advanced_statics_and_velocity_link.md`:
- Added concept-check question on correlation domains.
- Added concept-check question on the overdetermined/under-constrained nature of the surface-consistent system.
- Added detailed answers for both new questions.

Updated `wiki/lecture_ready/term01_lec04_advanced_statics_and_velocity_link.md` instructor notes to mention the NMO-stretch windowing consideration.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-04] lecture | Lecture 4 notes — correlation domains and over/under-constrained system

Updated `lecture_notes/en/term01_lec04_advanced_statics_and_velocity_link.en.md` with insights from Li (1999), Chapters 1–2:

- Added §2.2.1 **Correlation domains** with a table showing which static and dynamic factors contribute to traveltime differences in common-source, common-receiver, common-offset, and common-midpoint domains. Explains why source/receiver statics can be isolated in some domains while both appear together in CMP/common-offset gathers.
- Added §3.2.1 **Overdetermined and under-constrained** explaining the dual nature of the surface-consistent system: many more traces than unknowns (robust statistics) yet non-unique because a constant can be traded between source and receiver statics without changing the fit. This motivates the zero-mean constraint and the separate handling of long-wavelength statics.

Updated the slide outline (`slides/term01/lec03_advanced_statics_and_velocity_link/slide_outline.md`) with two new slides covering the same points.

Re-rendered the English PDF successfully.

Updated `wiki/lecture_ready/term01_lec04_advanced_statics_and_velocity_link.md` to list the new concepts and add Li (1999) to the source frontmatter.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-04] ingest | Li (1999) M.Sc. thesis, Chapters 1–2

Extracted text from `papers/statics/Li-MSc-1999.pdf`, pages 16–49 (document pages 1–34), covering Chapters 1 and 2 of Xinxiang Li's M.Sc. thesis *Residual statics analysis using prestack equivalent offset migration*.

Created source summary:
- `wiki/sources/li_1999_introduction_to_residual_statics_analysis.md` (status: reviewed).

Key insights captured:
- Three basic assumptions of statics analysis: frequency/amplitude independent, time-invariant, and surface-consistent.
- Physical justification of surface consistency: low-velocity near surface forces rays toward vertical by Snell's law, making near-surface traveltime depend mainly on source/receiver location.
- Field statics categories (elevation, refraction, uphole) and the distinction between long-wavelength field statics and short-wavelength residual statics.
- Residual statics as relative shifts with zero mean; a bulk shift biases velocity analysis, motivating floating datum.
- Three-step residual statics workflow: form reference traces, estimate time shifts by cross-correlation, decompose into surface-consistent components.
- Internal vs external reference traces; advantages and limitations of NMO correction before statics analysis.
- Cross-correlation basics, normalized correlation, correlation domains (source/receiver/CMP/offset), cycle skipping, and trace windowing considerations.
- Decomposition: initial two-component model, over-determined/under-constrained nature, subsurface-consistent (structure) term, residual NMO term after NMO correction.
- Iterative techniques: Gauss-Seidel, reference-trace updating, velocity updating, and convergence limitations tied to cable length and CDP fold.

Updated concept pages to cite the new source:
- `wiki/concepts/residual_statics.md` — added source to frontmatter and expanded the Gauss–Seidel discussion with the over-determined/under-constrained point.
- `wiki/concepts/static_corrections.md` — added source to frontmatter and noted Li's framing of near-surface traveltime anomalies as the core problem.
- `wiki/concepts/floating_datum.md` — added source to frontmatter and added the relativity-of-residual-statics argument for using a floating datum.
- `wiki/concepts/velocity_analysis.md` — added source to frontmatter and cited Li for the unchanged-curvature velocity-bias explanation.

Updated `wiki/index.md`:
- Added Li (1999) to the Sources table.
- Corrected inconsistent status values for Hutchinson & Link, Verschuur (2006), CGG ODT04 Part 1, and Hill & Rüger (2020) to match their actual frontmatter statuses.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-04] feedback | Sync Lecture 4 review into wiki

Refined wiki pages following the latest review of `lecture_notes/en/term01_lec04_advanced_statics_and_velocity_link.en.md`:

- `wiki/lecture_ready/term01_lec04_advanced_statics_and_velocity_link.md`
  - Added the new `term01_lec04_velocity_and_statics.png` figure to the figures table.
  - Updated key concepts to stress that long-wavelength statics shift $t_0$ but leave curvature unchanged.
  - Replaced the simplified floating-datum equation with the four-step operational workflow and the residual static equations.
  - Added instructor notes on the new figure, the curvature argument, non-surface-consistent residuals after long-wavelength removal, source/receiver QC, and correlation-window avoidance of first arrivals and multiples.

- `wiki/concepts/floating_datum.md`
  - Clarified that the velocity bias comes from fitting unchanged curvature to a hyperbola with the wrong $t_0$.
  - Replaced the generic `Δt_floating = Δt_total − Δt_smoothed` definition with the four-step workflow: smooth source/receiver fields, interpolate to CMPs, subtract half of the long-wavelength component from each side, apply residual corrections.
  - Added the consequence that residual source/receiver statics are no longer strictly surface-consistent after the long-wavelength component is removed in the CMP domain.

- `wiki/concepts/residual_statics.md`
  - Added the physical justification for surface consistency: sharp near-surface velocity contrast forces vertical rays, so near-surface traveltime depends mainly on source/receiver location.
  - Removed the specific `0.5–1 s` correlation-window recommendation; added the rule that windows must avoid first arrivals (too shallow) and multiples (too deep).
  - Added a "Quality control" subsection: source and receiver statics should have the same sign in nearby locations, except for buried sources.
  - Noted that after long-wavelength removal in the CMP domain, residuals are no longer strictly surface-consistent.

- `wiki/concepts/velocity_analysis.md`
  - Updated the "Bias from statics" section to state that the curvature is unchanged and that the same curvature is fitted to a wrong $t_0$.

- `wiki/concepts/static_corrections.md`
  - Connected the vertical-ray approximation to the sharp weathering-layer velocity contrast.
  - Added the source/receiver consistency QC point (with the buried-source exception).

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-06] ingest | Term 1 Lecture 2 amplitude correction and QC sources

Extracted text from source materials for Term 1 Lecture 2 (amplitude corrections and quality control of input data):

- `papers/textbooks/Yilmaz - Seismic Data Analysis_1.pdf` (Ch. 1.3, pp. 25–31) — amplitude, gain control, geometric spreading, AGC, AVO.
- `papers/textbooks/Steve J Hill - Introduction to Seismic Processing.pdf` (Ch. 21, pp. 88–100) — deterministic vs. statistical amplitude correction, spherical divergence, AGC, display issues.
- `papers/signal_processing/metcas - SCAC.ppt.pdf` (full slide deck) — surface-consistent amplitude correction, 4-factor model, Gauss–Seidel iteration, QC.
- `papers/general/ODT01A_DATA_ANALYSIS_PART1_v8.2.pptx` — attenuation definition, direct-arrival QC, divergence correction.
- `papers/general/ODT01A_DATA_ANALYSIS_PART2_v8.3.pptx` — 2D/3D geometry, sorting domains, attribute maps, QC domains.

Created new source pages:

- `wiki/sources/yilmaz_practical_seismic_data_analysis_amplitude.md`
- `wiki/sources/hill_introduction_to_seismic_processing_ch21.md`
- `wiki/sources/brown_2002_surface_consistent_amplitude_correction.md`

Updated existing source pages:

- `wiki/sources/cgg_odt01_data_analysis_part1.md` — added attenuation and direct-arrival QC content.
- `wiki/sources/cgg_odt01_data_analysis_part2.md` — added QC attribute maps and relation to Lecture 2.

Created new concept pages:

- `wiki/concepts/amplitude_effects.md`
- `wiki/concepts/spherical_divergence.md`
- `wiki/concepts/automatic_gain_control.md`
- `wiki/concepts/surface_consistent_amplitude.md`
- `wiki/concepts/seismic_data_qc.md`

Updated `wiki/index.md` with the new concept and source pages.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-06] lecture-ready | Term 1 Lecture 2 amplitude correction and QC

Created lecture-ready page for Term 1 Lecture 2:

- `wiki/lecture_ready/term01_lec02_amplitude_correction_and_qc.md`

Updated `wiki/index.md` to include the new lecture-ready page.

Ran `uv run python scripts/lint_wiki.py`; no issues found.

## [2026-07-10] wiki | Spectral-analysis and filtering concepts for Term 1 Lecture 5

Extracted source text for the new Term 1 Lecture 5 (spectral analysis and frequency filtering):

- Hatton, Worthington & Makin (1986) DJVU pages 19–23, 29–32, 47–48 — Fourier theory, DFT, aliasing, filtering, spectral analysis.
- Margrave (2006) *Methods of Seismic Data Processing*, PDF pages 36–111 — Chapter 2 signal-processing concepts.
- Yilmaz, *Practical Seismic Data Analysis*, PDF pages 20–31 — sampling, z-transform, aliasing, Fourier amplitude spectrum.

Created concept pages:

- `wiki/concepts/spectral_analysis.md`
- `wiki/concepts/frequency_filtering.md`
- `wiki/concepts/discrete_fourier_transform.md`
- `wiki/concepts/aliasing.md`

Updated source summaries:

- `wiki/sources/hatton_worthington_makin_1986_seismic_data_processing.md`
- `wiki/sources/margrave_2006_methods_of_seismic_data_processing.md`
- `wiki/sources/yilmaz_practical_seismic_data_analysis_amplitude.md`

Updated `wiki/index.md` with the new concept pages and source-title change.

## [2026-07-11] translate | Russian version of Term 1 Lecture 5

Created `lecture_notes/ru/term01_lec05_spectral_analysis_and_filtering.ru.md` — full Russian translation of the English lecture notes on spectral analysis and frequency filtering.

Updated `wiki/index.md` to include the new Russian notes.

## [2026-07-26] ingest | Regularization & interpolation foundation for Term 3 Lecture 06

Built the wiki knowledge base to support Term 3 Lecture 06 (regularization and interpolation of seismic data). Extracted raw text from 13 papers in `papers/regularization/` to `wiki/sources/_raw_text/`.

**Concept pages created (6):**
- `wiki/concepts/seismic_data_regularization.md` — umbrella: why regularize, interpolation vs regularization, the 3D→4D→5D dimensionality ladder, method families.
- `wiki/concepts/spatial_spectral_leakage.md` — leakage from irregular sampling; least-squares vs ALFT remedies.
- `wiki/concepts/anti_leakage_fourier_transform.md` — ALFT/AA-ALFT/MPFI algorithm, weighting, windowing, anti-alias, QC.
- `wiki/concepts/matching_pursuit.md` — MP/OMP greedy sparse recovery.
- `wiki/concepts/nonuniform_fourier_transform.md` — irregular-grid DFT, gridding, computational role in ALFT.
- `wiki/concepts/radon_interpolation.md` — sparse high-resolution Radon reconstruction (Trad 2002; Feng 2022 CNN priors).

**Concept page expanded (1):**
- `wiki/concepts/radon_transform.md` — was a stub; now covers linear/parabolic/hyperbolic variants and uses (demultiple, noise, interpolation).

**Source pages created (13):**
- `xu2010_antileakage_fourier_transform`, `schonewille2009_aa_alft`, `schonewille2013_mpfi_priors`, `trad2009_5d_interpolation`, `trad2002_radon_interpolation`, `zwartjes2006_fourier_reconstruction`, `tropp2007_omp`, `feng2022_cnn_radon`, `abma2005_interpolation_comparison`, `tang2017_5d_mpfi_srme`, `spitz1991_fx_interpolation`, `naghizadeh2009_fx_adaptive`, `gulunay2003_ft_interpolation`.

Updated `wiki/index.md` with the 6 new concept pages and 13 new source pages; refreshed the Radon transform summary.

**Reference decisions (from planning):**
- Chose Radon-domain interpolation (over curvelet/compressed sensing) for the modern-extensions section; `papers/regularization/` gained `trad2002.pdf` and `gxac041.pdf` (Feng 2022).
- Dropped the Persian-language `article_58889_…pdf` as a reading reference.

---

## 2026-08-29 — Term 2 Lecture 01 (Absorption and Q-compensation): source ingestion

**Lecture plan approved:** one 90-min lecture (`term02_lec01_absorption_and_q_compensation`), order = motivation → absorption & Q → KK/dispersion → Q models → compensation theory → practical aspects → Q estimation. KK derivation gets a dedicated document; spectral-ratio + centroid-shift derivations go inline in the notes. Slides drafted in English first. Instructor note: lecture notes must NOT reference specific module names (e.g. QAPP) — use generic "modern processing software" phrasing.

**Concept pages created (5):**
- `wiki/concepts/seismic_absorption.md` — mechanisms, Q via energy/amplitude, consequences (HF loss, nonstationarity).
- `wiki/concepts/velocity_dispersion.md` — causality → KK, Futterman log law vs Kjartansson power law, magnitudes.
- `wiki/concepts/q_models.md` — four families per Kjartansson Table 1 (frictional, Voigt–Ricker, NCQ, CQ).
- `wiki/concepts/inverse_q_filtering.md` — earth Q filter, Futterman phase route, Wang stabilized amplitude+phase, gain limit, reference frequency, modes.
- `wiki/concepts/q_estimation.md` — spectral ratio, centroid shift, LS spectrum modelling, match-filter; data prep rules (no AGC).

**Source pages created (7):**
- `futterman_1962_dispersive_body_waves`, `kjartansson_1979_constant_q`, `wang_2002_stable_inverse_q`, `wang_2006_inverse_q_resolution`, `schonleber_2014_kk_system_theory`, `cheng_margrave_2012_2013_q_estimation`, `paradigm_qapp_qest`.

Raw text extracted from `papers/q_and_absorption/` (Futterman, Kjartansson, Wang×2, Schönleber, Cheng & Margrave×2, QAPP/QEST refs, Q-Compensation P22 deck, q_compensation.pptx raw deck). David Brown legacy .ppt not extractable (needs catppt) — unused.

Updated `wiki/index.md` (5 concepts, 7 sources).

## 2025 — Term 2 Lecture 02 prep (linear noise attenuation: FK and tau-p)

**Source review:** surveyed `papers/radon_taup/`, `papers/noise_attenuation/`, textbooks. Margrave Ch. 2 FK/τ-p sections (§§2-53–2-76, PDF pp. 88–111) newly extracted — the primary theory reference. CGG ODT02 De-noise (K-filter, LNA, tau-P modules) already summarized. "Why Tau-P Transform.ppt" (WesternGeco) is text-poor and tau-p-decon oriented — deferred to the multiples lecture. Taner et al. 1990 and Marfurt et al. 1996 cited via Margrave (not in library).

**Source pages created (5):**
- `zhou_greenhalgh_1994_linear_parabolic_taup` — inverse-first derivations, p-direction deconvolution (aperture compensation), Rieber/CDR history.
- `bickel_2000_hyperbolic_radon_focusing` — envelope method unifying linear/parabolic/hyperbolic Radon (z=0/z→∞/z=νT₀).
- `maeland_1998_parabolic_radon` — parabolic Radon focusing geometry, peg-leg foci.
- `gower_2003_intouch_taup` — production tau-p noise suppression (model-and-subtract) + demultiple case study.
- `yilmaz_2001_seismic_data_analysis_taup` — §6.3 slant-stack chapter (RU translation): plane-wave decomposition, rho filter, f-k↔τ-p relation, Δp/aperture artifacts, dip filtering, interpolation, τ-p decon of multiples.

**Updated:** `margrave_2006_methods_of_seismic_data_processing` — added §§2-53–2-76 coverage (apparent velocity, 2-D F-K, spatial aliasing, projection-slice theorem, rho filter, LS τ-p).

Updated `wiki/index.md` (5 new source rows).

**Concept pages created (3, drafts feeding term02_lec02):** `fk_transform` (2-D FT, slope relation, spatial Nyquist), `fk_filtering` (mask types, tapers, low-f protection, QC), `rho_filter` (ramp |f| in inverse Radon, filtered back projection).

## [2026-10-04] translate | Russian version of Term 2 Lecture 02

Created `lecture_notes/ru/term02_lec02_linear_noise_attenuation.ru.md` — full Russian translation of the English lecture notes on linear noise attenuation (FK and tau-p): noise taxonomy, FK spectrum, spatial aliasing, FK filter masks, slant stack, reflection ellipses, Fourier slice theorem, inverse Radon and the rho filter. Rendered to PDF successfully. Terminology follows the project glossary (конус поверхностных волн, воздушная волна, кажущаяся скорость, наклонное суммирование, время пересечения, ро-фильтр, теорема о центральном срезе).

**Translation addendum:** created `lecture_notes/derivations/fk_taup_connection_and_rho_filter_derivation.ru.md` — Russian version of the companion derivation (projection-slice theorem, adjoint, round-trip 1/|f| defect, filtered back projection, rho-filter impulse response, matrix/LS view). The ru lecture's reference link now points to the ru derivation.

## [2026-10-04] slides | Term 2 Lecture 02 deck draft

Created `slides/term02/lec02_linear_noise_attenuation/slide_outline.md` (34 slides: title, objectives, motivation, noise taxonomy, FK spectrum, spatial aliasing, four FK masks + QC, slant stack, ellipses, tau-p aliasing/filtering, slice-theorem dictionary, inverse Radon + rho filter, LS teaser, summary, comprehension questions) and built `lec02_linear_noise_attenuation.pptx`. All 12 figures embedded (10 generated + 2 copied from the raw deck as `term02_lec02_noise_types.png`, `term02_lec02_ft_taup_connection.png`). Outline math adjusted to the plain-text LaTeX converter (no \boxed/\sqrt/\lesssim/\hat).

## [2026-10-25] wiki | Multiples lecture sources ingested (term02_lec03 prep)

Extracted and summarized 5 chapters of Verschuur's EAGE EET multiple-removal course from `papers/multiples/`: EET 01 (what's the problem), EET 02 (move-out discrimination, LS/high-res Radon), EET 05 (SRME principles), EET 06 (practical SRME), EET 07 (adaptive subtraction). Source pages: `verschuur_2006_eet01_multiples_problem`, `verschuur_2006_eet02_moveout_discrimination`, `verschuur_2006_eet05_principles_srme`, `verschuur_2006_eet06_practical_srme`, `verschuur_2006_eet07_adaptive_subtraction`.

**Concept pages:** created `multiples` (classification, characteristics, method families) and `srme` (feedback model, series/iterative forms, 2D matrix formulation, practical limitations); rewrote `adaptive_subtraction` to generalize the Wiener matching-filter/L1-L2/window-parameter treatment beyond surface waves to SRME demultiple. Updated `wiki/index.md` (5 sources + 2 concepts).

## [2026-10-25] lecture | Term 2 Lectures 03–04: Multiple Attenuation (two sessions)

Built the full demultiple lecture pair from the instructor's 8-point plan and the raw deck `slides/raw/multiples.pptx` (97 slides, RU), based on the ingested Verschuur EET chapters.

**Deliverables:**
- EN lecture notes: `term02_lec03_multiple_attenuation_kinematics` (nature, fingerprints, classification, FK/Radon demultiple incl. LS + high-res, limitations) and `term02_lec04_multiple_attenuation_prediction` (predictive decon → tau-p decon, SRME 1D/2D + wavelet + requirements, adaptive subtraction L1/L2 + parameters, shallow-water chain). Both rendered to PDF.
- Figures: 19 self-contained scripts (9 + 10) with honest numerics (adjoint-vs-LS Radon round trips; 2D SRME matrix engine with 8% prediction mismatch; IRLS L1 subtraction demos: 27%→1% primary damage; tau-p decon with 98% periodicity suppression) + 11 real-data carries extracted from the raw deck.
- Derivations: `highres_radon_derivation` (LS per-frequency → Cauchy sparsity → IRLS) and `srme_feedback_derivation` (feedback → implicit/series/iterative, surface operator, 2D matrix form, convergence condition).
- Decks: 29 + 27 slides from outlines via build_slides.
- Wiki: lecture_ready pages for both lectures; notation glossary extended (Δt_w, r_0, q, x_0/p_0, a(t), M, x_k, MCG, DRP, IRLS).

**Decisions (instructor, 2026-10-25):** two lecture numbers (lec03/lec04); HR Radon = objective + iteration demo in notes, full IRLS in derivation; shallow-water chain gets full figure + 5 min; figures = mix of synthetic + real-data carries. Exercises deferred by instructor. RU translation pending.

## [2026-10-25] figures | term02_lec03: taxonomy figure dropped (blackboard drawing)

Removed `term02_lec03_multiple_taxonomy.png` from `term02_lec03_multiple_attenuation_kinematics` (EN notes + slide 13 of the deck) per instructor decision: the two-axis taxonomy (surface vs. internal × long- vs. short-period) is drawn on the blackboard during the lecture. Notes renumbered (was Figure 7; Figures 8–12 → 7–11); slide 13 keeps the axes as bullets with a draw-on-board stage direction. Wiki figure list updated (8 synthetic + 5 real-data carries). The orphaned script `plot_multiple_taxonomy.py` and PNG are still in the repo pending cleanup decision.

## [2026-11-04] lecture | Term 3 Lecture 07: Introduction to Full-Waveform Inversion (wiki ingestion)

Ingested the FWI reference library from `papers/fwi/` ahead of building `term03_lec07_introduction_to_fwi`.

**Source pages (10):** `jones2019_fwi_mechanics_tutorial` (First Break tutorial — gradient/RTM link, cycle skipping), `metivier2026_fwi_nonconvexity_review` (GJI CC-BY review of non-convexity mitigations), `pratt1999_frequency_domain_fwi` (frequency-domain FWI, scale model, resolution), `tarantola1984_inversion_acoustic` (founding paper), `bohlen_fwi_lecture_series` (KIT course, 10 lectures), `zhang2015_land_data_fwi` (SPE land FWI strategies), `wang2020_land_fwi_challenges` (EAGE land FWI), `baldock2023_fwi_imaging` (EAGE FWI imaging), `keating2016_anacoustic_fwi` (CREWES Q-in-FWI hazards), `cova2017_land_multicomponent_conditioning` (CREWES land conditioning).

**Concept pages (2):** `full_waveform_inversion` (formulation, workflow, method comparison table, strengths) and `fwi_cycle_skipping` (mechanism, half-period criterion, mitigation taxonomy).

**Figures:** 19 figures extracted from the PDFs into `figures/term03_lec07/` (per instructor decision: reuse paper/course illustrations instead of generating). Extraction QC'd page-by-page.

## [2026-11-04] lecture | Term 3 Lecture 07: Introduction to Full-Waveform Inversion (built)

Built `term03_lec07_introduction_to_fwi` from the instructor's 4-topic plan (ray limits → formulation/non-linearity → advantages → modern challenges), conceptual/math-light per instructor decision, with **reused figures only** (19 extracted from `papers/fwi/`, none generated).

**Deliverables:**
- EN lecture notes (23 pp. PDF, 17 figures, 10 comprehension questions, reading list).
- Slide deck: 45 slides (18 figure slides) from `slides/term03/lec07_introduction_to_fwi/slide_outline.md`.
- Wiki: lecture_ready page + 2 concepts (`full_waveform_inversion`, `fwi_cycle_skipping`) + 10 source pages (logged above).
- Notation glossary (AGENTS.md) extended: FWI, RTM, m, d_obs/d_cal, C(m), ∂C/∂m, T/2, cycle skipping, frequency continuation, diving wave, adjoint source, sensitivity kernel, AWI, WRI, WEMVA, FWI imaging, parameter cross-talk.

**Structure:** §1 rays→wavefields (Fresnel floor, Pratt scale model, FWI idea, scales); §2 formulation & non-linearity (loop, gradient=RTM of residual, descent, cycle skipping + 5 work-around families, unifying relaxation principle); §3 advantages (BP 2004 resolution, Permian land, FWI imaging ×2, multiparameter + elastic test); §4 challenges (f⁴ cost, starting model/low freq, land, physics gaps, source/amplitudes, data quality); §5 summary table + questions.

**Pending:** instructor review of EN; RU translation after approval.

## [2026-11-04] lecture | Term 3 Lecture 07: expansion pass (timing rebalance)

After a timing estimate (~82–92 min for the first draft), applied the instructor-approved expansions without trimming:

- **§2.4 (new): wavenumber illumination** — |k| = (2f/v)·cos(θ/2) as the bridge between gradient anatomy, refraction-then-reflection practice, and long-offset value. Generated figure `term03_lec07_wavenumber_illumination.png` (self-contained script; the only non-reused figure) after Sirgue & Pratt (2004) / Métivier & Brossier (2026).
- **§3.1: gather-level QC figure** — Wang et al. (2020) Fig. 5 (Permian gathers flatten).
- **§4.3: land case studies** — Inner Mongolia workflow (Zhang & Dai 2015 Figs. 8–9, composited with row titles) and onshore Mexico DMFWI (Sheng et al. 2022 Figs. 2–3; new source page `sheng2022_land_fwi_imaging`). Corrected DMFWI = dynamic-matching FWI (cross-correlation misfit).
- **Checkpoints 1–2** — 2-minute discuss-with-neighbour moments (half-period calc; cost-vs-frequency calc), in notes and deck.

Deliverables after expansion: notes 27 pp. / 21 figures; deck 52 slides / 26 figure slides; timing ≈ 100 min untrimmed — trim candidates noted in lecture_ready (§2 gradient slides, scale-model-verdict merge). Pending instructor review; RU after approval.

## [2026-11-05] fix | Term 3 Lecture 07 §2.4: sum vs difference of slowness vectors (after source check)

Verified the wavenumber-illumination claim against Sirgue & Pratt (2004) (`papers/fwi/sirgue2003.pdf`, extracted to `_raw_text/sirgue2003.txt`). The paper's eq. (11) and Fig. 1: the update wavenumber is **k = k0(ŝ + r̂)** — the SUM of the source→scatterer and receiver→scatterer unit vectors. Our lecture/figure wrongly said "difference of the two slowness vectors pointing from the scattering point back toward the source and the receiver"; with those drawn directions it must be the sum (the difference convention belongs to propagation-direction vectors in diffraction tomography, where the receiver-side vector points scatterer→receiver — flipping it turns sum into difference). The magnitude formula (2f/v)cos(θ/2) and the end members were already correct and consistent only with the sum.

Changes: lecture §2.4 text + Figure 7 caption fixed; "Sum or difference?" aside added; `plot_wavenumber_illumination.py` now draws k ∝ p_s + p_r along the bisector (PNG regenerated, collision QC via figure-maker); new source page `sirgue2004_frequency_selection.md` + index row + reading-list entry; EN PDF re-rendered.

## [2026-11-05] edit | Term 3 Lecture 07 §2.4: "Why it works" geometric intuition added

After the |k| = (2f/v)cos(θ/2) formula, added the instructor-approved intuition: the update's phase = the total two-leg path S→point→R (Sirgue & Pratt eq. 11), one oscillation per λ of added path — oscillates only where both legs change together, smooth where one leg's gain pays the other's loss; equal-path loci = Fresnel ellipses (§1.3, Figure 5 impulse-response smiles), update paints stripes across them (λ/2 under the pair → reflection; broad/smooth along the ray path → transmission). EN PDF re-rendered.

## [2026-11-05] ingest | Warner et al. (2013) source page

Created `wiki/sources/warner2013_anisotropic_3d_fwi.md` from `papers/fwi/warner2013.pdf` (raw text extracted to `_raw_text/warner2013.txt`). Warner, Ratcliffe, Nangoo, Morgan, Umpleby, Shah, Vinje, Štekl, Guasch, Win, Conroy & Bertrand (2013), *Geophysics* 78(2), R59–R80, DOI 10.1190/geo2012-0338.1 — title verified against the Crossref DOI record. Page covers: half-cycle criterion for the starting model, cycle-skipping QA via wrapped phase residuals (Shah et al. 2012 approach), data-driven starting-frequency choice, the 13-step practical FWI workflow, sparse random-source inversion (~5–10× cheaper), six multiscale bands 3.0–6.5 Hz, λ/2 resolution bound, TTI starting model, Tommeliten Alpha results. Flagged that this is NOT the AWI paper (Warner & Guasch 2016 is separate). Added index row and a "Suggested reading and sources" entry in `lecture_notes/en/term03_lec07_introduction_to_fwi.en.md` (§2.6 citation previously missing from the list). Also: `plot_wavenumber_illumination.py` — removed the unlabeled black |k| bars in panel (b) per instructor request; PNG regenerated. EN PDF re-rendered.

## [2026-11-29] figures | Term 2 Lecture 04 adaptive subtraction

Rebuilt the L1/L2 comparison with identical lag support and correctly weighted residual equations. Split out the filter-length example so students can compare what short and long filters remove from the same synthetic trace. Updated the lecture notes and slide outline.

## [2026-11-29] figures | Term 2 Lecture 04 2D SRME

Redesigned the DRP figure around one source–receiver pair: highlight the water-bottom bounce in the MCG, sum across DRPs, and subtract the same prediction from the recorded trace. Synchronized the figure caption, slide outline and lecture-ready page.

## 2026-11-29 — Derivation organization

Moved derivation sources and accompanying PDFs into lecture-specific folders under `lecture_notes/derivations/`; updated current references. Historical paths above reflect their original locations.

## 2026-12-20 — Term 2 Lectures 05–06: migration and imaging

Added source guides for Gerritsma I–III, Robein's Kirchhoff and RTM teaching sequences, and Gray et al. (2001). Extended the Margrave guide with a visual review of selected Chapter 8 pages; recorded the coordinate, sign and speed conventions used in class. Added [Kirchhoff](concepts/kirchhoff_migration.md) and [wavefield migration](concepts/wavefield_migration.md) concept pages and teaching sequences for [Lecture 05](lecture_ready/term02_lec05_migration_geometry_and_kirchhoff.md) and [Lecture 06](lecture_ready/term02_lec06_wavefield_migration_and_rtm.md).
