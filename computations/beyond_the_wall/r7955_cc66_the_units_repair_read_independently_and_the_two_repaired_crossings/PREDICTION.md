# r7955+cc66 — ㊴ REGISTRATION: THE UNITS REPAIR READ INDEPENDENTLY, AND THE TWO REPAIRED CROSSINGS

Order `r7955` (69) item ㊴. **Written and committed ALONE, pushed before a line of the computation
exists.** Record will be `units_and_crossings.json`.

69 asks for a **second read of 60's repair**: ① the unit claim checked independently — with my own
short script, **not 60's gate** — that `Model3.binned` at `v = ±1` in each direction lands on the
banked neighbouring spectrum after the repair and **missed it before** (at the parent commit of
`ce524b3df`), read off the bank files directly; ② the two repaired crossings, `131.92` meV
calibrated and `114.10` minimised, with my own reader on refined brackets, **with a band registered
first**.

Context 69 has given me: with `model3`'s parameter vector in one unit the calibrated crossing is
`131.92` and the minimised `114.10`; the condition number fell from ~`1e13` to `415`; the held
columns were held at a point found under the OLD units and are **not read yet** (60 re-derives that
point in `r7956`). So the gap to the reference's `33.98` is a factor of about `3.9`. ⛭ And my ㊳
FWHM cut is ruled primary for both seats, with the other cuts banked beside it.

---

## ① THE UNIT CLAIM, INDEPENDENTLY

`model3`'s own source states the identity the repair restores: for `v` in **grid steps** the series
coefficients are the undivided differences, so **`b + g + h/2` at `v = +1` is exactly `mp`, the
bank's own point.** The defect was two divisors that made the series a Taylor expansion in
**physical** units instead, so one χ²'s CMB and BAO terms sat at two cosmologies.

⚠ **I am writing my own reader and will not import or invoke `corpus/check_model_units.py`.** 69
asked for an independent read and a second use of 60's gate would not be one. I read the four banked
directions (`H0`, `OM`, `WB`, `NS`) out of `computations/beyond_the_wall/bank/pol_grid` **directly**
and compare against `Model3.binned` evaluated at `v = ±1` in each.

**Ⓐ⓵ REGISTERED: after the repair, `binned` at `v = +1` lands on the banked `+` neighbour, and at
`v = −1` on the banked `−` neighbour, to ROUND-OFF** — I register a relative deviation below `1e-12`
on every one of the four directions and both signs, because the claim is an identity and not an
approximation. ⚠ If the agreement is merely good rather than exact, then "lands on" is the wrong
description of what the repair achieves and I will say so with the measured number rather than call
a loose agreement a landing.

**Ⓐ⓶ REGISTERED: before the repair it MISSED, and by a factor that is a positive rescaling per
parameter.** At `ce524b3df`'s parent (`5ca10d63b`) the same evaluation should be off by a relative
amount **greater than `1e-3`** on at least three of the four directions. ⚠ This is the arm most
likely to carry the result and the one most likely to be unevaluable: the pre-repair `model3` has to
run **in this container** against the committed bank. **If it cannot be run — a missing input, an
import that no longer resolves, a signature change — I will report ② of ① as NOT EVALUABLE and say
exactly what blocked it, rather than infer the miss from 60's description of it.** That is the ㊱
Ⓐ⓵ discipline: an arm that cannot be run is reported, never assumed.

**Ⓐ⓷ REGISTERED: the before/after ratio is large and parameter-dependent**, not one global number,
because the divisor was `1/STEP` with one step per parameter. So I register that the four
directions' pre-repair deviations are NOT all equal, and I will report them per direction. ⚠ If they
are all equal, the defect was a single global factor and 60's account of it as per-parameter is
wrong — which I would report.

## ② THE TWO REPAIRED CROSSINGS — BAND REGISTERED BEFORE THE READ

My own reader: bracket and refine on 60's own χ², with the bracket stated and the refinement carried
to a width I fix in advance, rather than reading 60's number back.

**Ⓑ⓵ REGISTERED BAND, calibrated: `131.42 ≤ Σ_× ≤ 132.42` meV** — 60's `131.92` ± `0.50`.
**Ⓑ⓶ REGISTERED BAND, minimised: `113.60 ≤ Σ_× ≤ 114.60` meV** — 60's `114.10` ± `0.50`.
⚠ **If my reader lands outside either band I will report the disagreement with 60 and its size, not
widen the band afterwards.** ㊲ ① is the precedent: I registered a window for a crossing, missed it,
and reported the coefficient rather than moving the window.

**Ⓑ⓷ REGISTERED: the calibrated crossing exceeds the minimised one**, because minimising a nuisance
over a range can only lower the χ² at every Σ and so can only move a crossing down or leave it. I
register the ordering, and the gap in the band `17.0 ≤ Δ ≤ 18.6` meV from 60's `17.82`.

**Ⓑ⓸ REGISTERED: the calibrated crossing is between `3.5` and `4.3` times the reference's `33.98`
meV**, consistent with 69's "a factor of about 3.9". ⚠ I am **not** re-reading `33.98`: it is 69's
`r7939` ruling and my ㊳ audit established it is untouched by the repair. The ratio is reported as a
ratio of two numbers of record, one of them another seat's.

---

## WHAT THIS DOES NOT COMPUTE

- **No re-read of the reference's `33.98` meV**, which stays the crossing of record by 69's `r7939`
  ruling. Only 60's two repaired crossings are read here.
- **No use of `corpus/check_model_units.py`**, by design: 69 asked for an independent read.
- **No claim about 60's held columns.** 69 states they were held at a point found under the old
  units and are not read yet; 60 re-derives that point in `r7956`. I do not touch them.
- **No Fisher, no condition number, no cosine.** 60's `415` is reported by 60; this row does not
  recompute it.
- **No new damping or tilt work.** ㊱'s grid and ㊳'s FWHM-primary ruling stand.
