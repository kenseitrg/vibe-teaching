---
title: "Term 2 Lecture 06 — Seismic imaging II: Wavefield migration and RTM"
author: Seismic Data Processing Course
---

```{=latex}
\renewcommand{\floatpagefraction}{0.85}
\renewcommand{\topfraction}{0.85}
\renewcommand{\textfraction}{0.1}
\ifdefined\floatplacement\floatplacement{figure}{!htbp}\fi
```

# How do the wavefields meet?

A strong arrival reaches a receiver a little later than the first ray predicted by our traveltime table. Do we keep the first arrival, the strongest one, or both? We can extend a Kirchhoff table to carry several arrivals. We can also change the calculation: propagate **the wavefield itself** and let the arrivals travel together.

Our test is the point from [Lecture 05](term02_lec05_migration_geometry_and_kirchhoff.en.md). It lies at $x=0$, $z=400$ m. The physical speed is 2,000 m/s and the zero-offset return arrives at 400 ms. We will form its image three ways: by reorganizing a spectrum, by continuing the field downwards in small steps and by making two waves meet at depth. The last step of the lecture asks how we would check the image if nobody told us the point's true depth.

## 1. Move the observation surface

Imagine we could lower our entire receiver line by 100 m while the exploding reflector stayed in place. What would the data look like at the new level?

In the exploding-reflector approximation all reflector points emit at time zero. We use $c=v/2=1{,}000$ m/s to make one upward journey take the same time as a physical round trip. A receiver 100 m below the surface and directly above our point is now 300 m away. It would record the pulse at 300 ms. A receiver 300 m to the side would see it at $\sqrt{300^2+300^2}/1{,}000\approx424$ ms, instead of the original 500 ms.

The central trace advanced by **100 ms**. The second trace advanced by only **76 ms**. A uniform time shift cannot produce the new wavefield. We must also change the shape of the diffraction.

This calculation of the field at a new level from the field at a known level is **wavefield continuation**. In the zero-offset model the surface record is $u(x,0,t)$ and the image is $u(x,z,0)$. We can build it one horizontal row at a time:

1. Reconstruct the wavefield at a new depth.
2. Save its values at $t=0$ as the image row for that depth.
3. Keep the **whole** continued wavefield, including nonzero times, to calculate the next level.

At 100 m depth the pulse above our point is still 300 ms away. At 400 m it reaches time zero. **Continuation** tells us the field at depth; the **imaging condition** tells us which part to keep. They are different operations.

## 2. Stolt migration: change the spectral coordinates

### 2.1 From frequency to vertical wavenumber

Recall the $f$–$k_x$ transform from Lecture 02. An oscillation along a trace gives a temporal frequency. An oscillation across traces gives a horizontal wavenumber. Stolt migration asks: *how rapidly must this particular wave also oscillate in depth?*

Start with a plane wave in a homogeneous medium. Its total wavenumber has magnitude $\omega/c$, where $\omega=2\pi f$. Horizontal and vertical wavenumbers are perpendicular components. By Pythagoras,

$$k_x^2+k_z^2=\left(\frac{\omega}{c}\right)^2.$$

Here both wavenumbers are in radians per metre. If we use cycles per metre instead, write $K_x=k_x/(2\pi)$ and $K_z=k_z/(2\pi)$. Then $K_x^2+K_z^2=(f/c)^2$. Either set works. Mixing Hz with radians per metre does not.

**One spectral sample.** At 50 Hz and $c=1{,}000$ m/s the total spatial frequency is 0.05 cycles/m. If the measured horizontal component is 0.03 cycles/m, the vertical component is

$$K_z=\sqrt{0.05^2-0.03^2}=0.04\ \text{cycles/m}.$$

It is the same 3–4–5 triangle as in the ray example, now drawn in a spectrum. The horizontal position axis has not changed, so its Fourier partner stays fixed.

![The plotted wavenumbers are in cycles/m. Keep the highlighted horizontal wavenumber fixed. Panel B shows which input frequency to read for each desired vertical wavenumber.](../../figures/term02_lec06/term02_lec06_stolt_mapping.png)

