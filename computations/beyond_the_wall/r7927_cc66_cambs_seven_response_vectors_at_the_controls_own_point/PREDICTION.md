# `r7927` (69) item ㉗ — REGISTRATION, BEFORE A LINE OF THE COMPUTATION EXISTS

Order `r7927`, item ㉗ ① (**this pass**) and ② (**registered here, computed only when both sides
are banked, as the order says**).

- ㉗ ① CAMB's seven per-bin response vectors `dC/dθ`, `θ ∈ {Σ, H0, Ω_m, ω_b, n_s, τ}` plus the
  amplitude direction, lensed CMB, 555 bins, amplitude projected, at **the control's own point at
  Σ = 0.06 eV**, three degenerate species, one-sided toward `0.15` for `Σ` and central for the rest.
  Steps recorded. `60` banks the instrument's seven at the same point.
- ㉗ ② the Fisher-metric cosine and amplitude ratio per `θ` between the two sides, and on each side
  the cosine between `dC/dΣ` and the span of the other five. **Not computed in this pass.**

---

## THE POINT, AND HOW IT IS OBTAINED RATHER THAN RESTATED

**The control is the `lcdm` arm.** `limits_nuhier.py:334` builds `M6.Model6('lcdm')`, `r7926`'s
`limit_split.py:64` the same, and `limit_split.json` records `amp_prim = 8.404284135e-10`, which
`r7926`'s `RESULT.md` table gives as the **`lcdm`** composite's factor. `r7926`'s `PREDICTION.md:89`
calls `ns = 1.015066` "the control's"; that is the `cr` arm's tilt by the same table, and the three
tracked reads above outrank the one line of prose. **If the `cr` arm is what `69` means, every number
of ① is at the wrong point and the whole pass is void** — so this reading is stated first and loudly,
not buried.

**`60`'s record itself is not in the repository.** `limit_split.py:34` reads
`r7884_60_*/limits_nuhier.json`, which `limits_nuhier.py` writes **beside itself** and rewrites on
every run; it is untracked and absent from this container, as is the `_legs/` composite the model is
built on. ⇒ So the point is obtained by **re-running `limits_nuhier.py` whole and unmodified** — it
assembles `_legs/` from the *committed* banks and writes the record — and the point is read from
`record['calibrated']['x_at_node']['0.06']`. Its cold starts are seeded (`_cold(seed=7870)`) and
Nelder–Mead is deterministic, so the re-run is expected to reproduce `60`'s numbers, not merely
resemble them.

**The offsets are grid-step offsets, and the conversion is tracked.** `model6.py:9` —
`x = [H0, OM, WB, NS (grid-step offsets), Sum (eV), tau]`. Both generators that made the grid,
`r7870/gen_pol_nufd_only.sh:32-34` and `r7884/gen_pol_nuhier.sh`, carry the same bases and steps:

| | `lcdm` base | step |
|---|---|---|
| `H0` | `67.40` | `2.0` |
| `Ω_m` | `0.3150` | `0.0150` |
| `ω_b` | `0.0224` | `0.0008` |
| `n_s` | `0.965` | `0.020` |

and `r7870`'s own offset legs are generated at `base ± step` in those same variables, so
`physical = base + offset × step` is exact and not a calibration of mine. `τ` is `x[4]`, already
physical.

## Ⓟ THE POINT'S OWN GATE — AND NOTHING IS REPORTED IF IT FAILS

**Ⓟ⓵** The re-run's own split at that point reproduces `r7926`'s **tracked** `limit_split.json` row
at `Σ = 0.06` on every term — `cmb 537.4440199353805`, `lensing 9.00260308895895`,
`bao 14.481375174527557`, `tau 0.08642599880806756`, `total 561.0144241976751` — to `< 1e-6`
absolute. *Refuted by any term off by more.* ⚠ **If Ⓟ⓵ fails, ① reports no response vector at all**:
a vector at a point I cannot show is `60`'s point answers nothing, and the failure is the result.

**Ⓟ⓶** At `Σ = 0.06` CAMB builds **three massive species in one degenerate eigenstate and zero
massless**, read off the `CAMBparams` object and not off the argument list (`r7923` ruling ⑴).
*Refuted by any other configuration.*

## WHAT IS COMPUTED, DEFINED SO IT CANNOT DRIFT

`C(θ)` is the binned lensed-CMB vector `SC.bin_three(ls, Dtt, Dte, Dee)` on the instrument's own
mask — `BIN_LO ≥ 100`, `BIN_HI ≤ 1996`, blocks TT/TE/EE — which is **555** bins, 185 per block
(`r7903` ⑲①). The metric is that mask's own `SC.fisher_for(keep)`; `⟨u,v⟩ ≡ uᵀFv` throughout, so a
"norm" below is `√(vᵀFv)` and a "cosine" is `⟨u,v⟩/(‖u‖‖v‖)`. The CAMB build is `r7923`'s
`ref555_deg` **imported, not re-typed**, so the solve is identical to ㉕'s by construction.

The amplitude enters the likelihood as `A·C`, so the amplitude direction is `dC/d ln A = C` itself.
"Amplitude projected" is `v⊥ = v − (⟨v,C⟩/⟨C,C⟩) C` for each of the six.

