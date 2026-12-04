# r7950 (60) — RESULT

Order `r7949` (69), items ①–③.  Three modules, **31 gates, 0 failed**.
**ALL THREE REGISTERED CALLS ARE REFUTED, one of them was ill-posed as well, and three readings are
WITHHELD rather than published — each with the number that withholds it.**

---

## ⛔ THE HEADLINE IS NOT THE DAMPING

69 sent this revision after the pointwise damping, as the one carrier of `r7946`'s orthogonal `Ω_m`
tail that nobody had compared.  It parts — by `25` to `28` per cent — but **item ② found something
larger in the parameter 69's own reasoning leans on: the two codes' TILT responses are
ANTI-CORRELATED above `ℓ = 400`.**  `-0.7268` across the peaks and `-0.9822` in the tail, against
agreement below `400` at `+0.9147`.

⇒ *The `Ω_m` tail orthogonality is not the worst code-to-code disagreement on this axis.  `n_s`'s is,
and `n_s` is one of the two parameters whose freedom `r7948` ② showed takes `H0` out of the
instrument's degeneracy.*

## ① THE POINTWISE DAMPING PARTS BY `25` TO `28` PER CENT — MY CALL REFUTED

`pointwise.py`, 11 gates, 0 failed.  At fixed `k` across the `TT` tail, `d ln(−ln S)/dΩ_m`:

| | tail start | tail middle | mask edge |
|---|---|---|---|
| instrument | −1.354299 | −1.331578 | −1.310361 |
| CAMB | −1.811956 | −1.811956 | −1.811956 |
| apart | 25.2576 | 26.5116 | 27.6825 |

Converged to `0.015` per cent on halving.  `ω_b`'s own parts by `28.0717` to `34.2073` per cent.
And the two objects are not the same SHAPE, measured not argued: CAMB's log derivative is identical
at all three `k` because its effective damping IS one scale by construction, while the instrument's
varies across the tail.

**⛔ MY REGISTERED CALL IS REFUTED (I registered under `20` per cent) — AND MY REGISTRATION DID NOT
ENUMERATE THE STATE THE MEASUREMENT PRODUCED.**  I set `20` per cent for "not the carrier" and `40`
for "the carrier", and the answer landed in the gap.  *A disjunction that leaves a gap is not a
disjunction.*  Reported rather than resolved by picking whichever branch reads better.

**⛔ AND A FIRST FORM OF THIS MODULE HAD A CLAMP, NOT A FINDING.**  Each run built its own `k` grid
from its own projection distance and interpolated onto the centre's; at the window's ends the
neighbours' grids do not reach, `np.interp` CLAMPED, and the response came back `-0.4579`,
`-1.3325`, `-0.3870` — a middle three times its own ends, which no smooth function of `k` has.
Every point now evaluates at ONE shared `k` list and nothing is interpolated.

**⛔ AND ONE READING IS WITHHELD.**  Putting the damping difference against the tail's TOTAL response
needs `r7946`'s banked vectors as a ratio.  Those were built FOR COSINES, where every normalisation
cancels.  Used as a ratio they give the two codes' fractional tail responses `106.38` apart —
`-171.2144` against `-1.6095`, with no zero crossing in either model — which cannot be reconciled
with `r7946`'s own tail share ratio of `5.291842`.  **The share is not taken.**  Both readings are
recorded, and the check that would settle it is named: re-derive one tail bin's `d ln C/dΩ_m` in
each code from a fresh step and see which reading it reproduces.

## ② THE TILT RESPONSES ARE ANTI-CORRELATED ABOVE `ℓ = 400`, AND `τ` CANNOT BE ASKED

`others.py`, 10 gates, 0 failed, on `r7946`'s own axis and whitening.

| parameter | whole | below 400 | the peaks | beyond 1500 |
|---|---|---|---|---|
| `Σ` | +0.989926 | +0.9986 | +0.9974 | +0.9958 |
| `H0` | +0.990104 | +0.9637 | +0.9542 | +0.7067 |
| `Ω_m` | +0.945570 | +0.9937 | +0.6837 | −0.0387 |
| `ω_b` | +0.981473 | +0.9988 | +0.9849 | +0.9755 |
| **`n_s`** | **−0.248305** | **+0.9147** | **−0.7268** | **−0.9822** |
| `τ` | no cosine | — | — | — |

