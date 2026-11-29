# Derivation: From Least-Squares to High-Resolution Radon

This document derives the least-squares parabolic Radon transform used for
multiple attenuation, and then the high-resolution (sparse) version. It is the
mathematical companion to Term 2 Lecture 03 (Sections 4.3–4.4); the lecture
keeps the intuition, this document keeps the algebra.

> **Prerequisites.** Complex exponentials, matrix multiplication, and the
> normal equations of least squares (Term 1 Lecture 06 derived the same
> structure for the Wiener filter). No calculus beyond partial derivatives.

---

## 1. Why parabolas, and why frequency by frequency

Look at one multiple from the worked example. After NMO it arrives 24 ms
later at 2000 m than at zero offset, but only 6 ms later at 1000 m.
Halving the offset quarters the delay. A parabola describes that pattern:

$$
t(x) \;\approx\; t_0 + q\,x^2 ,
$$

Here $t_0$ is the zero-offset arrival time. The curvature $q$ has units of
s/m$^2$; the figure labels each curvature by its **delay at maximum offset**,
$q x_{\max}^2$, in ms. These are not the same quantity. For hyperbolic
moveout corrected with a slightly different velocity, the parabola is a
short-offset approximation, not a law at all offsets.

Write the gather in the temporal frequency domain, trace by trace:
$d(x, f)$. An impulse of amplitude $a$ following this parabola has the
spectrum

$$
d(x, f) \;=\; a\, e^{-i 2\pi f (t_0 + q x^2)} .
$$

**Key observation:** at a *fixed frequency* $f$, the offset dependence
$e^{-i 2\pi f q x^2}$ does not involve $t_0$ or time in any way. So for each
frequency we can treat the gather as a vector over offset
($\mathbf{d} \in \mathbb{C}^{N_x}$) and the Radon panel slice as a vector over
curvature ($\mathbf{m} \in \mathbb{C}^{N_q}$), linked by a matrix that depends
only on $f$ and the geometry. The 2-D transform factorizes into $N_f$
independent small matrix problems — this is the entire computational
attraction of the parabolic form. (For the *hyperbolic* Radon transform the
shift $x^2/v^2$ sits inside a square root together with $t_0^2$; no such
factorization exists.)

---

## 2. Adjoint and inverse

One column of the modeling matrix predicts what **one candidate curvature**
looks like across all offsets. Its entries shift the phase by the delay for
each trace; the model coefficient supplies amplitude and intercept-time phase
(and the wavelet spectrum for a band-limited event). At frequency $f$:

$$
L_{ji}(f) \;=\; e^{-i 2\pi f q_i x_j^2}, \qquad
\hat{\mathbf{d}} \;=\; \mathbf{L} \mathbf{m}.
$$

$\mathbf{L}$ maps a Radon slice to a data slice (model → data);
its conjugate transpose $\mathbf{L}^{\mathsf H}$ maps data to model
(data → model). The **adjoint Radon transform** ("stack along parabolas") is

$$
\mathbf{m}_\text{adj} \;=\; \mathbf{L}^{\mathsf H}\, \mathbf{d}.
$$

### 2.1 Why the adjoint is not an inverse

The adjoint recovers the model exactly only if
$\mathbf{L}^{\mathsf H}\mathbf{L} = \mathbf{I}$. In reality:

- different curvatures $q_i, q_j$ produce nearly parallel phase functions
  over a finite aperture, so columns of $\mathbf{L}$ are far from
  orthogonal — the Gram matrix $\mathbf{G} = \mathbf{L}^{\mathsf H}
  \mathbf{L}$ has strong off-diagonal entries;
- the number of curvatures is typically larger than the number of offsets
  ($N_q > N_x$), so $\mathbf{G}$ is rank-deficient.

Consequences: energy smears along the $q$ axis in the panel, and the round
trip $\mathbf{L} \mathbf{L}^{\mathsf H}$ does not reproduce the
input.

### 2.2 The least-squares inverse

Keep the forward model $\mathbf L$ fixed. To go the other way, estimate a model that trades off data fit against model size:

$$
\mathbf{m}_\text{ls} \;=\; \arg\min_{\mathbf{m}} \left\| \mathbf{d} -
\mathbf{L}\mathbf{m} \right\|_2^2 + \lambda^2\|\mathbf m\|_2^2 .
$$

