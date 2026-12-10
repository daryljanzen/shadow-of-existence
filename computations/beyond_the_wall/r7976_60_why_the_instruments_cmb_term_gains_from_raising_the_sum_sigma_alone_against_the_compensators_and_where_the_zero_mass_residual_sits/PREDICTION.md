# `r7976` (60) — REGISTRATION ONLY, BEFORE THE NUMBERS

Order `r7975` ①–③: **why the instrument's CMB term gains from raising `Σ`.** `r7974` ② measured the
instrument's CMB term FALLING by `1.16358426` between `Σ = 0` and `Σ = 0.060` while `cc66`'s rises by
`1.33276449`, with the two codes' `Σ` responses aligned at `+0.996` (`r7969`). The order separates the
two places the sign difference can sit: the residual each code leaves at `Σ = 0`, or the compensator
moves.

---

## ⛔⛔ WHAT IS **NOT** BLIND, DECLARED BEFORE ANYTHING ELSE

`register-before-measure` is the rule, and on item ① **I broke it and am not hiding it.** While
establishing that the wiring imports in this container and that the CMB term reproduces `r7974`'s
recorded `-1.16358426`, an unregistered probe also printed the top-level split of item ①. So:

- **SEEN BEFORE THIS FILE WAS PUSHED, and therefore NOT a registered call:** item ①'s two halves —
  the `Σ`-alone part and the compensators' part of the `1.16358426` fall. They are reported in
  `RESULT.md` as **MEASURED, NOT PREDICTED**, and no call below claims them.
- **BLIND, and registered here:** item ①'s split of the compensator share BY PARAMETER and its
  interaction remainder (`Ⓞ`), the whole of item ② (`Ⓡ`), and the whole of item ③ (`Ⓓ`). None of
  these has been computed, printed or inspected.

*Stated this way round because a register written after the fact is not a register, and a revision
that quietly folds a seen number into a "prediction" is worth less than one that says which number
it saw.*

---

## THE WIRING, FIXED HERE

`r7974`'s, in its order, because the profile of record is its output: `RUNG=nufd_only` before
`envelope_closed`; `POL_DIR`/`PPGRID` after it and before `model6`; `model3` imported before
`distances`; `LIVELENS` at its default, which `r7968` made ON. The `Σ = 0` and `Σ = 0.060` points are
`r7974`'s `locate.json` `x_at_node`, not re-minimised here.

- `Ⓦ⓵` **STRONG.** The CMB term is `model3.chi2_cmb`, which profiles the amplitude `A` internally
  (`A = (m F d)/(m F m)`, then `r = d - A m`). So **the `FOURPI` halving cannot touch item ①**: it
  scales `mod.amp_cmb`, which the CMB term never calls. The gate asserts `chi2_cmb` is **bit-identical**
  at both points with the halving applied and with it absent. ⇒ Reachable negative: a single bit
  differs, which would mean the halving reaches the CMB term after all and every CMB-term number in
  `r7972`, `r7974` and here is read on the wrong model.

## `Ⓞ` — ITEM ①, THE COMPENSATOR SHARE SPLIT BY PARAMETER

Hold `H0`, `OM`, `WB`, `NS` at the `Σ = 0` optimum and move exactly one to its `Σ = 0.060` value, with
`Σ` already at `0.060`; the four one-at-a-time changes plus an interaction remainder sum to the whole
compensator share by construction.

- `Ⓞ⓵` **STRONG.** `n_s` is the **largest single contributor by magnitude** of the four. Basis: it is
  the largest mover between the two points in the instrument's own grid steps (`+0.151681`, `r7974`
  ③), and `r7948`/`r7952` located the tilt as the compensator the CMB block is most sensitive to.
  ⇒ Reachable negative: `H0`, `Ω_m` or `ω_b` is larger.
- `Ⓞ⓶` **STRONG.** `n_s` and `ω_b` **together** carry more than half the compensator share's
  magnitude. ⇒ Reachable negative: they carry less than half, putting it on the geometric pair.
- `Ⓞ⓷` **WEAK.** The interaction remainder is **smaller in magnitude than the largest single
  parameter's share**. ⇒ Reachable negative: the remainder exceeds it, which would say the
  compensators pay for `Σ` only jointly and no single parameter can be named as the payer.

## `Ⓡ` — ITEM ②, THE `Σ = 0` RESIDUAL PROJECTED ONTO THE COMPENSATOR-PROJECTED `Σ` DIRECTION

The whitening is the record's: `W = cholesky(F, lower=True).T`, so `|W v|² = v F v` (`r7946`,
`r7950`, `r7952`, `r7970` all use this one). The direction is `r7970`'s: the `Σ` response with the
span of the four compensators' responses **and** the amplitude direction removed in the `F` metric.
The residual is `r = d - A m` at the `Σ = 0` optimum, `A` profiled as `chi2_cmb` profiles it.

**Two block readings are registered, because "by block" is not one object:**
 ⒜ the **exactly additive** per-bin split `c_i = r_i (F v̂)_i`, which sums to the whole projection
 and attributes each part to the bin whose residual contributes it — the bins being the loci the
 instrument itself distinguishes; and ⒝ the **block-restricted** reading, each block whitened by its
 own Cholesky factor as `r7960`/`r7970` built it. ⒜ is the primary for "which block carries it",
 because only ⒜ adds up.

