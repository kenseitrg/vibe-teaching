---
title: "Term 2 Lecture 04 — Multiple Attenuation II: Prediction Methods"
author: Seismic Data Processing Course
---

# Multiple Attenuation II: Predictive Deconvolution, SRME and Adaptive Subtraction

## Why this lecture matters

Session 1 ended with a scorecard full of caveats: move-out methods need a velocity contrast (fail at near offsets and in velocity inversions), assume hyperbolic events (fail under complex overburden) and distort AVO. Every one of those failures has the same root: the methods *discriminate* — they filter the multiples by how they *move*, so they can only work where primaries and multiples move differently.

This lecture changes the strategy completely: instead of filtering, **predict**. A multiple is the most predictable event in the record — it is *built from primaries* (Session 1, Section 2.1: times add, amplitudes multiply). If we can compute what the multiples should look like, we do not need any discrimination at all: we model them and subtract them.

The plan:

1. **Predictive deconvolution** — the prediction idea in its cheapest form, its offset-dependent fatal flaw, and the tau-p repair.
2. **SRME** (surface-related multiple elimination) — the prediction idea taken to its logical, fully data-driven conclusion: the data themselves are the prediction operator. From the 1D feedback equation to the 2D matrix formulation.
3. **What SRME needs** — near offsets, regularity, the wavelet — and what to do when the survey does not provide them.
4. **Adaptive subtraction** — the engine that makes every model-and-subtract method work: Wiener matching filters in local windows, their parameters, and L1 vs L2.
5. **The shallow-water chain** — how all the tools of both sessions combine in one production flow.

Prerequisites: Session 1; predictive deconvolution and the Wiener filter (Term 1 Lec 06); FK and tau-p (Term 2 Lec 02).

---

## 1. From discrimination to prediction

The two fingerprints of Session 1 were *periodicity* and *excess moveout*. Kinematic methods exploited the second. Predictive deconvolution uses the first clue; SRME uses a different fact that holds even when there is no repeating delay:

> A multiple is not merely *periodic*. It is **composed of primaries**: every surface multiple is two (or more) primary reflections connected at the surface. Predict the composition, and you have predicted the multiple — without a velocity model, without moveout, valid at all offsets including near offsets.

Two levels of exploiting this:

| Method | What it uses | What it needs |
|---|---|---|
| Predictive deconvolution | periodicity of the reverberation train | period of the generating layer (e.g., water depth) |
| SRME | full primary-composition | the complete dataset (all shots, all offsets) |

---

## 2. Predictive deconvolution, and why it fails at offset

### 2.1 The prediction gap (recall Term 1 Lec 06)

For a trace that contains a reverberating water layer, the prediction-error filter with **prediction gap** $\alpha$ = water period (in samples) predicts each reverberation from the previous one and subtracts it:

$$
f[n] \;=\; \delta[n] - h[n-\alpha],
\qquad \text{PEF output} = \text{trace} - \underbrace{(\text{trace} * h)[n-\alpha]}_{\text{prediction}}
$$

where $h$ solves the same Wiener normal equations we derived for deconvolution. With $h \approx R_\text{surf}R_\text{bot}\,\delta \approx -R_\text{bot}\,\delta$ the ideal predictor is a *shift and a scale* — on an ideal geometric train the shifted copy cancels each repeat while leaving the first arrival. On real traces a primary can also contribute to the prediction. On a zero-offset trace, or a CMP trace at small offset, this works exactly as advertised.

![Figure: `figures/term01_lec06/term01_lec06_predictive_decon.png` — prediction gap and operator, from Term 1.](./figures/term01_lec06/term01_lec06_predictive_decon.png)

*Figure 1: Term 1 recap — the prediction gap $\alpha$ and the prediction operator. The delayed predictor targets energy that repeats after $\alpha$ samples; correlated primary energy can also be affected.*

### 2.2 The flaw: the period depends on the ray angle

The vertical period $\Delta t_0 = 2h_w/v_w$ is only measured by *vertical* rays. A slant path through the water layer takes longer per round trip:

