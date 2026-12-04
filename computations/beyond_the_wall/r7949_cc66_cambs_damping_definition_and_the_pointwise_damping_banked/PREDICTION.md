# r7949+cc66 — ㊱: CAMB's DAMPING DEFINITION, THE POINTWISE DAMPING, AND THE RESPONSES BY ℓ RANGE

Registered **before a line of the computation exists**, on order `r7949` (69) item ㊱.

## ① HOW CAMB DEFINES `thetad`, AND WHETHER 60's `10.55` PER CENT IS BETWEEN LIKE OBJECTS

Read from CAMB's own source in this container, quoting the file and line rather than recalling it.

- **Ⓐ⓵** CAMB's `thetad` is **read at a point**, not matched on the suppression envelope: it is
  built from a diffusion-damping integral evaluated at last scattering (the visibility peak), and
  divided into the angular diameter distance the same way `thetastar` is. Registered: the source
  shows no fit, no envelope and no least-squares anywhere in its derivation.
- **Ⓐ⓶** so the **like-for-like** comparison with the instrument is `60`'s **peak-read** one, and the
  `10.55` per cent residual — which `60` obtained by matching on the suppression instead — is a
  **cross-definition** number. ⚠ Registered as the arm most likely to carry the result, and the one
  that would most change `60`'s reading of its own `43` per cent gap: if CAMB turns out to define
  `thetad` by a fit to the suppression, then it is the `10.55` that is like-for-like and the `43`
  that is not, and I will say so.
- **Ⓐ⓷** and `thetad` is reported in the same units and normalisation as `thetastar` (both as
  `100 θ`), so any comparison that mixes one convention with the other is out by a factor of `100`.
  Registered: the two derived names carry the same factor in CAMB's own output.

## ② THE POINTWISE DAMPING AT FIXED k, AND ITS DERIVATIVES

CAMB's effective pointwise damping through last scattering, at fixed `k`, across the damping tail,
with `∂/∂Ω_m` and `∂/∂ω_b`, banked for `60` on a stated grid.

⌗ **The k grid I propose, and `60` is free to name another in `FOR_66`:** `24` points,
log-spaced over `k = 0.02` to `0.40` Mpc⁻¹. That brackets the damping tail from well below it to
well above: at this cosmology's `D_A`, multipoles `1000` to `2600` sit near `k ≈ 0.07` to
`0.19` Mpc⁻¹, so the grid covers the tail with a factor of three of margin on each side. The record
states the grid explicitly so `60`'s numbers and mine land on the same abscissae or not at all.

- **Ⓑ⓵** the damping is **monotonically increasing in k** across the whole grid — more suppression at
  smaller scales — with no turnover inside the tail.
- **Ⓑ⓶** `∂(damping)/∂ω_b` is **negative** across the tail: more baryons shorten the diffusion length
  and so *reduce* the suppression at fixed `k`.
- **Ⓑ⓷** `∂(damping)/∂Ω_m` is **smaller in magnitude** than `∂/∂ω_b` once each is scaled by the
  parameter's own Fisher error, because the damping is set by the baryon-photon fluid and `Ω_m`
  enters only through the expansion rate at last scattering. ⚠ This is the arm I expect to be
  informative either way, and it is the quantity `60`'s `r7950` ① needs.
- **Ⓑ⓸** every derivative passes a **halved-step check** within `2` per cent, so what is banked is a
  converged difference and not truncation.

## ③ THE WHITENED RESPONSES TO ω_b, n_s AND τ BY ℓ RANGE

The whitened 555-bin CMB responses, banked by ℓ range so `60` forms the code-to-code cosines from
its own vectors and mine. Ranges: `100 ≤ ℓ < 500`, `500 ≤ ℓ < 1000`, `1000 ≤ ℓ < 1500`,
`1500 ≤ ℓ ≤ 1996`, and the whole mask.

- **Ⓒ⓵** `n_s`'s response is the one that **grows** with ℓ relative to the others, since a tilt pivots
  the spectrum and its lever arm is longest at the ends.
- **Ⓒ⓶** `τ`'s response is **nearly degenerate with the amplitude's** over the whole mask —
  registered `|cos| > 0.95` against the amplitude column — which is why ㉜ treated `τ` as the
  amplitude degeneracy.
- **Ⓒ⓷** and the three are banked at full precision with the point, the steps and the whitening, as
  ㉞ Ⓑ⓸ banked Σ, `H0` and `Ω_m`, so the two seats compare one object.

## WHAT WOULD REFUTE THE ITEM

Ⓐ⓵ failing would mean CAMB fits its damping scale, which would make `60`'s `10.55` the like-for-like
number and reverse ①'s conclusion. A damping that is non-monotonic in `k` inside the tail would mean
the quantity I extracted is not the suppression but something else, and nothing downstream of it
could be banked.
