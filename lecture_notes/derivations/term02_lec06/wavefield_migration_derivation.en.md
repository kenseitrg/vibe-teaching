# Wavefield migration: from a plane wave to a shot image

Companion to [Term 2 Lecture 06](../../en/term02_lec06_wavefield_migration_and_rtm.en.md). Steps 1–4 derive the post-stack operators. Step 5 returns to physical shots. Steps 6–7 give two ways to check the model using travel times.

**Keep two speeds separate.** In Steps 1–4 the wave travels once from an exploding reflector to the surface at $c=v/2$. In Steps 5–7 the source and receiver legs are separate, each at physical speed $v$. Depth increases downwards. Frequencies $\omega$ and wavenumbers $k$ use radians, not cycles.

## 1. Reduce a wave equation to a triangle

In a source-free constant-speed region the scalar equation in two dimensions is

$$u_{tt}=c^2(u_{xx}+u_{zz}).$$

Start with one sinusoid. Complex notation lets us carry amplitude and phase in one number; the physical wave is its real part:

$$u=Ae^{i(k_xx+k_zz+\omega t)}.$$

Every derivative brings down the corresponding multiplier. For example $u_t=i\omega u$, so $u_{tt}=-\omega^2u$. Similarly $u_{xx}=-k_x^2u$ and $u_{zz}=-k_z^2u$. Substitute and cancel the common nonzero component:

$$-\omega^2=-c^2(k_x^2+k_z^2),\qquad k_z^2=(\omega/c)^2-k_x^2.$$

### Which square root?

Hold $x$ and the phase constant. Then $k_z\,dz+\omega\,dt=0$, so a crest at that fixed $x$ moves with $dz/dt=-\omega/k_z$. For an upgoing component, depth decreases as time increases. With our **plus** sign on $\omega t$, choose $k_z>0$ when $\omega>0$. For a real trace, reversing both $k_x$ and $\omega$ conjugates the spectral coefficient. Choose the opposite $k_z$ for the negative-frequency partner:

$$k_z=\mathrm{sgn}(\omega)\sqrt{(\omega/c)^2-k_x^2}.$$

This statement is for propagating waves. When $|k_x|>|\omega|/c$ the square root is imaginary. The field then decays or grows exponentially with depth instead of oscillating. Attempting to reverse the decay can amplify noise severely. We omit this region in the simple reconstruction. At the grazing boundary $k_z=0$ the crest-speed argument above does not apply.

## 2. Stolt migration is a change of integration variable

Let $D(k_x,\omega)$ be the two-dimensional Fourier transform of the surface record. Use a negative sign in the forward transform, so the inverse is

$$d(x,t)=\frac{1}{(2\pi)^2}\iint D(k_x,\omega)e^{i(k_xx+\omega t)}\,dk_x\,d\omega.$$

At depth $z$ each propagating sinusoid has one additional phase $k_z z$. Set $t=0$ to form the image:

$$I(x,z)=\frac{1}{(2\pi)^2}\iint D(k_x,\omega)e^{i(k_xx+k_zz)}\,dk_x\,d\omega.$$

The exponential already looks like an inverse spatial Fourier transform, but the last integration variable is still $\omega$. Keep $k_x$ fixed and solve Step 1 for $\omega$. On the positive branch,

$$\omega(k_z)=c\sqrt{k_x^2+k_z^2},\qquad
\frac{d\omega}{dk_z}=\frac{c k_z}{\sqrt{k_x^2+k_z^2}}.$$

The negative branch uses $\omega=-c\sqrt{k_x^2+k_z^2}$ with $k_z<0$. The derivative is again positive. The factor that converts an interval $dk_z$ into its corresponding interval $d\omega$ is therefore

$$J=\frac{c|k_z|}{\sqrt{k_x^2+k_z^2}}.$$

This is the **Jacobian**. Each new bin represents an interval of the original spectrum. A bin that covers only half as much frequency should not carry the same integration weight. After substitution the spectrum to inverse transform is

$$\boxed{\widehat I(k_x,k_z)=J\,D\big(k_x,\omega(k_x,k_z)\big).}$$

This scaling follows from the stated continuous transforms and the image $u(x,z,0)$. FFT sample intervals, a different image coordinate or an additional amplitude correction can change the overall scaling. The isolated origin needs a convention; seismic data commonly have their mean removed.

### Two numerical checks

1. At $k_x=0$ we have $\omega=c k_z$ and $J=c$ away from the origin. A horizontally uniform event at time $t_0$ maps to $z=ct_0$. With $t_0=0.4$ s and $c=1{,}000$ m/s we get 400 m, not 800 m.
2. In cycles/m, $K_x=0.03$, $K_z=0.04$ give $f=c\sqrt{K_x^2+K_z^2}=50$ Hz. The local derivative is $800$ m/s, so a small output interval of $0.001$ cycles/m spans about $0.8$ Hz. At $K_z=0.03$ the target frequency is about 42.43 Hz. With input samples at 40 and 50 Hz the linear interpolation weights are 0.757 and 0.243. Apply them to complex coefficients before the Jacobian.

