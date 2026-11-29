# Slide outline — Term 2, Lecture 4: Multiple Attenuation II — Prediction Methods

---


## Slide 1 — Title
- Multiple Attenuation II: Predictive Deconvolution, SRME and Adaptive Subtraction
- Term 2, Lecture 4
- Figure: none

---

## Slide 2 — Learning objectives
- Apply the prediction idea to periodic multiples; explain the offset-dependent failure of predictive decon and the tau-p repair.
- Derive the 1D SRME feedback relation; use its series and iterative forms; explain the surface operator and the wavelet problem.
- Explain the 2D SRME construction: virtual source at the downward reflection point, multiple contribution gather, sum over all DRPs.
- List SRME's data requirements and their production fixes.
- Formulate adaptive subtraction as a Wiener matching filter; choose parameters; decide L1 vs L2.

---

## Slide 3 — From discrimination to prediction
- Session 1's failures share one root: filtering by HOW MULTIPLES MOVE.
- New strategy: PREDICT them from what they are made of.
- A multiple is built from primaries (times add, amplitudes multiply) — the most predictable event in the record.
- No velocity model, no moveout assumption, near offsets welcome.

---

## Slide 4 — Predictive decon recap (Term 1)
- Prediction gap $\alpha$ = water period in samples; prediction-error filter subtracts the periodic train.
- In an ideal train, a shifted and scaled copy cancels the repeats and leaves the first arrival.
- The vertical water period is a good starting gap at near offsets.
- Figure: `term02_lec03_multiple_raypaths.png`

---

## Slide 5 — The flaw: period varies with angle
- Vertical period $\Delta t_0 = 2h_w/v_w$ is measured by vertical rays only.
- A slanted ray takes longer to make one round trip: $\Delta t(\theta) = \Delta t_0 / \cos\theta$.
- At fixed offset, successive multiples arrive at different angles. Their time gaps vary even on one trace.
- Figure: `term02_lec04_period_vs_offset.png`

---

## Slide 6 — The repair: deconvolve in tau-p
- Tau-p organizes data by ray parameter: one angle per family per trace -> period constant along each p-trace.
- Compute the gap $\Delta\tau(p) = \Delta t_0 \sqrt{1 - (p v_w)^2}$ from water depth and velocity; fit the Wiener predictor to each $p$-trace.
- Compare the two $\tau$–$p$ panels at the same gain: the seabed primary stays, its repeats weaken. The figure isolates deconvolution; it does not show a $p$-mute or the inverse transform.
- Figure: `term02_lec04_taup_decon.png`

---

## Slide 7 — tau-p decon: the fine print
- The fixed-offset trace has uneven arrival spacing; the $p$-trace ACF has alternating extrema at multiples of the 124 ms gap.
- The generator must be locally flat and the repeat pattern stable over the filter-design window. Correlated primary energy can also be affected.
- Cannot predict peg-legs with no short period at all -> need composition, not period.
- Figure: `term02_lec04_taup_decon.png`

---

## Slide 8 — SRME: the 1D building block
- Where does a first-order surface multiple come from? From the primary, twice, glued at the surface.
- $t_{mult} = t_1 + t_2$, $A_{mult} = -A_1 A_2$ -> convolution: $m_1 = -x_0 * x_0$, $m_2 = +x_0 * x_0 * x_0$, ...
- In the input panel, compare the repeat at 0.80 s with the peg-leg at 1.45 s: each has two legs and one surface bounce.
- Figure: `term02_lec04_srme_1d_series.png`

---

## Slide 9 — The feedback equation
- The surface is a mirror: each loop convolves the total response with the primaries once more.
- $x = x_0 - x_0 * x$ (minus sign from $r_0 = -1$).
- Implicit: $x_0 = x + x_0 * x$. Series: $x_0 = x + x*x + x*x*x + ...$ — removal by AUTO-CONVOLUTION OF THE INPUT.
- Follow the marked arrivals: first order disappears in panel 3, second order in panel 4. Compare the recovered trace with the dashed true primaries.
- Figure: `term02_lec04_srme_1d_series.png`

---