Setting the gradient to zero (identical algebra to the Wiener normal
equations, with $\mathbf{L}$ playing the role of the wavelet
matrix):

$$
\boxed{\;
\left(\mathbf{L}^{\mathsf H}\mathbf{L} + \lambda^2 \mathbf{I}\right)
\mathbf{m}_\text{ls} \;=\; \mathbf{L}^{\mathsf H}\,\mathbf{d}
\;}
$$

The stabilization $\lambda^2 \mathbf{I}$ prevents division by tiny eigenvalues.
For a noise-free model component with Gram eigenvalue $g$, reconstruction
retains the fraction $g/(g+\lambda^2)$. Thus poorly distinguished patterns
(small $g$) are attenuated most. Truncation is a different remedy: it discards
components below a cutoff instead of shrinking them gradually.

**Sanity checks.**

1. If $\mathbf{G}$ were exactly $\mathbf{I}$ (perfectly orthogonal
   parabolas), the undamped LS solution would equal the adjoint. The adjoint is what the LS solution *degenerates to* in the ideal
   case.
2. Reconstruction: $\hat{\mathbf{d}} = \mathbf{L}
   \mathbf{m}_\text{ls}$ need not fit $\mathbf{d}$ exactly. Measure its residual rather than assuming
   a percentage; the size of the adjoint round trip also depends on the stack normalization.
3. The price: a real event can share energy across neighboring curvatures
   that fit almost equally well. A sparse penalty can reduce these tails.

---

## 3. High-resolution Radon: changing the prior

When several models fit equally well, damped LS prefers the one with the
smallest total squared amplitude. But when we expect just a few events, we may
prefer a panel with a few strong bins. One way to express that preference is
the **Cauchy penalty** (a penalty, not a norm):

$$
J(\mathbf{m}) \;=\; \left\| \mathbf{d} - \mathbf{L}\mathbf{m}
\right\|_2^2 \;+\; \lambda \sum_{i} \ln\!\left(1 + \frac{|m_i|^2}{\sigma^2}\right).
$$

### 3.1 Why Cauchy

Compare penalties per coefficient:

- **L2** ($\lambda |m_i|^2$): doubling a coefficient quadruples its penalty —
  big coefficients are expensive. The optimizer prefers many small ones.
- **L1** ($\lambda |m_i|$): penalty grows linearly — splitting one positive amplitude among positive bins
  leaves its L1 cost unchanged. Unlike L2, L1 gives no reward for that split;
  its sharp corner at zero can yield exactly zero coefficients.
- **Cauchy** ($\lambda \ln(1 + |m_i|^2/\sigma^2)$): grows like L2 for
  $|m_i| \ll \sigma$ (small coefficients are strongly discouraged) but like
  $\ln|m_i|$ for $|m_i| \gg \sigma$ (adding amplitude costs progressively less). This smooth penalty is
  **nonconvex**: the result can depend on the starting model. $\sigma$ sets
  the crossover, not a hard threshold separating noise from events.

### 3.2 The normal equations become iterative

$J$ is non-quadratic in $\mathbf{m}$, so we cannot solve it in one linear
step. Set the gradient to zero:

$$
\mathbf{L}^{\mathsf H}\left(\mathbf{L}\mathbf{m} - \mathbf{d}\right)
+ \lambda\, \mathbf{Q}(\mathbf{m})\, \mathbf{m} \;=\; 0,
\qquad
Q_{ii}(\mathbf{m}) \;=\; \frac{1/\sigma^2}{1 + |m_i|^2/\sigma^2}
\;=\; \frac{1}{\sigma^2 + |m_i|^2},
$$

where $\mathbf{Q}$ is a *diagonal* matrix of weights that depend on the
current model. To obtain a linear update, freeze those weights at the
current estimate and solve for the next one:

$$
\boxed{\;
\left(\mathbf{L}^{\mathsf H}\mathbf{L} +
\lambda\,\mathbf{Q}(\mathbf{m}^{(k)})\right) \mathbf{m}^{(k+1)}
\;=\; \mathbf{L}^{\mathsf H}\,\mathbf{d}
\;}
$$