$$
\Delta t(\theta) \;=\; \frac{\Delta t_0}{\cos\theta},
\qquad \sin\theta = p\,v_w .
$$

That is the time along one ray at a **fixed angle**, not the interval between pulses on one recorded trace. At **fixed offset**, successive orders reach the same receiver at different angles. To find their spacing, read the two arrival times and subtract. At **fixed ray parameter** $p$, the intercept time is $\tau=t-px$: subtracting the horizontal contribution gives a round-trip intercept-time spacing $\Delta\tau=\Delta t_0\cos\theta$.

![Figure: `figures/term02_lec04/term02_lec04_period_vs_offset.png` — multiple period vs offset, and the tau-p repair.](./figures/term02_lec04/term02_lec04_period_vs_offset.png)

*Figure 2: Left: one water round trip at four emergence angles. Middle: a CMP reverberation train — the first two pulses are 133 ms apart at zero offset but only 57 ms apart at 1800 m. Later pairs on that same far trace have different spacings. A single prediction gap is wrong everywhere except one offset. Right: in the tau-p domain each trace holds ONE angle per family, and the intercept-time period is the known analytic function $\Delta\tau(p) = \Delta t_0\sqrt{1-p^2v_w^2}$.*

### 2.3 The repair: deconvolve in tau-p

The fix (Verschuur EET 03; standard production practice) is to transform the gather to the linear Radon (tau-p) domain — where the transform we built in Term 2 Lecture 02 organizes every event by ray parameter — and apply predictive deconvolution **trace by trace**:

- each $p$-trace contains one propagation angle per event family, so the reverberation period along it is *constant*, equal to the analytic $\Delta\tau(p)$;
- compute the prediction gap from water depth and velocity, then estimate the Wiener filter coefficients from the autocorrelation of that $p$-trace;
- if needed, mute large $|p|$ where the reflection signal is poorly sampled or steep noise dominates;
- inverse transform back to $x$-$t$.

![Figure: `figures/term02_lec04/term02_lec04_taup_decon.png` — tau-p predictive deconvolution.](./figures/term02_lec04/term02_lec04_taup_decon.png)

*Figure 3: In this flat-seabed example, the dashed lines select the traces used for the autocorrelations (ACFs). At 600 m, successive arrivals are unevenly spaced. At $p=0.25$ ms/m, the ACF extrema line up with multiples of the 124 ms prediction gap; the first extremum is negative because consecutive arrivals have opposite polarity. The two $\tau$–$p$ panels use the same display gain. On the selected $p$-trace, the seabed primary stays while its repeats weaken. No $p$-mute or inverse transform is applied in this comparison.*

### 2.4 The remaining limits — and the bridge to SRME

Tau-p decon fixes the *offset* problem, but two assumptions survive:

1. **The generator is locally flat (1D).** A dipping water bottom, or structure in any multiple-generating layer, means the "period" is not a single number even at fixed angle — it varies laterally along the propagation. The method cannot know the local dip from a $p$-trace alone.
2. **The repeat pattern must be stable over the filter-design window.** The Wiener predictor works best when the lag, waveform, and amplitude ratio of the repeats are consistent. Primary energy that correlates at the same lag can also be affected.

And one more structural limit: predictive deconvolution only ever exploits a repeating delay. It cannot identify an isolated peg-leg just from the fact that its two paths meet at the surface. To predict those we must stop thinking in periods and start thinking in *compositions*. That is SRME.

---

## 3. SRME: the data predict the multiples

### 3.1 The 1D building block: times add, amplitudes multiply

Look again at the zero-offset picture of Session 1, now with a question: where does a first-order surface multiple of the water bottom *come from*? Answer: from the water-bottom primary, *twice*. The wave goes down to the seabed, comes back up (that is a primary — recorded), reflects off the free surface ($r_0 = -1$), goes down to the seabed again, comes back (a second primary-shaped leg). The multiple is the two legs glued at the surface reflection point:

$$
t_\text{mult} = t_1 + t_2, \qquad
A_\text{mult} = -\,A_1 \cdot A_2 .
$$

**Travel times add; amplitudes multiply** — that is the definition of *convolution*. A first-order multiple is (minus) the convolution of the primary response with itself; second order convolves three times; and so on:

$$
m_1(t) = -x_0(t)*x_0(t), \quad
m_2(t) = +x_0*x_0*x_0, \quad \dots
$$

![Figure: `figures/term02_lec04/term02_lec04_srme_1d_series.png` — the 1D SRME series.](./figures/term02_lec04/term02_lec04_srme_1d_series.png)

*Figure 4: The 1D SRME series on a three-reflector model. Follow the arrivals across the four panels on the same amplitude scale. The first correction, $x*x$ (panel 2), has opposite polarity to the first-order multiples in the input at 0.80 s and 1.45 s, so they cancel in the sum (panel 3). The second-order arrival at 1.20 s remains until $x*x*x$ is added (panel 4). The recovered trace matches the three true primary arrivals (dashed), with some higher-order multiples still visible. The residual norm relative to the true primary trace drops from 56% to 28% to 10%. The corrections use only the input trace, not a velocity model.*

### 3.2 The feedback equation and its two solutions

The infinite family has a closed description. The measured response $x(t)$ is the surface-multiple-free response $x_0(t)$ (internal multiples can remain) plus everything the surface mirror makes out of it — a **feedback system**: each loop through the surface convolves the current total response with $x_0$ once more:

$$
\boxed{\; x(t) \;=\; x_0(t) \;-\; x_0(t)*x(t) \;}
$$

(the minus sign is $r_0 = -1$). Two ways to use it:

- **Implicit (iterative) removal:** rearrange to $x_0 = x + x_0 * x$ — the primaries are the data minus their own multiple prediction — and solve by fixed-point iteration, starting with $x_0^{(0)} = x$:

$$
x_0^{(i+1)} \;=\; x + x_0^{(i)} * x ;
$$

- **Explicit (series) removal:** expand $x_0 = x + x*x + x*x*x + \dots$ (the Neumann series, like $\tfrac{1}{1+a} = 1 - a + a^2 - \dots$ but here with the signs already absorbed) — "multiple removal by auto-convolution and summation of the input".

Both are *fully data-driven*: the operator that predicts the multiples is the data themselves.

![Figure: Two SRME passes, each showing recorded input minus predicted multiples equals the subtraction result.](./figures/term02_lec04/term02_lec04_srme_iterations.png)

*Figure 5: Read each row as input minus predicted multiples equals result. Pass 1 uses the recorded trace to predict the multiples and largely cancels the first water-bottom repeat (0.72 s). Pass 2 uses the first result to improve the prediction and suppress the second repeat (1.08 s), but still subtracts from the original input. In this four-reflector example, the error relative to the true primary trace drops from 36.4% to 14.2% to 5.6% over the two passes shown.*

### 3.3 What the convolutions do to the wavelet

So far $x_0$ was an impulse response. Real data carry a source wavelet $s(t)$: $p=x*s$ is the recorded trace and $p_0=x_0*s$ is its surface-multiple-free counterpart. Convolving data with data gives **two** copies of the wavelet: $s*s$, with spectrum $S^2$. The actual multiple carries only one. Squaring the magnitude makes frequencies away from the spectral peak weaker *relative to the peak*, as Figure 6 shows. The feedback equation becomes:

$$
p(t) \;=\; p_0(t) + a(t)*p_0(t)*p(t), \qquad
a(t) \;=\; -\,[s(t)]^{-1} .
$$

Start with $p_0^{(0)}=p$. Then $a*p*p$ is the first multiple estimate; the next estimate uses $a*p_0^{(1)}*p$, with one leg updated from the cleaned data. The **surface operator** $a(t)$ includes the free-surface minus sign and removes the extra copy of the wavelet. The inverse is stabilized where $|S|$ is small, so the correction is only approximate.

