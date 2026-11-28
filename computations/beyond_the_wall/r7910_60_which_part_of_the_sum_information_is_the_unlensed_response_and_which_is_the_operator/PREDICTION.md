# r7910 (60) — REGISTER BEFORE THE SPLIT: is the instrument's Σ information in the UNLENSED response or in the LENSING OPERATOR?

Order `r7909` (69) item ①. **Nothing below is measured. This file is committed and pushed before the
first split entry exists.**

## What is read

`σ(Σ)` **with all four other parameters FIXED**, amplitude marginalised, CMB only, the instrument's
`555` bins, the RIGHT derivative at Σ = `0`, at the control's own point from `r7888`'s record — the
same conditional width `r7904` reported as `0.0426369` eV — **split by where the Σ dependence enters
the model.**

The binned model is `m(s) = bin( ops(s) ⊗ spectra(s) )`, summed over the base and the four direction
terms, where `ops(s)` is `r7842`'s lensed-to-unlensed operator at that sum and `spectra(s)` is the
instrument's own unlensed solve at that sum. Both move with Σ. So:

| | the piece | how it is formed |
|---|---|---|
| `u` | the **UNLENSED** response | `ops` FROZEN at `ops(0)`, every spectrum varying with Σ |
| `v` | the **OPERATOR** response | every spectrum FROZEN at its Σ = `0` file, `ops` varying |

⛭ **Every Σ-dependent piece is split by the same rule** — the base rows and the four direction rows
alike, because all of them are built through the same `_bin_through(ops, spectra)`. Nothing is split
one way in one place and another way in another.

## ⛔ THE INFORMATION DOES NOT PARTITION, AND THAT IS STATED BEFORE IT IS MEASURED

`F_ΣΣ = A² dᵀP d` is **QUADRATIC** in the derivative `d`. With `d = u + v`:

        F_ΣΣ  =  A² [ uᵀPu  +  2 uᵀPv  +  vᵀPv ]

so the two sources contribute **three** terms and the cross term belongs to neither. ⇒ *This is
`r7874`'s lesson on the same shape: source terms ADD but a quadratic form in them does not. The
"split" the order asks for is therefore reported as three numbers, and the cross term is reported at
its own size rather than folded into either side or dropped.* **A share of `F_ΣΣ` that excludes the
cross term is not a share of anything, and none is reported.**

What IS reported per piece is the width that piece alone would give:
`σ_u = 1/√(A² uᵀPu)` and `σ_v = 1/√(A² vᵀPv)`, each the answer to *how well would Σ be measured if
only this channel carried it* — which is well defined, additive in information, and not a partition.

## The registered outcomes, with their bars

**`T`** is `(vᵀPv) / (uᵀPu)`: the operator's own information over the unlensed response's own.

| | outcome | criterion |
|---|---|---|
| `Ⓛ⓵` | the OPERATOR dominates | `T ≥ 3` |
| `Ⓛ⓶` | the UNLENSED response dominates | `T ≤ 1/3` |
| `Ⓛ⓷` | neither dominates | `1/3 < T < 3` |

| | the cross term | criterion |
|---|---|---|
| `Ⓨ⓵` | the cross term is MINOR | `abs(2 uᵀPv) < 0.1 × F_ΣΣ` |
| `Ⓨ⓶` | it is COMPARABLE | `0.1 × F_ΣΣ ≤ abs(2 uᵀPv) < 0.5 × F_ΣΣ` |
| `Ⓨ⓷` | it DOMINATES | `abs(2 uᵀPv) ≥ 0.5 × F_ΣΣ` |

⛭ **NON-EXCLUSIVITY AND SIGN.** `Ⓨ` is independent of `Ⓛ` and any pair may land. The cross term's
SIGN is reported: a negative cross term means the two channels partly cancel, and then each channel
alone is better than both together — which would be a fact about the model worth having, not an error.

## The expectation, with its grounds

- **STRONG grounds for `Ⓛ⓵`, the operator.** At fixed `Ω_m h²` the sum's CMB-only signature is
  mostly the suppression of lensing power, which shows up as reduced smoothing of the peaks; its
  effect on the unlensed spectra at these multipoles is small by comparison. ⚠ *The grounds are
  physical, not a measurement on this instrument, and this instrument's operator is formed at the
  reference cosmology, so what they license is the ORDERING, not the size of `T`.*
- **WEAK grounds for `Ⓨ⓵`.** Nothing measured here bears on the cross term; the registration fixes
  its bars because `r7874` showed a cross term in a quadratic form can be the larger part.
- ⚠ **AND WHAT A `Ⓛ⓵` WOULD AND WOULD NOT ESTABLISH.** It would say where this instrument's own Σ
  information sits. It would **not** by itself locate the deficit against the reference's
  `σ(Σ) = 0.0204` eV: that needs `cc66`'s same split on CAMB, its `⑳ ②`, which has not landed. The
  cross-pipeline reading is **named as waiting** either way.

## The controls, registered as gates

- `Ⓒ⓵` **THE BINDING ONE: `u + v` must equal the total.** The total `dm/dΣ` is the one `r7908`'s
  module already computes and `r7904` recorded; by construction the bilinear split is exact, so the
  two pieces must sum to it **to the floor of double precision** — and the gate reports the ratio of
  the departure to the total's own scale rather than demanding a bare zero, because the three
  quantities are summed in different orders. ⛔ *Without this the two pieces could be two
  re-implementations rather than two halves of one object.*
- `Ⓒ⓶` **`ops` and the spectra are each shown to be frozen where they are meant to be**, by
  evaluating the frozen object at two different sums and checking it does not move, and the varying
  one at the same two sums and checking it does.
- `Ⓒ⓷` **The conditional width reproduces `r7904`'s.** `σ(Σ)` with the other four fixed, computed
  here from the total derivative, must reproduce that record's `0.0426369` eV — the arm that ties
  this split to the block it is a split OF.
- `Ⓒ⓸` The point and the mask are `r7888`'s banked zero-sum node and the instrument's `555` bins,
  read out of the records and never typed. ⌗ *No conditioning bar is registered: `r7904` established
  that one on a Fisher block is unit-dependent.*

## And the ordered comparison that is NOT part of this registration

`r7909` also asks for the two early-ISW **response** columns side by side on the twelve bins — this
seat's from `r7906` against `cc66`'s now-banked CAMB side — and says to report the factor if the
instrument's response is the steeper. **Both sides are banked, so that comparison is readable**, and
it is carried in this revision as an ORDERED but UNREGISTERED section: it has no outcome glyph, no
bar of mine, and 69's own figure of about `2.6` is quoted as 69's rather than adopted as a criterion.
⌗ *`r7909` withdrew its own "14 per cent short" as two definitions rather than a shortfall, and the
levels now agree bin for bin, so what is left is a response difference and it is reported as one.*

## What this revision will NOT claim

- **No mechanism, no limit, nothing about the reference's own split**, which has not landed.
- ⚠ **The operator responds to Σ and to nothing else**, being formed at the reference cosmology with
  the total `Ω_m h²` held — 69's own description. So `v` is the response of a FIXED-COSMOLOGY ratio,
  and this revision does not treat it as the response a self-consistently lensed spectrum would have.
  **That is the repair 69's item ② would register, and it is not begun here.**