## 3. Use the same triangle to take one depth step

For one Fourier component the ratio of the fields at two levels is

$$\frac{e^{ik_z(z+\Delta z)}}{e^{ik_z z}}=e^{ik_z\Delta z}.$$

All other factors cancel. For a layered $c(z)$ approximate each thin layer by a constant $c_j$. In the one-way approximation, ignoring interface reflections and transmission-amplitude changes,

$$U_N(k_x,\omega)=D(k_x,\omega)\prod_{j=1}^N e^{ik_{z,j}\Delta z_j}
=D(k_x,\omega)e^{i\sum_j k_{z,j}\Delta z_j}.$$

The horizontal wavenumber stays fixed in horizontally invariant layers, while the vertical wavenumber changes. In constant speed the sum reduces to $k_z z$. Thus continuous phase-shift and Stolt migration evaluate the **same image integral** in that limit. One evaluates it at successive $z$ values; the other changes variables first. Numerical interpolation, sampling and tapers can produce small differences.

### The time-zero row

Once the spectrum at a depth is known, set $t=0$ in the inverse transform. Since $e^{i\omega 0}=1$, we can sum the temporal frequencies and then inverse transform in $k_x$:

$$I(x,z)=\frac{1}{2\pi}\int e^{ik_xx}
\left[\frac{1}{2\pi}\int U(k_x,z,\omega)\,d\omega\right]dk_x.$$

This explains why time-zero extraction need not involve computing an entire movie. We must still retain the frequency-dependent field for the next depth step.

### Separate bulk advance and focusing

Write $k_z=\omega/c+(k_z-\omega/c)$. The operator factors into

$$e^{ik_z\Delta z}=e^{i\omega\Delta z/c}\;e^{i(k_z-\omega/c)\Delta z}.$$

Multiplication by $e^{i\omega a}$ produces $d(t+a)$: a pulse initially at $t_0$ appears at $t_0-a$. Thus the first factor advances all traces by $\Delta z/c$. The second depends on horizontal wavenumber. It equals one at $k_x=0$ and changes the relative phases of dipping components.

Some algorithms remove the time advance during continuation. After accumulating the vertical time $\tau=\sum_j\Delta z_j/c_j$, the full field is the focusing-only field evaluated at $t+\tau$. Hence full continuation at $t=0$ and focusing-only continuation at $t=\tau$ give the same row. This is the origin of the **diagonal** imaging rule in a time-stepping display.

## 4. How a one-way approximation becomes a finite-difference equation

For $\omega>0$, set $a=(c k_x/\omega)^2$. If the plane wave travels at angle $\theta$ to the vertical, $a=\sin^2\theta$. The square root is

$$k_z=\frac{\omega}{c}\sqrt{1-a}.$$

To obtain the first approximation, square $1-a/2$. The result is $1-a+a^2/4$, so it agrees with $1-a$ to first order. Dropping terms of order $a^2$ and higher gives

$$k_z\approx\frac{\omega}{c}-\frac{c k_x^2}{2\omega}.$$

For a $15^\circ$ wave the exact normalized factor $\cos\theta$ is 0.966 and the approximation is 0.967. For $60^\circ$ they are 0.500 and 0.625. The name *15-degree approximation* describes its intended range, not a sharp cutoff. A small phase error per step can accumulate with depth.

### From wavenumbers to neighbours

Let $B$ be the focusing-only spectrum after removal of the bulk advance. Differentiating its phase with respect to depth gives

$$\partial_z B=i(k_z-\omega/c)B\approx-\frac{i c k_x^2}{2\omega}B.$$

Multiply by $i\omega$. The left side becomes the transform of $\partial_t\partial_z b$ and $k_x^2B$ is the transform of $-\partial_x^2 b$. Hence, for this homogeneous derivation,

$$\boxed{\partial_t\partial_z b=-\frac{c}{2}\partial_x^2 b.}$$

At a fixed nonzero temporal frequency write $B_j^n$ for the field after transforming back to horizontal position, at trace $j$ and depth step $n$. Approximate horizontal curvature by

$$D_{xx}B_j^n=\frac{B_{j-1}^n-2B_j^n+B_{j+1}^n}{(\Delta x)^2}.$$

For example, the three values $1,2,1$ at 10 m spacing give $-2/100=-0.02$ amplitude units per square metre. Averaging this curvature at the old and new levels gives a centred step:

