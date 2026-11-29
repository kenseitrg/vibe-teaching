# Derivation: SRME from the Feedback Equation

This document derives the surface-related multiple elimination (SRME)
relations step by step: the feedback model, the implicit equation, the
series (explicit) solution, the iterative scheme, the surface operator,
and the 2D matrix formulation. It is the mathematical companion to Term 2
Lecture 04 (Sections 3.1–3.4).

> **Prerequisites.** Convolution, the convolution theorem, geometric
> series, and — for the 2D part — matrix multiplication. No wave
> equation is needed; the whole derivation is signal bookkeeping on one
> honest physical assumption.

---

## 1. The physical starting point

Write $x_0(t)$ for the **subsurface impulse response without free-surface
reflections** (no mirror at $z=0$). It contains only primaries in our
simplified example. In a real earth it can include internal multiples:
those paths do not bounce at the free surface, so SRME leaves them in. The free surface has reflection coefficient
$r_0 \approx -1$ (a pressure-release boundary: nearly perfect mirror).

**One honest assumption**: a wave that reaches the surface reflects
back down with coefficient $r_0$; whatever happens below the surface
is described by the same linear response $x_0$ every time. The earth
is a linear, time-invariant system; the surface is its feedback loop.

### 1.1 Building the multiple family order by order

- **Primaries** (order 0): the recorded response without any surface
  bounce: $x_0(t)$.
- **Order 1**: a primary comes up, reflects down ($\times r_0$),
  propagates through the subsurface *again* — that second round trip is
  exactly $x_0(t)$ as the operator. In the time domain, "propagate the
  response again" = convolve with $x_0$:

$$
m_1(t) \;=\; r_0\, x_0(t) * x_0(t) \;=\; -\,x_0 * x_0 .
$$

- **Order 2**: another loop — convolve once more:

$$
m_2(t) \;=\; r_0^2\, x_0 * x_0 * x_0 \;=\; +\,x_0 * x_0 * x_0 ,
$$

and in general $m_n = r_0^{\,n}\, x_0^{*(n+1)}$ ($n$-fold convolution of
$x_0$ with itself, $n+1$ factors). The **total recorded response** is

$$
x(t) \;=\; \sum_{n=0}^{\infty} m_n(t)
\;=\; x_0 \;-\; x_0*x_0 \;+\; x_0*x_0*x_0 \;-\;\dots
$$

Check the signs: each surface bounce contributes one factor
$r_0 = -1$, so the orders alternate $+,-,+,\dots$

---

## 2. The feedback (implicit) equation

The infinite sum has a closed form. Factor the series:

$$
x \;=\; x_0 \;-\; x_0 * \underbrace{(x_0 - x_0*x_0 + \dots)}_{=\;x}
\;=\; x_0 \;-\; x_0 * x .
$$

$$
\boxed{\; x(t) \;=\; x_0(t) \;-\; x_0(t)*x(t) \;}
$$

Read this as a feedback loop: convolve the output $x$ with the subsurface
response $x_0$, multiply by the surface coefficient $r_0 = -1$, and add
the result to the input $x_0$. (In the frequency domain it is simply
$X = X_0 - X_0 X = X_0(1 - X)$.)

### 2.1 Solving for the primaries — three equivalent ways

**(a) Implicit form.** Rearranging:

$$
x_0(t) \;=\; x(t) + x_0(t)*x(t) .
$$

The primaries are the data minus their *own* multiple prediction —
still implicit ($x_0$ on both sides).

**(b) Explicit series.** Solve the algebra in the frequency domain:
$X_0 = X/(1-X)$, and expand with the geometric series
$\frac{1}{1-a} = 1 + a + a^2 + \dots$ (converges for $|X(f)| < 1$,
i.e. reflectivity weak enough — see §4):

$$
\boxed{\;
x_0(t) \;=\; x(t) \;+\; x(t)*x(t) \;+\; x(t)*x(t)*x(t) \;+\;\dots
\;}
$$

**Multiple removal by auto-convolution and summation of the input.**
The first correction $x*x$ cancels the first-order surface multiple when added to $x$. Because $x$ already contains multiples, this correction also contributes at higher orders; the following terms correct their weights.

**Try one arrival.** In the impulse example a primary of amplitude $+0.30$
arrives at 0.36 s. The first surface repeat arrives at $0.36+0.36=0.72$ s
with amplitude $-0.30^2=-0.09$. At that time the primary convolved with
itself contributes $+0.09$ to $x*x$. So *adding* the correction cancels
the negative repeat. It does not cancel every later repeat in one pass.

**(c) Iterative (fixed-point) scheme.** Use the implicit form as an
update rule — start with the data as the first guess:

$$
\boxed{\;
p_0^{(0)} = p, \qquad
p_0^{(i+1)} \;=\; p \;-\; a * p_0^{(i)} * p
\;}
$$

($a$ is the surface operator, §3; with $a = -\delta(t)$ this is the pure
impulse-response version.) Each iteration removes one more multiple
order to leading accuracy:

- iteration 1 subtracts $a*p*p$, the first multiple estimate;
- iteration 2 subtracts the prediction computed from the *cleaned*
  estimate, correcting the next order;
- With the exact surface operator and $|X(f)| < 1$, the estimate
  converges geometrically to the primary response. The lecture figure
  uses a stabilized operator (see §6).

Why the iteration is preferred in practice: it never forms the higher
auto-convolutions explicitly (which grow long and expensive), and it
pairs naturally with adaptive subtraction at each pass.

---

## 3. The wavelet and the surface operator

Real sources are not impulses: the primary response is convolved with
the source signature $s(t)$ (and the receiver response; absorb
everything into one wavelet). Then

$$
p_0(t) = x_0(t)*s(t), \qquad p(t) = x(t)*s(t),
$$

and the naive feedback would read $p \overset{?}{=} p_0 - p_0*p$ —
which is dimensionally wrong: $p_0*p$ carries *two* wavelets
(spectrum $\propto S^2$), while a multiple in $p$ carries one
($\propto S$). The correct loop must divide one wavelet out at each
convolution. Define the **surface operator**

$$
\boxed{\; a(t) \;=\; -\,[s(t)]^{-1} \;}
\qquad\text{(an inverse-source filter, } A(f) = -1/S(f) \text{)}
$$

and the feedback becomes

$$
p(t) \;=\; p_0(t) \;+\; a(t) * p_0(t) * p(t) ,
$$

giving the practical iterative scheme (the one implemented in the
lecture figures):

$$
p_0^{(i+1)} \;=\; p \;-\; a * p_0^{(i)} * p .
$$

**Practical notes.**

1. $1/S(f)$ must be stabilized (the wavelet spectrum vanishes at low
   and high frequencies): use $A(f) = -\overline{S(f)} /
   (|S(f)|^2 + \varepsilon)$ with $\varepsilon$ a small fraction of
   $\max|S|^2$, plus a band taper — outside the usable band the
   operator must vanish or the iteration amplifies noise and diverges.
2. $s(t)$ is never perfectly known, and directivity/3D effects are not
   in $a$ at all — hence adaptive subtraction as the final step.
3. Sign bookkeeping: $a$ already contains the surface reflection
   coefficient ($r_0 = -1$); do not multiply it in twice.

---

## 4. When does the series converge?

In the frequency domain the series solution is geometric:
$X_0 = X(1 + X + X^2 + \dots)$. At each frequency this converges if and
only if $|X|<1$. Using $X=X_0/(1+X_0)$, the test is

$$
|X_0|^2 < |1+X_0|^2 = 1 + 2\operatorname{Re}(X_0) + |X_0|^2,
\qquad\text{or}\qquad \operatorname{Re}(X_0)>-1/2.
$$

Do not confuse this **inverse** series with the **forward** series in §1,
whose ratio is $-X_0$. If $X_0=-0.6$ at one frequency, forward reverberations
decay there, yet $X=-0.6/0.4=-1.5$ and the inverse series grows. For our
impulse train, $|X_0|\le\sum_k |R_k|=0.47$, so the inverse test passes at
every frequency. This bound is sufficient, not necessary. It does not predict
how many passes field data need. With a stabilized wavelet operator the
iteration ratio is $-AP$, not necessarily $X$.

---

## 5. The 2D formulation

### 5.1 From scalar to matrix

In 2D, the recorded data are a function of source and receiver:
$P(x_r, x_s, t)$ — and "convolve the response with itself" becomes
"convolve a shot-gather trace with a receiver-gather trace, integrated
over the surface". Justification by ray bookkeeping (the lecture's
Figure 7):

- take a surface multiple recorded at $(x_s \to x_r)$ with downward
  reflection point $x_k$;
- **leg 1**: $x_s \to$ subsurface $\to x_k$ — this is a trace of the
  *shot gather* of $x_s$: $P(x_k, x_s)$;
- **leg 2**: $x_k \to$ subsurface $\to x_r$ — a trace of the
  *receiver gather* of $x_r$, i.e. a "shot" at $x_k$: $P(x_r, x_k)$;
- the multiple's travel time is the sum of the legs' times; its
  amplitude the product of the legs' amplitudes (and $r_0$) — time
  convolution again, this time trace-to-trace.