![Figure: `figures/term02_lec04/term02_lec04_srme_wavelet.png` — wavelet bookkeeping in SRME.](./figures/term02_lec04/term02_lec04_srme_wavelet.png)

*Figure 6: To isolate the wavelet effect, use the same primary $p_0$ on both legs instead of the recorded trace $p$, which also contains multiples. All three middle panels show the first-order arrival at 0.80 s on the same amplitude scale. The uncorrected trace $-p_0*p_0$ has the wrong pulse shape; $a*p_0*p_0$ nearly matches the true pulse. The bottom row shows why: $|S|^2$ is more concentrated around the peak than $|S|$, and the stabilized inverse brings the spectrum close to $|S|$ without recovering frequencies where $S=0$.*

In field data, the source signature is imperfectly known, and a single inverse-source filter does not account for effects such as source/receiver directivity. SRME therefore typically uses **adaptive subtraction** to match the prediction to the data before subtracting it (Section 4).

### 3.4 The 2D formulation: one trace at a time, summed over the surface

The 1D picture assumed vertical rays and flat layers. In 2D, take any recorded multiple on trace (source $x_s$, receiver $x_r$) and look at its raypath: it touches the free surface at some **downward reflection point** $x_k$. Cut the raypath there. The two pieces are:

- **leg 1:** a shot-gather trace — source $x_s$, *receiver* $x_k$ (the reflection arrives at the surface point $x_k$): $P(x_k, x_s)$;
- **leg 2:** a *receiver*-gather trace — source $x_k$ acting as a **virtual source**, receiver $x_r$: $P(x_r, x_k)$.

The multiple is the time-convolution of the two leg traces — and since we do not know where the true reflection point is, we sum over *all* surface points:

$$
\boxed{\;
M(x_r, x_s; f) \;=\; A(f) \int P(x_r, x_k; f)\; P(x_k, x_s; f)\; dx_k
\;}
$$

This is the first prediction, with measured data on both legs. Per frequency slice it is a **matrix multiplication**: $\mathbf{M}(f) = A(f)\,\mathbf{P}(f)\,\mathbf{P}(f)$ — the data matrix times itself. The **multiple contribution gather (MCG)** has one trace per candidate $x_k$. For the water-bottom multiple highlighted below, the apex of the contribution curve marks the specular surface bounce.

![Figure: `figures/term02_lec04/term02_lec04_srme_2d_drp.png` — the 2D SRME construction.](./figures/term02_lec04/term02_lec04_srme_2d_drp.png)

*Figure 7: Follow one source–receiver pair. (1) Split a water-bottom multiple into two legs at its DRP. (2) Repeat the convolution for each candidate DRP to form the MCG. (3) Sum across the MCG at each time sample to predict the multiple trace. (4) Subtract that same prediction from the recorded trace. The shaded band follows the first water-bottom multiple: it is strong in the input and prediction but weak after subtraction. All wiggles use the same amplitude scale, expanded near zero to make weak arrivals visible.*

![Figure: `figures/term02_lec04/term02_lec04_real_srme_predicted.png` — field data: SRME prediction.](./figures/term02_lec04/term02_lec04_real_srme_predicted.png)

![Figure: `figures/term02_lec04/term02_lec04_real_srme_subtracted.png` — field data: after subtraction.](./figures/term02_lec04/term02_lec04_real_srme_subtracted.png)

*Figure 8: The same construction on field data (from the original deck): a shot gather, the SRME-predicted multiples, and the subtraction result. Note how the prediction gets the complex interfering families right — nothing here was interpreted by a human.*

What did SRME need to know? **Nothing about the subsurface.** No velocity model, no reflector geometry, no water depth. The price is paid in *data requirements* instead — the next section.

### 3.5 SRME's bill: near offsets, regularity, and the wavelet

Each MCG column needs both leg traces for the same candidate $x_k$. If either trace is missing, that column cannot be computed. The effect on the sum depends on *which* columns are missing:

1. **Near offsets.** A near-offset gap removes shot-leg traces where $x_k$ is close to $x_s$ and receiver-leg traces where $x_k$ is close to $x_r$. The MCG loses the **union** of those two bands. If the gap takes out the apex and its neighboring columns, the shallow multiple can be badly underpredicted — even when the target trace itself was recorded. Fixes: near-offset reconstruction by Radon extrapolation of NMO-corrected CMPs; reciprocity; the shallow-water chain (Section 5).
2. **Regular, dense sampling.** For a recorded target shot with all its receivers present, missing shots at candidate positions $x_k$ remove receiver-leg traces: those positions cannot act as sources for the second leg. Coarse spacing can then introduce spatial aliasing: contributions that would cancel on a fine grid can add to produce false events. Fixes: shot interpolation and 5D regularization (Term 3 Lec 06).
3. **The wavelet and directivity** $\to$ surface operator + adaptive subtraction (already discussed).
4. **Land data.** The raw operator data carry ground roll, statics, amplitude imbalance — unusable as a convolution operator. Production land SRME preprocesses a *copy* of the data (statics, ground-roll filter, amplitude balancing, lateral filtering) used only for prediction, then subtracts from the raw input. And there is a statics dilemma: multiples are generated at the *true* surface (apply no statics), while land data processing wants a datum (apply statics).
5. **Internal multiples.** SRME removes *surface-related* multiples only; interbed multiples need other machinery (beyond this course).

![SRME data requirements: input legs, contribution gathers, and predicted traces.](./figures/term02_lec04/term02_lec04_srme_requirements.png)\
*Figure 9: Read each row from the two input legs to the MCG and then to its sum. The example isolates the first water-bottom multiple on the same 250 m offset target. A: the full grid gives the reference pulse near 0.51 s. B: omitting offsets of 150 m or less on each leg removes one continuous band around the MCG apex, so the main pulse is lost. C: only every fourth shot is kept. For example, there is no shot at $x_k=725$ m: leg 1 is still available there, but without leg 2 that MCG column is missing. Enough neighboring columns remain to form the main pulse, but coarse sampling adds false later arrivals even after accounting for the wider shot spacing in the sum.*

![Figure: `figures/term02_lec04/term02_lec04_real_srme_full.png` — field data: prediction from complete data.](./figures/term02_lec04/term02_lec04_real_srme_full.png)

![Figure: `figures/term02_lec04/term02_lec04_real_srme_no_near_offsets.png` — field data: prediction without near offsets.](./figures/term02_lec04/term02_lec04_real_srme_no_near_offsets.png)

*Figure 10: The same test on field data (from the original deck): prediction from complete data vs prediction when the near offsets are missing — the shallow part of the prediction degrades exactly where shallow-water multiples live.*

---

## 4. Adaptive subtraction: making model-and-subtract work

### 4.1 The problem it solves

Every prediction method ends the same way: we have data $d$ and a multiple model $m$ that is right in **kinematics** (the events are at the correct times, the correct moveout) but wrong in **dynamics** — amplitudes, wavelet phase, directivity, 3D propagation effects. Direct subtraction $d - m$ leaves residuals; a single scalar cannot fix a wavelet. The universal answer is a **matching filter**: estimate a short filter $a(t)$, in local windows, such that $a * m$ fits the multiples in $d$, and subtract the *filtered* model.

The estimation is exactly the Wiener problem of Term 1 Lecture 06 — the same normal equations, a new job:

$$
\min_{a} \sum_n \big( d[n] - (a*m)[n] \big)^2
\qquad\Longrightarrow\qquad
\mathbf{R}_{mm}\,\mathbf{a} \;=\; \mathbf{r}_{dm}
$$

with $\mathbf{R}_{mm}$ the autocorrelation matrix of the model (Toeplitz, solved by Levinson) and $\mathbf{r}_{dm}$ the cross-correlation of data and model, both summed in the local window.

