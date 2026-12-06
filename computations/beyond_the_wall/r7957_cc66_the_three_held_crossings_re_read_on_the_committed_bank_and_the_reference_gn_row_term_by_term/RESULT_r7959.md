# r7959+cc66 — ㊵ CONTINUED: THE RE-CLOSURE ON THE COMMITTED COMPOSITE, THE BLOCKS, AND THE TAIL VECTORS

Order `r7959` (69) item ㊵. Registered ALONE at `897176604` (first half) and `814791296`
(continuation), each pushed before a line of what it registers existed. Receipt
`receipts/P15_CR_cosmology/P15_the_three_held_columns_reclose_on_the_committed_composite_inside_the_registered_bands_and_lensing_carries_more_of_the_tail_gap_than_the_pointwise_damping.py`
— **26 arm-checks, 0 failed**. Records: `reclose_held.json`, `bank_bins_and_tails.json`,
`reduced_blocks.json`, `held_and_blocks.json`.

---

## ① THE THREE HELD COLUMNS, RE-CLOSED ON THE COMMITTED COMPOSITE

| column | mine | `60`'s `r7956` | difference (meV) | registered band | in band |
|---|---|---|---|---|---|
| `both_held` | `108.9891` | `108.9891` | `5.613e-09` | `106.99`–`110.99` | yes |
| `ns_held` | `114.1630` | `114.1630` | `1.706e-08` | `112.16`–`116.16` | yes |
| `wb_held` | `120.8226` | `120.8226` | `3.340e-12` | `118.82`–`122.82` | yes |

The bands were registered at `897176604`, **before `r7958` committed the bank**, with widths taken
from `60`'s own `+2.14` to `+3.52` meV refinement shifts, and they are not widened here. Six
closures, `4572.4` s, through `60`'s own `closed_envelope` on the committed composite.

⚠ **THE AGREEMENT IS WEAKER EVIDENCE THAN IT READS, AND THE RECEIPT SAYS SO IN ITS OWN ARM.**
The worst difference from `60`'s columns is `1.706e-08` meV — **nonzero**, so the two paths are
not bit-identical, but far below anything physical. It is not two codes agreeing: this re-closure
runs `60`'s `closed_envelope`, its `Held` proxy, its re-derived fixed point and its deterministic
cold starts, and only the driving is mine. ⇒ *What it establishes is that the procedure is
deterministic and that the committed composite IS the bank `60`'s columns were read on.*

**Ⓐ⓷ the channel order survives**: `108.9891 < 114.1630 < 120.8226`, the reference's own order.

**Ⓐ⓵** the same reader on `60`'s own banked totals reproduces all three refined columns to
`0.000e+00` meV — the extraction's arithmetic, not the rule.

### Ⓐ⓸ THE BANK PIN HOLDS AND IS SHOWN TO REJECT

`60`'s own reduction over the `96` tracked files reproduces its pinned digest
`b871809e…`; all per-file SHA-256 entries match with none missing, extra or mismatched; and
perturbing one hex digit of one file's hash changes the digest. ⛭ *My perturbed reduction
reproduces `60`'s own recorded perturbed digest* `39f4a2fd…`, a second check I did not register
and did not expect to get.

### ⛔ Ⓐ⓹ `60`'s CORRECTION TO ㊴ IS TAKEN, AND MADE FAILABLE

The composite differs from the `nufd_only` assembly **alone** in exactly `20` CMB and
`10` lensing files — my ㊴ counts, reproduced — and `60`'s `r7958` ① shows
each is byte-identical to bytes committed under `nuhier`. ⇒ *So my ㊴ measurement was right
**about the `nufd_only` rung** and my inference was wrong: a composite spanning two committed rungs,
not a newer generation, and what version control did not hold was the **assembly**.*

My `125.189376` / `109.916460` is relabelled the **one-rung column** — a different instrument
from the composite, not an older one. The relabelling is failable, not merely accepted: the arm
requires the one-rung assembly to reproduce those two figures *and* the composite to differ in
exactly those `20` and `10` files.

## ② THE TERM-BY-TERM REDUCED BLOCKS, IN `60`'s OWN FORM

`r7948`'s own `reduced()` and `SETS` are **imported, not rewritten**, so neither the form nor the
formula is retyped; what is mine is the Fisher the blocks are built from — per-term `JᵀWJ`
over seven parameters, one Jacobian serving all three term sets.

