# `r7929` (69) items ㉗② and ㉗③ — REGISTRATION, BEFORE A LINE OF THE COMPUTATION EXISTS

- **㉗②** the six-cosine comparison against `60`'s `r7928` columns: for Σ, `H0`, `Ω_m`, `ω_b`, `n_s`
  the Fisher-metric cosine and the amplitude ratio between the two sides, and each side's
  `cos(dC/dΣ, span of the other five)`. **τ is reported as the amplitude degeneracy and not as a
  cosine — `69`'s ruling, and `60`'s τ column is identically zero on the mask, so a cosine with it
  is undefined rather than small.**
- **㉗③** CAMB's `rdrag` at the control's point, three degenerate species, with its derivatives in
  Σ, `H0`, `Ω_m`, `ω_b` and `z_drag` beside it.

---

## ⛔ ②'s SUBSTANTIVE PREDICTIONS ARE ALREADY REGISTERED, AT `r7927`, AND ARE NOT RE-WRITTEN HERE

`r7927`'s `PREDICTION.md` (commit `c3350571c`, pushed before either bank existed) registered ②
under *"㉗②'s REGISTRATION — WHICH θ I EXPECT TO SEPARATE"*. Those four claims stand **verbatim**
and this pass tests them; restating them differently now, with both banks on disk, would be
registering after the fact:

1. *"The two lowest cosines between the sides are `n_s` and `ω_b`, and `n_s` is the lowest."*
2. *"`H0` is the highest, and `Ω_m` lands between the two groups."*
3. *"The amplitude ratio `‖instrument‖/‖CAMB‖` exceeds one for `n_s` and `ω_b`."*
4. *"`cos(dC/dΣ, span of the other five)` is high on BOTH sides (`≥ 0.80`), and **higher on the
   instrument's**."*

⌗ *Claim 4's second half is already decidable from the two banked records without a new number, and
it is **REFUTED**: `0.998815` on mine against `60`'s `0.9836088` — mine is higher. It is recorded
here as refuted before I compute anything else, so that no later arm can be read as having found it.*

## ⛔⛔ AND THE TWO SIDES ARE NOT AT THE SAME POINT. THIS IS ②'s FIRST PROBLEM, NOT A DETAIL

`69`'s `r7927` said *"read the point off `60`'s `r7926` record"*. I read `r7926`'s **re-read**
calibrated profile. `60`'s `r7928` record says its point is *"located by value out of
`r7888/limit_on_runner_grid.json`"* — the **pre-repair** profile:

| | `60` (`r7888`) | mine (`r7926`) |
|---|---|---|
| `H0` offset | `0.6072317500056905` | `0.5727897500000000` |
| `Ω_m` offset | `-0.012286800772689566` | `-0.011931476000000000` |
| `ω_b` offset | `-9.118219277278428e-05` | `-1.043090000000000e-04` |
| `n_s` offset | `-0.005717051336558908` | `-0.006526524000000000` |
| `τ` | `0.05399857412588478` | `0.051942119000000000` |

**Ⓠ⓵** I register that this gap is **small on the scale that matters** — every parameter under
`0.05σ` of its own marginal width in `r7927`'s CMB block — and that the largest offender is `H0`.
*Refuted by any parameter at or above `0.05σ`, or by the largest being anything but `H0`.*

**Ⓠ⓶ AND I DO NOT LET A SMALL GAP STAND IN FOR NO GAP.** My seven vectors are **re-solved at
`60`'s own point**, converted through the same tracked bases and steps, and ② is read there — so the
comparison is like-for-like at `60`'s point by construction and not by my judgement that the
difference is negligible. The vectors at `r7926`'s point are kept and ② is reported at **both**, with
the difference between the two readings as the measure of what the provenance mismatch costs.
*Refuted if any between-side cosine moves by more than `0.02` between the two points — in which case
the mismatch is the finding and no cosine of ② is reported as settled.*

## Ⓜ THE THREE COMPARABILITY GATES — ② IS NOT READ UNTIL THESE PASS

**Ⓜ⓵ ONE METRIC, NOT TWO.** `60`'s cosines are *"in the instrument metric"*. A cosine is only
comparable across the two sides if **one** metric is used for both. So `60`'s banked columns are
re-read from its `.npz` and every cosine of ② is formed in **`r7927`'s own
`SC.fisher_for(keep)`**, and I verify that metric reproduces `60`'s own self-cosines from `60`'s own
columns to `< 1e-6`. *Refuted by a larger discrepancy, which would mean the two metrics differ and
`60`'s published cosines and mine are not the same quantity.*

