# `r7976` (60) — THE CMB TERM DOES NOT GAIN FROM `Σ`. IT GAINS FROM `ω_b` AND `Ω_m`, AND THE PULL IT DOES HAVE SITS IN `TE` BELOW `ℓ 800`, NOT IN THE DAMPING TAIL

Order `r7975` ①–③, asking *why the instrument's CMB term gains from raising `Σ`.*

**It does not.** `Σ` alone **costs** the CMB term `+3.85359585`. Every bit of `r7974`'s
`-1.16358426` fall is the compensators' doing, and the two that do it are `ω_b` and `Ω_m` — not the
tilt, which is the largest mover of the four and the smallest payer of the four.

Ten arms in `split.py`, twenty-six in `project.py`, **none failed**, **eight registered calls
refuted**, each refutation restated as a live gate and `Ⓔ⓵` asserting that none was logged without
one. **One CAMB solve** of the two `Ⓑ⓵` allowed.

---

## ① THE FALL, SPLIT

⛔ **The two halves were printed by an unregistered probe before `PREDICTION.md` was pushed, and are
reported as SEEN, not predicted.** `PREDICTION.md`'s first section says so; the per-parameter split
below is blind.

| | `Δχ²_CMB` |
|---|---|
| the whole fall, `0 → 0.060` | `-1.16358426` |
| **`Σ` ALONE, the four held** | **`+3.85359585`** |
| **the COMPENSATORS, `Σ` already at `0.060`** | **`-5.01718010`** |

Reproduces `r7974` ②'s recorded fall to `1.737e-09` relative, and the parts close exactly (`0.000e+00`
on both closures, `Ⓢ⓵`).

**The compensator share, one parameter at a time** (`Σ` held at `0.060`, the remainder carried as the
interaction):

| | move, in the instrument's own grid steps | share of the `-5.01718010` | per cent |
|---|---|---|---|
| `ω_b` | `+0.10009357` | **`-3.95238392`** | `78.78` |
| `Ω_m` | `-0.04651333` | **`-3.35567326`** | `66.88` |
| `H0` | `+0.00827050` | `+1.99420147` | `-39.75` |
| `n_s` | `+0.15168082` | `-0.23484716` | `4.68` |
| interaction | — | `+0.53152277` | `-10.59` |

Three things in that table, and the registered calls got two of them wrong:

- **`Ⓞ⓵` REFUTED.** `n_s` is not the largest contributor; `ω_b` is. `n_s` is the **smallest of the
  four**, at `6` per cent of `ω_b`'s share — while being the **largest mover** of the four in grid
  steps, `1.5×` `ω_b`'s step. ⇒ *The size of a parameter's move is not the size of its payment, and
  `r7974` ③'s "largest mover is `n_s`" does not license "`n_s` carries it".* (`Ⓞ⓵ᵃ`)
- **`Ⓞ⓶` REFUTED.** The pair that carries it is the **geometric** one: `ω_b` and `Ω_m` take
  `76.63` per cent of the magnitude, against `43.90` for the registered `n_s`/`ω_b`. (`Ⓞ⓶ᵃ`)
- **`H0` charges this term rather than paying it** (`+1.99420147` against a share of `-5.01718010`),
  so of the four compensators only three move the CMB term the way the profile wants, and `H0`'s
  move is being bought by the other terms. (`Ⓞ⓸ᵃ`, and `r7948` ② is the standing reading of why `H0`
  is the expensive one outside the CMB.)
- `Ⓞ⓷` held: the interaction (`+0.53152277`) is smaller than the largest single share.

**`Ⓦ⓵`: the `FOURPI` halving cannot reach any of this, and it is gated rather than assumed.** The CMB
term profiles its amplitude internally (`A = (m F d)/(m F m)`, then `r = d - A m`) and never calls
`amp_cmb`, so the term is **bit-identical** with the halving on and off — `539.01715581` and
`537.85357155` either way. *Every crossing in the record is read on the halved model; a reader is
entitled to know that this number is not.*

## ② WHERE THE `Σ = 0` RESIDUAL SITS

At the `Σ = 0` optimum: `A = 10814.09060679`, `χ²_CMB = 539.01715581`, and the profiled amplitude
leaves the residual `F`-orthogonal to the model to `-1.561e-14` (`Ⓜ⓵`), so no separate amplitude
projection is owed.

