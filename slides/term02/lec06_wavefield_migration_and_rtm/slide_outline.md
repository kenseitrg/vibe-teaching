# Term 2 · Lecture 06 — Seismic imaging II

---

## Slide 1 — Wavefield migration and RTM
- Seismic Data Processing · Term 2 · Lecture 06
- Where and when do the two waves meet?

---

## Slide 2 — The first arrival is weak. Now what?
- In A, two rays reach the same target. Suppose the later arrival carries most of the energy.
- A first-arrival table drops it. We could trace both branches and assign weights to each.
- What if we propagated the entire wavefield instead? Would that solve B as well?
- Figure: `term02_lec06_propagation_limits.png`

---

## Slide 3 — Lower the receivers by 100 m
- Return to the point at x = 0, depth 400 m. For zero-offset data, use c = v/2 = 1,000 m/s.
- Directly above the point, the path shortens from 400 to 300 m. The pulse arrives 100 ms earlier.
- At x = 300 m, the new path is √(300² + 300²) ≈ 424 m. How much earlier does that pulse arrive?
- Figure: `term02_lec05_kirchhoff_duality.png`

---

## Slide 4 — Continuation changes the curve
- At the side station the time drops from 500 to 424 ms. That is a 76 ms advance, not 100 ms.
- Continue the whole field to a new depth. Save its values at t = 0 as one image row.
- Keep all other times for the next depth step. The point reaches zero time at 400 m.
- Figure: `term02_lec05_wavefield_slices.png`

---

## Slide 5 — A triangle in the spectrum
- A plane wave oscillates in time, along the line and in depth. The recording gives us the first two.
- In cycles per metre, as in the plot, write Kx² + Kz² = (f/c)². Find the vertical component by Pythagoras.
- In radians per metre: kx² + kz² = (ω/c)². Use ω = 2πf. Keep the two sets of units separate.
- Figure: `term02_lec06_stolt_mapping.png`

---

## Slide 6 — Stolt migration: follow one sample
- Hold Kx at 0.03 cycles/m. At 50 Hz and c = 1,000 m/s the total spatial frequency is 0.05 cycles/m.
- The missing side is Kz = √(0.05² − 0.03²) = 0.04 cycles/m.
- Follow the orange dot from the input frequency in A to the vertical wavenumber in B.
- Figure: `term02_lec06_stolt_mapping.png`

---

## Slide 7 — Where is the 42.4 Hz sample?
- The output grid also needs Kz = 0.03 cycles/m. At the same Kx, this requires f ≈ 42.43 Hz.
- The input grid has 40 and 50 Hz. Interpolate the complex values with weights 0.757 and 0.243 to retain phase information.
- Account for the change in grid spacing. Omit the region with no real vertical wavenumber in this example.
- Figure: `term02_lec06_stolt_mapping.png`

---

## Slide 8 — One mapping for the whole section
- Transform the recorded section from position and time to horizontal wavenumber and frequency.
- Replace frequency by vertical wavenumber. Invert the spatial Fourier transform to get position and depth.
- Stolt migration is fast at constant velocity. If a slow layer overlies a fast layer, which speed would set the vertical wavelength?

---

## Slide 9 — Phase shift: one layer at a time
- Set c(z) = v(z)/2 in each layer. For positive frequencies, kz = √[(ω/c)² − kx²]. A depth step Δz adds phase kz Δz.
- Check the sign on a vertical arrival. As we move closer to the reflector, the pulse should arrive earlier.
- Extract one image row at zero time. Change velocity for the next layer and continue the field again.
- Figure: `term02_lec06_phase_shift.png`

---

## Slide 10 — Move the apex or focus the flanks?
- B: advance every trace by 400 ms. The apex reaches zero, but the hyperbola remains.
- C: apply only the dip-dependent phase correction. The energy focuses at 400 ms.
- D: combine both steps. The focus is now on the dotted zero-time line.
- Figure: `term02_lec06_phase_shift.png`

---

## Slide 11 — What if speed changes sideways?
- One Fourier component spans the line. A single phase shift cannot fit different speeds on its left and right halves.
- Phase shift plus interpolation (PSPI): continue one step at several reference speeds. Return each field to horizontal position.
- At 2,200 m/s, combine 60% of the 2,000 m/s field with 40% of the 2,500 m/s field. Interpolate before making the image.

---

