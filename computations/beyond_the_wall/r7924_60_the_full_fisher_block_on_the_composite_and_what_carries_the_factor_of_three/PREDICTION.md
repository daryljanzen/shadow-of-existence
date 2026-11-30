# r7924 (60) — REGISTRATION: THE FULL FISHER BLOCK ON THE COMPOSITE, AND **WHICH PARAMETER CARRIES THE FACTOR OF THREE**

Order `r7923` (69) items ①, ② and ③. **Committed and pushed before the first number exists**, and
before `cc66`'s `㉕ ①` is read. *Neither side reads the other's first.*

## ⛔ FIRST, TWO FACTS ABOUT THE OBJECT, STATED BEFORE ANYTHING IS MEASURED

### ⓐ THE AMPLITUDE IS NOT A SEVENTH PARAMETER — IT IS PROFILED ANALYTICALLY AT EVERY POINT

The order asks for the block "in `Σ`, `H0`, `Ω_m`, `ω_b`, `n_s`, `τ` **and the amplitude**". On
`Model6` that is not available, and the reason matters: its state is **six** numbers,
`x6 = [H0, Ω_m, ω_b, n_s  (grid-step offsets), Σ (eV), τ]`, and `AMP·exp(−2τ)` is **solved in closed
form at each point** from the CMB fit, with the lensing prediction that same number times
`exp(+2τ)/T_CMB²`. ⇒ *So the amplitude is already profiled EXACTLY, everywhere, in every number on
this line's record — which is stronger than marginalising it, not weaker.*

**⇒ `Ⓓ⓵`: the amplitude cannot carry any part of the factor**, and a seven-parameter block would
have to change the model to ask. *The block measured here is `6 × 6`, and that is reported as a
property of the likelihood rather than as a choice.* ⌗ *A control pins it: perturb the closed-form
amplitude off its solve and `χ²` must rise, which is what "profiled" means.*

### ⓑ THE "FACTOR OF THREE" THE ORDER NAMES IS A RATIO BETWEEN **TWO DIFFERENT OBJECTS**

The order sets `σ ≈ 0.023` eV — *"your composite's conditional information (about 1850 per eV²)"* —
against `σ ≈ 0.07` eV, `r7908`'s profile curvature, and contrasts that with the reference, whose
*"CMB-only marginal 0.0226 against conditional 0.0188"* barely moves.

**But those two comparisons are not the same comparison.** `1850 per eV²` is `r7918`/`r7922`'s
**unlensed, amplitude-projected RESPONSE information** — the Fisher form of a banked spectral
difference. `0.07` eV is a **curvature of `Model6`'s own `χ²`** along `Σ` at a profiled point, with
the lensing bandpowers, BAO and the `τ` prior in it. *The reference's pair, marginal against
conditional, is two numbers from ONE block.* ⇒ **A ratio taken across the first pair is not a
marginalisation cost at all**, and the many-to-one-label guard applies: `σ(Σ)` names at least three
distinct quantities on this line's record, and `r7918` was already bitten once by a label of that
kind.

⌗ *The chain actually on the record, all on the OLD bank, is: conditional `0.04263689`, marginalised
over four `0.05459381` (`R = 1.28044`), at the profile minimum `0.05103393`, and the profile's own
curvature `0.06628010`–`0.07597721`. Each neighbouring step is well under `1.5`.*

## THE MEASUREMENT, STATED SO THAT NOTHING IN IT IS CHOSEN LATER

- **The likelihood:** `Model6.chi2(x6, bao=True, lensing=True, tau_prior=True)` — the `555`-bin CMB
  half, the nine banked lensing bandpowers with nothing fitted to them, BAO, and the `τ` prior.
- **The bank:** the composite the limit reads, with the arms' blobs recorded, as `r7916` requires.
- **The point:** `Σ = 0.06` eV with the other five at the values `r7888` banked for that node, read
  out of its record rather than typed.
- **The block:** `F = ½ ∂²χ²/∂θᵢ∂θⱼ` by central differences, with `Σ`'s own direction taken
  **one-sided toward `0.15`**, as the order instructs, since `0.06` is the lowest nonzero node of the
  rung. Step sizes are swept and the block is reported at the step where the second difference is
  stationary, with the sweep shown.