This is **iteratively re-weighted least squares (IRLS)**: at iteration $k$,
solve a *linear* stabilized system whose damping is diagonal and
model-dependent:

- coefficients that are currently **large** get $Q_{ii} \rightarrow 0$: almost
  no additional damping — they survive and grow;
- coefficients that are currently **small** get $Q_{ii} \rightarrow
  1/\sigma^2$: strong damping — they are crushed toward zero.

Each iteration is the same cost as one LS solve. Start from
$\mathbf{m}^{(0)} = \mathbf{m}_\text{ls}$ and monitor changes in the fit and the panel. In
practice $\lambda$ may be *decreased* across iterations (continuation):
start with a stronger penalty, then give the data fit more influence.
At zero penalty there is no sparsity preference at all. Beware, though: as $\lambda \to 0$ the redundant
curvature grid re-opens near-null directions of $\mathbf{G}$ and the solve
can blow up. The lecture figure holds the damping scale and $\sigma$ fixed
across iterations, so changes between the displayed iterates come from
reweighting alone. It also pools energy across frequencies to assign the
same weight to a curvature in every frequency slice (see Section 4).

### 3.3 What is gained, what is paid

- **Gained:** when the available offsets and frequencies can distinguish the events,
  a more compact panel can reduce multiple energy leaking into the keep-zone.
  If two curvatures predict identical samples, sparsity alone cannot tell which is real.
- **Paid:** multiple solves cost more than one damped LS solve, and the
  sparsity scale $\sigma$ and damping need tuning. The pre-mute data fit
  can improve or worsen relative to damped LS: strong bins receive less
  damping, but a sparse model can miss energy when the data do not match
  the operator. Check both the pre-mute fit and the post-mute gather.

### 3.4 Connection forward

Ask **what gets reweighted**. Here it is a *model coefficient*: can a few
curvatures explain the gather? In robust adaptive subtraction (Lecture 04)
it is a *data residual*: should one large mismatch dominate the filter fit?
Both can use repeated weighted solves, but they solve different problems.

---

## 4. Worked numerical example (the lecture figure, quantified)

![Follow the first multiple across the three solutions: a tighter curvature estimate leaves less energy inside the mute.](../../../figures/term02_lec03/term02_lec03_highres_radon.png)

The example uses a noise-free synthetic gather:

- 101 offsets (0–2000 m, $\Delta x = 20$ m), 21 curvature bins spanning
  $-40$ to $+120$ ms of far-offset moveout, and a 20 Hz Ricker wavelet
  restricted to 10–60 Hz. All five events are on the grid: primaries at
  $-8$, $0$, and $0$ ms, multiples at $+24$ and $+48$ ms.
- Damped LS starts with diagonal damping $\alpha(f) = 0.01\,\|\mathbf{G}(f)\|_2$.
  IRLS multiplies that damping at each curvature by
  $w_q = (1 + \sum_f |m(q,f)|^2/\sigma^2)^{-1}$. The scale $\sigma$ is fixed
  at 5% of the largest curvature-bin norm $\max_q \|m_\text{LS}(q,\cdot)\|_2$.
  The figure shows iterations 0, 4, and 12, with no separate refit.

Before muting, the data misfit is 3.55%, 0.12%, and 0.06%, respectively.
After keeping only $|q x_\text{max}^2| \le 12$ ms, the RMS error relative
to the true primaries in the 0.82–1.02 s window falls from 25% to 15% to 4%
of the first input multiple's RMS in that window. The two measurements
answer different questions: does the full panel fit the data, and does the
muted panel leave the right energy in the output?

---

## References

- Hampson, D. (1986). Inverse velocity stacking for multiple elimination.
  *SEG Expanded Abstracts*.
- Sacchi, M. D. & Ulrych, T. J. (1995). High-resolution velocity gathers
  (off-line and on-line) via hyperbolic Radon transform. *SEG Expanded
  Abstracts*.
- Trad, D., Ulrych, T. & Sacchi, M. (2003). Latest views of the sparse Radon
  transform. *Geophysics*, 68(1), 386–399.
- Verschuur, D. J. (2006). *Seismic Multiple Removal Techniques*, EET
  Chapter 2. `wiki/sources/verschuur_2006_eet02_moveout_discrimination.md`