- `Ⓡ⓵` **STRONG.** By spectrum, **TT** carries the largest share of the projection under ⒜.
  ⇒ Reachable negative: `TE` or `EE`.
- `Ⓡ⓶` **STRONG.** By `ℓ` range (`< 800`, `800`–`1500`, `> 1500`), **`> 1500`** — the damping tail —
  carries the largest share under ⒜. Basis: `r7960` put the damping at `71 %` of `Ω_m`'s tail
  disagreement and `r7968`/`r7970` kept the code difference there. ⇒ Reachable negative: either of
  the two lower ranges.
- `Ⓡ⓷` **WEAK.** The projection's **sign penalises** raising `Σ` along the projected direction.
  ⇒ Reachable negative: it pays. *That negative is content and not a slip: it would say the part of
  `Σ` the compensators cannot absorb points UP while the full move points DOWN, and the two halves of
  item ① would then be telling opposite stories about the same step.*
- `Ⓡ⓸` **STRONG.** ⒜ and ⒝ **agree on which spectrum and which `ℓ` range is largest**.
  ⇒ Reachable negative: they disagree, in which case neither ranking is a fact about the residual and
  the disagreement is the finding.

## `Ⓓ` — ITEM ③, THE TWO CODES' `Σ = 0` SPECTRA ON THE SAME DIRECTION

⛭ **ITEM ③ AS `r7975` LITERALLY REGISTERS IT IS NOT RUNNABLE YET, AND IS NOT BEING SUBSTITUTED.**
It asks for *"cc66's `Σ = 0` best-fit spectra (on your mask, cc66 banks them as ㊺ ②)"*. `㊺` is
unanswered in `origin/main:FOR_66.md` as of this registration, and nothing banked carries it:
`r7970`'s `camb_arms.npz` holds CAMB at **the instrument's `Σ = 0.06` point**, not the reference's own
zero-mass optimum. ⇒ The registered form is **OWED on `㊺ ②`** and is routed in
`FOR_66_FROM_60.md`, not replaced.

What **is** run here is the clause ③ serves — *"a difference in the instrument's spectrum shape at
zero mass"* — in the form that isolates it with no fit on either side:

- `Ⓓ⓵` **STRONG.** `Δ = ` the instrument's `Σ = 0` best-fit binned spectrum **minus CAMB at exactly
  the same `(H0, Ω_m, ω_b, n_s, τ)`**, amplitude-matched and whitened, projected onto the **same**
  direction as `Ⓡ`, carries **more than half** of `Ⓡ`'s projection magnitude. ⇒ Reachable negative:
  less than half, which would put the zero-mass sign difference in the two codes' differing parameter
  optima rather than in the spectrum shape.
- `Ⓓ⓶` **STRONG.** `Δ`'s largest block under ⒜ is **the same spectrum and the same `ℓ` range** as
  `Ⓡ`'s. ⇒ Reachable negative: a different block, which would mean the shape difference and the
  residual do not live in the same place and ③ cannot be read as explaining ②.
- `Ⓓ⓷` **WEAK.** `Δ` is of the sign that makes the instrument's zero-mass spectrum, not the
  reference's, the one sitting off the data along this direction. ⇒ Reachable negative: the other
  sign.

⌗ *`Ⓓ` is a ONE-COSMOLOGY code-to-code comparison and is labelled as such everywhere it is reported.
It is **not** `best fit minus best fit`: that object also carries the two codes' different optima, and
`r7972` ② is the standing reminder of what a cross-model comparison costs when it is not labelled.*

## `Ⓑ` — THE BOUNDS

- `Ⓑ⓵` **At most TWO CAMB solves**, both at one cosmology (the instrument's `Σ = 0` optimum): one for
  `Ⓓ`, one spare if the first is refused by a build guard. Over two ⇒ item ③ is **NOT COMPLETED** and
  says so. *`r7970` spent twelve in `43.9` s, so the cost is known and this is a cap, not a guess.*
- `Ⓑ⓶` **Zero** envelope runs and **zero** minimisations. Items ①–③ read `r7974`'s banked points.
- `Ⓑ⓷` A wall clock of `1200` s for the whole revision outside the CAMB solves.

## `Ⓢ` — THE STOP

- `Ⓢ⓵` Item ①'s parts must **close exactly**: the four one-at-a-time shares plus the interaction
  remainder must equal the compensator share to `1e-10` absolute, and the `Σ`-alone part plus the
  compensator share must equal the total to `1e-10` absolute, with the total reproducing `r7974`'s
  `-1.16358426` to `1e-6` relative. ⇒ If it fires, the split is not a decomposition of the recorded
  fall and nothing in ① is reported as one.
- `Ⓢ⓶` The projector of `Ⓡ` must be **idempotent to `1e-10`** in the whitened metric and must
  annihilate each of the four compensator responses and the amplitude direction to `1e-10` relative.
  ⇒ If it fires, "compensator-projected" does not name what it says and `Ⓡ`/`Ⓓ` are withheld.

---

**Nothing above has been computed except where the declaration at the top says it has.**
