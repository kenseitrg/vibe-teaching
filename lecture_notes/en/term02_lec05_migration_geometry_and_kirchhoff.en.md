---
title: "Term 2 Lecture 05 — Seismic imaging I: Geometry and Kirchhoff migration"
author: Seismic Data Processing Course
---

```{=latex}
\renewcommand{\floatpagefraction}{0.85}
\renewcommand{\topfraction}{0.85}
\renewcommand{\textfraction}{0.1}
\ifdefined\floatplacement\floatplacement{figure}{!htbp}\fi
```

# Where does a reflection belong?

Cover the lower half of Figure 1. Start at the left edge of the upper panel and follow the shallow reflection towards the centre of the depression. At the crossing, which branch would you follow? Now look to the right. Would you drill at the crest of that broad arch?

![One folded bed produces the bow tie on the left. A single scatterer produces the arc on the right. The dashed bed and the ring mark the known model. At 2,000 m/s, vertical two-way time in milliseconds happens to equal depth in metres.](../../figures/term02_lec05/term02_lec05_syncline_and_point.png){width=82%}

The crossing is real in the recording. It is not a crossing of beds. Several parts of the same concave reflector can send a normal-incidence return to the same station. As we move along the line, the order in which the returns arrive changes. Connecting peaks by arrival time alone can produce a structure that does not exist.

**Migration** uses a velocity model to put recorded energy at the subsurface locations that could have produced it. Figure 1 gives us two separate tests:

- **Position:** does the image follow the bed, including its steep flanks and its deepest point?
- **Focus:** does the response of the small object contract to a compact spot?

We know the answers because we made the data. In a field survey we need other evidence, such as a well tie. A sharp event can be in the wrong place. And if a multiple survives the work of Lectures 03–04, an algorithm that treats it as a primary can give us a sharp image of a nonexistent bed.

## 1. Three ways to draw one dipping reflector

### The actual bed

Work in a vertical section along the direction of dip. Depth $z$ increases downwards. The velocity $v$ is constant and the source and receiver occupy the same surface position $m$ (zero offset). To return to that position after a specular reflection, the ray must strike the bed at right angles.

In Figure 2 the bed deepens to the right. Follow the normal ray from the right-hand station. The ray goes **left** as it descends. The reflection point cannot be directly under the station.

![Compare the solid bed with the dashed line obtained by plotting the measured path length vertically. The arc keeps the distance from the station fixed. The normal ray selects the point of tangency with the bed.](../../figures/term02_lec05/term02_lec05_dip_geometry.png)

### The event in time

Call the one-way path length $R$. The recorded time is $t=2R/v$. Move both source and receiver a horizontal distance $\Delta m$ down dip. Only the component of this move perpendicular to the plane changes the distance to the plane. For geological dip $\delta$ that component is $\Delta m\sin\delta$. Thus

$$
\Delta R=\Delta m\sin\delta,\qquad
\frac{\Delta t}{\Delta m}=\frac{2\sin\delta}{v}.
$$

This is a **time slope**, measured, for example, in ms/m. The angle you see on a time section changes when you stretch the plotting window. The measured slope does not.

### The event in apparent depth

Suppose we convert every arrival into a distance $z'=vt/2$ and plot it straight below its station. We have calculated $R$ correctly but drawn it in the wrong direction. On a plot with equal horizontal and vertical distance scales, the dashed line has apparent dip $\alpha$:

$$
\boxed{\tan\alpha=\frac{\Delta z'}{\Delta m}
=\frac{v}{2}\frac{\Delta t}{\Delta m}=\sin\delta.}
$$

**A pick on a section.** The event gets 50 ms later in 100 m. At 2,000 m/s the apparent slope is $1{,}000\times0.050/100=0.5$. The apparent angle is $\arctan(0.5)=26.6^\circ$. The geological dip is $\arcsin(0.5)=30^\circ$.

How far do we move an individual point? Take a return at 500 ms on a bed with the same dip. The path length is 500 m. Its actual horizontal displacement from the station is $500\sin30^\circ=250$ m updip. Its depth is $500\cos30^\circ\approx433$ m, not 500 m. The point moves **updip and shallower**, yet the bed becomes **steeper**. Deeper points on the same plane move farther.

For a horizontal bed the two drawings coincide. For a very steep bed, the apparent slope approaches one. A measured slope greater than one after this scaling is a warning to revisit the assumptions or the pick, not an angle to put into an inverse sine.

## 2. Data and image are two slices of a wavefield

Imagine all the points of the reflector emitting a short pulse at the same instant, $t=0$. Give the pulse a fictitious propagation speed $c=v/2$. It makes just one trip to the surface, but that trip takes

$$
\frac{R}{c}=\frac{2R}{v}.
$$

This **exploding-reflector model** reproduces the time of the zero-offset round trip when the outward and return paths coincide. No physical explosion occurs at the reflector. We have replaced many separate experiments by one convenient experiment that gets their primary arrival times right.

![Follow the horizontal position axis common to both faces. On one face a point has already sent energy to many stations. On the other it has just started to emit.](../../figures/term02_lec05/term02_lec05_wavefield_slices.png)

Let $u(x,z,t)$ be that wavefield, where $x$ is horizontal position. Imagine a movie of the wavefield filling a vertical section. There are two ways to extract a picture from the movie:

- Keep just the **top row of every frame**: $d(x,t)=u(x,0,t)$. This is our ideal zero-offset data section.
- Keep **all rows of the first frame**: $I(x,z)=u(x,z,0)$. This is the image we want.

Between the two, the constant-density acoustic wave equation away from sources is

$$
\frac{\partial^2 u}{\partial t^2}
=c^2\left(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial z^2}\right).
$$

Spatial curvature of the wavefield determines how the field accelerates in time. **Forward modelling** starts with a proposed structure, chooses the outgoing waves and predicts the surface record. **Imaging** starts with the recorded field and a propagation model, and tries to reconstruct the initial pattern. The different migration algorithms are different ways of using this connection.

A line of receivers records only part of the escaping field, over a limited range of frequencies and times. We cannot simply run a perfect movie backwards. The image is a band-limited estimate, not the complete geology or a calibrated map of reflection coefficients. For a real shot, time zero is the firing of the source, not the simultaneous emission of all reflectors. Lecture 06 will therefore change the imaging condition.

## 3. Why isn't NMO followed by stack enough?

For this lecture use $X$ for **full source–receiver offset** and $m$ for the midpoint. On a common-midpoint (CMP) gather we change $X$ while keeping $m$ fixed. Normal moveout (NMO) estimates a zero-offset time from the separate arrival times. Stack combines the corrected traces and assigns the result to $m$.

Over a flat reflector at constant velocity this is an excellent first image. The reflection points coincide beneath the midpoint, the arrivals line up and random noise decreases. Over a dipping bed, different offsets can illuminate different points. Even if our stack reproduces the **exact** zero-offset time, Figure 2 says that the zero-offset reflection itself came from somewhere else.

Try this thought experiment: give the computer a perfect zero-offset section to start with. There is no offset moveout left to remove. Both the bow tie and the diffraction in Figure 1 are still present. To fix them we must combine information **across surface positions**, not just across offsets at one midpoint.

## 4. Make a diffraction before trying to remove it

### 4.1 Forward: one point, many arrivals

Put a small scatterer at $P=(x_P,z_P)=(0,400\,\mathrm{m})$. Move the coincident source and receiver from station to station. Each trace records a wavelet delayed by twice the distance to $P$ divided by $v$:

$$
T(m;P)=\frac{2}{v}\sqrt{z_P^2+(m-x_P)^2}.
$$

Directly above the point the arrival is at 400 ms. Move 300 m away: the ray, the horizontal distance and the depth form a 3–4–5 triangle. The path is now 500 m each way and the return is at 500 ms. Moving left or right gives the same answer.

