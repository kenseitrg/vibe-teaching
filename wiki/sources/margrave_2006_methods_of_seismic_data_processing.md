---
title: Margrave (2006) — Methods of Seismic Data Processing. Course Lecture Notes
status: reviewed
type: lecture notes
source_file: papers/textbooks/Methods of Seismic Data Processing.pdf
pages: 410
concepts:
  - seismic_data_processing
  - fk_transform
  - spatial_aliasing
  - radon_transform
  - rho_filter
  - deconvolution
  - minimum_phase
  - wiener_filter
  - predictive_deconvolution
  - convolutional_model
  - surface_consistent_deconvolution
  - static_corrections
  - residual_statics
  - floating_datum
  - layer_replacement
  - seismic_velocities
  - normal_moveout
  - velocity_analysis
  - spectral_analysis
  - frequency_filtering
  - discrete_fourier_transform
  - aliasing
  - z_transform
tags: [seismic-processing, fk-transform, tau-p, radon, slant-stack, rho-filter, spatial-aliasing, deconvolution, convolutional-model, minimum-phase, wiener-filter, predictive-decon, q-attenuation, lecture-notes, statics, residual-statics, floating-datum, layer-replacement, velocities, nmo, velocity-analysis, spectral-analysis, frequency-filtering, dft, aliasing, migration, exploding-reflector, stolt, phase-shift, kirchhoff, finite-difference]
---

# Margrave (2006) — Methods of Seismic Data Processing

Course lecture notes for Geophysics 557/657, University of Calgary, Winter 2006.
Extracted pages 125–205 cover minimum phase, the convolutional model, and deconvolution.
**OCR-extracted pages 206–298 cover surface-consistent methods, velocity definitions, and normal moveout/stack.**
**Extracted PDF pages 36–111 cover Chapter 2 signal-processing concepts: convolution, Fourier transforms, DFT, sampling, filtering, Z-transform, correlation, and spectral estimation. Pages 88–111 (§§2-53–2-76) cover wavelength components, apparent velocity, the 2-D f-k transform, spatial aliasing, τ-p transforms (projection-slice theorem), inverse τ-p (rho filter), and least-squares τ-p/f-k — extracted for Term 2 Lecture 02.**
**Chapter 8, Migration Concepts (printed 8-1–8-52, PDF pp. 299–350): selected image-only pages visually reviewed for Term 2 Lectures 05–06; no OCR or full transcription.**

## Relevant chapters / sections

