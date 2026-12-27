---
title: "Robein (2016) — Kirchhoff Depth and Pre-Stack Time Migration"
status: draft
source_type: course
authors: "Étienne Robein"
year: 2016
lectures: [term02_lec05, term02_lec06]
tags: [migration, kirchhoff, common-offset, azimuth, image-gathers, residual-moveout]
---

# Robein — Kirchhoff depth and pre-stack time migration

Étienne Robein, *Seismic Depth Imaging and Anisotropic Velocity Model Building: a review*, EAGE 2016 Moscow training. References are **1-based PDF pages within each chapter**. Local files: `papers/migration/Chap 02_EAGE_2016_Moscow_ Kirchhoff depth.pdf` and `papers/migration/Chap 03_EAGE_2016_Moscow_ Kirchhoff Time.pdf`. Extracts: `_raw_text/robein_2016_kirchhoff_ch02.txt` and `_raw_text/robein_2016_kirchhoff_ch03.txt`.

## Depth imaging: from one sample to a common-image gather

- **Common-offset sorting (Ch. 02 pp. 3–16, 21–29).** Build one volume per offset class by binning on surface midpoint. For multi-/wide-azimuth data, distinguish azimuth sectors within offset classes or tile by Cartesian offset-vector components $(h_x,h_y)$. Robein illustrates regularization to one trace per midpoint bin per tile. The regular surface layout does **not** imply regular subsurface illumination (pp. 109–119, 162–166); surface offset/azimuth and subsurface scattering angle are different gather coordinates.
- **Isochrons and aperture (Ch. 02 pp. 31–42, 56–76, 144–157).** One recording time gives a locus $T_s(P)+T_r(P)=t$, not a location. The wall/reflector sequence builds from one trace to 3, 11 and 41; the ellipse (p. 36) applies to the simple homogeneous case. Ray-traced one-way tables are retrieved/interpolated and added at each candidate image point. The trace at midpoint 180 m in the 150 m offset section illustrates turning rays, a shot shadow zone and multiple receiver-side paths (pp. 57, 66–68). Too little aperture can miss steep dips; too much admits more smiles (p. 60). The deck sometimes calls the migration of a **whole trace** its “impulse response” (p. 56); distinguish that contribution from a single sample’s isochron. Pages 145–157 show the same diffractor focused by spreading input samples or gathering along its diffraction curve.
- **2-D salt-model demonstration (Ch. 02 pp. 43–52, 77–83, 102).** The simulated survey uses shots every 15 m and hydrophones every 7.5 m, sorted into common-offset sections spanning 30–900 m. At offset 150 m the baseline migration nearly recovers the stair-step horizon; p. 79 also labels diffraction aliasing, stretch, an edge effect and a ray-tracing/multipathing problem. Compare the same section at 15, 45, 75 and 150 m trace intervals. This demo emphasizes geometry, not amplitude fidelity: production Kirchhoff uses dynamic and other weights, and denser traveltime tables trade memory and work for accuracy. Multipathing is an implementation issue, not a prohibition (pp. 66, 102, 158; compare [Gerritsma](gerritsma_2020_migration.md), III pp. 43–49).
- **CIGs and residual moveout (Ch. 02 pp. 84–101, 133–139).** Migrate each offset subset through the same depth model, then collect traces at one **image** position (not an unmigrated CMP gather). Compare the true anisotropic model with (i) true vertical velocity but no anisotropy, giving far-offset “hockey sticks” while flat horizons keep their zero-offset depth, and (ii) isotropic migration at 92% of true sediment vertical velocity, with true salt velocity, giving nonflat and mispositioned events (pp. 92–98). The RMO scan (pp. 99–100) uses Al-Yahya’s approximation

  $$Z^2(h)=Z_0^2+(\gamma^2-1)h^2,\qquad h=X/2,$$

  where $Z_0$ is migrated zero-offset depth and $\gamma\approx V_{\mathrm{avg,mig}}/V_{\mathrm{avg,true}}$ in 1-D. In this parameterization $\gamma=1$ is flat and $\gamma>1$ is too fast in the simple 1-D case. Pick $\gamma(z)$ on RMO semblance panels, update the model by tomography and remigrate. The flowchart checks **both** gather flatness and agreement with wells (p. 101); multiples and pick density matter (p. 100). A residual flattening correction before stack is not itself a model update.

## Time imaging: compare at the same display coordinate

**Ch. 03 pp. 3–11, 18–30, 42–44.** Distinguish recording time, PSTM image time, and the two-way vertical time used to display a depth-migrated image, $\tau(x,z)=2\int_0^z dz'/v_{\mathrm{vert}}(x,z')$. The last is a vertical coordinate conversion, not a second migration. Conventional PSTM uses a laterally invariant column within each aperture, though effective $V_{\mathrm{nmo}}$ and $\eta$ may vary between columns. Page 29 gives an analytic 1-D nonhyperbolic NMO approximation; setting $\eta=0$ gives $t^2\approx\tau^2+X^2/V_{\mathrm{nmo,eff}}^2$. The two migration legs generally have different lateral distances from the image point (pp. 21–22; see Gerritsma I pp. 127–128 for the Cheops surface). Ray-traced layered PSTM operators are also possible (p. 43).

**Field example (Ch. 03 pp. 13–17, after Debenham & Westlake, 2012).** In Australia’s Browse Basin, the PSTM panel labels 600–800 m seafloor channels and roughly 4 km amplitude shadows at depth (p. 14). Statics partially improve PSTM (p. 15); compare with PSDM converted to two-way vertical time (p. 16) so the contrast is not just seconds versus metres. Page 17 shows the depth image, 2-D tomography and anisotropic well ties. Do not present this as a change of migration operator with the velocity model held fixed.

**Counterexamples (Ch. 03 pp. 45–55).** Even the synthetic “true” effective $V_{\mathrm{nmo}}$ leaves distorted horizons and nonflat time CIGs beneath complex structure. In the isotropic dip/strike test, the fitted dip-direction PSTM velocity is 10% above $V_{\mathrm{rms}}$ and the strike-direction fit is close to $V_{\mathrm{rms}}$. Azimuthal differences in a PSTM fit can come from lateral structure, not necessarily anisotropy.
