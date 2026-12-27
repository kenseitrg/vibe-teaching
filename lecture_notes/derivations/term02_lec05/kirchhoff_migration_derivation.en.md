# From a normal ray to the Kirchhoff migration sum

Companion to [Term 2 Lecture 05](../../en/term02_lec05_migration_geometry_and_kirchhoff.en.md), Sections 1, 4 and 6.

Steps 1–2 use triangles to locate a reflection. Steps 3–5 explain the amplitude and phase factors. Step 6 returns to sampled traces.

## 1. Find the reflection point, not just its distance

Take $z$ positive downwards. A plane crosses $x=0$ at depth $b$ and dips to the right by $\delta$. Its equation is

$$z=b+x\tan\delta.$$

At zero offset the ray from $S=(m,0)$ meets the bed at right angles and retraces its path. Why does $\delta$ appear twice? Rotate the horizontal and the bed by $90^\circ$. They become the vertical and the normal ray, with the same angle between them.

![The one-way distance $R=vt/2$ plotted vertically gives the apparent point $(m,R)$. Measured along the normal, it gives the reflection point $P$.](../../../figures/term02_lec05/term02_lec05_normal_ray_geometry.png){width=77%}

From $S$ to $P$, the ray goes left by the opposite side $R\sin\delta$ and down by the adjacent side $R\cos\delta$. The leftward shift is **subtracted** from $m$:

$$x_P=m-R\sin\delta,\qquad z_P=R\cos\delta.$$

The same point must lie on the plane. Substitute the two coordinates:

$$R\cos\delta=b+(m-R\sin\delta)\tan\delta.$$

Multiply by $\cos\delta$ and collect the two terms in $R$:

$$R(\cos^2\delta+\sin^2\delta)=b\cos\delta+m\sin\delta.$$

The bracket is one. On a zero-offset section the arrival time is $t=2R/v$, so

$$\frac{dt}{dm}=\frac{2\sin\delta}{v},\qquad
\frac{d(vt/2)}{dm}=\sin\delta=\tan\alpha.$$

For a picked time slope $p=dt/dm$ define $a=vp/2$. We can now migrate the pick without evaluating an angle:

$$
\boxed{x_P=m-\frac{vt}{2}a,\qquad
z_P=\frac{vt}{2}\sqrt{1-a^2}.}
$$

**Checks.** A horizontal reflector gives $a=0$. Reversing the dip changes the sign of the horizontal shift, not the depth. With $t=0.5$ s, $v=2{,}000$ m/s and $p=0.0005$ s/m, $a=0.5$ and $R=500$ m. For the station at $m=600$ m in Figure 1, the apparent point is $(600,500)$ m. We move 250 m to the left and 67 m upwards to reach $P\approx(350,433)$ m.

This is a 2-D constant-speed result. In three dimensions a single line generally measures only one component of the time gradient. At a crossing even the slope to pick may be ambiguous. A migration operator can use all plausible directions without requiring us to pick a single slope first.

## 2. The same equation read in two directions

In the exploding-reflector model $c=v/2$. Write the zero-offset relation as

$$c^2t^2=(m-x_P)^2+z_P^2.$$

**Hold the point fixed.** Solve for positive time. Squaring the result and writing $\tau=z_P/c$ gives

$$T(m)^2=\tau^2+\frac{(m-x_P)^2}{c^2}.
$$

This is a data-space hyperbola. **Hold one sample $(m,t)$ fixed** instead. The possible points satisfy

$$z_P=\sqrt{(ct)^2-(m-x_P)^2},\qquad |m-x_P|\le ct.$$

This is the lower semicircle in image space. For separate source and receiver, restore physical speed $v$ and replace $2R$ by the sum of the two leg lengths. A constant sum gives an ellipse, not a circle.

### Where does the reflection touch the diffraction?

Return to the dipping bed in Figure 1. As the station moves, the normal ray to the **bed** finds a new reflection point. Its time $t(m)$ follows a straight line because the bed has constant dip. The diffraction time $T(m)$ follows a hyperbola because we keep aiming at **one fixed point** $P$ on that bed.

The normal ray is the shortest path from the station to the bed. The path to $P$ therefore takes at least as long, with equality only at the station where the ray to $P$ is normal to the bed. The curves touch there without crossing: they have the same time and the same slope.

