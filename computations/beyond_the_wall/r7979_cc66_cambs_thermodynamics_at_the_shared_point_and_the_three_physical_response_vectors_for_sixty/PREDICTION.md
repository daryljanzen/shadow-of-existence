# r7979 (cc66) — ㊼: CAMB's thermodynamics at the shared point, and three physical response vectors for 60

Order: `FOR_CC66.md` ⚑ `r7979` (69), item ㊼, two items. **Registered before a line of either
instrument exists.**

## What I have ALREADY OBSERVED, so the registration is honest

- 60's shared ⒜ point, from the order and from `r7976`'s own cache: Σ = 0, `H0 = 68.0372665`,
  `Ω_m = 0.30267205`, `ω_b = 0.0222067339`, `n_s = 0.9572983225`, `τ = 0.0559551232`.
- My own Σ = 0 optimum, banked at `r7939` and read at `r7975`: `H0 = 68.62531028`,
  `Ω_m = 0.29899472`, `ω_b = 0.02249767`, `n_s = 0.96811913`, `τ = 0.05620504`, with
  `χ²_CMB = 584.41972850`. **These are two different points and item ① is at 60's, item ② at
  mine**, as the order sets it out.
- From `r7977` ①, my own measurement: below ℓ 800, `N_eff` takes `0.401254` of 60's Δ alone, `Y_He`
  `0.298091`, `θ*` `0.269564`. That is the evidence I will use to choose ②'s damping template, and
  the choice is therefore **not** a prediction.
- 60's `r7978`, from the order: its pull peaks at ℓ 500–800 while its shape difference peaks at
  ℓ 200–500, and in 500–800 TE's difference is a shift in ℓ. Nothing of that is recomputed here.

## ① The thermodynamic bank, at 60's point

One CAMB solve at the ⒜ point in the same configuration `r7923`'s module builds, then read off:
`z*`, `H(z*)`, `r_s(z*)`, `r_D(z*)`, `θ*`, `θ_D`, `θ_D/θ*`, the visibility function's peak and
width **in both z and conformal time**, and `T_CMB`, `N_eff`, `Y_He` **as actually set** rather than
as assumed. Then `d(θ_D/θ*)/dN_eff` at that point, so 60 can convert its difference into an
equivalent `N_eff` shift.

- **Ⓐ⓵** The visibility peak sits at a HIGHER redshift than `z*` as CAMB defines it. *Weak: `z*`
  is the optical-depth-unity surface and the peak of the visibility need not coincide with it, and
  I register which way round I expect them before measuring.*
- **Ⓐ⓶** `θ_D/θ*` comes out between `0.2` and `0.5`. *A range wide enough to be no achievement
  and narrow enough to catch a unit slip, which is what it is for.*
- **Ⓐ⓷** `d(θ_D/θ*)/dN_eff` is **positive**: more relativistic species damp more, at fixed
  everything else CAMB holds fixed here.
- **Ⓐ⓸** The two-sided and one-sided estimates of that derivative agree to better than `5` per
  cent, so the number I hand 60 is a derivative and not a step artefact.
- **Ⓐ⓹** The visibility width in z is between `50` and `150`.

## ② The three response vectors, at MY Σ = 0 optimum

Whitened on 60's own `555` mask with the whitening `model3` supplies — the same `W`, `F` and mask
this seat used at `r7977`, so 60 can orthogonalise them against its own vectors without a change
of metric. Three responses, each a central difference at a declared step, banked as a `.npz`:

1. **θ\*** — `H0` varied at FIXED `ω_b` and `ω_c`, which is the order's own prescription.
2. **the primordial amplitude** — `A_s`.
3. **the damping scale** — and **the choice is reasoned from `r7977`'s own measurement, not
   guessed**: `N_eff` at fixed `θ*` is the one I will take, because `N_eff` took the largest alone-
   fraction of 60's Δ below ℓ 800 (`0.401254` against `Y_He`'s `0.298091`), and holding `θ*` fixed
   is what makes it a damping direction rather than a geometry one. `Y_He` is banked **beside** it
   so 60 can check that the two agree about the direction, and the record says which is which.

- **Ⓑ⓵** The amplitude response is NOT a pure rescaling of the model: its whitened cosine against
  the model vector itself is below `0.999`. *Because lensing enters the lensed spectra nonlinearly
  in `A_s`, so a pure scaling would be a bug, not a result.*
- **Ⓑ⓶** The θ\* and damping responses are **not** near-degenerate on this mask: their whitened
  cosine has magnitude below `0.9`.
- **Ⓑ⓷** `N_eff`-at-fixed-`θ*` and `Y_He` agree about the damping direction, with a whitened
  cosine above `+0.5`. *If this fails, the two knobs are not the same direction on this mask and
  60 must be told which one it is holding.*
- **Ⓑ⓸** Each response is dominated by `ℓ > 800` EXCEPT the amplitude's, measured as the share of
  whitened norm above and below that multipole.
- **Ⓑ⓹** All three responses have a larger whitened norm in TT than in TE on this mask.

## Budget and idempotency

**At most 20 CAMB solves**, one closed run, each cached by its own key in `thermo.npz` /
`responses.npz` so a re-run skips what is done. Steps declared in the modules and recorded in the
output.

**No limit, no crossing and no width is formed, and nothing of 60's is recomputed.** Item ② is a
bank handed over, not an analysis: 60 orthogonalises, and this pass draws no conclusion from the
three vectors beyond the registered reads above.