## Slide 10 — Iterative SRME
- Fixed point: $p_0^{(0)} = p$; $p_0^{(i+1)} = p - a * p_0^{(i)} * p$.
- Read each row: original input − predicted multiples = cleaned trace. The pass 1 result updates the prediction in pass 2, not the trace it is subtracted from.
- Follow the water-bottom repeats at 0.72 s and 1.08 s. Error vs. true primaries drops from 36.4% to 14.2% to 5.6%.
- Figure: `term02_lec04_srme_iterations.png`

---

## Slide 11 — What happens to the wavelet
- Real data carry one source wavelet per event. Convolving two legs without correcting the wavelet gives $s*s$ instead of $s$.
- The figure uses two primary legs to isolate one first-order arrival. Compare $-p_0*p_0$ with $a*p_0*p_0$ on the same scale.
- The stabilized surface operator $a(t) \approx -[s(t)]^{-1}$ includes the free-surface minus sign. It nearly recovers the pulse but cannot recover spectral zeros; field predictions typically need adaptive matching.
- Figure: `term02_lec04_srme_wavelet.png`

---

## Slide 12 — 2D: the virtual source picture
- Any multiple splits at its downward reflection point (DRP) into two primary-shaped legs.
- Leg 1: shot-gather trace $P(x_k, x_s)$. Leg 2: receiver-gather trace $P(x_r, x_k)$ — "virtual source" at $x_k$.
- The multiple = time-convolution of the two legs.
- Figure: `term02_lec04_srme_2d_drp.png`

---

## Slide 13 — 2D: sum over all reflection points
- We do not know the DRP -> integrate over the whole surface:
- $M(x_r,x_s;f) = A(f) \int P(x_r,x_k;f) P(x_k,x_s;f) dx_k$ — per frequency a MATRIX PRODUCT $M = A P P$.
- Each candidate $x_k$ gives one column of the multiple contribution gather (MCG). Sum across columns at each time sample to predict one target trace, then subtract that prediction from the same recorded trace.
- Figure: `term02_lec04_srme_2d_drp.png`

---

## Slide 14 — 2D SRME on data
- In the synthetic example, the prediction lines up with the multiple arrivals; direct subtraction weakens them while preserving the primaries.
- Field data: complex interfering families predicted without human interpretation.
- The prediction uses recorded traces, not a subsurface model.
- Figure: `term02_lec04_real_srme_predicted.png`

---

## Slide 15 — SRME's bill 1: near offsets
- For each candidate $x_k$, check both input legs: if either is missing, so is that MCG column.
- Read rows A and B left to right: the two near-offset gaps combine into a missing band in the MCG. Here it covers the apex, so the main water-bottom multiple pulse is lost.
- Figure: `term02_lec04_srme_requirements.png`

---

## Slide 16 — SRME's bill 2: regularity, land, internal
- In row C of the preceding figure, the target shot stays, but missing shots at $x_k$ remove receiver-leg traces and their MCG columns. The main pulse survives; coarse sampling introduces false later arrivals.
- Fixes: shot interpolation, 5D regularization, reciprocity, near-offset reconstruction (Radon extrapolation).
- Land: ground roll/statics/amplitudes -> preprocess a COPY for prediction; statics dilemma (true surface vs. datum).
- Internal multiples: out of scope (need other machinery).
- Figure: `term02_lec04_real_srme_no_near_offsets.png`

---

## Slide 17 — Adaptive subtraction: the problem
- Predictions are right in KINEMATICS, wrong in DYNAMICS (amplitude, wavelet, directivity, 3D).
- Direct subtraction leaves residuals; one scalar cannot fix a wavelet.
- Universal answer: estimate a short MATCHING FILTER in local windows; subtract the filtered model.
- Figure: `term02_lec04_adaptive_subtraction.png`

---

## Slide 18 — The Wiener matching filter
- Same normal equations as Term 1 decon, new job: $R_{mm} a = r_{dm}$ (Toeplitz, Levinson).
- Worked example: the model is 40% too strong and 6 ms late, with a different wavelet. The 11-tap filter cuts relative RMS error against the true primary from 108% to about 3%.
- The engine of EVERY model-and-subtract method: SRME, surface waves (Term 3), 4D matching.
- Figure: `term02_lec04_adaptive_subtraction.png`