Plot these arrivals against station position. The result is a **diffraction hyperbola**. Now put a row of such points on a dipping bed. Where many wavelets arrive nearly together, their peaks reinforce. Elsewhere their positive and negative lobes tend to cancel. A continuous reflection emerges along the envelope of many diffraction curves. Gerritsma illustrates this by replacing one bed segment with 6, 11, 21 and finally 101 points. The denser the sampling, the harder it is to see the individual hyperbolas.

### 4.2 Depth migration: ask a question at every point

Choose a candidate location $P$ in a depth grid. **If a reflector were here, when would each trace have recorded it?** For a source at $s$ and receiver at $r$, the answer is

$$T(P;s,r)=T_s(P)+T_r(P).$$

The first time describes travel from the source to $P$. The second is travel from $P$ to the receiver; in a reciprocal medium we can compute it by starting at the receiver. In a depth model we follow rays through the interval velocities encountered along each path. A fast body far above $P$ can change both times even if nothing changes at $P$ itself.

Read the **signed** trace amplitudes at those predicted times and add them. Put the result at $P$. At the correct point, many wavelets contribute the same part of their pulse. A neighbouring trial point generally samples a mixture of peaks, troughs and quiet trace. Repeat over the grid. This is the geometric idea of a diffraction stack.

**Velocity has two effects.** At the station above the point, a 400 ms return gives 360 m with 1,800 m/s, 400 m with 2,000 m/s and 440 m with 2,200 m/s. All three fit that one observation. The off-centre stations test the *shape* of the predicted curve, and therefore the focus. One trace alone cannot do this.

### 4.3 Time migration: a cheaper prediction

Instead of specifying depth, label our candidate by its horizontal position and vertical two-way image time $\tau$. For constant velocity, $\tau=2z_P/v$. Squaring the point formula gives the usual zero-offset time-migration operator:

$$
T^2(m)=\tau^2+\frac{4(m-x_P)^2}{V_{\mathrm{mig}}^2}.
$$

Here $V_{\mathrm{mig}}=v$ in our simple earth. In practice we can choose a local effective focusing velocity at each image location and time. The operator is inexpensive to compute. Its two flanks are mirror images. The factor four appears because $m-x_P$ is a **station-to-point lateral distance**, traversed on both legs. It is not the full offset in the familiar NMO equation.

Conventional time migration treats the overburden as approximately laterally invariant **within the contributing width**, or aperture. A more sophisticated local operator can include vertical layering. Changing the local velocity from one output point to the next still does not describe rays crossing a strong sideways contrast within a single aperture.

![Part of the right-hand ray travels at 3,000 m/s instead of 2,000 m/s. The symmetric trial curve matches the apex and the marked right-hand arrival. Follow it to the left: the predicted arrival is 134 ms too early.](../../figures/term02_lec05/term02_lec05_lateral_velocity.png)

In Figure 4 the stations at $-800$ and $+800$ m have direct returns at about 894 and 760 ms. A curve centred on the correct point must predict **the same time** at both stations if it is symmetric. No choice of its velocity can do that correctly. A search may improve the sum by moving the centre away from the true point. This is how an apparently well-focused time image can be laterally misplaced.

### 4.4 Two different reasons for distorted structure

**Vertical scale.** A 100 m interval takes 100 ms two ways at 2,000 m/s and only 67 ms at 3,000 m/s. A time section makes the slower interval look thicker. A good vertical time-to-depth conversion can correct this scale effect.

**Lateral position.** Stretching each trace vertically cannot move a fault to a neighbouring trace. A depth migration can change the raypaths themselves. To separate these effects, display a depth-migrated image in vertical two-way time and compare it with the time-migrated result.

Robein shows this comparison beneath seafloor channels in Australia's Browse Basin. Channels only 600–800 m wide are associated with amplitude shadows roughly 4 km wide deeper in the time image. Statics help only partly. The comparison with a depth workflow displayed in time shows why the units on the vertical axis alone cannot tell us how an image was made. Both the model and the propagation calculation matter.