**⛔ `Ⓞ⓶`'s `n_s` HALF IS REFUTED, AND IT IS THE SHARPEST READING IN THE REVISION.**  I registered
`n_s` above `+0.9` in the tail because a tilt is a smooth power law both codes implement the same
way.  *The low-`ℓ` agreement is what establishes this as a SHAPE difference rather than a sign
convention: a flipped axis would be negative everywhere, not only above `ℓ = 400`.*  The `ω_b` half
holds — below `Σ`'s and above `Ω_m`'s.

**⛔ AND `τ` CORRECTS THE ORDER'S PREMISE.**  The instrument's `τ` CMB response is IDENTICALLY ZERO:
measured here from the live model at `max_abs 0.0`, and asserted off `binned(self, x4, sum_ev)`'s
own signature — four grid offsets and the sum, no optical depth — while CAMB's is `9.137755e+00`.
So the set 69 named reduces to **`ω_b` and `n_s`** on the CMB term, and `τ` reaches `H0` only
through the lensing half and its own prior.

⚠ **AND THE TWO SETS OF ROWS ARE NOT ON ONE BIN SET**, measured rather than glossed: this item's
ranges are a plain cut summing to all `555`, `r7946`'s are `99`/`363`/`87` summing to `549` — six
bins in no range, by a rule its record does not carry and that four plain conventions fail to
reproduce.

## ③ THE RULED DIRECTION IS A DIFFERENT OBJECT, AND MY CALL WAS ILL-POSED

`ruled.py`, 10 gates, 0 failed.  On `v = F⁻¹∇θ_*` the `F`-metric overlap needs no inverse in its
numerator, because `⟨e_p, v⟩_F = ∇θ_*|_p`, so
`share_p = ∇θ_*|_p² / (F_pp · ∇θ_*ᵀF⁻¹∇θ_*)`.  **The unit invariance 69 gave as the reason for the
ruling is MEASURED and not quoted:** rescaling a parameter's unit by `1000` and re-running the whole
construction moves every share by `7.772e-14`.

| | `H0` | `Ω_m` |
|---|---|---|
| ruled, CMB only | 0.027772 | below 1e-5 |
| ruled, full stack | 0.058106 | below 1e-5 |
| `r7946`, numerical | 0.948267 | 0.910571 |

**⛔ MY CALL IS REFUTED AND WAS ALSO ILL-POSED, WHICH MATTERS MORE.**  I registered the shares moving
under `0.05`.  But the ruled share and `r7946`'s are DIFFERENT OBJECTS — one is a parameter axis's
overlap with `F⁻¹∇θ_*` in PARAMETER space, the other the fraction of that parameter's RESPONSE lying
along an `ℓ`-rescaling in `C_ℓ` space.  *A move between them is a change of question, not a
correction of a number, and my registration assumed they were comparable.*

**⛔ TWO MORE THINGS WITHHELD.**  `Ω_m`'s share is reported as a BOUND, under `1e-5`, because at a
condition of `1e13` an inverse cannot carry a number that small.  And **my own conditioning test
refuted its own premise**: I expected the full stack four orders better conditioned, having read
that off the least eigenvalue (`1.488508e+01` against `6.011258e-08`) instead of the condition
number, which is `3.135505e+13` against `6.687052e+13` — a factor of two.  What the two metrics
agree on, `H0`'s share being a few per cent, is all that is taken from them.

⚠ **The reference side is built HERE on one construction with the instrument's and is NOT a re-read
of cc66's block**, whose record carries its row, its condition and its eigenvalue but not its
matrix.  If cc66's own re-read differs, that is for cc66 and this seat to settle.

---

## WHAT THIS REVISION LEAVES

- **The damping is implicated but not sufficient**, and the number that would settle its share is
  named rather than guessed.
- **`n_s` is the new question**, and it is bigger than the one this revision was sent after.  The
  two codes agree on the tilt below `ℓ = 400` and anti-correlate above it, which is a statement
  about how the instrument carries a primordial power law into the damping tail.
- **No edit to the instrument's bytes**, as ordered; nothing here needed one.