**Only `2.5956` per cent of the whitened `Σ` direction survives the compensator span** — the four
compensators plus the amplitude absorb `97.4` per cent of it (`Ⓡ⓹ᵃ`; the projector is idempotent to
`1.443e-15` and annihilates the span to `8.827e-16`, `Ⓢ⓶`). The `Σ` response norm is stable to
`0.85` per cent across a `4×` step range (`Ⓥ⓵`), and the projected unit direction is the **same
vector** whether it is built from the bare response or the fitted model's (`3.254e-14` apart,
`Ⓐ⓵`) — so nothing here turns on the amplitude convention.

**The projection of the residual onto that surviving direction is `+0.79143453`, and it PAYS.**
The sign convention, stated once: with `r = d - A m`, moving the fitted model by `+ε u` gives
`δχ² = -2 ε (r F u)`, so a positive projection means moving along `u` lowers the score. On the raw
`Σ` direction it is `+0.13385916`, also paying.

**⒜ the exactly additive split** `c_i = r_i (F û)_i`, which sums to the whole projection
(`0.000e+00`, `Ⓡ⓿`) and attributes each part to the bin whose residual contributes it:

| | `ℓ < 800` | `ℓ 800–1500` | `ℓ > 1500` | the block |
|---|---|---|---|---|
| `TT` | `+0.35636791` | `-0.14235887` | `+0.12387627` | `+0.33788532` |
| `TE` | `+0.40705097` | `+0.14655612` | `+0.06443125` | **`+0.61803834`** |
| `EE` | `-0.13721430` | `-0.05281437` | `+0.02553954` | `-0.16448913` |
| all three | **`+0.62620458`** | `-0.04861712` | `+0.21384706` | `+0.79143453` |

- **`Ⓡ⓵` REFUTED.** `TE` carries the largest share, not `TT`, and `EE` pulls the **other way**.
  (`Ⓡ⓵ᵃ`)
