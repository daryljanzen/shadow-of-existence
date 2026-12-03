# r7945+cc66 — ㉞: THE GN ROW REBUILT AS 60 ADVISES, AND THE WHITENED RESPONSE VECTORS

Registered **before a line of the computation exists**, on order `r7945` (69) item ㉞.

㉞ ① puts a specific defect to my ㉝ ② row: that differentiating the already-profiled prediction
double-counts the amplitude's own response. **I have read my own `gn_fisher.jacobian` before
registering, and it passes the SAME `A` to both perturbed points** — so on my reading the double
count is not in that build. ⛔ **But my reading of my own code is exactly the thing that cannot be
trusted here**, so every arm below settles it by MEASUREMENT: the row is built BOTH ways and the
difference is the size of the double-count, not an opinion about it.

## ① THE REBUILD, AND WHETHER ㉝ ②'s FINDING SURVIVES IT

- **Ⓐ⓵** the double-count is **absent from ㉝'s build**: re-profiling `A` at every perturbed point
  and differencing `A(θ)m(θ)` gives a row that differs from ㉝'s published row, while holding `A`
  and carrying it as its own column reproduces ㉝'s row exactly. Registered: the A-held rebuild
  reproduces ㉝'s `corr(Σ, H0) = −0.6603` to within `0.0005`, and the A-reprofiled build differs
  from it by more than `0.05` on at least one of the five. ⚠ If the two builds agree to better
  than `0.05` everywhere, the double-count is immaterial at this point and I will say so rather
  than claim a distinction that does not measure.
- **Ⓐ⓶** marginalising the 7×7 by inverting it **IS** the Schur complement: the Σ row from `F⁻¹`
  equals the row from `F_θθ − F_θA F_AA⁻¹ F_Aθ` to within `1e-10`. So ㉝ already removed the
  amplitude the way the order asks, under a different name.
- **Ⓐ⓷** there is **no `r_d` to carry**: this likelihood runs `mode = 'rd_camb'`, which takes CAMB's
  own `rdrag` as a PREDICTION rather than minimising over it. Registered: the BAO term's ruler
  equals `get_derived_params()['rdrag']` exactly, and no minimiser is called on it.
- **Ⓐ⓸** **the dimensionless pull, per parameter**, `|∂χ²/∂θ| / √(½ ∂²χ²/∂θ²)` at my point.
  Registered: the five parameters the profile minimised over (`H0`, `Ω_m`, `ω_b`, `n_s`, `τ`) have
  pull **below 1**, and Σ does NOT, because the point is a profile minimum at fixed Σ and nothing
  ever minimised the total in Σ. ⚠ Registered risk: `r7853`'s profile ran Nelder-Mead at
  `xatol=1e-3, fatol=5e-3`, which is loose enough that a pull above 1 on one of the five is
  possible; that would mean my point does not minimise the function I curve, and would be a finding
  about ㉝'s base point rather than about either estimator.
- **Ⓐ⓹** and the order's decisive question: ㉝ ②'s "a different object" finding **STANDS**, because
  the rebuilt row does not move toward ㉜'s Hessian rungs. Registered: the rebuilt row stays within
  `0.01` of ㉝'s on all five, so the worst gap to ㉜'s 1/8 rung stays above the `0.05` band.
- **Ⓐ⓺** and the dropped term is **measured, not named**: the diagonal of `rᵀW ∂²m/∂θ²` beside the
  diagonal of `JᵀWJ`, per parameter, as the fraction of the curvature Gauss–Newton discards.
  Registered: that fraction exceeds `10` per cent on at least one parameter — which is what a
  `χ²/dof` near 2 should produce, and what makes the two constructions different objects.

## ② THE WHITENED RESPONSE VECTORS, FOR COMPARISON WITH 60's r7946 ②

The CMB response to Σ, `H0` and `Ω_m` at the same point, whitened by the data covariance
(`L⁻¹ ∂m` with `L L ᵀ = C` over the 555 kept bins), with the `θ_*`-direction split.

- **Ⓑ⓵** Σ's whitened response is **strongly aligned** with `H0`'s: registered `|cos| > 0.9`. That
  alignment is what a `corr(Σ, H0)` of `−0.66` is made of, and its sign must be NEGATIVE under the
  sign convention I will state with the number.
- **Ⓑ⓶** and Σ's response is **less aligned with `Ω_m`'s than with `H0`'s**: registered
  `|cos(Σ, Ω_m)| < |cos(Σ, H0)|`.
- **Ⓑ⓷** the `θ_*`-direction carries **most of Σ's whitened response**: registered that the
  projection of Σ's response onto the `θ_*` direction is more than `50` per cent of its norm, since
  ㉝ ③ measured `dθ_*/dΣ` as nonzero and the acoustic angle is what the peaks see. ⚠ I am NOT
  registering the residual's direction.
- **Ⓑ⓸** and the three response vectors are banked at full precision with the point, the steps and
  the whitening, so `60`'s CAMB numbers and mine are compared on the same object rather than on two
  descriptions of it.

## WHAT WOULD REFUTE THE ITEM

If the A-held and A-reprofiled rows agree everywhere, then ㉝ ②'s construction was never at risk
and 60's warning, though right in general, does not bite at this point. If the rebuilt row moves to
within `0.05` of ㉜'s 1/8 rung, my "different object" finding WAS the double-count and I will say so
plainly: that is the outcome the order names and it would retract ㉝ ②'s headline.