| Section | Pages | Topic |
|---------|-------|-------|
| 1-1 to 1-2 | 6–9 | The big picture: imaging vs deconvolution, inverse problems, bandlimited reflectivity |
| 2-1 to 2-5 | 36–40 | Convolution as shifting/scaling/summing; matrix view |
| 2-6 to 2-16 | 49–51 | Fourier transforms and convolution; Ricker wavelet amplitude/phase spectra |
| 2-17 to 2-24 | 55–59 | Fourier analysis/synthesis, transform pairs, the delta function |
| 2-25 to 2-32 | 61–67 | DFT, sampling, spectrum replication, aliasing, anti-alias filtering |
| 2-33 to 2-40 | 73–75 | Filtering and five generic wavelets |
| 2-41 to 2-44 | 75–77 | Z-transform and minimum phase |
| 2-49 to 2-52 | 83–87 | Spectral estimation and windowing |
| 2-53 to 2-57 | 88–92 | Wavelength components; apparent velocity; emergence angle |
| 2-58 to 2-62 | 93–97 | The 2-D F-K transform; transform pairs; spatial aliasing (f_crit = v_a/2Δx) |
| 2-63 to 2-67 | 98–102 | τ-p transforms via the projection-slice theorem (polar view of f-k); discrete τ-p incompleteness |
| 2-68 to 2-70 | 103–105 | Properties and uses of τ-p: point/ellipse mapping, Δp rule, interpolation, multiples |
| 2-71 to 2-73 | 106–108 | Inverse τ-p: Fourier method; filtered back projection (rho filter \|f\|) |
| 2-74 to 2-76 | 109–111 | Least-squares τ-p and f-k transforms; Marfurt et al. 1996 |
| 3-14 to 3-18 | 125–129 | Constant-Q attenuation; non-stationary wavelet |
| 3-18 to 3-26 | 129–137 | Minimum phase: intuitive, Hilbert transform, partial energy, dispersion |
| 4-1 to 4-5 | 145–149 | Bandlimited reflectivity; convolutional model and simplifying assumptions |
| 4-? | ~149– | Frequency-domain spiking deconvolution; Wiener spiking deconvolution; gapped predictive deconvolution; Burg deconvolution |
| 5-1 to 5-9 | 206–215 | Seismic line coordinates; surface-consistent convolutional model; surface-consistent methods |
| 5-10 to 5-16 | 216–222 | Statics and datums; statics with uphole times |
| 5-17 to 5-24 | 223–230 | Surface-consistent residual statics; Wiggins model; Gauss–Seidel solution |
| 5-25 to 5-29 | 231–234 | Refraction statics; delay-time geometry |
| 6-1 to 6-7 | 235–241 | Velocity definitions: instantaneous, average, RMS |
| 6-8 to 6-17 | 242–251 | Interval velocity, Dix formula, constraints on physically plausible RMS decreases |
| 6-18 to 6-25 | 252–260 | Snell's law; ray parameter; raytracing in v(z); linear v(z) rays are circular arcs |
| 7-1 to 7-5 | 261–265 | Normal moveout; stacking velocity as best-fit hyperbola |
| 7-6 to 7-9 | 266–269 | Dipping reflector NMO: stacking velocity = V / cos(δ) |
| 7-10 to 7-14 | 270–275 | NMO in v(z) medium; Dix link between stacking and RMS velocities |
| 7-15 to 7-29 | 276–298 | NMO removal, multiples, CMP stacking, ZOS model, Fresnel zones |
| 8-2 to 8-13 | 300–311 | Normal-incidence dip, wavefront circles, diffraction and Huygens modelling |
| 8-14 to 8-26 | 312–324 | Exploding-reflector model and Stolt F–K migration |
| 8-27 to 8-39 | 325–337 | Phase-shift extrapolation; time versus depth migration |
| 8-40 to 8-42 | 338–340 | 3-D Kirchhoff integral and weighted diffraction summation |
| 8-43 to 8-52 | 341–350 | Finite-difference concepts and 15° one-way time migration |

## Key takeaways

### The big picture (introductory view)
- Seismic data processing does **not** undo all physical effects exactly; we are limited by ignorance of the subsurface.
- The problem is an **inverse problem**: to undo wave propagation we need to know the very subsurface properties we hope to discover.
- We therefore subdivide, approximate, and compartmentalize the problem into solvable pieces.
- Two broad families of processes:
  - **Imaging processes** place energy at the correct spatial position (NMO, CMP stack, migration).
  - **Deconvolution processes** remove the illuminating wavelet and improve resolution (gain recovery, statistical deconvolution, inverse-Q filtering, wavelet processing).
- The simplest usable model is the **convolutional model**: trace ≈ wavelet convolved with reflectivity.

### Convolution and the Fourier view
- Convolution is the operation of shifting, scaling, and summing one waveform against another.
- It can be written as a matrix multiplication, which makes the stationary nature of the operator explicit.
- In the Fourier domain, convolution becomes multiplication: filtering a trace is equivalent to multiplying their spectra.
- A Ricker wavelet is zero phase; its amplitude spectrum peaks at the dominant frequency and its phase spectrum is zero.

### DFT, sampling, and aliasing
- The DFT samples the continuous Fourier transform at discrete frequencies.
- Sampling in time makes the spectrum periodic; the period is the sampling frequency `f_s = 1/Δt`.
- Energy above the Nyquist frequency `f_N = f_s/2` folds back into the principal band; anti-alias filters are required before digitization.

