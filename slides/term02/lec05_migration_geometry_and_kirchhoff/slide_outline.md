# Term 2 · Lecture 05 — Seismic imaging I

---

## Slide 1 — Geometry and Kirchhoff migration
- Seismic Data Processing · Term 2 · Lecture 05
- Where did the reflection come from?

---

## Slide 2 — Would you drill at the crest?
- Follow the shallow event from the left on the zero-offset section. Which branch would you take at the crossing?
- On the right, sketch the structure you would expect below the broad arch.
- What evidence would change your interpretation?
- Figure: `term02_lec05_syncline_and_point.png`

---

## Slide 3 — One bed can give several arrivals
- Several normal rays can return from one bed. Migration uses a velocity model to put their energy back where it originated.
- Left: does the image follow the dashed bed down both flanks? That tests position.
- Right: does the arc shrink to the marked point? That tests focus.
- Figure: `term02_lec05_syncline_and_point.png`

---

## Slide 4 — What does a zero-offset trace measure?
- Put the source and receiver together at surface position m. Take v = 2,000 m/s throughout the model.
- A specular ray must hit the bed at right angles to return to its starting point.
- The time gives a distance R = vt/2. What tells us which direction to draw it?
- Figure: `term02_lec05_dip_geometry.png`

---

## Slide 5 — Measure slope before measuring dip
- Move the station down dip by Δm. Only the motion along the bed normal changes the path length: ΔR = Δm sin δ.
- The measured time slope is Δt/Δm = 2 sin δ / v.
- Stretch the display vertically. The angle on screen changes. Does the slope in ms/m change?
- Figure: `term02_lec05_dip_geometry.png`

---

## Slide 6 — Two angles from the same pick
- The event arrives 50 ms later over 100 m. Plot vt/2 vertically, with equal distance scales on both axes.
- Apparent slope: 1,000 × 0.050 / 100 = 0.5.
- Apparent dip α = arctan(0.5) = 26.6°. True dip δ = arcsin(0.5) = 30°.
- Figure: `term02_lec05_dip_geometry.png`

---

## Slide 7 — Move a 500 ms pick to the bed
- At 2,000 m/s the one-way path is 500 m. Start at m = 600 m.
- Move left by 500 sin 30° = 250 m. The reflection point is at x = 350 m.
- Its depth is 500 cos 30° ≈ 433 m. Deeper picks move farther updip, so the bed gets steeper.
- Figure: `term02_lec05_normal_ray_geometry.png`

---

## Slide 8 — A perfect stack still needs migration
- NMO aligns arrivals across offsets at a fixed midpoint. Stack assigns the combined trace to that midpoint.
- On a dipping bed, even the zero-offset reflection comes from a different horizontal position.
- Migration combines traces from different surface positions. Which of the two features in our opening section would NMO alone remove?

---

## Slide 9 — Replace a round trip by one trip
- Imagine every reflector point emitting a pulse simultaneously at t = 0.
- Let each pulse travel upwards at half speed: c = v/2. Then R/c = 2R/v.
- This exploding-reflector model reproduces zero-offset primary times when the two raypaths coincide.
- Figure: `term02_lec05_wavefield_slices.png`

---

## Slide 10 — Two slices of the same wavefield
- Picture a movie of the wavefield u(x,z,t).
- Data: take the top row of every frame. At z = 0 we record u(x,0,t).
- Image: recover the entire first frame. At t = 0 we want u(x,z,0).
- A finite receiver line and bandwidth limit what we can recover.
- Figure: `term02_lec05_wavefield_slices.png`

---

## Slide 11 — Predict three arrivals from one point
- Put a scatterer at x = 0, depth 400 m. Move the coincident source and receiver along the surface.
- At m = 0, the round trip takes 800 / 2,000 = 0.400 s.
- At m = ±300 m, each leg is √(400² + 300²) = 500 m. Both returns arrive at 500 ms.
- Figure: `term02_lec05_kirchhoff_duality.png`

---

## Slide 12 — How do points make a bed?
- Return to the dipping bed. This time fix one scatterer on it at (350 m, 433 m).
- The orange reflection touches the blue diffraction at 600 m, 500 ms. At that station the ray to the point is normal to the bed.
- Add more points along the bed. Their pulses reinforce along the common envelope.
- Figure: `term02_lec05_diffraction_tangent.png`

---

## Slide 13 — Depth migration tests a location
- Pick a trial point P. If a reflector were here, when would its echo reach each receiver?
- Add the travel time from source to P and the time from P to receiver. Use interval velocities along both paths.
- Read each trace at its predicted time. Add the signed amplitudes at P and repeat for the next point.
- Figure: `term02_lec05_kirchhoff_duality.png`

---

## Slide 14 — Time migration tests a local curve
- Label the trial point by vertical two-way time τ. Let d be the horizontal distance from the station to the point’s surface projection.
- At zero offset, predict T² = τ² + 4d²/V² using a local migration velocity V.
- Why the 4? The wave covers d on each leg. Here the source–receiver offset is zero.

---

## Slide 15 — Can one velocity fit both flanks?
- Part of the right-hand ray crosses a faster body. At ±800 m the arrivals are 894 ms on the left and 760 ms on the right.
- A symmetric curve fitted on the right predicts the left arrival 134 ms too early.
- Shifting the curve sideways may improve the sum. What happens to the position of the image?
- Figure: `term02_lec05_lateral_velocity.png`

---

## Slide 16 — Depth conversion or depth migration?
- Two 100 m intervals take 100 ms and 67 ms at 2,000 and 3,000 m/s. A vertical conversion can recover equal thicknesses.
- Stretching one trace cannot move a fault to the next trace. Depth migration can change the raypaths.
- Compare both results in vertical time. A difference in fault position then cannot be explained by changing the axis units.