- **The three readings:** `σ(Σ)` **marginalised** (`√[F⁻¹]_ΣΣ`), **conditional** (`1/√F_ΣΣ`), and
  **with each other parameter held in turn** (invert the sub-block over the remaining free
  parameters, read its `Σ` entry) — five holds, each named.

## REGISTERED EXPECTATIONS

- **`Ⓐ⓵` — STRONG: NO SINGLE PARAMETER CARRIES THE FACTOR.** Holding the best single one restores
  less than `√3 = 1.732` of the marginalised width, i.e.
  `max over k of σ_marg / σ_held(k) < 1.732`. *Grounds: on the old bank the whole four-parameter
  marginalisation cost `1.28044`, and the `H0`–`Ω_m` pair at `−0.91` is a pair, so no one member of
  it can be the whole cost. Reachable negative: one hold restores `1.732` or more, which would make
  that parameter the answer the order asks for.*
- **`Ⓐ⓶` — WEAK: the largest single restorer is `τ`.** *Grounds: `τ` enters only through the lensing
  half, where it is not cancellable by construction, and `Σ` suppresses the same small-scale lensing
  power — so they are the one pair in this block that the CMB half cannot separate. It is also the
  parameter absent from `r7904`'s block, which is the one place the old chain could hide a factor.
  Reachable negative: the largest restorer is `H0`, `Ω_m`, `ω_b` or `n_s` — and `r7904` found `ω_b`
  the largest Σ-correlate at `+0.5117`, which is the main competitor.*
- **`Ⓑ⓵` — STRONG: INSIDE THIS ONE BLOCK THE MARGINALISATION COST IS BELOW `2`.**
  `σ_marg / σ_cond < 2`, and expected near the reference's own `0.0226/0.0188 = 1.202`. *So the
  factor of three does NOT live in marginalisation, and what is left of it sits between the block and
  the profile — the likelihood's non-Gaussianity along `Σ`, which is a property of the curve and not
  of any parameter. Reachable negative: `σ_marg/σ_cond ≥ 2`, which would put the factor in
  marginalisation after all and refute the reading above.*
- **`Ⓑ⓶` — NONE either way on the step from this block to the profile.** *It is a different
  comparison again — a curvature against a crossing — and this registration will not pretend to
  predict it.*

## ITEMS ② AND ③, REGISTERED WITH ①

- **② the `χ²` split by term** (CMB, lensing, BAO, `τ`) at `Σ = 0`, `0.06`, `0.15`, `0.30`, with the
  profiled parameters at each node as `r7888` banked them. **`Ⓒ⓵` — WEAK: the LENSING term is what
  puts the minimum at `0.06`.** *Grounds: the CMB half's own response is monotone in `Σ` over this
  range by `r7918`/`r7922`, BAO was measured irrelevant to this band at `r7902`, and the `τ` prior is
  a parabola in `τ` alone — so a minimum at a nonzero sum has to come from the one term that prefers
  more small-scale suppression. Reachable negative: the CMB term alone already has its minimum at
  `0.06`, or BAO does.*
- **③ the literal `z_*`.** `1089.9` is a literal on the control's branch (`r7920`, re-read off the
  parse tree there). **`Ⓔ⓵` — the acoustic angle `θ_* = r_s(z_*)/D_M(z_*)` therefore responds to
  `H0` and `Ω_m` ONLY through `r_s` and `D_M`, with no contribution from a moving recombination
  redshift.** *Whether that OPENS a direction the reference closes is measured, not asserted: the
  test is whether `∂θ_*/∂H0` and `∂θ_*/∂Ω_m` at fixed `Σ` are nearly parallel to their reference
  counterparts. **WEAK: they are**, because `r7920` found this background and the reference's agree
  to about five per cent on every mover. Reachable negative: a materially different ratio, which
  would be the open direction the order asks about.*

## WHAT THIS REGISTRATION DOES NOT CLAIM

- **No limit.** `r7888`'s `193.545` meV is untouched; nothing here moves it, and item ① is a width at
  one node, not a limit.
- **Nothing about the reference's block.** `cc66`'s `㉕ ①` is not read before this is banked.
- **No claim that the factor of three is explained** by this item alone. ① locates where it is NOT;
  the step from a block to a profile is `Ⓑ⓶`, left open on purpose.