![The diffraction apex is directly above $P$ at $m=350$ m. The reflection is tangent to the right flank at $m=600$ m and $t=500$ ms. Later times plot lower on the page.](../../../figures/term02_lec05/term02_lec05_diffraction_tangent.png){width=93%}

To recover the position of $P$ from the tangent, differentiate the squared hyperbola with $P$ fixed:

$$2T\frac{dT}{dm}=\frac{2(m-x_P)}{c^2}.$$

At tangency $T=t$ and $dT/dm=p$. Rearranging gives $m-x_P=c^2tp$. Read the dashed triangle in Figure 2 along the **straight line**, not the curved flank: $p=100\ \mathrm{ms}/200\ \mathrm{m}=0.5$ ms/m. Converting to seconds gives $p=0.0005$ s/m, so

$$x_P=m-c^2tp=600-1{,}000^2\times0.500\times0.0005=350\ \mathrm{m}.$$

The 250 m from the pick back to the apex is exactly the updip shift $R\sin\delta$ in Figure 1.

## 3. Where the boundary integral comes from

We know **when** to sample each trace. But how much should that sample contribute to the image? To find the weight, imagine a flat sheet of hydrophones at $z=0$. We want to reconstruct the acoustic pressure at a point $P$ below the sheet. We start with constant speed $c=v/2$ and a complete recording plane in three dimensions.

### 3.1 What does a hydrophone measure, and what is missing?

A hydrophone at $Q$ records pressure as a function of time, $d(Q,t)=u(Q,t)$. We can compare samples at two times on that trace, or compare neighbouring traces along the sheet. Neither comparison tells us directly how pressure changes **perpendicular to the sheet**.

Imagine a second hydrophone a short distance $h$ above the first. Subtract their readings at the **same instant** and divide by their separation. As the spacing shrinks, this gives the **normal derivative**:

$$\partial_n u(Q,t)=\lim_{h\to 0}\frac{u(Q+h\mathbf n,t)-u(Q,t)}{h}.$$

Here $\mathbf n$ points out of the region we want to image. That region is below the sheet, so its outward normal points **up**. Depth increases downwards, hence $\partial_n u=-\partial_z u$. This normal belongs to the recording plane, not the dipping bed in Figure 1.

![Two possible waves, one hydrophone trace. At the marked instant both give the same pressure at $Q$. Move a little above $Q$: one pressure increases while the other decreases.](../../../figures/term02_lec05/term02_lec05_pressure_and_normal.png){width=95%}

**Read Figure 3 from left to right.** An upward pulse reaches the upper hydrophone later; a downward pulse reaches it earlier. If both would give the trace $w(t)$ at $Q$, the two possible readings a distance $h$ above it are

$$u_{\rm up}(h,t)=w(t-h/c),\qquad u_{\rm down}(h,t)=w(t+h/c).$$

At $h=0$ even the entire time traces agree. Their spatial slopes, $-w'(t)/c$ and $+w'(t)/c$, have opposite signs. Pressure is measured in Pa, its time derivative in Pa/s and its normal derivative in Pa/m. Differentiating a hydrophone trace in time does **not** supply the missing spatial measurement.

#### Why do both quantities appear in the formula?

Work with one frequency at a time. Write $U$ for the pressure at that frequency. Introduce a second, **calculated** field $G$: the response of a unit point source placed at the target $P$. This is called a Green's function. It lets us ask how each patch of the recording plane connects to this particular target.

**Why start with a line?** The wave equation describes what happens throughout a volume, but our receivers are on its boundary. We need a way to turn a sum over the **inside** into a sum over the **boundary**. On a line the boundary is just two endpoints, so we can see exactly what survives.

Imagine drawing a straight vertical cut through a box of water. Hold $x$ and $y$ fixed and let $s$ measure distance down the cut, from the top face at $a$ to the bottom face at $b$. This is a spatial coordinate, not a raypath. We can make the same calculation along $x$ and $y$ because the wave equation adds the second derivatives in all three directions.