### 2.2 Why interpolation is needed

The recorded spectrum has regularly spaced frequencies. The output inverse Fourier transform needs regularly spaced vertical wavenumbers. At nonzero $K_x$ the mapping is curved, so the two grids do not line up.

Take the next example from Figure 1. For $K_x=0.03$ and desired $K_z=0.03$ cycles/m we need

$$f=c\sqrt{K_x^2+K_z^2}\approx42.4\ \mathrm{Hz}.$$

On the illustrated 10 Hz grid that sample does not exist. We interpolate the **complex spectrum**, preserving phase information, between 40 and 50 Hz. We also apply a scale factor for the change in sample spacing. For $|k_x|>|\omega|/c$ there is no real vertical wavenumber. These evanescent components do not behave like freely propagating waves; we exclude them in this basic imaging example.

The complete Stolt calculation is a 2-D Fourier transform of the input, a remapping from $(k_x,\omega)$ to $(k_x,k_z)$, and an inverse spatial transform to $(x,z)$. It is fast because we can do the whole section in one mapping. But which velocity should we put in that mapping if the upper layer is slow and the lower layer is fast? A single constant cannot give both layers the correct vertical wavelengths.

## 3. Phase shift: travel a little way, then change the speed

### 3.1 The continuation operator

A time shift changes the phase of a sinusoid. So does moving the observation surface by a depth $\Delta z$. For a propagating positive-frequency component of the upgoing wavefield, with depth positive downwards, we use

$$
U(k_x,z+\Delta z,\omega)=U(k_x,z,\omega)e^{i k_z\Delta z},
\qquad k_z=\sqrt{(\omega/c)^2-k_x^2}.
$$

We use the inverse-transform convention $e^{i(k_x x+\omega t)}$. The sign is easy to check on a vertical arrival: going closer to the source of the pulse should make the arrival **earlier**. For negative frequencies use the matching conjugate branch so the reconstructed field is real.

In each layer we calculate $k_z$ with that layer's speed $c(z)=v(z)/2$, apply the phase shift and extract the time-zero image row. The next layer can have another speed. This recursive method is **phase-shift migration**. In a horizontally layered model we can carry each horizontal wavenumber independently through the layers. We are continuing an upgoing field, not generating a new set of internal multiples at every interface.

### 3.2 Which part moves the apex and which part focuses it?

Add and subtract the phase for vertical propagation:

$$
k_z\Delta z=
\underbrace{\frac{\omega}{c}\Delta z}_{\text{common time advance}}
+\underbrace{\left(k_z-\frac{\omega}{c}\right)\Delta z}_{\text{focusing}}.
$$

The first part is independent of $k_x$. It advances every trace by $\Delta z/c$. The second is different for each dip and vanishes at $k_x=0$. It corrects the overly large advance that the first part would give the inclined waves. Remember the 76 ms advance on the side trace versus 100 ms in the centre.

![A 400 m continuation. Compare B and C before looking at D. The horizontal dotted line is zero recording time, not the top of the plotting window.](../../figures/term02_lec06/term02_lec06_phase_shift.png)

- **Advance only:** the apex reaches zero, but the hyperbola is still there.
- **Focusing only:** the flanks collapse towards the apex, which is still at 400 ms.
- **Both:** the point focuses at zero time. We put it in the image row at 400 m.

The multiplication by a phase factor is simple in the Fourier domain. In the original coordinates it combines information from neighbouring traces. That is where the sideways movement comes from.

**A check with the class demonstration.** On the same single-point input, the toy Kirchhoff, Stolt and phase-shift implementations all place the strongest sample at $x=0$, within one 2 ms sample of 400 ms on a vertical-time display. That agreement tests geometry in constant velocity. It says nothing about calibrated amplitudes or about the performance of those routines below a salt body.

### 3.3 When velocity changes sideways