## Slide 12 — How can adjacent traces help?
- Finite differences estimate horizontal curvature from neighbouring amplitudes at one depth and time.
- With values 1, 2, 1 at 10 m spacing, curvature ≈ (1 − 2 × 2 + 1) / 10² = −0.02 per m². Three equal samples give zero.
- The next depth step uses these local differences. Its coefficients can vary with the speed from one grid point to the next.

---

## Slide 13 — Which error can a finer grid fix?
- With too few samples per wavelength, numerical dispersion distorts the wave. A finer grid helps.
- The 15° one-way approximation also makes an angular error. At 60° from vertical it uses 0.625 instead of cos 60° = 0.500.
- A smaller grid interval cannot repair that approximation. Finite differences can solve either one-way or full wave equations.

---

## Slide 14 — Two different ways to lose a wave
- A: both arrivals travel downwards. One-way continuation can carry both, even if a first-arrival table keeps only one.
- B: the wave turns upwards. A calculation that always steps deeper cannot follow the rising leg.
- Near a salt overhang, that leg may be the only way to illuminate the target.
- Figure: `term02_lec06_propagation_limits.png`

---

## Slide 15 — RTM returns to a physical shot
- In reverse-time migration (RTM), only the source fires at t = 0. Use the actual speed v = 2,000 m/s, not half speed.
- Step in time and update all depths together. Energy can move down, sideways and back up.
- For a source directly above the 400 m point, when does the wave hit it? When does the coincident receiver record the echo?

---

## Slide 16 — Two receivers, one reflection time
- At zero offset the echo arrives at 400 ms. Backtrack 200 ms to reach the point at physical time 200 ms.
- Move only the receiver to x = 300 m. Its 500 m leg takes 250 ms, so the echo arrives at 450 ms.
- Backtrack again: 450 − 250 = 200 ms. Different recorded times lead to the same reflection time.
- Figure: `term02_lec06_rtm_snapshots.png`

---

## Slide 17 — Reconstruct the two fields
- A: inject the shot wavelet. Save the source field as it propagates forwards. At 200 ms an entire front could be reflecting.
- B: start at the record end. Impose one row of the shot gather at the receivers, step backwards and repeat.
- Find the marked point on both fronts at the same physical time.
- Figure: `term02_lec06_rtm_snapshots.png`

---

## Slide 18 — Multiply first, then accumulate
- C: at every grid point multiply the two signed amplitudes for the same time. A negative reflection matters too.
- D: sum these products over time, multiplying by the time step Δt. This is zero-lag cross-correlation.
- Zero lag means matching clocks. It does not mean zero offset or using only the frame at t = 0.
- Figure: `term02_lec06_rtm_snapshots.png`

---

## Slide 19 — Check the clock yourself
- A pulse arrives at 650 ms. At a trial point, the source leg takes 270 ms and the receiver leg takes 380 ms.
- Which two snapshots should overlap there? What would you compare if you used 650 ms instead?
- Now try a neighbouring point whose receiver leg takes 400 ms. Keep the source time fixed. How far apart are the pulse centres?

---

## Slide 20 — RTM checks the Kirchhoff time
- The receiver pulse reaches the first point at 650 − 380 = 270 ms in the reverse calculation. It meets the source pulse there.
- At the second point it arrives at 250 ms. A 20 ms mismatch samples the wavelet autocorrelation away from its peak.
- Kirchhoff predicts the sum of the two leg times. RTM checks the same timing through wavefield overlap.

---

## Slide 21 — What else can correlate?
- Two branches in each field give four products. Only one pair may describe the primary we want.
- An upgoing reflection generated in the source field can overlap the reconstructed upgoing field along a long path. A broad background builds up.
- Test smoothing or directional separation against the target reflection. A cleaner background alone is not enough.

---

## Slide 22 — Could we store every snapshot?
- A 500 × 500 × 300 grid contains 75 million samples. At four bytes per sample, one pressure snapshot takes 300 MB.
- For 3,000 time steps that is 900 GB per shot for just one field.
- Save selected states and recompute the missing steps, compress the field or reconstruct it from boundary values. Which option trades memory for extra computation?

---

## Slide 23 — One point gives a surface of times
- Let m be midpoint and X the full signed offset. Source and receiver positions are s = m − X/2 and r = m + X/2.
- For our point at (0, 400 m), add the two lengths √(s² + 400²) and √(r² + 400²), then divide by v.
- Plot time against both m and X. This data surface is the pyramid of Cheops.
- Figure: `term02_lec06_cheops.png`