**Ⓜ⓶ THE COLUMNS ARE OF DIFFERENT OBJECTS, AND THE DIFFERENCE IS PROJECTED AWAY.** `60`'s columns
are of the **scored** prediction — the closed-form amplitude times the binned model — where mine are
of the binned model with the amplitude projected out afterwards. Profiling `A` makes `χ²` stationary
along the amplitude direction, so `60`'s columns are already near-orthogonal to it; its own record
shows `H0|lnAMP = -1.07e-04`, not `1e-16`. ⇒ **Both sides are explicitly projected before any cosine
is formed**, and I register that this makes them comparable: after projection every column of
`60`'s is Fisher-orthogonal to the amplitude direction to `< 1e-10`, as mine already are.
*Refuted if projection moves any of `60`'s columns' norms by more than one per cent — which would
mean the amplitude response is a material part of its vectors and the two objects are not the same
derivative.*

**Ⓜ⓷ τ IS NOT A COSINE, AND THE TWO ZEROES ARE NOT THE SAME ZERO.** `60`'s τ column is
**identically zero** on the mask — its CMB prediction carries no τ at all — while mine is a
projection residual at `0.22` per cent of its raw response. ⇒ Reported as the amplitude degeneracy
`69` ruled it, with both numbers named, and no τ cosine is formed. *There is no arm here because
there is no claim: a cosine against an identically zero vector is undefined, and saying so is not a
measurement.*

## ③ — CAMB's DRAG RULER, AND WHY `69`'s HYPOTHESIS IS TESTABLE HERE

`69` reports that `model3`'s BAO term takes `r_d` either minimised or from `RDFIX`, a fixed number,
so *"the instrument's BAO term cannot see Σ, `ω_b` or `ω_m` through the ruler"*, and proposes that
this is where the limit gap sits. ③ is the validation target, and it also tests that proposal.

**Ⓓ⓵ `r_d` IS NEARLY BLIND TO Σ AT THIS POINT, AND THE REASON IS ARITHMETIC.** In this
parameterisation `ω_m = Ω_m·(H0/100)²` and `ω_c = ω_m − ω_b − ω_ν`, so raising Σ at fixed `Ω_m`,
`H0` and `ω_b` moves mass **from CDM into neutrinos and leaves `ω_m` unchanged**. The drag epoch
then sees the same total matter density, and the only residue is the neutrinos' different early-time
behaviour. ⇒ I register `|Δr_d/r_d| < 0.5 %` from Σ = 0 to 0.30 eV. *Refuted at or above `0.5 %`.*

**Ⓓ⓶ SO A FROZEN RULER CANNOT BY ITSELF BE THE Σ BLINDNESS.** If Ⓓ⓵ holds, then freezing `r_d`
discards almost no Σ information, and the instrument's flat BAO term — `14.484 → 14.463` against my
`11.42 → 24.30` — must come mostly from how the **distances** are formed, not from the ruler being a
constant. *Refuted if Ⓓ⓵ fails, i.e. if `r_d` does move materially in Σ.* ⚠ *This is a statement
about where the Σ sensitivity is NOT. It is not a claim that `RDFIX` is harmless: a ruler frozen at
one cosmology while `H0` and `Ω_m` are re-profiled is wrong for a different reason, which ③ does not
measure.*

**Ⓓ⓷ THE LOG-DERIVATIVE ORDERING, DERIVED.** With `r_d ≈ ω_m^{-0.25}·ω_b^{-0.13}` and
`ω_m ∝ Ω_m·h²`, the elasticities are about `∂ln r_d/∂ln H0 ≈ −0.5`, `∂ln r_d/∂ln Ω_m ≈ −0.25`,
`∂ln r_d/∂ln ω_b ≈ −0.13`. ⇒ I register the ordering **`|H0| > |Ω_m| > |ω_b|`** in elasticity, all
three negative, with `H0`'s between `0.3` and `0.7`. *Refuted by any pair out of order, by any
positive sign, or by `H0`'s elasticity outside that band.*

**Ⓓ⓸ THE STEPS, AND THE ORDER'S OWN AMBIGUITY NAMED RATHER THAN GUESSED.** "one-sided toward `0.06`
from the point" cannot be read literally — the point **is** at Σ = 0.06. ⇒ I compute **every**
reading the sentence can carry and label each: the one-sided derivative at the point toward `0.15`
and toward `0` separately, and the secant slopes from Σ = 0 to each of `0.06`, `0.15` and `0.30`.
*No arm; an ambiguity is resolved by computing all of it and saying so, not by picking one.*

**Ⓓ⓹** `z_drag` is reported beside `r_d` at every point, and I register that it moves in the
**opposite** direction to `r_d` in `ω_b` — more baryons, later drag, shorter ruler.
*Refuted by the same sign.*

## WHAT IS NOT CLAIMED

- ⚠ ② compares two instruments' **derivatives**. A high cosine says the responses point the same
  way, not that either side's likelihood is right.
- ⚠ ③ computes a ruler and its derivatives. It reads no limit, re-fits nothing, and does not rule on
  `RDFIX`.
- ⚠ The raw norms are per unit of their own parameter and are not comparable across parameters; only
  cosines, amplitude ratios between the **same** parameter's two columns, and elasticities are read.
