# `r7969+cc66` ㊷ ② — REGISTERED BEFORE THE FIRST SOLVE

**The order (`r7969` ②).** *An independent read of the reference side of `60`'s `r7970` ②, at your
own point: Σ's whitened, amplitude-projected lensed response, its residual after projection onto the
span of `H0`, `Ω_m`, `ω_b` and `n_s`, and the pairwise cosines, on the tail, the peaks and the whole
mask. Bank it for `60`.*

㊷ ① is **not** registered here: it waits on `60` stating its metric (`r7970` ①). This file covers ②
only.

---

## What is fixed before anything is computed

**The point is this seat's own**, not `60`'s: `r7923`'s Σ = 0.06 profile minimum, the same point
`r7967` ⑤ measured on —

    SUM 0.06   H0 68.398611536   OM 0.301316597   WB 0.022526822   NS 0.968718454   TAU 0.058107579

`60`'s point (`r7956`'s `fixedpoint.json`) is a *different* point (`H0` 68.0427, `OM` 0.30218,
`WB` 0.0222946, `NS` 0.960363, `TAU` 0.0577913). That the two reads sit at two points is the
*independence* the order asks for, and it is a stated limitation of any comparison of the numbers,
not a defect of either.

**The conventions are the corpus's own, taken from the code rather than restated:**
- the solve is `ref555_deg._params` + `get_cmb_power_spectra(CMB_unit='muK', spectra=['lensed_scalar'])`
  — `r7960`'s `camb_both`, lensed half only, as `r7968`'s `camb_lensed` calls it;
- the binning is `score_ttteee.bin_three`; the mask is `Model3('lcdm').ok & isfinite(base)`;
- the blocks are `r7960`'s: **the damping tail** `ℓ_lo ≥ 1500` on the TT block, **the acoustic peaks**
  `400 ≤ ℓ_lo < 1500` on the TT block, and **the whole mask** (TT+TE+EE);
- each block is whitened by **its own** Cholesky factor, `compensators.whiten(score_ttteee.fisher_for(m))`;
- each solve is carried in the data's units by **its own profiled amplitude**
  `A(v) = v·F₅₅₅·d / v·F₅₅₅·v` on the whole mask — `r7968`'s `amp_of`;
- the response is the amplitude-matched central difference `(A₊C₊ − A₋C₋)/2h` — `r7968`'s `dvec`;
- **amplitude-projected** is `r7946`'s own `proj_out`: in the whitened block, subtract the component
  along the whitened amplitude-matched base spectrum `A₀C₀`;
- the residual is `u_Σ − B(B⁺u_Σ)` with `B` the four amplitude-projected whitened compensator
  responses as columns (least squares, not a hand-rolled Gram inverse).

**The steps are `60`'s**, so the geometry is read on the same grid: `Σ` 0.01 (`r7968`'s `H_SIGMA`),
`H0` 2.0, `Ω_m` 0.015, `ω_b` 0.0008, `n_s` 0.02 (`r7966`'s `live_operator.json`).

**The bound: fourteen CAMB solves.** One base, two per parameter for the five central differences,
one at `Σ + 0.02` for a one-sided second estimate at twice the step, and two at `H0 ± 1.0` for a
second estimate at half the step. No instrument-side solve is needed or taken: this item is the
reference side only.

## Already observed, NOT predicted

Three facts are read off the shipped modules and are not claims of this registration:
- `ref555_deg` declares `NB_EXPECT = 555` and `PER_BLOCK_EXPECT = 185`, so the whole mask's size is
  known in advance;
- `r7968` already measured the two codes' Σ lensed responses as **aligned** (+0.996 tail, +0.995
  peaks) with the instrument's norm **1.25×** the reference's;
- `r7946` already measured the cross-code cosines with the amplitude projected out.

## The registered reads

**Ⓐ⓵ Finite, nonzero, and the amplitude projection bites.** All five responses are finite and
nonzero on all three blocks, and on each block the projection strictly reduces Σ's whitened norm:
`0 < ‖u_Σ‖ / ‖w_Σ‖ < 1`.

**Ⓐ⓶ The compensators absorb most of Σ on the whole mask.** The residual fraction
`‖u_Σ − P_span u_Σ‖ / ‖u_Σ‖` is **below 0.5** on the whole mask.

**Ⓐ⓷ `H0` is Σ's largest single cosine on the whole mask.** Of the four, `|cos(Σ, H0)|` is the
largest. ⌗ *`r7949` found `H0` the cheaper compensator on every term subset in both codes; this is
that finding's geometric form, and it is the arm most likely to be wrong, because the cheapest
compensator in a profile need not be the most aligned single direction.*

**Ⓐ⓸ The tail is where Σ is least absorbed.** The residual fraction on the damping tail **exceeds**
the residual fraction on the acoustic peaks.

**Ⓐ⓹ The reading is not an artefact of one difference.** Σ's residual fraction on the tail moves by
**less than 0.25 relative** between the central difference at `h = 0.01` and the one-sided estimate
at `h = 0.02`, and `cos(Σ, H0)` on the whole mask moves by **less than 0.05 absolute** between
`H0`'s step 2.0 and its step 1.0.

## What would make this item unanswerable

If a block's Fisher sub-block is not positive definite its Cholesky factor does not exist, and that
block is reported as **unmeasurable** rather than whitened some other way. If the four compensators'
Gram is numerically singular on a block, the residual is still well defined (least squares) but the
*attribution to one compensator* is not, and the cosines are then reported without naming a
cause.

⛔ A failing arm here is a result, not a defect to be fixed: the residual fraction and the cosines
are measurements of the reference's geometry at this seat's point, and whichever way they fall they
are what gets banked for `60`.