At one depth, suppose the left half of the section needs a different phase shift from the right half. A Fourier component extends across the entire line. We cannot assign one multiplier to the left half of that component and another to the right while keeping the calculation diagonal in $k_x$.

**Phase shift plus interpolation (PSPI)** uses several reference speeds. For one depth step, extrapolate the field separately at each reference speed. Transform each result back to horizontal position. At each position interpolate between the fields using the local velocity. A location at 2,200 m/s between reference physical speeds of 2,000 and 2,500 m/s would use 60% of the first field and 40% of the second in simple linear interpolation. We interpolate the wavefields, not the two finished images. More references cost more transforms at every step.

## 4. One-way finite differences and the paths we can lose

### 4.1 Work on neighbouring grid samples

An alternative is to approximate the one-way square root and write the result as an equation in position and depth. A simple example estimates horizontal curvature at trace $j$ from three amplitudes at the same time and depth:

$$u_{xx}(x_j)\approx\frac{u_{j-1}-2u_j+u_{j+1}}{(\Delta x)^2}.$$

For three equal amplitudes this estimate is zero. At a local peak it is negative. The continuation equation uses such differences to let neighbouring samples influence the next depth level. The coefficients can depend on the local $v(x,z)$, so a laterally varying model is natural on the grid.

There are two distinct approximations here. The classical **15-degree equation** approximates the propagation angle dependence and becomes inaccurate for steep waves. A finite grid approximates derivatives and can introduce numerical dispersion if there are too few samples per wavelength. A finer grid helps the second error but does not restore a missing direction of propagation. Finite differences are a numerical tool; RTM can use them too.

### 4.2 A missed arrival is not the same as a forbidden direction

![Left: both paths progress downwards. Right: following the complete path requires a reversal of vertical direction. These are different limitations.](../../figures/term02_lec06/term02_lec06_propagation_limits.png)

**Left panel: multipathing.** A lens creates two paths from the same source to the same point. The fastest ray may carry little energy. A Kirchhoff implementation that stores only the first time misses the other arrival. We can use several ray branches if we can track and weight them. Gerritsma's Marmousi comparison shows that the earliest and strongest branches need not coincide. One-way wavefield continuation can carry interfering arrivals when they travel in its permitted direction.

**Right panel: turning.** Follow the ray from its source. At first it moves deeper, then it rises towards the target. An algorithm that always marches the field from one depth level to a deeper one cannot follow this entire path. Improving the angular approximation alone will not solve the problem. A ray method that explicitly traces turning paths may follow it. A two-way wave equation allows it without selecting that ray in advance.

This matters at steep salt flanks and overhangs. Sometimes the useful illumination arrives only after turning or reflecting from another boundary. In a prism path, for example, energy reflects from two differently oriented surfaces. To use it we must model the relevant propagation and have enough recorded energy. No algorithm can manufacture coverage that the survey never acquired.

## 5. Reverse-time migration: two fields, one clock

### 5.1 Return to a physical shot

The source now fires at the surface. The subsurface is **not** emitting simultaneously at time zero. Use the **physical speed $v$**, not $v/2$. In two-way propagation we step through time and update all depths together. Energy can move down, sideways or back up.

A recorded reflection contains time on both sides of the reflection point. Which part belongs to the source leg and which to the receiver leg? Try the point at 400 m. The source directly above it reaches it at 200 ms. The coincident receiver records the return at 400 ms. Reconstruct that arrival backwards for 200 ms: at physical time **200 ms**, it is back at the point. Now the two fields meet.

Move the receiver to $x=300$ m without moving the shot. The receiver leg is 500 m and takes 250 ms. Its trace records the event at **450 ms**. Back-propagating it by 250 ms again places it at the point at physical time **200 ms**. We have found the same reflection time using two different recorded times.

### 5.2 Build one shot image

![One shot and 61 receivers spanning −600 to +600 m. A–C show the same physical time. D accumulates products over time. This teaching model shifts 25 Hz pulses by their ray times and omits spreading and boundary reflections. Panels are independently scaled.](../../figures/term02_lec06/term02_lec06_rtm_snapshots.png)