**From local slopes to endpoints.** For a moment, take any smooth profile $F(s)$. Its derivative $F'(s)$ tells us how fast the profile changes per unit distance. Over a short step $\Delta s$, the change is approximately $F'(s)\Delta s$. What happens if we add these changes along the whole line?

![Read downwards at $s=1$: the tangent slope in the upper plot is the height of the lower plot. Read across the lower plot: the signed areas give the rise and fall of the upper curve.](../../../figures/term02_lec05/term02_lec05_line_derivative.png){width=93%}

In Figure 4 the curve rises from 1 to 5, then falls to 4. Add the two changes: $(5-1)+(4-5)=4-1=3$. The intermediate value cancels.

The same cancellation works for any number of steps. As the steps shrink, the sum of slope times distance becomes the integral of the derivative. Only the endpoint values remain:

$$\int_a^b F'(s)\,ds=F(b)-F(a).$$

**Which derivative do we need for the wave equation?** We want to compare the spatial curvatures of the pressure $U$ and the calculated response $G$. In one direction the combination is $GU''-UG''$. We will see below why this subtraction singles out $P$. For now the question is: can we write it as a single derivative, like $F'$ in Figure 4?

Try $GU'$ first. Its derivative is $GU''+G'U'$. That extra product of slopes is inconvenient. Differentiating $UG'$ produces the **same** extra product, so subtracting removes it:

$$\frac{d}{ds}\underbrace{(GU'-UG')}_{F(s)}
=G'U'+GU''-U'G'-UG''=GU''-UG''.$$

Now apply the endpoint rule. The curve in Figure 4 was just an example; the rule works for this new $F$ too:

$$\int_a^b (GU''-UG'')\,ds=\big[GU'-UG'\big]_a^b.$$

At each end we need the **slope of the pressure** $U'$ multiplied by a known value $G$, and the **pressure itself** $U$ multiplied by a known slope $G'$. This is where the pair comes from.

**From endpoints to faces.** At the bottom of our vertical cut the outward direction is along increasing $s$, so $\partial_n U=+U'$. At the top it is the opposite, so $\partial_n U=-U'$. The same signs apply to $G$. Thus the minus sign in $F(b)-F(a)$ is already accounted for when we use the **outward** derivative at each end.

Place many vertical cuts side by side. Their endpoints cover the top and bottom faces. Repeat along the other two axes to cover the four side faces. When two boxes share a face, their outward normals point in opposite directions. The contributions cancel, just like the $+5$ and $-5$ in our example. Only the outside boundary remains.

**Why does the sum give $U(P)$?** Away from $P$ both fields satisfy the same wave equation. In one frequency slice the sum of the three spatial second derivatives, written $\nabla^2$, obeys

$$\nabla^2 U=-k^2U,\qquad \nabla^2G=-k^2G-\delta_P,\qquad k=\omega/c.$$

The extra $\delta_P$ represents a unit spike at $P$, not the dip angle of Section 1. In $G\nabla^2U-U\nabla^2G$ the two terms containing $k^2$ cancel. Only $U\delta_P$ remains. Summing this over the volume picks out $U(P)$, just as a unit spike in a sampled trace picks out one sample.

Imagine closing the recording plane with a huge hemisphere below it. For the source-free upgoing field and the matching backward Green's function, the hemisphere's contribution vanishes as its radius grows. Only the recording plane $A$ remains. Adding its patches $dA$ gives the **Kirchhoff boundary integral**:

$$U(P)=\int_A\left[
\underbrace{G\,\partial_n U}_{\text{needs the pressure slope}}
-\underbrace{U\,\partial_nG}_{\text{uses recorded pressure}}
\right]dA.$$

We can calculate $G$ and $\partial_nG$. We recorded $U$. The one quantity we did not record is $\partial_nU$. **Could we choose a different calculated field whose value is zero on the sheet?** Then the whole first term would vanish.

### 3.2 Why introduce a mirror source?

Place an imaginary source directly above the target, at the same distance from the recording plane, but with **opposite sign**. If $P=(x,y,z)$, the mirror is $P^*=(x,y,-z)$. It is outside our integration volume, so it introduces no additional spike inside. The volume sum still picks out just $U(P)$.

For a receiver $Q=(\xi,\eta,0)$, call the distances to the two sources $R_P$ and $R_*$. The opposite sign means we subtract their calculated responses:

$$G_D(Q)=G(R_P)-G(R_*).$$

![Move the observation point, not the sources. On the recording plane the two paths have equal length. A small upward move lengthens the path to $P$ and shortens the path to its mirror.](../../../figures/term02_lec05/term02_lec05_mirror_source.png){width=97%}

**On the plane: the values cancel.** Both distances equal $R$, so $G_D=G(R)-G(R)=0$ at every receiver. We have made the coefficient of the unknown slope zero. We have **not** set the measured pressure to zero or added a physical reflection to the data.

**Across the plane: the slopes add.** A function can be zero at a point and still have a slope there. For example, $h-(-h)=2h$ is zero at $h=0$ but its slope is two. Figure 5 shows the same idea with distances. The target is 300 m sideways and 400 m down, so both paths are 500 m. Move $Q$ upwards by 1 m. The path to $P$ grows by about 0.8 m; the path to $P^*$ shrinks by about 0.8 m.

To see where 0.8 comes from, let $L$ be the horizontal distance to the target and $h$ the upward displacement of $Q$. By Pythagoras,

$$R_P(h)=\sqrt{L^2+(z+h)^2},\qquad R_*(h)=\sqrt{L^2+(z-h)^2}.$$

Differentiate at $h=0$. With $\theta$ measured from the vertical, $z/R=\cos\theta$:

$$\frac{dR_P}{dh}=+\frac{z}{R},\qquad \frac{dR_*}{dh}=-\frac{z}{R}.$$

Here $R=\sqrt{L^2+z^2}$ and $L^2=(x-\xi)^2+(y-\eta)^2$. In Figure 5, $z/R=400/500=0.8$.

Now $G'(R)$ means the change of the calculated response per metre of **path length**. Multiply it by the change of each path per metre of **receiver motion**. The minus sign of the mirror turns the second negative slope into a positive contribution:

$$\partial_n G_D=G'(R)\frac{z}{R}-G'(R)\left(-\frac{z}{R}\right)
=2\cos\theta\,G'(R).$$

Put these two results back into the boundary integral. The first term disappears because $G_D=0$. In the second term use the recorded pressure spectrum $U(Q,\omega)=D(Q,\omega)$:

$$\boxed{U(P,\omega)=-2\int_A D(Q,\omega)\cos\theta\,G'(R)\,dA.}$$

This pressure-only form is the **Rayleigh integral**. The factor two comes from the two equal slope contributions, not from the two-way journey. The latter is already included in $c=v/2$.

**Check the sign.** What if we added a mirror of the *same* sign? The values would double and the slopes would cancel. We would keep only the term containing $\partial_n U$, exactly the measurement we lack.

**What made this possible?** We chose the upgoing field and assumed a flat, complete plane in a homogeneous medium. The mirror construction does not let us separate an arbitrary mixture of upgoing and downgoing waves from one pressure trace. Figure 3 shows why.

## 4. Differentiate once: two terms appear

The spatial derivative we still need is that of the **known** point response, not the measured pressure. For backward continuation in three dimensions use

$$G(R)=\frac{e^{i\omega R/c}}{4\pi R}.$$

The denominator describes spherical spreading. With the inverse Fourier convention $d(t)=\int D(\omega)e^{i\omega t}\,d\omega/(2\pi)$, multiplying by $e^{i\omega R/c}$ advances the trace: at time $t$ we read the later sample $d(t+R/c)$. This is how we undo the propagation delay.

Differentiate the spreading factor, then the exponential:

$$G'(R)=\frac{e^{i\omega R/c}}{4\pi}
\left[-\frac{1}{R^2}+\frac{i\omega}{cR}\right].$$

Substitute into the boxed integral. The $-2$ changes both signs. Transform back to time, remembering that $i\omega$ corresponds to $\partial_t$:

$$
u(P,t)=\frac{1}{2\pi}\int \cos\theta
\left[\frac{d(Q,t+R/c)}{R^2}
-\frac{\partial_t d(Q,t+R/c)}{cR}\right]dA.
$$

Setting $t=0$ gives the lecture's migration integral. For positive recording times we evaluate at **positive** $R/c$. Writing the forward, retarded kernel $d(t-R/c)$ instead would also change the derivative sign. Do not mix the two conventions.

Three checks catch most transcription errors:

1. Directly overhead $R=z$ and $\cos\theta=1$. An obliquity factor that vanishes there cannot be correct for this geometry.
2. Both terms have units of field per square metre. Multiplication by $dA$ restores field units.
3. For a sinusoid the ratio of far-field to near-field amplitudes is $|\omega|R/c=2\pi R/\lambda$, with $\lambda=c/f$. At many wavelengths it is reasonable to keep only the derivative term. This argument fails near the source and near zero frequency.

## 5. Why a line survey uses a half derivative

A true 2-D wave problem describes a structure invariant in the crossline direction. Taking a single row of a 3-D surface integral is **not** that problem. We must add contributions from all crossline positions, even though the recorded waveform does not depend on crossline position.

Here is the far-field calculation. Set $y=0$ and let $\rho=\sqrt{(x-\xi)^2+z^2}$ be the in-line range. Near the shortest crossline path,

$$R=\sqrt{\rho^2+\eta^2}\approx\rho+\frac{\eta^2}{2\rho}.$$

At high frequency the rapidly oscillating contributions far from $\eta=0$ mostly cancel. Keep the slowly varying weight at $R=\rho$, but retain the quadratic travel-time difference in the phase. The crossline part is now a standard Fresnel integral. For $\omega>0$,

$$\int_{-\infty}^{\infty} e^{i\omega\eta^2/(2c\rho)}\,d\eta
=e^{i\pi/4}\sqrt{\frac{2\pi c\rho}{\omega}}.$$

The important feature is $1/\sqrt{\omega}$: doubling frequency narrows the strip that adds coherently. Multiplying by the 3-D far-field factor gives

$$
\frac{-i\omega}{2\pi c\rho}\;e^{i\pi/4}\sqrt{\frac{2\pi c\rho}{\omega}}
=\frac{\sqrt{\omega}\,e^{-i\pi/4}}{\sqrt{2\pi c\rho}}.
$$

The unchanged factors are $z/\rho$, the time advance and the input spectrum. For negative frequencies take the conjugate branch. Our line filter therefore has response

$$H(\omega)=\sqrt{|\omega|}\,e^{-i\,\mathrm{sgn}(\omega)\pi/4}.$$

This is the backward-continuation **half derivative**: its square is $-i\omega$. At four times the frequency it doubles the amplitude, whereas a full derivative multiplies it by four. A 2-D line through a genuinely 3-D earth can also contain out-of-plane energy; changing the filter alone cannot relocate it correctly.

## 6. Why the two discrete implementations agree

Let the predicted time for image point $i$ and trace $j$ lie between samples $k$ and $k+1$, at fraction $a$ of a sample past $k$. The contribution to output $i$ is

$$W_{ij}\big[(1-a)q_j[k]+a q_j[k+1]\big].$$

For a concrete example let $a=0.25$, the two sample values be $4$ and $-2$, and the weight be $0.6$.

- **Gather:** interpolate first, $0.75(4)+0.25(-2)=2.5$. Multiply by $0.6$ to get $1.5$.
- **Spread:** the first sample contributes $0.6(0.75)(4)=1.8$. The second contributes $0.6(0.25)(-2)=-0.3$. Add them to get $1.5$.

Now include all traces and points. Write $b_{ijk}$ for the interpolation coefficient (zero for samples outside the interpolation window). Then

$$I_i=\sum_j\sum_k W_{ij}b_{ijk}q_j[k].$$

An output loop visits $i$ first. An input loop visits $(j,k)$ first and adds to every eligible $i$. They agree by distributivity, apart from rounding. An independently drawn thin ellipse with nearest-neighbour assignment need not match a gather with linear interpolation.

**A last distinction.** If the forward model is a matrix $L$ of weighted deposits, the matching reverse sum uses its transpose $L^T$ for real samples. Applied to synthetic data it gives $L^TL$ acting on the model. The response to one point has finite width and sidelobes, so $L^TL$ is not generally the identity. This is the same adjoint-versus-inverse distinction encountered in the Radon transform. Additional migration filters and weights must be specified before claiming an exact adjoint pair.