Steps: `Σ` **one-sided** `0.06 → 0.15` (`h = 0.09`), with a halving ladder for convergence; the other
five **central**, at `h = ` half the grid step for the four the instrument shares
(`H0 1.0`, `Ω_m 0.0075`, `ω_b 0.0004`, `n_s 0.010`) and `τ ± 0.005`. Every step is recorded beside
its vector.

## Ⓡ THE REGISTERED READS OF ① — each with its refuter

**Ⓡ⓵ STRUCTURAL.** The projection is exact: `|⟨v⊥, C⟩| / (‖v⊥‖‖C‖) < 1e-10` for all six, and the
amplitude direction's own projection is identically zero. *Refuted by either.*

**Ⓡ⓶ THE ORDERING, AND IT IS THE REAL TEST.** `r7923` measured which parameter's freedom costs
`σ(Σ)` the most on the reference's full likelihood: holding each in turn tightens `Σ` in the order
**`H0 > Ω_m > τ > n_s > ω_b`**, a factor `17.27` between the ends. A degeneracy is a cosine, so I
register that **the Fisher-metric cosine `|cos(dC/dΣ, dC/dθ⊥)|` falls in that same order**, with
`H0` the largest. *Refuted by any adjacent pair out of order.*
⚠ **Two differences could reorder it and that is why it is worth registering:** `r7923`'s ordering is
on the **full** likelihood (555 + lensing + BAO + `τ` prior) at the **reference's** point with `A`
free; this is **CMB-only** at the **control's** point. I register the ordering anyway and will report
which differences moved it.

**Ⓡ⓷ THE Σ–SPAN COSINE, DERIVED AND SHARPENED.** `r7923` measured `σ_marg/σ_cond = 2.650189` at
matched step on the full likelihood. For one parameter against a span,
`σ_marg/σ_cond = 1/√(1−cos²)`, so that ratio **is** `cos = √(1 − 1/2.650189²) = 0.926077`. I register
`cos(dC/dΣ, span{H0, Ω_m, ω_b, n_s, τ}⊥) ≥ 0.926`, i.e. **higher than the full likelihood's**,
because BAO and the lensing bandpowers — the two terms that break the `H0`–`Ω_m`–`Σ` degeneracy —
are absent here. Band `0.926`–`0.995`. *Refuted below `0.926` (the derived value), and the structural
claim "`Σ` is strongly degenerate" is refuted below `0.80`.*

**Ⓡ⓸ CONVERGENCE OF THE ONE-SIDED STEP.** Halving `h = 0.09` moves `‖dC/dΣ‖` by `< 15 %` and the
cosine between successive rungs stays `> 0.999`. *Refuted by either.* ⚠ *Registered knowing a
one-sided difference carries `O(h)` error where the others carry `O(h²)`, and that at `r7923` the
`eighth` rung moved `1.43 %` where the `quarter` moved `14.16 %` — my noise-amplification account of
that was wrong then, so no account of the ladder's shape is claimed here, only the bound.*

## ㉗ ②'s REGISTRATION — WHICH `θ` I EXPECT TO SEPARATE

`69`'s own reading: the instrument's `Σ` absorbers are **`n_s`, `ω_b` and `Ω_m` jointly** (`60`'s
`r7924`); the reference's are **`H0` and `Ω_m`** (`r7923`). Two sides whose absorbers differ must
differ in the directions those absorbers point. So, before either bank exists:

1. **The two lowest cosines between the sides are `n_s` and `ω_b`**, and `n_s` is the lowest.
2. **`H0` is the highest**, and `Ω_m` lands between the two groups — it is the one absorber both
   sides share.
3. **The amplitude ratio `‖instrument‖/‖CAMB‖` exceeds one for `n_s` and `ω_b`**: the side that
   absorbs in a direction responds more strongly along it.
4. **`cos(dC/dΣ, span of the other five)` is high on BOTH sides** (`≥ 0.80`), and **higher on the
   instrument's**, because its CMB term moves only `+8.48` across `0 → 0.30 eV` where the
   reference's moves `+22.05` — the same preference absorbed more completely.

*Each is refuted by its own inequality. ⚠ ② is NOT computed in this pass; the order says "when both
are banked, not before", and `60`'s seven do not exist yet.*

## WHAT IS NOT CLAIMED

- ⚠ Nothing here says either side is right. A cosine is a comparison of responses, not a verdict on
  a likelihood.
- ⚠ The 555-bin CMB block is the whole of `C`. The lensing bandpowers, BAO and the `τ` prior enter
  no vector of ①, by the order's own letter.
- ⚠ The separable approximation in the instrument's lensing interpolation (`model6.py:18`), the
  `49.8 %` normalisation drift and `χ²/dof = 2.05` on the nine bandpowers all stand untouched; none
  of them enters ①, and ② will be read beside them rather than after them.
- ⚠ The control's point is a **profiled** point, so it carries whatever the profile's own
  convergence is worth. Ⓟ⓵ tests that I am at `60`'s point, not that `60`'s point is a minimum.