We do not know $x_k$, so we sum over all surface points. With recorded
data on **both** legs this is the *first-pass prediction*, not the exact
multiple field:

$$
\boxed{\;
M(x_r, x_s; f) \;=\; A(f) \int P(x_r, x_k; f)\, P(x_k, x_s; f)\;dx_k
\;}
$$

Discretizing the surface ($N$ points, spacing $\Delta x$) and
collecting the data per frequency slice into the **data matrix**
$\mathbf{P}(f) = [P(x_r, x_s; f)]$ (receivers as rows, shots as
columns):

$$
\mathbf{M}(f) \;=\; A(f)\,\Delta x\; \mathbf{P}(f)\,\mathbf{P}(f) ,
$$

a matrix product per frequency — this *is* the multidimensional
convolution. On this common, uniformly spaced source/receiver grid define
$B=A\,\Delta x$. The exact feedback relation uses the surface-free response
on one leg, not the recorded data on both:

$$
\mathbf{P} \;=\; \mathbf{P}_0 \;+\; B\,\mathbf{P}_0\,\mathbf{P}
\qquad\Longrightarrow\qquad
\mathbf{P}_0 \;=\; \mathbf{P} - B\,\mathbf{P}_0\,\mathbf{P} ,
$$

solved by the same iteration $\mathbf{P}_0^{(i+1)} =
\mathbf{P} - B\,\mathbf{P}_0^{(i)}\mathbf{P}$.

### 5.2 The multiple contribution gather

For one target trace, the integrand $A\,P(x_r, x_k) P(x_k, x_s)$ as a
function of $x_k$, transformed back to time, is the **multiple contribution
gather (MCG)**: one trace per candidate bounce point. In the flat water-bottom
example the apex marks the specular bounce: neighboring contributions arrive
at nearly the same time and reinforce one another. A near-offset gap removes
columns near the source **or** receiver, wherever either leg is missing.
If those columns contain the apex, the predicted pulse can be weak even on
a recorded target trace (companion lecture, Figure 9).

### 5.3 What the discretization hides

The integral $\int dx_k$ assumes the surface is densely and
completely sampled: **missing data are missing prediction**. The
dimensional prefactor $\Delta x$ (and, in rigorous treatments, the
geometrical-spreading/obliquity weights of the representation theorem)
is absorbed in practice into the surface operator $A$ and the adaptive
subtraction — which is why the teaching engine of the lecture figures
calibrates the coupling constant and still recovers the multiples.

### 5.4 3D and beyond

In 3D the integral runs over the 2D surface: $M(x_r, x_s) =
A \iint P(x_r, x_k) P(x_k, x_s)\, dx_k dy_k$ — the data become one full
matrix per frequency. Each row identifies a receiver by two horizontal
coordinates; each column likewise identifies a shot. Prediction now requires
adequate crossline as well as inline sampling. This is why 3D SRME drove the
industry to wide-azimuth acquisition, shot interpolation and 5D
regularization. Internal multiples require removing the "surface"
assumption entirely — extension methods (IME, Marchenko) exist but are
beyond this course.

---

## 6. Worked example (the lecture figure, quantified)

![Read each row from left to right: subtract the new prediction from the same recorded trace.](../../../figures/term02_lec04/term02_lec04_srme_iterations.png)

The figure shows the first two passes
of §3 on a four-reflector model ($R = 0.30, 0.08, 0.05, 0.04$;
$\sum|R| = 0.47 < \tfrac12$). It uses a 26 Hz wavelet and $A(f)$
stabilized at $\varepsilon = 10^{-3}\max|S|^2$ with a band taper at
$10\%\,|S|_{\max}$. Each pass updates the prediction, but subtracts it
from the same recorded trace.

The relative error is $\|p_0^{(i)} - p_0\|_2 / \|p_0\|_2$, from the
input ($i=0$) through pass 5:
$36.4\% \to 14.2\% \to 5.6\% \to 1.9\% \to 0.9\% \to 0.9\%$.
The error levels off because the stabilized operator is not an exact
inverse. The true primary trace is used only to measure the error,
not to produce the prediction.

---

## References

- Verschuur, D. J. (2006). *Seismic Multiple Removal Techniques: Past,
  Present and Future*, EET Chapter 5. `wiki/sources/verschuur_2006_eet05_principles_srme.md`
- Berkhout, A. J. & Verschuur, D. J. (1997). Estimation of multiple
  scattering by iterative inversion, Part I. *Geophysics* 62(5).
- Verschuur, D. J., Berkhout, A. J. & Wapenaar, C. P. A. (1992).
  Adaptive surface-related multiple elimination. *Geophysics* 57(9).
- Companion lecture notes: Term 2 Lecture 04, Sections 3.1–3.4.
