# Term 02 · Seismic migration and imaging — draft outline

**Lecture 05 (90 min):** Where does a reflection belong? Geometry and Kirchhoff migration.

**Lecture 06 (90 min):** How do we reconstruct the wavefield? One-way methods, RTM and production decisions.

**Opening and closing question:** A stack shows a crossing of events and a broad arc. Are there two reflectors and a curved bed, or one folded reflector and a small diffractor? Ask for a sketch before showing the geology. Return to the same section at the end of the term: what evidence would make us trust the migrated image?

**Through both lectures:** Follow one point, then a dipping bed and a syncline. Change only one thing at a time: the velocity, the propagation method or the offset. Judge **position** against the known structure and **focus** by how tightly the diffraction collapses. A sharp image can still be in the wrong place.

**Notation for the board:** In the wavefield $u(x,z,t)$, $x$ is horizontal position, $z$ increases downwards. Use $m$ for surface midpoint, $X$ for **full** source–receiver offset, $P=(x_P,z_P)$ for an image point, $t$ for recording time and $\tau$ for migrated vertical two-way time. Start in 2-D, isotropic, constant physical velocity $v$. Label each change of assumptions.

---

## Lecture 05 — From apparent structure to Kirchhoff migration

**Proposed notes:** `lecture_notes/en/term02_lec05_migration_geometry_and_kirchhoff.en.md`

**Prerequisites:** CMP geometry, NMO and stacking (Term 01); summation along curves and the distinction between an adjoint and an inverse (Lec 03); why multiples survive processing (Lecs 03–04).

### Learning objectives

Students should be able to:

1. Predict how migration changes a dipping event, a syncline and a point diffraction.
2. Convert a measured zero-offset time slope into geologic dip under stated assumptions.
3. Draw the data and image slices of a wavefield and explain what NMO + stack leaves unresolved.
4. Construct a traveltime curve and an impulse response, and use either to explain the same Kirchhoff sum.
5. Recognize when a symmetric time-migration curve cannot put an event in the right place.

### 1. What do we want the interpreter to see? (6 min)

- Show the unmigrated section first. Mark a flank, a crossing and a diffraction apex. Ask the class to trace the bed and locate the end of a reflector.
- Reveal the migrated section, then the model. Separate **structural correction** (move the flank, steepen the dip, untie the synclinal bow tie) from **focusing** (collapse the diffraction from a small object or edge).
- Connect to demultiple: an extra arrival can be migrated into a convincing false reflector. Migration assumes a propagation history; it does not identify primaries for us.

### 2. Three drawings of one dipping bed (12 min)