---

## Slide 24 — Where does the factor of four go?
- B: set X = 0 and vary m. Both legs span the same horizontal distance, giving T² = (2z/v)² + 4m²/v².
- C: hold m = 0 and vary X. Each leg spans half the offset, giving T² = (2z/v)² + X²/v².
- At X = 1,200 m the centre return is now 721 ms. Which cut describes an NMO test?
- Figure: `term02_lec06_cheops.png`

---

## Slide 25 — Why keep the offsets separate?
- After stack: align each CMP gather, sum it and migrate the approximate zero-offset section. This is fast.
- At a crossing, the correction that aligns one dip may smear the other. Migration cannot reliably recover signal lost in the stack.
- Before stack: migrate with the actual source and receiver positions. Compare partial images before adding them.
- Figure: `term02_lec05_syncline_and_point.png`

---

## Slide 26 — Build a common-image gather
- A CMP gather groups input traces by surface midpoint. For this Kirchhoff example, first migrate each offset class in the same model.
- At one image position, take a vertical trace from every partial image. Arrange them by offset to form a common-image gather (CIG).
- For a flat bed at 400 m, what should remain constant across the gather?
- Figure: `term02_lec06_image_gathers.png`

---

## Slide 27 — Work out the bend at 600 m offset
- At 600 m full offset, the measured time is 0.500 s. A trial speed of 1,800 m/s gives 450 m per leg.
- Half-offset is 300 m. The migrated depth is √(450² − 300²) ≈ 335 m, compared with 360 m at zero offset.
- The event bends shallower. At 2,200 m/s it bends deeper, from 440 to 461 m.
- Figure: `term02_lec06_image_gathers.png`

---

## Slide 28 — A flat gather is one check
- Pick the residual moveout (RMO), update the model using many paths, then remigrate. Simply shifting the traces flat hides the evidence.
- The bend rule assumes a flat bed and isotropy. Missing anisotropy can curve far offsets even at the correct vertical velocity.
- Check wells, focus, continuity and illumination before the final stack.
- Figure: `term02_lec06_image_gathers.png`

---

## Slide 29 — Which migration would you run?
- Overnight noise test: compare post-stack time migrations with identical velocities and display settings. Did a burst turn into a smile?
- For mild lateral changes, try pre-stack time migration. Can a local curve fit both flanks?
- Strong lateral changes: try pre-stack Kirchhoff depth migration. Inspect ray branches and image gathers.
- A salt overhang illuminated by turning waves: test RTM. Check coverage, unwanted correlations and storage needs.

---

## Slide 30 — Can we defend the final image?
- Return to the crossing and the arch. Can one velocity model reproduce the arrivals, restore the folded bed and focus the point?
- If the stack looks convincing but far offsets bend systematically, what would you check before delivery?
- Bring one independent test to the next discussion: a well depth, a nearby line or an offset range held out of the model update.
- Figure: `term02_lec05_syncline_and_point.png`

---

## Slide 31 — Appendix: the Stolt scale factor
- At fixed Kx, a small step in Kz spans a frequency interval set by the local slope of the mapping.
- For Kx = 0.03 and Kz = 0.04 cycles/m, the slope is c × 0.04 / 0.05 = 800 m/s.
- A step of 0.001 cycles/m therefore spans about 0.8 Hz. After interpolation, weight by the change of variable.
- Figure: `term02_lec06_stolt_mapping.png`

---

## Slide 32 — Appendix: check the RTM time step
- For a simple second-order 2-D scheme with equal grid spacing h, stability requires v(max) Δt / h ≤ 1/√2.
- With h = 5 m and a maximum speed of 3,000 m/s, Δt must be no more than about 1.18 ms.
- A recording interval of 2 ms is too large for this simulation step. Check dispersion separately.

---

## Slide 33 — Appendix: estimate the speed error
- For this flat isotropic model, let γ be trial speed divided by true speed. Use the same arrival time in both models.
- Subtract the squared zero-offset depth from the squared depth at half-offset h. The difference is (γ² − 1) h².
- Here γ² = 1 + (335.4² − 360²)/300² ≈ 0.81. The trial speed is 10% low: 1,800/0.9 = 2,000 m/s.
- Figure: `term02_lec06_image_gathers.png`