$$i\omega\frac{B_j^{n+1}-B_j^n}{\Delta z}
=-\frac{c}{4}\left(D_{xx}B_j^{n+1}+D_{xx}B_j^n\right).$$

The unknowns on the new level are neighbours, so the equations must be solved together. This illustrates why a finite-difference method needs boundary conditions as well as a grid. Practical variable-velocity schemes can use local coefficients, but removing a spatially varying time advance also changes horizontal derivatives. A naive substitution into the homogeneous focusing-only equation is not an exact variable-velocity solver.

## 5. What changes in two-way time stepping?

Switch to the physical wave speed $v$. Instead of solving a square root for one vertical direction, keep $u_{tt}=v^2(u_{xx}+u_{zz})$ away from sources. Approximate the second time derivative at time index $n$ by the centred difference and solve for the next field:

$$u^{n+1}=2u^n-u^{n-1}+v^2\Delta t^2(D_{xx}+D_{zz})u^n.$$

Here each $u^n$ is an **entire spatial grid**. Swapping $n+1$ and $n-1$ gives the corresponding reverse step in this lossless example. Source forcing, receiver injection and absorbing boundaries require their own treatment. For equal spatial increments $h$ in 2-D, this simple second-order stencil requires $v_{\max}\Delta t/h\le1/\sqrt{2}$ for stability; avoiding dispersion is an additional requirement. Other stencils have different limits.

With $h=5$ m and $v_{\max}=3{,}000$ m/s the stability limit is about 1.18 ms. A 2 ms **recording** interval therefore does not imply a safe 2 ms **simulation** step. The ability to follow a turning path comes from retaining the two-way equation, not merely from choosing finite differences.

## 6. Why zero-lag correlation tests a two-leg travel time

For one path, write the pulse reaching a candidate point from the shot as $u_s(P,t)=A_s w(t-T_s)$. If a pulse was recorded at $t_d$, reconstruction from a receiver puts its centre at $t_d-T_r$. For this timing argument assume the same real pulse shape on reconstruction:

$$u_r(P,t)=A_r w\big(t-(t_d-T_r)\big).$$

Multiply and integrate. Set $q=t-T_s$ and $\Delta=t_d-(T_s+T_r)$:

$$I(P)=A_sA_r\int w(q)w(q-\Delta)\,dq=A_sA_r\phi_{ww}(\Delta).$$

The autocorrelation of a finite pulse has its largest magnitude at zero lag. The travel-time match is therefore $T_s+T_r=t_d$. For $T_s=200$ ms, $T_r=250$ ms and $t_d=450$ ms the mismatch is zero. At a neighbouring point the sum may be 470 ms, and the product samples the pulse autocorrelation 20 ms away from its peak. Bandwidth determines how precisely this test separates nearby points.

Now suppose each field has two branches. The product is

$$(s_1+s_2)(r_1+r_2)=s_1r_1+s_1r_2+s_2r_1+s_2r_2.$$

Even if only one pair describes the desired primary, **all four products** enter the sum. Unwanted pairs that overlap coherently do not disappear by averaging. This is the mathematical reason for the correlation artifacts in Robein's sequence.

## 7. A velocity check independent of the wavefield calculation

Take a flat reflector at true depth $z_*$ in constant speed $v$. The source and receiver are each a horizontal distance $h=X/2$ from the midpoint. The true two-way time satisfies

$$\left(\frac{vt}{2}\right)^2=z_*^2+h^2.$$

The migration uses a trial speed $v_m$ and the **same measured time** to infer $z_m$:

$$z_m^2=\left(\frac{v_m t}{2}\right)^2-h^2.$$

Eliminate $t$, and set $\gamma=v_m/v$:

$$\boxed{z_m^2=\gamma^2 z_*^2+(\gamma^2-1)h^2.}$$

The first term is the square of the migrated zero-offset depth. The second controls residual moveout. It vanishes when $\gamma=1$, is negative for a slow model, and positive for a fast model.

| Trial speed (m/s) | Depth at full offset 0 m | Depth at full offset 600 m |
|---|---|---|
| 1,800 | 360 m | 335.4 m |
| 2,000 | 400 m | 400.0 m |
| 2,200 | 440 m | 461.0 m |

**Reverse the calculation.** Suppose a gather gives 360 m at zero offset and about 335.4 m at 600 m. The half-offset is 300 m. Then

$$\gamma^2=1+\frac{335.4^2-360^2}{300^2}\approx0.81.$$

The trial velocity is about 90% of the true velocity. In this example we recover $1{,}800/0.9=2{,}000$ m/s. In a layered or laterally variable earth the residual integrates errors along many paths. It is not a direct measurement of the interval velocity at the reflector. That is why the production workflow updates a model using many picks and remigrates the data.