- Draw a plane in true depth and two normal-incidence rays. Plot each return directly under its surface station, first in time, then in apparent depth $z'=vt/2$. Which distance is measured along the ray? Which is vertical?
- **Board derivation:** on a line along dip, the change in normal path length is $\Delta m\sin\delta$. For true dip $\delta$ and apparent dip $\alpha$ on an equally scaled $(m,z')$ plot,

  $$\frac{dt}{dm}=\frac{2\sin\delta}{v},\qquad \tan\alpha=\frac{v}{2}\frac{dt}{dm}=\sin\delta.$$

- **Worked pick:** 50 ms over 100 m at 2,000 m/s gives $\tan\alpha=0.5$, so $\alpha\approx26.6^\circ$ and $\delta=30^\circ$. A time display has a slope in ms/m, not a scale-independent angle.
- Swing the apparent point back along a circle of constant path length. It moves updip and shallower; the reconstructed bed is steeper. Check the horizontal-bed limit. Simply relabelling time as depth cannot move a point sideways.

### 3. Two views of one wavefield; what stacking achieves (10 min)

- Draw an $(x,z,t)$ box. In the **zero-offset exploding-reflector model**, let all reflector points emit at $t=0$ and use propagation speed $c=v/2$ to reproduce two-way times. The recorded section is the face $d(x,t)=u(x,0,t)$; the target image is $I(x,z)=u(x,z,0)$.
- **Board:** $u_{tt}=c^2(u_{xx}+u_{zz})$ away from sources. Modelling propagates the initial pattern to the surface. Migration uses the observations and a velocity model to estimate that pattern. Limited aperture and bandwidth make this an approximate reconstruction, not an exact inverse.
- Start from real source–receiver pairs. NMO corrects moveout towards zero offset; stacking combines traces at their CMP. For a flat bed in a simple medium this works well. On a dip the reflection points need not coincide or lie below the CMP. A flat gather does not prove correct lateral position.
- **Question:** If the arrival time is right, what determines how far sideways we should move the event? Draw two candidate raypaths. Save the two-wavefield answer for Lec 06.

### 4. Build a diffraction, then image it in depth and in time (15 min)

1. **Forward model (5 min).** Light up one point at $(0,400\,\mathrm{m})$ in $v=2{,}000$ m/s. Move the coincident source and receiver along the line. The apex is at 400 ms. At $m=300$ m the one-way distance is 500 m, so the return is at 500 ms. Add more points: overlapping wavelets reinforce along the reflection event.
2. **Depth migration (5 min).** Pick a trial $P$ in a depth model. Trace rays and add the source and receiver times, $T(P;s,r)=T_s(P)+T_r(P)$. Sample the signed amplitudes at those times, sum and place the result at $P$. Repeat at a neighbouring point. Compare correct, slow and fast models: check depth **and** loss of focus.
3. **Time migration (5 min).** Use an analytic, symmetric zero-offset curve about the trial image position:

   $$T(m)^2=\tau^2+\frac{4(m-x_P)^2}{V_{\mathrm{mig}}^2},\qquad \tau=2z_P/v\ \text{in constant velocity}.$$

   Here $m-x_P$ is the lateral distance to the point, **not** source–receiver offset. The formula is exact in the simple model; conventional time migration approximates the overburden locally over the aperture. Show two separate effects: equal thicknesses occupy different time intervals in different velocities; a lateral velocity contrast bends rays and skews the diffraction. Changing one symmetric curve's curvature cannot match both flanks. Compare with a depth image displayed in time to isolate lateral error.

### 5. Classify a migration by four questions (7 min)

| Question | Choices and immediate trade-off |
|---|---|
| Where is the image built? | Time: economical local traveltimes. Depth: follow refraction through a spatial interval-velocity model, which must be built and checked. |
| When are offsets combined? | Post-stack: fewer traces, lost offset information. Pre-stack: keep source–receiver geometry and velocity diagnostics at higher cost. |
| How is propagation computed? | Ray-based Kirchhoff: flexible traveltime sums, often a limited set of arrivals. Wavefield extrapolation: propagate interfering arrivals on a computational grid. |
| Which propagation directions are retained? | For wavefield methods, conventional one-way depth stepping versus two-way propagation in time (RTM). Turning paths motivate the extra cost. |

Have students classify **post-stack Kirchhoff time migration** and **pre-stack Kirchhoff depth migration**. Both use the same summation idea. Ray methods also come from the wave equation; the distinction is how much of its solution we compute.

### 6. Kirchhoff migration: two ways to do one sum (20 min)

- **Raypaths → tables → surface (5 min).** Draw rays from a source and a receiver to a grid of trial points. Add the two one-way tables. Fix a recorded time and contour the sum: this is an **isochron**, the impulse response of one sample. In constant velocity it is a lower half-ellipse with source and receiver at its foci; at zero offset it becomes a semicircle. Fix $P$ instead and vary the trace: now we have a diffraction curve (a surface for areal acquisition).
- **What weights the sum? (6 min).** Start with the unweighted diffraction stack. Annotate the 3-D constant-velocity, planar-surface Kirchhoff integral from Margrave 8-40–41, one factor at a time. Mark the surface element, time argument, obliquity $\cos\theta$, distance $R$, and wave speed $c$. The near-field term scales as $u/R^2$; the far-field term as $\partial_t u/(cR)$. At many wavelengths the latter dominates. Explain differentiation, spreading and directionality before dropping the near field. The 2-D line example illustrates the geometry, not the full 3-D amplitude filter.
- **Build the image twice (7 min).** First spread each filtered input sample along its image-space isochron and add overlapping arcs. Then hold one image point fixed, gather the filtered trace samples along its data-space traveltime curve and place the sum there. Colour the same three sample–point pairs in both drawings. For trace $j$, filtered data $q_j$, weight $W_j$ and predicted time $T_j$:

  $$I(P)=\sum_j W_j(P)\,q_j\!\left(T_j(P)\right).$$

  Draw a small table with traces as columns and image points as rows. Filling it column by column or row by row gives the same row sums **if the weights, aperture and interpolation agree**. These are two implementations of migration, not modelling versus migration.
- **What could spoil the sum? (2 min).** Truncate the aperture, skip traces or add a burst. Predict missing steep dips, aliased arcs and migration smiles before showing the panels.

### 7. Demo: can we recover the point and the syncline? (10 min)

Use `../experiments/migr_python/migr_demo/` with precomputed panels so the class spends time interpreting, not waiting for loops.

1. `HuygensForwardModelling.model_single_diffraction(0, 400)` → mark the 400 and 500 ms picks. Ask which samples contribute to the target.
2. `MigrationTemplate.migrate_kirchhoff(velocity_model=...)` → compare 1,800, 2,000 and 2,200 m/s on the **same data**, aperture and scale. Hide the labels and let students choose the best focus. This is post-stack **time** migration; use the depth example in §4 for depth errors.
3. `DepthModel('syncline')` → `forward_model_huygens(add_noise=False)` → migrate and overlay the known horizon in vertical time. The default 100 m spacing of model points makes individual diffractions visible. Use the deck's continuous-bed example for the complete bow tie.

### 8. Check understanding and bridge to Lec 06 (10 min, including questions)

- Why can a perfectly NMO-corrected reflection still be misplaced?
- Sketch what **one image point** produces in the data and what **one input sample** produces in the image. Which sketch changes if source and receiver separate?
- A fast lens distorts only one flank of a diffraction. What will a symmetric time-migration operator miss?
- **Bridge:** What if two rays reach the same point and the later arrival is stronger? Which time goes into our table?

---

## Lecture 06 — Wavefield continuation, RTM and the final image

**Proposed notes:** `lecture_notes/en/term02_lec06_wavefield_migration_and_rtm.en.md`

**Prerequisites:** Lec 05; Fourier time shifts and the $f$–$k_x$ spectrum (Term 01 and Term 02 Lec 02); cross-correlation and stacking.

### Learning objectives

Students should be able to:

1. Explain Stolt mapping and phase-shift continuation as two uses of the same wave equation.
2. Separate vertical time shift from focusing and identify what changes for $v(z)$ and $v(x,z)$.
3. Distinguish a missing ray arrival from a propagation direction excluded by one-way modelling.
4. Build one RTM image contribution from two snapshots and recognize an unwanted correlation.
5. Use migrated gathers to propose a velocity check and choose a suitable QC or production migration.

### 1. Reopen the wavefield box (6 min)

- Replay the 400 ms diffraction. Instead of summing selected samples, move the observation level down through the model. Where is the apex when the new level reaches 400 m?
- Return to the exploding boundary: simultaneous emission at $t=0$, speed $c=v/2$, approximate zero-offset input. **Continue → read $t=0$ → step again.** The time-zero samples collected at successive depths form the image. This is not yet a physical shot experiment.

### 2. Stolt migration: change the spectral coordinates (9 min)

- Show a dipping event and one marked spectral component. Keep horizontal wavenumber fixed. The wave equation tells us which vertical wavenumber belongs to its frequency.
- **Board** (angular units, $\omega=2\pi f$): $k_z^2=(\omega/c)^2-k_x^2$. Draw the propagating region. Map $(k_x,\omega)$ to $(k_x,k_z)$, interpolate onto a regular grid, apply the amplitude factor and inverse transform to $(x,z)$.
- One fast transform pair and a remapping work for constant velocity. Ask why one global mapping cannot describe two layers with different speeds. Leave the Jacobian and branch conventions to the derivation.

### 3. Phase shift: focus and advance one layer at a time (12 min)

- Use the same dispersion relation locally. For a propagating component with positive frequency, write the continuation factor as $e^{i k_z\Delta z}$ with the Fourier convention of Margrave 8-33. Update $c(z)=v(z)/2$ for each layer, read the time-zero slice and repeat.
- **Board and visual:** $k_z\Delta z=(\omega/c)\Delta z+(k_z-\omega/c)\Delta z$. The first term shifts every trace by the same time; the second depends on dip and focuses the diffraction. For $k_x=0$ the focusing term vanishes. Show shift alone, focusing alone, then both.
- Compare the point from Lec 05 using `migrate_stolt()` and `migrate_phase_shift()`. Both toy routines use constant velocity. Use the layered sketch, not the toy code, to explain $v(z)$.
- **Lateral variation:** phase shift plus interpolation (PSPI) extrapolates with several reference velocities, then interpolates the wavefields at each lateral position. What extra work buys this flexibility?

### 4. Which paths do we lose? One-way finite differences and ray methods (10 min)

- Draw a depth step and neighbouring grid samples. Finite differences approximate a one-way wave equation with local $v(x,z)$. Contrast a narrow-angle approximation with a steeper event. A variable coefficient does not remove dip or direction limits.
- **Two different failures:** (a) draw two paths reaching the same point. A first-arrival table drops the later, possibly stronger branch. Multi-arrival Kirchhoff exists; one-way wave extrapolation can carry interfering branches travelling in the allowed direction. (b) Draw a ray turning back towards shallower depths. A conventional single-direction depth march cannot follow the entire path.
- Show a steep salt flank or prism reflection. Ask what changes if we step in **time** and allow propagation both up and down.

### 5. RTM: build a shot image one snapshot at a time (20 min)

Switch explicitly to a physical shot and the **full velocity $v$**. Two wavefields now replace the exploding-reflector shortcut. Revisit the 400 m point with a coincident source and receiver directly above it. The source front reaches the point at 200 ms. Back-propagating the 400 ms return for 200 ms puts the receiver front there at the same physical time. This is the wavefield version of $T_s+T_r=400$ ms.

Use Étienne Robein's `slides/raw/migration/RTM_WEM.pdf` (PDF page numbers below).

1. **Source (3 min).** Fire the known wavelet at the shot point, propagate the two-way wave equation forward, save or reconstruct source snapshots $u_s(P,t)$. Mark the wavefront at 1.0 s.
2. **Receivers (4 min).** Read the last row of the shot record first. Inject the recorded samples at receiver positions in reverse chronological order and propagate back through the same model. Follow one returning front (pp. 1–5, 45, 48, 63). This reconstruction is $u_r(P,t)$.
3. **Meet at the same physical time (5 min).** Pause at 1.0 s and retrieve the source snapshot for **that** time. Multiply the two values at every grid point. Where is the product large? Add it to the running image (pp. 77–82, 86). Only now name the zero-lag cross-correlation imaging condition:

   $$I_{\mathrm{shot}}(P)=\sum_t u_s(P,t)\,u_r(P,t)\,\Delta t.$$

4. **Accumulate (3 min).** Step through a few more times, reveal the migrated shot and compare with the model (pp. 121–122). Sum contributions from many shots for coverage. `rtm.pdf` pp. 1–7 and 42–43 are the short replay.
5. **What else correlates? (5 min).** Return to `RTM_WEM.pdf` pp. 123–126. Reflections generated in the velocity model can make same-direction waves coincide and produce broad, low-wavenumber artifacts. Contrast one intended and one unwanted product. Mention directional separation or a smooth propagation model, with the risk of losing useful energy. Balance turning-wave and multipath imaging against velocity sensitivity, illumination, computation and snapshot storage/recomputation.

### 6. Why migrate before stacking? Return to Kirchhoff (14 min)

- **The pyramid of Cheops (5 min).** Fix the point $P$ and move source $s=m-X/2$ and receiver $r=m+X/2$. In constant velocity draw the two lengths before writing the double square root:

  $$T(m,X;P)=\frac{\sqrt{(s-x_P)^2+z_P^2}+\sqrt{(r-x_P)^2+z_P^2}}{v}.$$

  Build the diffraction surface in $(m,X,t)$. Slice at $X=0$ to recover Lec 05, then at fixed nonzero offset to get a common-offset migration curve. Slice at $m=x_P$ to recognize NMO-like moveout. The pyramid is a **data-space** object.
- **Two processing orders (4 min).** Compare NMO → stack → migrate with a common-offset Kirchhoff workflow: bin by offset (and azimuth in 3-D) → migrate each subset with its own geometry → collect the images at one lateral position → inspect → mute/weight and stack. This is one pre-stack implementation; the RTM example grouped by shot.
- **Make velocity errors visible (5 min).** Compare common-image gathers (CIGs) with residual curvature versus aligned events. Pick residual moveout → update the interval-velocity model → remigrate → check flatness, focus and well depths before the final stack. Flatness is evidence, not proof of correct depth. Ask what diagnostic was lost by stacking first.

### 7. Choose a method and place it in the processing sequence (9 min)

**Production path:** geometry and datum checks → amplitude/phase conditioning, noise and multiple attenuation → sampling QC and regularization where needed → pre-stack migration ↔ gather QC and model updates → final migrated stack → interpretation. Regularization is particularly important for grid-based methods; Kirchhoff can use irregular coordinates but cannot restore missing illumination.

**QC path:** branch off early and after major processing changes. Use a quick stack and post-stack time migration with fixed display and velocity to see whether a fault sharpens, multiples persist or a burst spreads into smiles. Check statics, aperture, spatial sampling and offset/azimuth coverage before blaming the algorithm.

| Task / method | Relative cost for this workflow | What we gain / what to check |
|---|---|---|
| Quick QC: post-stack time migration | Low | Rapid structural comparison; lost offset diagnostics, limited lateral accuracy. |
| Mild lateral variation: pre-stack Kirchhoff time migration | Low–moderate | Retains offsets; check symmetric-curve assumption. |
| Production workhorse: pre-stack Kirchhoff depth migration | Moderate | Flexible geometry, targeted imaging and CIGs; check model and missing arrivals. |
| One-way wave-equation depth migration | Moderate–high | Interfering arrivals and lateral variation; check steep and turning paths. |
| Complex geology: RTM | High | Two-way propagation; check illumination, spurious correlations and storage budget. |

Cost ranks are indicative, not fixed ratios. Frequency, grid size, aperture, number of shots and model iterations can change the ranking.

### 8. Term close: defend an image (10 min, including questions)

- Return to the opening crossing and arc. Which change supports a structural interpretation, and which shows improved focus? What independent observation could disprove the depth placement?
- Give three jobs: overnight processing QC, a production survey with lateral velocity variation, and a turning-wave salt-flank target. Pick a method, name the approximation being accepted and specify one QC display.
- A migrated stack looks clean but its gathers curve with offset. What should happen before delivery? Carry this question into Term 03's processing QC lecture.

---

## Preparation map

**Math depth:** derive the dip relation and point times in Lec 05; build the weighted sum from the drawing. In Lec 06 use the dispersion relation, split the phase, multiply two snapshots and construct the double square root from distances. Keep Green's-function derivation and 2-D versus 3-D filtering in a separate Lec 05 derivation; reserve Fourier signs, Stolt scaling and the one-way finite-difference approximation for a Lec 06 derivation. No code walkthrough required.

### Visuals and local references

Slide numbers refer to `slides/raw/migration/migration.pptx` (133 slides), not the older numbering in `notes.docx`. Margrave references are **printed chapter pages** in `papers/textbooks/Methods of Seismic Data Processing.pdf`, Ch. 8 (PDF pp. 299–350). Other references below are under `papers/migration/` unless noted.

| Visual to prepare or reuse | Starting material |
|---|---|
| True bed / time slope / apparent depth; stack versus migrated section | Deck 2–5, 27; Margrave 8-2–8-8; Gerritsma Part I p. 56 for the bow tie. |
| One point → many diffractions → reflector; slow/right/fast velocity | Deck 7–38; Margrave 8-9–8-19; toy point and syncline panels. |
| Time stretch versus lateral misplacement under a velocity contrast | Deck 39–52; Margrave 8-37–8-39; Robein EAGE Ch. 03 pp. 13–20 (seafloor channels). |
| One sample → isochron; one point → diffraction; annotated integral | Deck 53–57, 63–80; Margrave 8-40–8-45; Gerritsma Part III pp. 9–10, 35; `Movie of Ray-based migration.pdf` for progressive buildup. |
| Wavefield box, Stolt grid and phase-shift sequence | Deck 92–116, especially 106; Margrave 8-14–8-36. Use the same point and time scale as Lec 05. |
| One-way stencil, first versus later arrival, turning path | Deck 117–130, 133; Margrave 8-46 onward; Gray, Etgen, Dellinger & Whitmore (2001), *Seismic migration problems and solutions*, pp. 1629–1631. |
| RTM source / receiver / product / accumulated image | Deck 58–62, 131; Robein snapshot sequence in Lec 06 §5. Keep the four panels in fixed positions. |
| Cheops slices, common-offset images, CIGs and final stack | Gerritsma Part I pp. 127–128, 147; deck 6, 81–91, 132; Robein EAGE Ch. 02 pp. 56, 101, 158. |

**Demo preparation:** `migration_algorithms.py` currently runs phase shift by default. Call the three methods explicitly on the same noiseless input. In the single-point check the peaks were at $x=0$ and 398–402 ms (one 2 ms sample from the predicted 400 ms). Compare position and focus, not absolute amplitudes. Use each output's own sample count when plotting; the Stolt result has one fewer time sample than the input.

**Course links:** [NMO](../../wiki/concepts/normal_moveout.md) · [Velocity analysis](../../wiki/concepts/velocity_analysis.md) · [Multiples](../../wiki/concepts/multiples.md) · [F–K transform](../../wiki/concepts/fk_transform.md) · [Aliasing](../../wiki/concepts/aliasing.md) · [Regularization](../../wiki/concepts/seismic_data_regularization.md) · [Margrave source page](../../wiki/sources/margrave_2006_methods_of_seismic_data_processing.md)