### Filtering
- Frequency-domain filtering multiplies the trace spectrum by the filter spectrum.
- Common types: low-pass, high-pass, band-pass, notch.
- Truncating an ideal sharp filter causes ringing (Gibbs effect); longer filters and windowing reduce this.

### Wavelength components, apparent velocity, and the 2-D F-K transform (§§2-53–2-62)
- Wavelength components along coordinate axes: λx = λ/sinθ, λz = λ/cosθ; components add as inverse squares → the wavenumber vector and the dispersion relation k² = kx² + kz² (Fourier-domain scalar wave equation).
- **Apparent velocities**: vx = f/kx etc.; nothing physical travels at an apparent velocity — it is a property of the recording direction. The emergence angle θ sets what a surface array measures.
- The 2-D F-K transform presents the wavefield as a superposition of plane waves. Analytic transform pairs: a single linear event → a **radial line kx = p·f** in (kx, f); all events sharing an apparent velocity collect onto one radial line; a diffraction/hyperbola family → fan-shaped (triangular) region bounded by p_max = 1/v.
- **Spatial aliasing** (unlike temporal aliasing, "always present" to some degree): with spatial sample rate Δx and apparent velocity va, all temporal frequencies above f_crit = va/(2Δx) are spatially aliased. Margrave points to Hatton et al. pp. 43–45 and Yilmaz pp. 62–69 for illustrations.
- Discrete forward/backward DFT are exact inverses of each other — a convenience NOT shared by the Radon transform (see below).

### τ-p transform: projection-slice theorem and properties (§§2-63–2-70)
- Substituting p = kx/f in the f-k integral shows the τ-p transform equals the f-k transform in **polar coordinates** followed by an inverse FT from f to τ: the slant stack u(τ,p) = ∫d(x, τ+px)dx falls out by swapping integration order (development parallels Yilmaz 1987 eq. 7.5).
- The analytic τ-p transform is complete (same information as f-k), but the **discrete** one is not: no set of discrete p values covers the (f, kx) grid uniformly, so a round trip τ-p → x-t always alters the data somewhat.
- Mapping properties: linear event → a point at (τ0, p0); hyperbola → an **ellipse**; body waves in a constant-velocity earth occupy the compact region |p| ≤ 1/v (a triangle in f-k).
- **Δp rule of thumb** (Taner et al., 1990, Geophysics 55, 1496–1503): Δp = 1/[f_max·(x_max − x_min)] ≈ Δkx/f_max. Slant stacks constructed in (x,t) or (x,f) are not directly affected by horizontal aliasing, but Δp choice governs p-aliasing.
- Uses: apparent-velocity filtering by muting in either domain; "**smart interpolation**" to finer trace spacing / un-aliasing (Yilmaz 1987, p. 435); multiples are **periodic in τ-p but not in offset** → predictive decon works better there (Treitel et al. 1982); τ-p migration (Diebold & Stoffa 1981).

### Inverse τ-p: filtered back projection and the rho filter (§§2-71–2-73)
- Two routes: (a) **Fourier method** — interpolate the (f, p) spectrum back onto a rectangular (f, kx) grid, then inverse 2-D FFT; (b) **filtered back projection** — change the kx integral to a p integral (kx = fp): Ψ(x,t) = ∫∫ f·φ(p,f)e^{−2πifpx}e^{2πift}dp df, which factors into an **adjoint slant stack followed by a convolution** whose spectrum is |f| — the **rho filter**.
- Frequency-domain implementation: ψ(x,f) = f·∫φ(p,f)e^{−2πifpx}dp — multiply by f (the ramp) per frequency, sum over p, inverse FT.

### Least-squares τ-p and f-k (§§2-74–2-76)
- Matrix view per frequency: φ = Rψ (forward), ψ = f·R*Tφ (inverse with ramp). The LS estimate φ = (RR*T)⁻¹Rf⁻¹ψ reconstructs with fewer artifacts because the discrete τ-p pair is incomplete. LS is most valuable exactly where transforms are most incomplete/ill-posed: parabolic and hyperbolic stacks, and the DFT for irregularly sampled data (see Marfurt et al. 1996, "Pitfalls of using conventional Radon transforms on poorly sampled data", Geophysics 61, 1467–1482).