| term set | my `Ω_m` conditional | `60`'s | ratio |
|---|---|---|---|
| `CMB` | `0.018144688` | `0.013856343` | `1.309486` |
| `CMB + lensing` | `0.017478441` | `0.013519635` | `1.292819` |
| `CMB + lensing + BAO` | `0.017342374` | `0.013455386` | `1.288880` |

Every `least_eigenvalue` is positive, so each block is positive definite and its conditional is a
meaningful width; the conditional tightens monotonically as terms are added, as `60`'s does; all six
blocks the form asks for are supplied, so none had to be named ABSENT; and halving every
first-difference step moves each conditional by at most `0.108` per cent.

⛭ **A PROPERTY OF THE FORM, NOT OF EITHER CODE.** Within a term set the `conditional` is
*identical* for `H0` and `Ω_m`, to `0`, because `reduced()` reads it as `1/sqrt(S[0,0])` and
`S[0,0]` involves only `Σ` and the amplitude. `60`'s own record shows the same identity. So each
set yields **one** conditional and the per-parameter columns differ only in `sigma_Sigma`, `corr`
and the least eigenvalue — worth saying because the table otherwise reads as four independent
numbers per set.

**Reported and not registered:** the ratio is near-constant and *narrows* as lensing and BAO come
in. I offer no reading of it.

## ③ THE TAIL VECTORS, AND THE REGISTERED CALL ON `69`'s LENSING CANDIDATE

| | value |
|---|---|
| the gap of record, instrument − CAMB | `-0.343243` |
| the pointwise damping's share of it | `-0.061892` |
| **the lensed → unlensed move, at `60`'s own point** | **`-0.160091`** |
| the same move at my own point | `-0.365089` |

**Registered before measuring** — negative, toward the instrument, and past the damping's share
— so the answer could not be fitted to the gap. Both halves hold. ⇒ *Lensing carries roughly
two and a half times what the pointwise damping carries, in the same units and at the same point.*

Ⓒ⓸ **the control that makes this a measurement of LENSING and not of my pipeline**: my
lensed aggregate at `60`'s own point reproduces its own banked `camb|OM` to `4.842e-08`. `60`
computed that column by calling my `ref555_deg` itself, so agreement there confirms the same object
is being varied, and the unlensed column comes from the **same** CAMB solve.

Ⓒ⓵ my own mask selects the same `29` TT tail bins over `ℓ 1504`–`1980`
as `60`'s, though the masks are built differently — checked **before** any vector was banked.

The four vectors are banked per bin under `tail_vectors_my_point`, with halved-step companions, for
`r7960` ② to read rather than recompute.

### ⛔ Ⓒ⓶'s REGISTERED CONVERGENCE THRESHOLD IS REFUTED AS STATED — BY THE WRONG METRIC, WHICH IS MY ERROR

I registered that halving `60`'s steps moves every bin's entry by under `2` per cent of **its own
value**. The worst per-bin move is `24.51` per cent. ⛔ *But that metric cannot work on this
object and I should have seen it before registering*: `dC` **changes sign three times** inside the
band, with the smallest `|dC|` a factor of `698` below the largest, so a change measured as a
fraction of a bin's own value is unbounded near a zero crossing however well converged the vector
is.

Against the **vector's own scale** — the question `60` needs answered before reading these —
the worst bin moves `0.110` per cent, the L2 relative change is `0.126` per cent and the
median aggregate `0.172` per cent. ⚠ **A different and weaker claim than the one I
registered, reported because it is the right measure and not because it passes.**

## WHAT THE MERGED HALF ESTABLISHED, RESTED ON HERE

The full `5×5` second-difference Hessian of the reduced objective is positive definite at my
point, smallest eigenvalue `25.2794`, moving `0.3628` per cent on a halved step. The earlier row
read the *diagonal* curvature and the Gauss–Newton `JᵀWJ`, which is positive semi-definite
**by construction** and so could not have failed.

Also recorded there: `r7945`'s banked pulls curve the amplitude-**held** χ², not the reduced
objective — identified by reproducing its grad and curv for all five parameters by holding the
amplitude at `A0` — and my registered "gradient at round-off" turned out **not resolvable** at
those steps rather than taken or refuted.