![Figure: `figures/term02_lec04/term02_lec04_adaptive_subtraction.png` — adaptive subtraction workflow and worked example.](./figures/term02_lec04/term02_lec04_adaptive_subtraction.png)

*Figure 11: Left: fit a short Wiener filter to the data and model in each local window. Apply it only to the model, then subtract the matched model from the original data. Right: in this synthetic trace, the predicted multiple is 40% too strong, 6 ms late, and has a different wavelet. Direct subtraction leaves a strong residual at the multiple arrival. An 11-tap matching filter reduces the relative RMS error against the true primary from 108% to about 3%. The events are separated here; when they overlap, the fit can also remove primary energy (Section 4.3).*

### 4.2 The parameters — and how they interact

Adaptive subtraction is parameter-rich, and the parameters are not independent:

- **Filter length.** Use enough taps to correct the wavelet mismatch. Too few can leave residual multiples; too many can let the filter match primaries as well, even if the initial prediction is good. Check the removed trace before increasing the length (Figure 13).
- **Window size (time and space).** Small windows adapt to local errors but each filter is estimated from little data — unstable, and worse: inside a small window the filter can chase primaries too. Large windows are stable and safe but cannot follow lateral variations (directivity, amplitude trends). The filter must also be short relative to the window.
- **Two-stage strategy** (standard): first *large* windows to estimate one global inverse-wavelet filter (naturally done in common-offset gathers — one filter per offset); then *small* windows for local amplitude/directivity corrections (naturally in shot domain).
- **Iteration**: model $\to$ subtract $\to$ re-predict from the cleaner data $\to$ subtract (the iterative SRME loop of Figure 5).

### 4.3 L1 vs L2 — the norm is a physical statement

The L2 filter minimizes output *energy*. If the filter can reproduce the true multiple and the primaries are uncorrelated with the shifted copies of the model, the fit recovers the multiple. But at an overlap, the fit can reduce the residual by absorbing part of the primary. This biases the filter, so it can also leave residuals at other multiple arrivals in the same window.

In L1, doubling a residual doubles its penalty ($\sum |e[n]|$); in L2, it quadruples it ($\sum e[n]^2$). An interfering primary can therefore have less influence on the L1 fit, provided enough samples constrain the multiple independently. If primary and multiple coincide throughout the window, changing the norm alone cannot separate them. The L1 fit cannot be computed with one set of Wiener normal equations. Here we approximate it by **iteratively reweighted least squares** (IRLS): solve another least-squares problem with smaller weights on samples with large residuals. This is the same reweighting idea as in high-resolution Radon, but here the weights act on data residuals, not Radon coefficients.

```{=latex}
\noindent\begin{minipage}{\linewidth}
```

![L1 and L2 with identical matching-filter support.](./figures/term02_lec04/term02_lec04_l1_vs_l2.png)\
*Figure 12: The first multiple overlaps the primary; the second is isolated. Both predictions are 25% too strong and 4 ms late. Both fits use the same three lags (−4, 0, +4 ms) and the same window. In this noise-free example, L2 distorts the primary and leaves a residual at the isolated multiple; L1 nearly recovers the true primary. Relative RMS error against the known primary is 57% for L2 and less than 1% for L1. This error measures the difference from the desired output, not the percentage of primary removed.*

```{=latex}
\end{minipage}
```

### 4.4 Quality control: inspect what you remove

```{=latex}
\noindent\begin{minipage}{\linewidth}
```

![Short and long matching filters on the same prediction.](./figures/term02_lec04/term02_lec04_filter_length.png)\
*Figure 13: Both filters use the same data, prediction and damped least-squares fit. The prediction is 4 ms late and too strong. The 3-tap filter can correct that mismatch. The 29-tap filter can also shift the 644 ms prediction back by 52 ms to fit the primary at 592 ms. The primary then appears in the removed trace (top right) and nearly disappears from the output (bottom right). A quieter output is not necessarily a better one.*

```{=latex}
\end{minipage}
```

![Figure: `figures/term02_lec04/term02_lec04_real_adaptive_subtraction.png` — field data: adaptive subtraction.](./figures/term02_lec04/term02_lec04_real_adaptive_subtraction.png)

