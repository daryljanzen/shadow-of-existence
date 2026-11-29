# r7914 (60) — REGISTERED BEFORE THE MEASUREMENT: THE UNLENSED Σ RESPONSE *AWAY* FROM ZERO, AND WHETHER THE INFORMATION IT CARRIES AGREES WITH THE RIGHT DERIVATIVE AT ZERO

Order `r7911` (69) item ②. **This file is committed AND PUSHED before the first difference quotient
exists.** Nothing below is a measurement.

## The object, stated so it cannot be swapped later

The scorer is `model3.Model3('lcdm')` — the quadratic Taylor model with a cubic spline in Σ that
every limit on this line is read on. ⚠ *So this is the instrument AS USED, and it inherits that
interpolant's error; the banked arms it reads were generated at the sums `0`, `0.06`, `0.15`, `0.30`,
`0.45` and `0.60` eV.*

**THE UNLENSED RESPONSE IS THE ONE `r7910` DEFINED**, and it is defined the same way here so the two
are comparable: the lensing operator is **frozen at its zero-sum form** and only the spectra vary.
⌗ *The alternative — letting the operator move — is the TOTAL response, which is a different object;
`r7910` measured both and found the operator carrying `0.063566` of the unlensed channel's
information with an adverse cross term.*

For each Σ in `{0.06, 0.15, 0.30}` eV, on the instrument's own `555`-bin mask:

    q(Σ)  =  [ bin(ops(0) ⊗ spectra(Σ))  −  bin(ops(0) ⊗ spectra(0)) ] / Σ

and the information that difference quotient carries, with the amplitude **profiled out** exactly as
`chi2_cmb` profiles it and as `r7904` and `r7910` formed it:

    I(Σ)  =  A² · q(Σ)ᵀ P q(Σ) ,      P = F − F m mᵀF / (mᵀF m)

with `A`, `m`, `F` and `P` all formed at the zero node, so that the three quotients are scored
against ONE metric and the comparison between them is not a comparison of three metrics.

**THE REFERENCE POINT IS `r7910`'s OWN NUMBER:** `I(0⁺)` = `565.132365`, the information in the
unlensed RIGHT DERIVATIVE at Σ = `0`. *It is read out of that record rather than recomputed, and a
control below checks it is reproduced by this module's own code path.*

## Registered outcomes — the shape across the three sums

On `T₁ = I(0.30) / I(0.06)`:

- **`Ⓜ⓵`** the information **GROWS** with the sum: `T₁ ≥ 1.20`
- **`Ⓜ⓶`** it **FALLS**: `T₁ ≤ 0.8333` (that is `1/1.20`)
- **`Ⓜ⓷`** it **HOLDS** across the band: `0.8333 < T₁ < 1.20`

## Registered outcomes — the bottom end, which is what the order is really asking

On `T₂ = I(0.06) / I(0⁺)`, the finite quotient over the lowest interval against the derivative at the
boundary:

- **`Ⓝ⓵`** they **AGREE**: `0.90 ≤ T₂ ≤ 1.10`
- **`Ⓝ⓶`** the derivative is **HIGHER** than the secant: `T₂ < 0.90`
- **`Ⓝ⓷`** the derivative is **LOWER**: `T₂ > 1.10`

**The two axes are independent and any pair may fire.** A `Ⓜ⓷ + Ⓝ⓶` would say the response is
steady away from zero and the derivative at zero overstates it, which is the shape the order's own
reading names.

## The grounds, separated

- **WEAK for `Ⓜ⓷`.** At fixed total matter density the suppression of small-scale power by a massive
  species is close to linear in the sum over this range, so a difference quotient should be nearly
  flat; but this instrument's Σ dependence is a cubic spline through six nodes, and `r7908` measured
  `σ(Σ)` falling monotonically along the profile rather than holding — *which is a statement about
  the full block and not about this channel, so it is grounds for expecting SOME trend and not for a
  direction.*
- **WEAK for `Ⓝ⓵`.** A smooth near-linear function has its secant over `[0, 0.06]` close to its
  derivative at `0`. ⚠ *But Σ = `0` is a BOUNDARY of the clamp, the derivative there is one-sided and
  is taken off a spline whose first interior node is at `0.06`, so the two quantities are not forced
  to agree and a departure would be information about the interpolant rather than an error.*
- **NONE either way on which of `Ⓝ⓶`/`Ⓝ⓷` fires if `Ⓝ⓵` does not.** A plausible story runs each
  way — a spline's one-sided end derivative can overshoot or undershoot its first secant depending on
  the curvature it fits — *and a story that runs both ways is not grounds.*

## Controls, registered with the outcomes

- **`Ⓒ⓵` BINDING:** as Σ → `0` the difference quotient must approach the right derivative. Measured
  as `I` on the quotient over `[0, 0.06]` against `I(0⁺)`, this is `T₂` itself, so the control is
  that the module's own `I(0⁺)` reproduces `r7910`'s recorded `565.132365` — **entry for entry
  through this module's code path, not by copying the number.** *Without it a departure at the bottom
  could be two implementations rather than one object.*
- **`Ⓒ⓶`** the operator is shown FROZEN and the spectra shown VARYING, on the objects themselves: the
  frozen operator must differ from itself by exactly zero across the three sums, and the spectra must
  not.
- **`Ⓒ⓷`** the mask and the metric are the records' own — `555` bins, and the zero node of `r7888`'s
  own banked grid — read out and never typed.
- **`Ⓒ⓸`** every quotient is formed on the SAME bin set, so the three informations are comparable;
  and `P` is checked to annihilate `m`, which is what "amplitude profiled out" means.

## What will NOT be claimed

- ⚠ **No comparison against CAMB.** `cc66` gives that side's three numbers and they have not landed.
  **Whatever this measures, the cross-pipeline reading is NAMED AS WAITING.** ⌗ *And the order's own
  conditional — that agreement away from zero but not near it would put the deficit in low-mass
  behaviour — is a reading about BOTH sides, so it cannot be drawn from this side alone.*
- **No attribution to the momentum binning or to the interpolation.** Those are the two candidates
  the order names; distinguishing them needs a run at a different binning or a different node set,
  and neither is done here.
- **No limit and no mechanism.** `r7888`'s `193.545` meV is untouched.
- ⚠ **And the convention `r7912` established stands over all of this:** the bank holds the TOTAL
  matter density, removes `ω_ν` from the clustering matter alone, and carries the strictly massless
  neutrino perturbations. *Every number this revision produces is a number about THAT instrument.*