### Spectral estimation
- Estimating spectra from finite, noisy windows involves leakage; tapering the window reduces edge effects.
- Power spectrum can be computed from the DFT of the time series or from the Fourier transform of the autocorrelation.

### Z-transform and minimum phase
- The Z-transform is a polynomial in the unit-delay operator `z`; setting `z = exp(-iωΔt)` gives the Fourier transform.
- A causal, stable time series with a causal, stable inverse is minimum phase.
- Factoring the Z-transform into elementary dipoles shows whether a wavelet is minimum, maximum, or mixed phase.

### Convolutional model
- Ultimate goal: recover the earth's reflectivity as a function of position.
- Because seismic sources do not generate useful power at all frequencies, the best achievable result is **bandlimited reflectivity** — the true reflectivity convolved with a zero-phase wavelet.
- Sheriff & Geldart decompose the earth impulse response into near-surface effects, propagation effects (multiples, absorption, mode conversions), and target reflectors. Margrave notes this terminology can be self-contradictory if the "impulse response" is supposed to be only the desired signal.
- For deconvolution theory we need stronger simplifying assumptions than pure linearity.

### Minimum phase
- Infinitely many wavelets share the same amplitude spectrum; only a few have practical use.
- A **minimum-phase wavelet** is the most front-loaded of all causal wavelets with the same amplitude spectrum.
- Minimum-phase wavelets arise naturally in the earth from causality and linearity; constant-Q attenuation is a minimum-phase process.
- For a causal, stable function with a causal stable inverse, amplitude and phase are related by the Hilbert transform. The phase is `φ(ω) = H[ln A(ω)]`.
- Partial energies `E_p = Σ_{k=0}^{p} f_k^2` are larger for the minimum-phase wavelet than for any other causal wavelet with the same amplitude spectrum, for all `p`.
- If the amplitude spectrum of a minimum-phase dataset is changed, the phase spectrum must also change to preserve the minimum-phase relationship.

### Deconvolution algorithms
- Frequency-domain spiking deconvolution: divide the trace spectrum by the wavelet spectrum. Prewhitening is essential for stability.
- Wiener spiking deconvolution designs a finite least-squares inverse filter using the autocorrelation of the trace.
- The autocorrelation matrix is Toeplitz and symmetric; use the Wiener-Levinson (Levinson-Durbin) recursion.
- Gapped predictive deconvolution: desired output is the trace shifted by the prediction gap; the residual is the deconvolved trace.
- Burg (maximum entropy) deconvolution explicitly constructs a minimum-phase prediction-error filter.

### Surface-consistent methods (Chapter 5)
- Seismic data are recorded in shot gathers but can be re-sorted into receiver, CMP, or offset gathers. The coordinate pairs `(s, r)` (acquisition) and `(x, h)` (processing) are linked by `x = (s + r)/2` and `h = (r - s)/2`.
- The surface-consistency assumption splits effects into those that vary with source/receiver coordinates (near surface) and those that vary with midpoint/offset (subsurface).
- A surface-consistent trace model in frequency domain is `H(s,r,x,h,ω) = A(s,ω) B(r,ω) C(x,ω) D(h,ω)`. Taking logs turns it into a linear least-squares problem.
- Near-surface terms (attenuation, ghosts, peg-leg multiples, instrument response) are more stationary and more minimum-phase than subsurface terms, making them good deconvolution targets.
- **Statics and datums**: a static correction is an approximate vertical-ray downward continuation that replaces the variable near surface with a smooth replacement layer. The datum should be a smoothed version of topography; the replacement velocity should be an average near-surface velocity. Large bulk shifts degrade NMO and migration, so mean statics are often removed and saved for final datum shift.
- **Uphole statics**: measured uphole times give a direct estimate of the weathering-layer traveltime, but shots in the weathered layer, inaccurate picks, and sparse coverage cause problems.
- **Residual statics**: Wiggins et al. (1976) model total traveltime as `T_ij = S_i + R_j + G_k + M_k X_ij^2` plus a pilot trace. The shifts are measured by cross-correlation and solved as a sparse least-squares system, often by Gauss–Seidel iteration. Long-wavelength trends (greater than a spread length) are not reliably resolved and should be constrained to zero mean.
- **Refraction statics**: first-break refraction methods give the delay time `t_i = 2Z_1 cos(θ_crit)/V_1`, which approximates the vertical traveltime through the weathering layer when `V_1 << V_2`.