## 5. Four questions to ask about any migration

1. **Time or depth?** Is the output location tested with a local time operator or with paths through a spatial velocity model? A depth workflow requires us to build and check that model.
2. **Before or after stack?** Post-stack migration processes far fewer traces. Pre-stack migration retains the source and receiver positions and lets us test whether different offsets image the same structure.
3. **Ray summation or wavefield propagation?** Kirchhoff methods predict arrival times and weights. Wavefield methods propagate an entire field, including interference between arrivals. Both have a wave-equation basis.
4. **For wavefield propagation, which directions?** A conventional one-way depth step follows a selected direction through depth. A two-way time step can follow a wave that turns back upwards. The extra freedom costs computation and memory.

The choices can be combined. A quick post-stack Kirchhoff time migration and a production pre-stack Kirchhoff depth migration use the same summation principle with different input geometry and different traveltime calculations.

## 6. Kirchhoff migration: two ways to make the same image

### 6.1 Start with one recorded sample

Take one nonzero sample from one trace and set every other sample to zero. What does the migration algorithm produce? This is its **impulse response**.

In a constant-velocity medium the sum of distances from the source to $P$ and from $P$ to the receiver must be $vt$. A constant sum of distances to two fixed points defines an ellipse. Only its subsurface half is relevant. At zero offset the foci coincide: the ellipse becomes a semicircle of radius $vt/2$. In a variable velocity model, form two tables of one-way times over the grid, add them and draw the contour equal to the sample time. This equal-time contour is an **isochron**. It need not be an ellipse.

![Match the colours between panels. A 500 ms sample at the left station permits an entire arc of candidates. Including the centre and right stations selects the neighbourhood of one point.](../../figures/term02_lec05/term02_lec05_kirchhoff_duality.png)

### 6.2 Why do we filter and weight the samples?

The geometry tells us **where** to read. The wave equation also tells us **what** to add. Here is one explicit case: a 3-D constant-speed exploding-reflector field, measured over a flat surface. Let $Q$ be a point on the surface, $d(Q,t)$ the recording, $R$ the distance from $Q$ to $P$, and $\theta$ the angle with the vertical. With recording time increasing forwards, one form of the backward continuation at time zero is

$$
I(P)=\frac{1}{2\pi}\int_A \cos\theta
\left[\frac{d(Q,T)}{R^2}
-\frac{1}{cR}\frac{\partial d}{\partial t}(Q,T)\right]dA,
\qquad T=R/c.
$$

Read this from the inside out:

- **Time $T$:** sample where the predicted wavelet should be. Here $c=v/2$ already accounts for the two-way journey.
- **Near field:** the first term uses the trace itself and decreases as $1/R^2$.
- **Far field:** the second uses the time derivative and decreases as $1/R$. Differentiation changes phase and emphasizes higher frequencies. The minus sign belongs to our backward-continuation convention.
- **Direction:** $\cos\theta=z_P/R$ weights the contribution through the horizontal recording surface. It is one directly above the point and small for a grazing path.
- **Surface sum:** $dA$ represents a patch of acquisition surface. The factor $1/(2\pi)$ is the normalization for this planar geometry.

For a sinusoid the derivative multiplies amplitude by $2\pi f$. At 30 Hz, $R=400$ m and $c=1{,}000$ m/s, the far-field term has about $2\pi fR/c=75$ times the amplitude of the near-field term. This is why the latter is usually dropped at exploration distances. A true 2-D line problem has different spreading and a **half derivative**. Do not copy the full 3-D filter into a 2-D example. The [mathematical companion](../derivations/term02_lec05/kirchhoff_migration_derivation.en.md) derives the weights and explains the distinction.

### 6.3 Spread the input or gather the output?

For filtered trace $q_j$, weight $W_j(P)$ and predicted time $T_j(P)$, the practical sum is

$$I(P)=\sum_j W_j(P)\,q_j\big(T_j(P)\big).$$