**A. Propagate the source forwards.** Inject the known source signature at the shot point. Calculate the source field $u_s(P,t)$ throughout the model. Save snapshots or enough information to reconstruct them later. At 200 ms our source pulse reaches a whole front of possible reflection points. The source field alone cannot tell us which point scattered energy.

**B. Reconstruct the receiver field backwards.** Start at the end of the record. Read one time row of the shot gather, impose the samples at their receiver locations and step backwards. Read the preceding row and continue. The simultaneous contributions form the reconstructed receiver wavefield $u_r(P,t)$. We are not simply reversing the order of samples on each trace and plotting them below that receiver.

**C. Match the clock.** When the reverse calculation reaches time $t$, retrieve the source snapshot for that same $t$. At every grid point multiply the two signed amplitudes. Keep the sign: a negative reflection is useful information. At 200 ms the marked point lies on both fields.

**D. Accumulate.** Add each product to the running image. By the end we have the zero-lag cross-correlation imaging condition:

$$\boxed{I_{\mathrm{shot}}(P)=\Delta t\sum_n u_s(P,t_n)\,u_r(P,t_n).}$$

Zero lag means **the same physical time**, not zero source–receiver offset and not just the snapshot at $t=0$. Sum the images of many shots to improve coverage. The amplitude also depends on illumination: a source that illuminates one point strongly can produce a large product even if the reflection coefficient is modest.

**Why this agrees with Kirchhoff geometry.** If the source pulse arrives at $T_s(P)$ and a sample was recorded at $t_d$, the backward pulse visits $P$ at $t_d-T_r(P)$. They meet when $T_s(P)=t_d-T_r(P)$. Rearranging gives exactly $t_d=T_s(P)+T_r(P)$. Kirchhoff predicts this time explicitly. Reverse-time migration (RTM) tests coincidence through the propagated fields.

### 5.3 Follow a more complicated shot

In Étienne Robein's classroom sequence the shot contains several reflections. The numbers below refer to that model, not to our 400 m point.

1. At 1.4 s, identify the single row of receiver samples entering the reverse calculation. Follow the reconstructed front as the clock runs towards earlier times.
2. At 1.0 s, compare the stored source snapshot with the reconstructed receiver snapshot. Predict the product before revealing it. Which features in the two wavefields disappear when multiplied?
3. At 0.75 s, look for the marked coincidences. Each one contributes only part of a reflector. The calculation uses every millisecond even though the displayed sequence skips frames.
4. Compare the accumulated single-shot image with the starting velocity model. Some parts have been illuminated well, others hardly at all. The outlines of the entire model should not appear simply because we used it for propagation.

### 5.4 What else can correlate?

The product has no label saying *this pair of waves belongs to a primary*. At a sharp model boundary the forward source field can generate an upgoing reflection. The reverse field can also cross an interface and generate another branch. Two waves travelling in the same physical direction can overlap over a long distance. Their products may add to a broad, slowly varying background rather than a localized reflector.

Robein's example shows both an unwanted upgoing source branch paired with the reconstructed upgoing field and an unwanted downgoing receiver branch paired with the downgoing source field. These low-wavenumber artifacts can dominate a shot image. A smoother propagation model can reduce artificial reflections but may remove a boundary needed for useful illumination. Directional separation can reject selected wave pairs but may also suppress useful complex paths. The right test is whether target reflections survive, not just whether the background looks cleaner.

**Cost.** Each shot requires forward and reverse calculations on a spatial grid. A modest 3-D grid of $500\times500\times300$ cells contains 75 million samples. One single-precision pressure snapshot needs about 300 MB. Keeping 3,000 such snapshots would require about **900 GB per shot** for just that field. In practice we save selected states and recompute intervening steps, compress fields or reconstruct them from boundary information. Memory, data movement and computation all enter the choice. A more complete propagator still needs a good velocity model.

## 6. Why migrate before stacking?