- **`Ⓡ⓶` REFUTED.** `ℓ < 800` carries the largest share. **The damping tail is not where it sits** —
  `+0.21384706` against `+0.62620458`, and the middle range is slightly negative. ⇒ *`r7960`'s
  tail (the damping at `71` per cent of `Ω_m`'s tail disagreement) and `r7968`/`r7970`'s tail are
  about the code-to-code RESPONSE disagreement. This is the residual's own pull, and it is a
  different object living in a different place. The register expected one to predict the other and
  it does not.* (`Ⓡ⓶ᵃ`)
- **`Ⓡ⓷` REFUTED, and the refutation is a change of clock, not a sign slip.** Item ① has `Σ` alone
  costing `+3.854` over a finite `0.060` step; the projection here has it paying at first order.
  Both are true of the same step. The gradient of the term along `Σ` alone at `Σ = 0` is
  `-13.412769` per eV — the same sign as the projection — and the measured ladder shows the term
  **dipping to `-0.42594354` at `Σ = 0.030` eV** before it climbs:

  | `Σ` | `0.00125` | `0.005` | `0.010` | `0.020` | `0.025` | **`0.030`** | `0.040` | `0.050` | `0.060` |
  |---|---|---|---|---|---|---|---|---|---|
  | `Δχ²_CMB` | `-0.01454` | `-0.04408` | `-0.09468` | `-0.30328` | `-0.40361` | **`-0.42594`** | `+0.01583` | `+1.41663` | `+3.85360` |

  ⇒ **`Σ` alone would put the CMB term's own minimum at `0.030` eV.** The profile's minimum is at
  `0.060`; the compensators are what move it there. (`Ⓝ⓵`, `Ⓝ⓶`, `Ⓡ⓷ᵃ`)
- **`Ⓝ⓷` REFUTED, and it is a limit on what the projection can be used for.** The `Σ = 0` quadratic
  (gradient `-13.412769`, curvature `+5020.080929` per eV²) puts the dip at `0.002672` eV and
  `0.017918` deep, and the measurement puts it `11.2×` further out and `23.8×` deeper; its chord to
  `0.060` is `+8.231380` against `+3.853596` measured, `2.14×` too large. ⇒ *The reconciliation of
  ① with ② is **qualitative** — the sign at the origin and the existence of the dip — and the size
  of the finite chord is set by nonlinearity the local derivatives do not carry. Said here rather
  than dressed up as a fit that works.* (`Ⓝ⓷ᵃ`, `Ⓝ⓸ᵃ`)
- `Ⓡ⓸` held: **⒝**, the block-restricted reading with each block whitened by its own Cholesky factor
  as `r7960`/`r7970` built it, agrees with ⒜ on both rankings — `TE` (`+0.91420947` against `TT`
  `+0.78889081` and `EE` `-0.54586813`) and `ℓ < 800` (`+0.85512938` against `-0.45591208` and
  `+0.54875274`). *Both readings are carried because "by block" is not one object; ⒜ is the primary
  because only ⒜ adds up, and the bins are the loci the instrument itself distinguishes — `W` is
  triangular, so a component of the whitened vector is not located anywhere.*

## ③ THE TWO CODES AT ZERO MASS

⛔ **This is NOT the object `r7975` registered, and it is labelled so in the module, the record and
the receipt.** The order asks for `cc66`'s own `Σ = 0` best-fit spectra, banked as `㊺ ②`. `㊺` is
unanswered and nothing banked carries it — `r7970`'s cached arms are CAMB at **the instrument's
`Σ = 0.06` point**, which is neither zero mass nor the reference's optimum. ⇒ **The registered form
is OWED on `㊺ ②` and routed in `FOR_66_FROM_60.md`, not substituted.**

What ran is the clause ③ serves — *a difference in the instrument's spectrum shape at zero mass* — as
a **one-cosmology** comparison: both codes at the same `Σ = 0`, `H0 = 68.0372665`,
`Ω_m = 0.30267205`, `ω_b = 0.0222067339`, `n_s = 0.9572983225`, `τ = 0.0559551232`, no fit on either
side. *That is the sharper read of the clause — best-fit-minus-best-fit also carries the two codes'
different optima — but it is a different object from the one ordered and is never reported as that
one.*

`Δ = A·m_instrument - A_reference·reference`, amplitude-matched, `|Δ|_F = 7.33148292` against the
residual's `|r|_F = 23.21674301`; the reference covers all `555` bins of the mask (`Ⓓ⓿`).

| | `ℓ < 800` | `ℓ 800–1500` | `ℓ > 1500` | the block |
|---|---|---|---|---|
| `TT` | `-0.52490187` | `+0.17214688` | `-0.16904977` | **`-0.52180476`** |
| `TE` | `-0.23694052` | `+0.40043174` | `-0.03918224` | `+0.12430899` |
| `EE` | `-0.36167978` | `+0.05549452` | `-0.00056568` | `-0.30675094` |
| all three | **`-1.12352216`** | `+0.62807314` | `-0.20879769` | `-0.70424672` |

- **`Ⓓ⓵` HELD, and it is the answer.** `Δ`'s projection is `-0.70424672`, **`88.98` per cent** of the
  residual's `+0.79143453`.
- **`Ⓓ⓷` REFUTED, and the refutation is the point.** `Δ`'s projection is **opposite in sign** to the
  residual's, which is exactly what makes the pull a property of the instrument alone: the
  reference's own residual at the same parameters is `r + Δ = +0.08718781`, **`11.02` per cent** of
  the instrument's. ⇒ **With the two codes' `Σ` responses aligned at `+0.996` (`r7969`), the
  instrument's zero-mass spectrum leaves a pull along `Σ` that the reference's does not, and `89`
  per cent of that pull is a code-to-code shape difference at one cosmology.** (`Ⓓ⓷ᵃ`, `Ⓓ⓸ᵃ`)
- **`Ⓓ⓶` REFUTED in half.** `Δ` and the residual agree on the `ℓ` range — both largest at `ℓ < 800` —
  and **part on the spectrum**: `Δ`'s largest block is `TT` (`-0.52180476`) against the residual's
  `TE`. (`Ⓓ⓶ᵃ`)

## WHAT THIS SETTLES AND WHAT IT LEAVES

**Settled.** The order's premise is withdrawn: the instrument's CMB term does not gain from raising
`Σ`. On `Σ` alone it has its own minimum at `0.030` eV and is `+3.854` worse at `0.060`. The gain is
the compensators', `ω_b` and `Ω_m` carry it, `H0` charges it, and `n_s` is nearly inert. Of the two
places `r7975` named for the sign difference, **both are occupied and they are not independent**: the
residual at `Σ = 0` does carry a pull along `Σ` (`+0.791`), `89` per cent of it is the zero-mass
spectrum shape difference, and the compensator moves then convert a `+3.854` cost into a `-1.164`
gain.

**Left.** ③ as registered — against `cc66`'s own `Σ = 0` optimum — is owed on `㊺ ②`; it would say
whether the shape difference or the two codes' differing optima carries the reference's side. And
`TE` against `TT` is unexplained: the residual's pull is largest in `TE` while the shape difference's
is largest in `TT`, so the block that holds the pull is not the block where the two codes most
disagree. *Nothing here names the cause of that, and it is not asserted as if it did.*