**Input first.** Take the blue sample in Figure 5 and spread its contribution along the blue arc. Repeat with the orange and green samples. Then process the rest of the traces. Near a true reflection, many contributions reinforce one another. Away from it, oscillating contributions tend to cancel. The envelope of many such arcs reconstructs the dipping bed.

**Output first.** Put your finger on $P$ in the right panel. Read the three times where the corresponding diffraction curve meets the traces in the left panel. Add those contributions at $P$, then move your finger to the next output location.

Imagine a spreadsheet with an image point per row and a trace per column. Both procedures fill the same cells and add across the rows. The order changes, not the result, provided that weights, interpolation and aperture agree. Both are **migration**. Forward modelling would instead start with the point and put a wavelet on each input trace.

### 6.4 When the arcs remain visible

The impulse response explains several familiar problems. An isolated high-amplitude noise burst draws its own arc, often called a migration smile. With too narrow an aperture, we omit the distant traces needed for steep dips. A very wide aperture increases cost and may admit mostly noise. And even well-sampled input reflections can be undersampled **along the summation curve** if it crosses too many milliseconds between adjacent traces.

For example, a slope of 0.8 ms/m and a 25 m trace interval give a 20 ms jump. A 40 Hz oscillation has a half-period of only 12.5 ms. The sum can alias. A local operator anti-alias filter reduces the frequencies used on that steep part of the curve. It trades some resolution for fewer spurious events. It is not the same as blurring the finished image.

## 7. A controlled migration test

Keep the original point at 400 m and generate the data **once**. Change only the trial velocity in the time-migration operator. Before looking at Figure 6, decide whether a slower trial velocity predicts arrivals too early or too late on the flanks.

![The same 30 Hz pulse, 4 m trace interval, 1 ms time sampling and 640 m half-aperture in all three panels. Compare the width of the focus and the direction of the residual curvature.](../../figures/term02_lec05/term02_lec05_velocity_focus.png)

At $\tau=400$ ms and 300 m from the candidate, the three operators predict about 521, 500 and 484 ms. The slow operator reads too late and leaves an under-migrated arch. The fast operator reads too early and produces the opposite curvature. The centre panel gives the most compact focus. The remaining small lobes reflect finite bandwidth and aperture, not additional geology.

In the class demonstration we first use one point, then add points along a syncline. With widely spaced model points we can still recognize individual diffractions. With dense sampling we recover the continuous-bed example of Figure 1. Notice how much more convincing a migration test becomes when we can compare the result with a known bed rather than merely choosing the prettiest section.

## Check your understanding

1. A time event changes by 30 ms over 100 m at 2,000 m/s. What are the apparent and true dips? Which angle changes if the time display is stretched?
2. A CMP gather is flat after NMO. Why could a fault still be misplaced on the stack?
3. Sketch the data response to one point, then the image response to one sample. What changes if the source and receiver separate?
4. Why can a time-to-depth conversion improve bed thickness without improving a fault's lateral position?
5. A traveltime table stores only the first ray reaching a target. What if most of the wave energy arrives on a second path? This is our starting question for Lecture 06.

## Further reading

- [Margrave (2006), *Methods of Seismic Data Processing*](../../wiki/sources/margrave_2006_methods_of_seismic_data_processing.md), Ch. 8, especially 8-6–8-19 and 8-37–8-42: dip, exploding reflectors and Kirchhoff weights.
- [Gerritsma (2020)](../../wiki/sources/gerritsma_2020_migration.md), Part I, pp. 21–24 and 56; Part III, pp. 32–40: diffraction superposition and isochrons.
- [Robein (2016)](../../wiki/sources/robein_2016_kirchhoff.md), Ch. 02, pp. 145–157 and Ch. 03, pp. 13–20: two summation orders and the Browse Basin example.
- [Gray et al. (2001), *Seismic migration problems and solutions*](../../wiki/sources/gray_et_al_2001_seismic_migration.md), *Geophysics* 66, 1622–1640, Figs. 5–9: time/depth imaging, impulse response and operator aliasing.