### Velocity definitions (Chapter 6)
- **Instantaneous velocity** `v_ins(z)` is the local P-wave speed; in a `v(z) = v_0 + c z` medium it becomes `v(τ) = v_0 e^{cτ}` as a function of vertical traveltime.
- **Average velocity** `V_avg = z / τ = (1/τ) ∫ v(τ) dτ` is an average over vertical traveltime, not depth.
- **RMS velocity** `V_rms^2 = (1/τ) ∫ v^2(τ) dτ` is always ≥ average velocity (Schwartz inequality).
- **Interval velocity** can be computed from RMS velocities via the Dix formula: `V_int^2(τ_1, τ_2) = (V_rms,2^2 τ_2 - V_rms,1^2 τ_1) / (τ_2 - τ_1)`. The result must be positive and physically plausible; rapid RMS decreases can produce imaginary interval velocities.
- **Snell's law and ray parameter**: for a horizontally layered or `v(z)` medium, `p = sin(θ(z))/v(z)` is conserved along a ray. Rays in a linear `v(z)` medium are circular arcs.

### Normal moveout and stack (Chapter 7)
- For a constant-velocity medium, reflection traveltime is a hyperbola: `t_x^2 = t_0^2 + x^2 / V^2`.
- **Stacking velocity** is the velocity parameter that gives the best-fit hyperbola to a CMP gather; it depends on the maximum offset used.
- For a dipping reflector: `V_stack = V / cos(δ)` (2-D) or `V_stack = V / sqrt(1 - sin^2(δ) cos^2(ω))` (3-D, where ω is the azimuth of the line relative to dip).
- In a `v(z)` medium, the traveltime series has `t^2(x) = c_1 + c_2 x^2 + c_3 x^4 + ...` with `c_1 = t_0^2` and `c_2 = 1 / (V_avg V_m) = 1 / V_rms^2`. This is the theoretical link between stacking velocities and RMS velocities (Dix, Al-Chalabi, Taner & Koehler).
- Higher-order moveout (`c_3`) becomes important when `H / z_0` is large or for converted/shear waves.
- Multiples have lower stacking velocities than primaries and are not flattened by the primary velocity, which helps attenuate them in CMP stacking.
- The CMP stack can be viewed as a zero-offset section (ZOS) model; it collapses Fresnel zones and improves S/N.

### Migration concepts (Chapter 8)

References below use printed chapter pages. Here $v$ is physical velocity and $c=v/2$ is the zero-offset exploding-reflector speed; the chapter uses $v$ for both in different places (explicitly half speed on 8-49).