### 6.1 One point makes a surface: the pyramid of Cheops

Return to Kirchhoff geometry. The source and receiver no longer have to move together. Write their horizontal coordinates in terms of midpoint $m$ and **full offset** $X$:

$$s=m-X/2,\qquad r=m+X/2.$$

For a fixed point $P=(x_P,z_P)$, draw two right triangles and add their travel times at physical speed $v$:

$$T(m,X;P)=\frac{\sqrt{(s-x_P)^2+z_P^2}}{v}
+\frac{\sqrt{(r-x_P)^2+z_P^2}}{v}.$$

This **double-square-root** formula describes a surface in the data coordinates $(m,X,t)$. Its shape has earned it the name **pyramid of Cheops**. It is the response of one point in the data, not a pyramid-shaped structure underground.

![Follow the three coloured cuts. At the central midpoint the point returns at 400 ms for zero offset, but at about 721 ms for 1,200 m offset. A fixed-offset curve is not generally a shifted copy of the zero-offset curve.](../../figures/term02_lec06/term02_lec06_cheops.png)

- **Set $X=0$.** The two lengths are equal. We recover Lecture 05's diffraction hyperbola with $4(m-x_P)^2/v^2$.
- **Hold a nonzero offset fixed.** Move source and receiver together. This gives the summation curve for one common-offset section.
- **Set $m=x_P$.** Each horizontal leg is $X/2$. Now $T^2=(2z_P/v)^2+X^2/v^2$, the familiar NMO form. This explains the different factors of four without memorizing two unrelated equations.

### 6.2 Stack then migrate, or migrate then stack?

**Post-stack:** correct moveout, stack each CMP gather, then migrate the resulting approximate zero-offset section. It is fast. But if two dips at a crossing need different moveout corrections, the velocity that aligns one may smear the other. Migration cannot reliably recover the information already cancelled by stacking.

**Pre-stack Kirchhoff, one common implementation:**

1. Sort into offset classes. In 3-D also distinguish azimuth sectors or use bins of the two horizontal offset components.
2. Migrate each subset through the same velocity model using its source and receiver geometry. Each subset now gives a partial image.
3. At one lateral **image** position, take a vertical trace from every partial image and arrange the traces by offset. This is a **common-image gather** (CIG).
4. Check whether each event appears at the same depth across offsets. Review noisy or poorly illuminated contributions, apply justified mutes and weights, then stack the partial images.

A CMP gather groups traces by their **surface midpoint** before migration. A CIG groups migrated contributions by their **output location**. A pre-stack method need not literally sort into common offsets: our RTM example grouped data by shot. Angle gathers use a subsurface direction, not simply the acquisition offset relabelled in degrees.

### 6.3 A velocity error we can measure

![This time the target is a flat bed at 400 m. The horizontal axis is full offset, not midpoint. A wrong velocity changes both zero-offset depth and curvature across the gather.](../../figures/term02_lec06/term02_lec06_image_gathers.png)

At a full offset of 600 m, the true source and receiver legs are each 500 m. The measured time is 0.5 s. A migration with 1,800 m/s interprets each leg as only 450 m. Remove the horizontal part of 300 m by Pythagoras:

$$z_{\mathrm{mig}}=\sqrt{450^2-300^2}\approx335\ \mathrm{m}.$$

At zero offset the same slow model gives 360 m. The event bends **shallower** towards far offsets. At 2,200 m/s it moves from 440 to about 461 m, bending **deeper**. The true model gives 400 m at both offsets. The [companion derivation](../derivations/term02_lec06/wavefield_migration_derivation.en.md) shows the general flat-bed formula.

This remaining offset dependence is **residual moveout** (RMO). We can pick it, update the velocity model using many paths, remigrate and check again. Simply shifting the traces flat before stack may improve the display without improving the model.

The direction rule above belongs to the simple flat, isotropic model. In Robein's salt example, even the correct vertical velocity gives far-offset curvature if anisotropy is omitted. Conversely a wrong model can make a limited offset range look flat. Check well depths, focus, geological continuity and illumination as well as gather flatness. This is why keeping offsets separate until late in processing is so valuable.