---

## Slide 17 — Reverse the question: one sample
- Keep just the blue 500 ms sample at m = −300 m. At 2,000 m/s, every point 500 m from that station is possible.
- The semicircle is an isochron: all its points predict the same time.
- Add the orange and green samples. Where do all three arcs meet?
- Figure: `term02_lec05_kirchhoff_duality.png`

---

## Slide 18 — What if the source and receiver separate?
- At constant v, the two path lengths must add to vt. Their sum is fixed, but each length can change.
- Draw an ellipse with the source and receiver at its foci. Keep the subsurface half. Bring the foci together to recover the semicircle.
- At variable velocity, contour the sum of two travel-time tables. The isochron need not be an ellipse.

---

## Slide 19 — Two ways to compute the same sum
- Gather: choose P in panel B. Add filtered, weighted samples along its diffraction curve in A.
- Spread: choose a sample in A. Add its contribution along the matching arc in B.
- Both are migration. They agree if the aperture, interpolation and weights match.
- Figure: `term02_lec05_kirchhoff_duality.png`

---

## Slide 20 — Check one fractional sample
- The predicted arrival is a quarter of the way from a sample of +4 to one of −2. The migration weight is 0.6.
- Gather: interpolate, then weight. 0.6 × [0.75 × 4 + 0.25 × (−2)] = 1.5.
- Spread: weight the two contributions separately. 1.8 − 0.3 = 1.5.
- Would rounding to the nearest sample give the same answer?

---

## Slide 21 — What sets the Kirchhoff weights?
- Travel time tells us where to read. The wave equation tells us how to filter and weight the trace.
- Follow the solid ray to P. On a flat 3-D surface the direction factor is cos θ = z/R = 400/500 = 0.8 here.
- The near-field term uses pressure divided by R². The far-field term uses its negative time derivative divided by cR.
- Figure: `term02_lec05_mirror_source.png`

---

## Slide 22 — Why the filter depends on dimension
- Differentiating a sinusoid multiplies its amplitude by 2πf. The 3-D far-to-near amplitude ratio is 2πfR/c.
- At 30 Hz, R = 400 m and c = 1,000 m/s, the ratio is about 75. The far-field term dominates.
- A true 2-D line needs a half derivative. Quadruple the frequency: its gain doubles instead of quadrupling.

---

## Slide 23 — When do the arcs stay visible?
- One strong noise burst can draw a migration smile. Check the original traces before interpreting an isolated arc.
- Too narrow an aperture omits the distant traces needed for steep dips.
- A wider aperture costs more. Do the added traces reinforce the event or mainly bring in noise?
- Figure: `term02_lec05_kirchhoff_duality.png`

---

## Slide 24 — Is the summation curve sampled well?
- With a local slope of 0.8 ms/m and 25 m trace spacing, the operator jumps 20 ms between traces.
- At 40 Hz, half a period is only 12.5 ms. The sum can alias even if the input event looks continuous.
- A local anti-alias filter limits this steep segment to about 25 Hz or less. It leaves gentler segments free to use higher frequencies.

---

## Slide 25 — Predict the velocity error first
- Keep the 400 m scatterer and the same recorded traces. Change only the trial migration velocity.
- At τ = 400 ms and d = 300 m, the observed arrival is 500 ms. Use T² = τ² + 4d²/V².
- Which trial velocity reads too late: 1,800 or 2,200 m/s? Sketch the remaining curvature before looking at the result.

---

## Slide 26 — Read the residual curvature
- At 1,800 m/s we read 521 ms: too late. An arch remains.
- At 2,000 m/s we read 500 ms. The focus is tightest; finite bandwidth still leaves small lobes.
- At 2,200 m/s we read 484 ms: too early. The curvature reverses.
- Figure: `term02_lec05_velocity_focus.png`

---

## Slide 27 — How would you defend this image?
- Compare the recovered flanks and the bottom of the syncline with the known bed. Then check the point separately.
- In field data, check a well tie and nearby lines. A surviving multiple can focus into a false reflector.
- Next: if the first ray is weak and a later arrival is strong, which time should we use?
- Figure: `term02_lec05_syncline_and_point.png`

---

## Slide 28 — Appendix: four choices in migration
- Time or depth: test a local time curve or trace paths through a spatial velocity model?
- Before or after stack: keep individual source and receiver positions or use fewer traces?
- Kirchhoff or wavefield methods: sum along predicted arrivals or propagate the entire field?
- For wavefield methods, can a wave reverse its vertical direction? We test this in Lecture 06.

---

## Slide 29 — Appendix: what did the hydrophone miss?
- Two waves can give the same complete pressure trace at Q. Move a little above it and the pressures change in opposite directions.
- The outward normal points up. The normal derivative measures change per metre, not per second.
- A time derivative of one trace cannot supply the missing spatial measurement.
- Figure: `term02_lec05_pressure_and_normal.png`

---

## Slide 30 — Appendix: from a volume to its boundary
- In the plot, add the signed areas under the derivative: +4 − 1 = 3. This equals F(3) − F(0).
- For pressure U and a calculated point response G, differentiate GU′ − UG′. The mixed terms cancel, leaving GU″ − UG″.
- Sum along all three axes. Neighbouring cells cancel at shared faces; only the outer boundary remains.
- Figure: `term02_lec05_line_derivative.png`

---

## Slide 31 — Appendix: why use a mirror source?
- On a complete flat plane, the boundary sum contains G times the unknown pressure slope and a term using measured pressure.
- Add an opposite-sign mirror of the calculated source. On the plane the two responses cancel, so the unknown term vanishes.
- The normal derivatives add. Their factor of two is separate from the half-speed model.
- Figure: `term02_lec05_mirror_source.png`