- **Dip and diffraction (8-2, 8-6–8-8, 8-10–8-13).** In 2-D along dip at constant $v$, normal path lengths change by $\Delta x\sin\delta$. Thus $dt/dx=2\sin\delta/v$ and, on an equally scaled apparent-depth plot $z'=vt/2$, $\tan\alpha=\sin\delta$. On 8-2, in $v(z)$, half the zero-offset time slope is the conserved ray parameter and dip uses the local speed at the reflector, not the surface speed. The apparent point is at the bottom of a circle of radius $vt/2$; the true reflector is tangent to the circle, updip and shallower at the point of contact. For a point at $(x_P,z_P)$, the 8-11 geometry gives $T^2=(2z_P/v)^2+4(x-x_P)^2/v^2$: $x-x_P$ is lateral distance, not source–receiver offset. The five-point diffraction chart on 8-12 shows sample wavefronts focusing the second and fourth hyperbolae separately. Pair with 8-13, where the tails of point diffractions add to make the *unmigrated* dipping event. One input sample spreads along an image-space wavefront; one image point predicts a data-space diffraction curve. “Migration dip” on 8-10 is a ray angle from vertical, not generally geologic dip.
- **Post-stack exploding reflector (8-14, 8-16–8-19).** A CMP stack approximates a zero-offset section, itself a composite, not a single shot wavefield. Let reflector points emit together at $t=0$ and travel upward at $c$ to reproduce primary two-way times; multiples and conversions are outside this model. Use 8-16’s geometry and 8-19’s flowchart: continue $d(x,t)=u(x,0,t)$ to successive datums, then put $u(x,z_k,0)$ at depth $z_k$ in the image. The flowchart’s sum means assembling distinct depth rows, not adding them into one trace. This is a geometric imaging model, not an assurance of true reflectivity amplitudes or an RTM shot imaging condition.
- **Stolt (8-20–8-26).** For constant $c$, in angular units, $k_z^2=(\omega/c)^2-k_x^2$. Remap the propagating region at fixed $k_x$, interpolate onto the regular $(k_x,k_z)$ grid, multiply by $d\omega/dk_z=c k_z/\sqrt{k_x^2+k_z^2}$ on the positive-frequency branch, and inverse Fourier transform to $(x,z)$ (8-25–8-26). Outside $|k_x|\le |\omega|/c$ the mode is evanescent. The “folded fan” on 8-24 shows dip recovery. In cycles/m the 8-23 boundary $2f/v$ is $f/c$; use the same speed convention throughout. Use the Fourier sign pair of 8-25/8-30 ($+\omega t+k_z z$, with $z$ down) for the positive upgoing branch; 8-21 prints the opposite time sign with the same vertical sign, so its branch statement does not follow literally from that exponential. Use the conjugate branch for negative frequencies with real data.
- **Phase shift and time versus depth (8-28–8-39).** With the 8-30/8-33 convention, multiply the positive-frequency spectrum by $e^{ik_z\Delta z}$ per step. In $c(z)$ the layer phases add (8-31–8-32, ignoring transmission losses). The split $k_z\Delta z=(\omega/c)\Delta z+(k_z-\omega/c)\Delta z$ separates bulk time advance from focusing; the second term vanishes at $k_x=0$. The 8-34–8-35 example uses five points at 200–1000 m with **exploding-reflector** speed 2000 m/s: stepping 200 m focuses the first at time zero with both terms, and advances the next apex from 0.2 s to 0.1 s. The lateral contrast on 8-39 skews the diffraction and shifts its apex; a laterally varying time advance changes the curve where focusing alone leaves the apex displaced. A tracewise stretch to $\tau(x,z)=\int_0^z dz'/c(x,z')$ changes display units, not lateral placement (8-36–8-38); the chapter’s time/depth equivalence after stretching is for $v(z)$ in its extrapolation model.
- **Kirchhoff (8-40–8-42).** The planar-surface, constant-$c$, 3-D scalar ERM integral uses $dA=dx_0dy_0$ and range $R$ from surface sample location to image point. Its two terms scale as $(\cos\theta/R^2)u$ and $(\cos\theta/(cR))\partial_t u$, with prefactor $1/(2\pi)$. The far-field term dominates for $|\omega|R/c\gg1$. For the normal obliquity use $\cos\theta=z/R$; 8-40 prints horizontal range divided by $R$, which incorrectly zeros the weight at vertical incidence. Equation (1) on 8-40 is written with retarded time $t-R/c$; it does not yield 8-41’s positive $R/c$ by setting $t=0$. With positive recording times the downward continuation reads $u(t+R/c)$ and the far-field derivative changes sign relative to the retarded kernel. For migration sample at $T=R/c$ after filtering, weight by obliquity and spreading, and sum over the surface. In variable velocity use ray-computed times, not $R$ divided by the speed at the output point; 8-41 itself calls for ray tracing and accurate interpolation. For a true 2-D line the far-field filter is a half derivative, not the 3-D full derivative (8-41). Irregular geometry and target-only imaging are advantages noted on 8-42.
- **One-way finite differences (8-46–8-52).** Approximate the one-way square root, turn the approximation into a PDE, difference the derivatives, and solve recursively. The 15° example keeps only the leading focusing term $k_z-\omega/c\approx-c k_x^2/(2\omega)$ (8-47–8-48); compare the parabolic and exact curves on 8-48. In 8-47 the squared quantity is $a=(c k_x/\omega)^2=\sin^2\theta$ and $\sqrt{1-a}=1-a/2-a^2/8+\cdots$, not the printed positive fourth-power term. The focusing-only time scheme images on the $t=\tau$ diagonal (8-51), equivalent to sampling residual time zero once the bulk advance is included. Local velocity coefficients allow lateral variation but do not cure dip error or restore the opposite propagation branch. Separate the one-way angular approximation from grid dispersion (8-52); neither is a limitation of all FD methods by definition.