---

## Slide 19 — Parameters and their interaction
- Filter length: enough taps to correct the wavelet mismatch, but not so many that the filter fits primaries.
- Window size = adaptivity vs. stability: small windows chase primaries; large windows miss lateral variation.
- Two-stage strategy: global inverse-wavelet filter in common-offset; local corrections in shot domain.
- Iterate: predict -> subtract -> re-predict from cleaner data.

---

## Slide 20 — L2 vs L1
- Same data, model and 3-tap filter support. Only the loss changes.
- L2 distorts the primary and leaves a residual at the isolated multiple.
- L1 gives large residuals less influence: relative RMS error against the true primary falls from 57% to less than 1% in this example.
- Figure: `term02_lec04_l1_vs_l2.png`

---

## Slide 21 — The filter-length trap
- Same prediction: 4 ms late and too strong. Three taps can fix both errors.
- With 29 taps, the filter can also shift the prediction far enough to fit the primary.
- Compare what was removed, not just what remains: a quieter output can be worse.
- Figure: `term02_lec04_filter_length.png`

---

## Slide 22 — Adaptive subtraction on field data
- Data, model, adapted subtraction output — the loop closes.
- Toolbox: L2 (fast, robust, crossing-event problems), L1 (interference), curvelets (dip+frequency separation).
- "A processor needs a toolbox approach." (Verschuur)
- Figure: `term02_lec04_real_adaptive_subtraction.png`

---

## Slide 23 — The shallow-water chain
- At 30–80 m water depth, the reverberation period can be comparable to the wavelet duration. Deeper surface multiples can arrive much later.
- Read the synthetic from top to bottom: a 68 ms prediction gap reduces water reverberation; matched 1D SRME subtraction then attenuates the deep multiple at 2.05 s. The dashed line shows the known primaries.
- The lower strip shows the field workflow (EET 06). The blue boxes mark the two stages illustrated on one zero-offset trace; the other steps are not simulated.
- Figure: `term02_lec04_shallow_water_strategy.png`

---

## Slide 24 — The method map (both sessions)
- Discrimination: moveout/dip; needs velocity model; weak at near offsets; cheap; long-period multiples.
- Prediction: periodicity/composition; no velocity model; near offsets essential (SRME) or handled (tau-p decon); wavelet matters.
- No silver bullet: internal multiples need their own tools; every serious survey combines methods.
- The chain, not the competition: each stage handles the family its physics exploits.

---

## Slide 25 — Summary
- Predictive decon: gap = layer period; period varies with angle -> tau-p decon, gap $= \Delta t_0 \sqrt{1-p^2 v_w^2}$ per trace.
- SRME: $x = x_0 - x_0 x$; series $x_0 = x + x^2 + x^3 + ...$; iteration $p_0^{(i+1)} = p - a p_0^{(i)} p$; 2D: $M = A \int P P dx_k$ per frequency.
- Wavelet: surface operator $a = -1/s$; adaptive subtraction closes the gap.
- SRME needs: near offsets, regularity, wavelet; land needs preprocessing; internal multiples out of scope.
- Adaptive subtraction: Wiener matching in windows; length = model trust; L1 for interference (IRLS).
- Shallow water: the chain. Toolbox approach.

---

## Slide 26 — Comprehension questions
- 75 m water, $v_w$ = 1500: vertical period; period at 30 degrees; which method and gap?
- Why does SRME NEED near offsets while Radon demultiple MUTES them?
- Over-prediction x2 and 5 ms late: what does the matching filter do, which parameters, what if too long?
- Why does L2 damage primaries at interference and L1 not? Name the scheme and its other appearance.
- 200 m near-offset gap over 60 m water: sketch the demultiple chain and each stage's target family.

---

## Slide 27 — References
- Verschuur (2006), EET Chapters 3, 5, 6, 7; Berkhout & Verschuur (1997); Verschuur et al. (1992); Guitton & Verschuur (2004).
- Companion derivation: SRME from the feedback equation.
- Wiki: srme, multiples, adaptive_subtraction, predictive_deconvolution, wiener_filter.