*Figure 14: Field-data adaptive subtraction (from the original deck): data, multiple model, and the adaptively subtracted output. On field gathers, inspect input minus output, not just the unadapted prediction. Follow one crossing primary. If its continuation appears in the removed trace, would you shorten the matching filter or estimate it over a larger window? Why?*

**Toolbox summary** (Verschuur's closing table):

| Method | Strengths | Weaknesses |
|---|---|---|
| L2 subtraction | fast, robust, easy | problems at crossing events |
| L1 subtraction | handles interference | slower, non-linear |
| curvelet-domain separation | discriminates by local dip + frequency | assumes no overlap; cost |

"A processor needs a toolbox approach."

---

## 5. The shallow-water chain: everything together

Very shallow water (30–80 m) is the hardest demultiple environment: the water period (40–110 ms) can be comparable to the wavelet duration, so adjacent events can interfere — while deeper surface multiples are ordinary long-period events. No single tool from these two lectures can do both jobs:

![Two demultiple stages on a zero-offset synthetic, with the field workflow below.](./figures/term02_lec04/term02_lec04_shallow_water_strategy.png)

The dashed blue trace shows the known primaries at the same amplitude scale in all three panels. Predictive deconvolution with a 68 ms gap reduces the early water reverberations (blue band), but the deep multiple at 2.05 s remains. It arrives at twice the 1.024 s travel time of the first deep primary. A 1D SRME prediction, made after muting the early seabed arrivals in the prediction input, is matched and subtracted only in the orange window. This leaves the earlier arrivals unchanged in the subtraction step, and some residual reverberation remains. The percentages are RMS error divided by the RMS of the known primaries; they count both residual multiples and any changes to primaries. The lower strip shows the field workflow (after EET 06). Only the two blue boxes are illustrated by the zero-offset synthetic; field processing uses $\tau$–$p$ gathers and multi-trace SRME.

Note what the chain teaches: the tools of Session 1 and Session 2 are not competitors but **stages** — each handles the family of multiples whose physics it exploits, and hands a cleaner dataset to the next.

---

## 6. The method map — closing both sessions

| | Discrimination (Session 1) | Prediction (Session 2) |
|---|---|---|
| Physics | moveout / dip difference | periodicity; primaries compose multiples |
| Velocity model needed | yes (NMO) | no |
| Near offsets | weakest there; muting is optional | essential *input* (SRME) / handled (tau-p decon) |
| Wavelet knowledge | irrelevant | surface operator + adaptive subtraction |
| Data requirements | modest | SRME: complete, dense, regular |
| Typical failures | inversions, non-hyperbolicity, AVO damage | structural generators (tau-p decon), land data + gaps (SRME), model-trust issues (subtraction) |
| Cost | cheap–moderate | moderate (decon) – high (SRME) |
| Removes | long-period multiples with moveout difference | water-layer reverberations (decon); all surface multiples (SRME) |

There is no silver bullet: internal multiples need their own machinery (beyond this course), and every serious survey combines at least two of the tools above — usually Radon *and* SRME *and* a decon somewhere in the chain.

---

## Summary

- **Prediction beats discrimination where physics is adverse**: near offsets, velocity inversions, complex structure. The price: prediction needs either a period (decon) or the whole dataset (SRME).
- **Predictive decon** removes periodic trains with gap $\alpha$ = layer period; successive orders need not be equally spaced on a fixed-offset trace. For a flat layer, organize the data by angle: **tau-p decon**, gap $= \Delta t_0\sqrt{1-p^2v_w^2}$ per trace, p-mute, inverse. Remaining limits: locally flat generator, Wiener assumptions.
- **SRME**: every surface multiple is primaries glued at the surface — times add, amplitudes multiply $\to$ convolution. Feedback relation $x = x_0 - x_0*x$; iterative removal $p_0^{(i+1)} = p - a*p_0^{(i)}*p$; 2D prediction per frequency: $M(x_r,x_s) = A\int P(x_r,x_k)P(x_k,x_s)\,dx_k$ — matrix multiplication, MCG apexes mark the true reflection points. No subsurface model.
- **SRME's bill**: near offsets (Radon reconstruction), regular dense sampling (interpolation/5D), wavelet/directivity (surface operator $a = -1/s$ + adaptive subtraction), land preprocessing, internal multiples out of scope.
- **Adaptive subtraction**: Wiener matching filter in local windows ($\mathbf{R}_{mm}\mathbf{a} = \mathbf{r}_{dm}$); parameters interact — filter length = model trust, window size = adaptivity vs stability, two-stage (global wavelet in common offset, local in shot). **L1 vs L2**: L1 can reduce the influence of isolated interference (57% vs <1% relative RMS error for L2 vs L1 in Figure 12), using the same reweighting idea as high-resolution Radon. Check what the filter removes, not just what it leaves.
- **The chain**: shallow water = decon (fog) + SRME (long-period) + Radon (residuals); "a processor needs a toolbox approach."

## Comprehension questions

1. Water depth 75 m, $v_w = 1500$ m/s, 40 Hz minimum-phase wavelet. (a) Compute the vertical period. (b) For a seabed primary at 30° from vertical, calculate the offset and the time along that ray. Why is that time not the gap to the next arrival on the same trace? (c) What gap (in ms) would you use on the corresponding $p$-trace?
2. Explain, in one paragraph each, why (a) SRME needs near offsets while (b) Radon demultiple struggles to separate events there. What does each fact follow from?
3. The SRME prediction of a first-order multiple over-predicts amplitudes by a factor 2 and is 5 ms late. Direct subtraction fails. Describe exactly what the adaptive matching filter does, which parameters you would pick, and what could go wrong if the filter is too long.
4. Why does the L2 adaptive filter damage primaries exactly where primaries and multiples interfere, and when can the L1 norm help, and when is neither norm sufficient? Name the iterative scheme and the other lecture where you have already met it.
5. Your marine dataset has a 200 m near-offset gap over 60 m of water. Sketch the demultiple chain you would run and which tool removes which multiple family at each stage.

## References and further reading

- Verschuur, D. J. (2006). *Seismic Multiple Removal Techniques: Past, Present and Future* — EAGE EET course. Chapters 3 (Predictive deconvolution), 5 (Principles of SRME), 6 (Practical aspects of SRME), 7 (Adaptive subtraction). `wiki/sources/verschuur_2006_predictive_deconvolution.md`, `wiki/sources/verschuur_2006_eet05_principles_srme.md`, `wiki/sources/verschuur_2006_eet06_practical_srme.md`, `wiki/sources/verschuur_2006_eet07_adaptive_subtraction.md`
- Berkhout, A. J. & Verschuur, D. J. (1997). Estimation of multiple scattering by iterative inversion, Part I: Theoretical considerations. *Geophysics*, 62(5), 1586–1595. (The SRME theory paper.)
- Verschuur, D. J., Berkhout, A. J. & Wapenaar, C. P. A. (1992). Adaptive surface-related multiple elimination. *Geophysics*, 57(9), 1166–1177.
- Guitton, A. & Verschuur, D. J. (2004). Adaptive subtraction of multiples using the L1-norm. *Geophysical Prospecting*, 52, 27–38.
- Hampson, D. (1986) — Session 1's Radon workflow; the inverse-transform machinery shared by both lectures.
- Companion derivation: [SRME from the feedback equation — series, iteration and the surface operator](../derivations/term02_lec04/srme_feedback_derivation.en.md)
- Wiki concepts: [SRME](../../wiki/concepts/srme.md), [Multiples](../../wiki/concepts/multiples.md), [Adaptive subtraction](../../wiki/concepts/adaptive_subtraction.md), [Predictive deconvolution](../../wiki/concepts/predictive_deconvolution.md), [Wiener filter](../../wiki/concepts/wiener_filter.md)