## 7. Which migration should we run?

A production sequence typically checks geometry and datums, conditions amplitudes and phase, attenuates noise and multiples, and checks spatial sampling before imaging. Where needed, **regularize before production migration**. Grid-based methods need data on appropriate grids. Kirchhoff can use irregular coordinates, but uneven sampling still affects weights and coverage. A regular surface grid does not guarantee that rays reached the target.

The next stage is often a loop: **migrate, inspect gathers, update the model, remigrate**. Only after these checks do we make the final migrated stack. Earlier in the project a cheap migration can serve a different purpose: run the same test line with the same velocity and display before and after a processing change. Did the fault sharpen? Did a burst spread into smiles? Did the demultiple step remove a false reflector or damage a real one?

| Job | Typical choice | Relative cost and main check |
|---|---|---|
| Frequent processing QC | Post-stack time migration | Low. Compare like with like; offset evidence is gone. |
| Mild lateral variation, offsets needed | Pre-stack Kirchhoff time migration | Low to moderate. Can a local symmetric operator fit both flanks? |
| Routine depth production and model updates | Pre-stack Kirchhoff depth migration | Moderate. A common workhorse; check branch selection and CIGs. |
| Several paths, mainly one vertical direction | One-way wave-equation migration | Moderate to high. Check dip accuracy and turning paths. |
| Overhangs, turning waves, complex illumination | RTM | High. Check the model, unwanted correlations and storage. |

These are relative costs for comparable jobs, not fixed speed ratios. The target area, aperture, usable frequency, grid, number of shots and number of model iterations may change the ranking. A target-only Kirchhoff test can be much cheaper than imaging an entire survey.

## End of Term 2: defend the image

Return to the crossing and the arc in Lecture 05. We now have a reason to interpret them as a folded bed and a small scatterer: one velocity model predicts the traces, restores a continuous bed and focuses the point. In a real survey the next question is whether independent offsets, nearby lines and wells support that interpretation. That question leads directly to processing quality control in Term 3.

1. Which part of the phase-shift operator moves an apex to zero time? Which part changes the diffraction's shape?
2. If an event disappears below a lens, how would you distinguish a lost arrival from a lost propagation direction?
3. A recorded pulse arrives at 650 ms. The trial source time is 270 ms and the receiver time is 380 ms. At which physical time should the RTM snapshots overlap? Why not 650 ms?
4. Why can a strong RTM product be an artifact? Give one example of a wave pair that should not be interpreted as a primary reflection.
5. Your final stack looks convincing but far offsets in the migrated gathers curve systematically. What would you inspect before delivering the image?
6. Choose a method and a QC display for an overnight test of noise suppression, a production survey with lateral velocity changes, and a steep salt overhang. What approximation are you accepting in each case?

## Further reading and classroom sequences

- [Margrave (2006)](../../wiki/sources/margrave_2006_methods_of_seismic_data_processing.md), Ch. 8, pp. 8-14–8-39 and 8-46–8-52: exploding reflectors, Stolt, phase shift and one-way finite differences.
- [Gerritsma (2020)](../../wiki/sources/gerritsma_2020_migration.md), I pp. 127–128 and III pp. 48–49, 85: Cheops, multiple arrivals and turning rays.
- [Robein (2016), RTM sequence](../../wiki/sources/robein_2016_rtm.md), `RTM_WEM.pdf` pp. 2–5, 77–86, 121–127; [Kirchhoff depth course](../../wiki/sources/robein_2016_kirchhoff.md), Ch. 02 pp. 84–101: gathers, anisotropy and the velocity-update loop.
- [Gray et al. (2001)](../../wiki/sources/gray_et_al_2001_seismic_migration.md), *Geophysics* 66, 1622–1640, Figs. 8, 12–14 and 16: propagation choices, computational grids and why flatness alone is insufficient.