### Practical notes
- Real data are non-stationary: the wavelet changes with time because of attenuation and with offset because of arrays/ghosts.
- Arrays of sources/receivers create a variable embedded wavelet, violating strict stationarity assumptions.
- Residual statics and velocity analysis form a chicken-and-egg problem: velocity analysis needs statics, residual statics need good NMO. Iteration and floating datums are the practical solutions.

## Figures useful for teaching

- Convolution matrix examples (pages 38–47).
- Ricker wavelet time and frequency plots (pages 49–51).
- DFT and sampling replication figures (pages 61–67).
- Generic wavelets and their amplitude spectra (pages 73–75).
- Spectral estimation comparison (pages 83–87).
- **F-K transform pairs gallery (page 2-62): flat event, six positive emergence angles, six negative angles, single and many diffraction hyperbolae with their FK amplitude spectra — ideal figure template for Term 2 Lecture 02.**
- **Spatial aliasing diagram with principal band and k_nyquist wraparound (page 2-61).**
- **Rectangular vs polar (f,kx) grids and radial p-lines (pages 2-66/2-67) — the geometry behind the projection-slice theorem.**
- Constant-Q amplitude spectra at increasing time (pages 125–126).
- Minimum-phase vs. zero-phase bandlimited reflectivity (page 146).
- Matrix representation of convolution (page 146).
- Surface-consistent coordinate systems (pages 207–208).
- Statics datum replacement model (pages 218–220).
- Residual statics linear system structure (page 226).
- Linear `v(z)` circular raypaths (page 259).
- NMO hyperbola family and dip-dependent NMO (pages 263–269).
- Chapter 8 (printed): three plots of a dipping bed (8-6), tangent wavefronts (8-7–8-8), wavefield slices and continuation loop (8-16–8-19), Stolt remapping (8-23–8-26), focusing versus time advance (8-34–8-35), shifted diffraction apex under a lateral velocity contrast (8-39), weighted Kirchhoff curve-to-point sketch (8-41), and 15° dispersion and imaging diagonal (8-48, 8-51).

## Relation to lecture notes
- Good source for the Hilbert-transform link between amplitude and phase spectrum.
- Explains why bandlimited reflectivity, not the full impulse response, is the realistic processing target.
- Provides matrix view of convolution and Wiener normal equations.
- **Chapter 2 directly supports Term 1 Lecture 5 (spectral analysis and frequency filtering).**
- **Sections 2-53–2-76 are the primary reference for Term 2 Lecture 02 (linear noise attenuation: FK spectrum, spatial aliasing, τ-p, rho filter, LS teaser) and for its derivation document (projection-slice theorem → rho filter).**
- Chapters 5–7 directly support Term 1 Lecture 03 (kinematics, velocities, field statics) and Lecture 04 (advanced statics, residual statics, floating datum, velocity-analysis link).
- **Chapter 8 supports Term 2 Lecture 05 (migration geometry and post-stack Kirchhoff) and the one-way wavefield portion of Lecture 06 (Stolt, phase shift, finite differences).** Use other sources for the RTM shot workflow and common-image gather QC.
