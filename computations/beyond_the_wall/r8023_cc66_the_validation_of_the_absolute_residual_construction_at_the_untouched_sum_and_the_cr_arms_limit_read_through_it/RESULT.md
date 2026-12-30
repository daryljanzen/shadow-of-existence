# `r8023`+cc66 — the validation at the untouched sum PASSES, and the CR arm's limit read through the construction

**Order `r8023` (69), item `(66)`, verbatim:** *"Your order is (66) ① then ②, unchanged: the validation as
registered, then, only if it passes, the CR arm of record's 95 per cent limit, Σ_min and both halves, with
the `lcdm` control beside it through the same construction, aimed at 46.55 meV. If it fails, stop and cost
the fix."*

**The register is `r8021_cc66_the_validation_bar_for_the_absolute_residual_construction_and_what_the_limit_read_through_it_would_cost/PREDICTION.md`, commit `d91042ec2`, pushed on 29 December at 01:08** — before 60's first `Σ = 0.15` point existed. 69 ruled on that ordering explicitly: *"Your register went up at 01:08 and 60's first Σ = 0.15 point landed after it, so the order holds."* Nothing below re-words a threshold, and `_val.py` reads its four constants off the register rather than choosing them.

---

## ⓪ WHAT LANDED, AND WHAT IT IS

60's `r8022` banked twenty new `cr` solves on both legs: the **eight parameter directions at `Σ = 0.15`**,
which is the sum the construction's coefficients were never fitted at, and **two new sum nodes at
`Σ = 0.375` and `Σ = 0.525`**. 60 named both sums in its own ⓪ before solving them. The instrument is blob
`d3ccd438…`, which differs from the coefficients' blob `3b163851…` **only by four snapshot metadata keys**
(60's `r8022` ⓪ᵇ shows the diff), so the validation points and the fitted points come off one instrument.

⚠ **The bank was verified off its own points, not assumed.** `_dcr.py` prints each validation point's own
recorded `config`: all eight read `MNU = 0.150`, `DNEFF = 0.044372344939395791`, `NUHIER = True`, blob
`d3ccd438`, and **exactly one coordinate displaced by exactly one grid step** — `H0p` at
`H0 = 70.570730 = 68.570730 + 2.0`, `OMm` at `0.276246`, `WBp` at `0.022443`, `NSm` at `0.995066`. A
direction set that was silently at some other sum, or at some other step, would have shown here.

`_dcr.py` is `r8019`'s reader extended **by name only** — the two bank spellings `cr_dirs_S030` (r8014) and
`crdirs_S015` (r8022) are both resolved, and the two new nodes are emitted with an `item` naming them as
②'s ladder and as seen by no coefficient. **All 32 points were re-measured in this revision** (26 new live
CAMB solves, 45.7 s wall); the 14 points `r8019` had were re-solved rather than copied, so every record
below is this revision's own.

---

## ① THE VALIDATION — **PASS**, EIGHT OF EIGHT AT ALL FOUR THRESHOLDS

The construction under test is the register's **absolute** reading ⒥:

> `δ(x, s) = δ_base(s) + Σ_k [ (δ⁺−δ⁻)/2 · x_k + ½ (δ⁺−2δ₀+δ⁻) · x_k² ]`

with `δ_base` the `CubicSpline` over the banked sum nodes and the stencil taken from the eight `Σ = 0`
direction points. **Nothing in it was fitted at `Σ = 0.15`.**

### ⒜ the four thresholds, as `⓪ᵇ` registered them

| | threshold | bar | worst over the eight | |
|---|---|---|---|---|
| **T1** | `max_b \|Δδ_b\| / σ_b` | `≤ 0.30` | **`0.1249`** | met |
| **T2** | `χ²(Δδ)` | `≤ 3.84` | **`0.4659`** | met |
| **T3** | worst `\|Δbp\| / bp σ` | `≤ 0.30` | **`0.0619`** | met |
| **T4** | `E_full / E_res` | `≥ 2` in max **and** `≥ 5` in `χ²` | **`2.8974`** / **`13.9152`** | met |

### ⒝ point by point, so no single point is hidden inside a worst-of

| point | T1 `max/σ` | T2 `χ²` | T3 `bp/σ` | T4 max | T4 `χ²` | |
|---|---|---|---|---|---|---|
| `H0p_S015` | `0.1130` | `0.4089` | `0.0481` | `3.65` | `18.23` | pass |
| `H0m_S015` | **`0.1249`** | **`0.4659`** | **`0.0619`** | `3.36` | `17.46` | pass |
| `OMp_S015` | `0.0631` | `0.1221` | `0.0323` | `3.64` | `18.22` | pass |
| `OMm_S015` | `0.0656` | `0.1307` | `0.0393` | `3.65` | `19.43` | pass |
| `WBp_S015` | `0.0292` | `0.0244` | `0.0063` | **`2.90`** | **`13.92`** | pass |
| `WBm_S015` | `0.0263` | `0.0214` | `0.0054` | `3.24` | `15.82` | pass |
| `NSp_S015` | `0.0033` | `0.0003` | `0.0551` | `19.83` | `576.51` | pass |
| `NSm_S015` | `0.0032` | `0.0003` | `0.0542` | `18.88` | `510.96` | pass |

The worst point on all three error norms is **`H0m_S015`**, and the worst `T4` point is **`WBp_S015`** — a
different point, because `T4` is a ratio and `WBp`'s residual is small in both numerator and denominator.

### ⒞ the in-sample row, as the check that this is the same reader

`_val.py` runs `Σ = 0.30` and `Σ = 0.15` through **one** `measure()`, so the in-sample numbers are produced
by the same code path. They reproduce `(65)` ②'s registered values **to every printed digit**:

| | worst `max/σ` | worst `χ²` | worst `bp/σ` | worst `T4` max | worst `T4` `χ²` |
|---|---|---|---|---|---|
| `Σ = 0.30`, in sample, absolute ⒥ | `0.2617` | `1.9803` | `0.1264` | `3.2624` | `17.3304` |
| `Σ = 0.15`, **out of sample**, absolute ⒥ | `0.1249` | `0.4659` | `0.0619` | `2.8974` | `13.9152` |
| `Σ = 0.30`, in sample, fractional ⒤ | `0.7858` | `3.2803` | `29.8509` | `1.1578` | `11.1536` |
| `Σ = 0.15`, **out of sample**, fractional ⒤ | `0.3089` | `0.7431` | `16.0299` | `1.2923` | `9.7662` |

⚠ **The out-of-sample error is SMALLER than the in-sample error on every norm.** That is not what an
extrapolation usually does, and the reason is visible in the table: `Σ = 0.15` sits **between** two nodes the
base spline interpolates (`0.06` and `0.30`) while `Σ = 0.30` sits **on** one, so the in-sample row carries
the stencil's error with no spline error to offset it, and the out-of-sample row carries a stencil error that
is smaller because the residual itself is smaller at the lower sum. **The construction is not being praised
here for extrapolating; it is being measured interpolating, which is what `Σ = 0.15` is.**

### ⒟ the four bars ⟨①⟩ the register wrote, adjudicated

| bar | claim | measured | verdict |
|---|---|---|---|
| **(v)** | the absolute reading ⒥ passes `⓪ᵇ` at all eight points | `8` of `8`, `thresholds_missed = []` | **HELD** |
| **(w)** | the fractional reading ⒤ fails `T1` out of sample as it did in sample | out of sample `0.30888` against the `0.30` line (in sample `0.78576`) | **HELD** |
| **(x)** | the out-of-sample worst `χ²(Δδ)` is no worse than twice the in-sample worst, `≤ 3.960` | `0.46587` against `3.960`; in sample `1.98033`; ratio out/in `0.2353` | **HELD** |
| **(y)** | the out-of-sample `T4` factor in max stays `≥ 2` | `2.8974` against `2.00` | **HELD** |

⚠ **`(w)` holds by three per cent and is reported as marginal, not as a clean hold.** `0.30888` against a
`0.30` line is a `2.96` per cent margin. The bar predicted that ⒤ would *fail*, and it does fail — but one
point's `H0` response moving by three per cent would have flipped the sentence. The bar is HELD because the
number is on the failing side of the line, and the margin is stated here rather than left to a reader to
compute from the appendix.

⚠ **`(x)` is the bar this seat said it was least sure of, and it holds with room.** The register wrote
*"this is the bar I am least able to defend in advance"*; the measured ratio is `0.2353`, so the error
**shrank** to a quarter out of sample where the bar allowed it to double. The reason is ⒞'s, and it is a
property of where `Σ = 0.15` sits in the ladder rather than of the construction's reach.

### ⒠ ⛔ A CORRECTION TO THIS SEAT'S OWN REGISTER: `T2`'s PROVENANCE IS WRONG

`r8021`'s `⓪ᵇ` justifies `T2 = 3.84` as *"the one-parameter 95 per cent threshold **the limit itself is read
at**"*. **The limit of record is not read at `3.84`.** It is read at `Δχ² = 2.71`:

* `r8005/_live.py:65` — `CROSS = 2.71`, with `crossing()` documented as *"`r7999`'s `read_halves.crossing`,
  copied verbatim: the first 2.71 upcrossing above the min"*;
* `r7870/envelope_closed.py:60` — `DCHI2 = 2.71`.

`2.71` is the one-sided one-parameter 95 per cent threshold and `3.84` is the two-sided one; the register
named the right number for a two-sided reading and the wrong provenance for it. **The threshold is NOT moved
after the fact** — a bar is not re-chosen once the measurement is in. It is recorded here that the registered
value is the two-sided threshold, that the limit of record uses the one-sided one, and that **the verdict is
invariant to the difference**: the measured worst is `0.4659`, which clears `2.71` as readily as `3.84`, by a
factor of `5.8` rather than `8.2`. The phrase in `_val.py`'s printed table carries the same wrong provenance
and is corrected in the same pass.

---

## ② THE LIMIT READ THROUGH THE CONSTRUCTION — PARTIAL, SEVEN LADDERS OF SIXTEEN

① passed, so ② is unlocked. What is being read, and the three choices the register left to this revision
— the hull, the BAO term, and τ — are in `_limit.py`'s own head. Seven of the sixteen variants are
finished; this section is written as they land rather than at the end, because this container is reclaimed
unpredictably and a result that exists only in a running process is a result that can be lost.

### ⑦ the ladders as they stand

Every crossing is `Δχ² = 2.71` above that ladder's own minimum, read by `r7870`'s own `crossing()`
reproduced in `read_profile`. `Σ_min` is where that minimum sits.

| variant | δ | half | bound | `Σ_min` | 95 % crossing | monotone |
|---|---|---|---|---|---|---|
| `camb_cmb_free` | `≡ 0` | CMB | free | `0.0000` eV | **`46.289` meV** | yes |
| `lcdm_cmb_free` | `δ_lcdm` | CMB | free | `0.0000` eV | `102.790` meV | yes |
| `cr_cmb_free` | `δ_cr` | CMB | free | `0.0300` eV | `153.008` meV | yes |
| `cr_cmb_hull` | `δ_cr` | CMB | hull | `0.2000` eV | `247.455` meV | yes |
| `lcdm_joint_free` | `δ_lcdm` | joint | free | `0.0000` eV | `82.079` meV | yes |
| `cr_joint_free` | `δ_cr` | joint | free | `0.0000` eV | **`32.993` meV** | yes |
| `cr_joint_hull` | `δ_cr` | joint | hull | `0.0000` eV | *`54.023`* ⚠ | **NO** |

### ⑧ the protocol is exonerated to `0.264` meV

`camb_cmb_free` carries `δ ≡ 0`: it is the reference's own CMB half, re-profiled live on the 555 ladder
through this revision's protocol and nothing else. It reads `46.289` meV against the banked
`REF_CMB_HALF = 46.552628` meV — a gap of **`0.264` meV, a twentieth of the mask's `5.1135`**. The
construction's protocol therefore reproduces the register's own yardstick, and every displacement below is
`δ`'s and not the reader's.

### ⑨ **(z) is REFUTED, at `56.237` meV**, and the `δ ≡ 0` arm says why

The bar asked the `lcdm` control through the construction to land within `5.1135` meV of `46.552628`.
It lands at `102.790` — **`56.237` meV out, eleven times the bar**. Holding the protocol fixed and
switching `δ` from zero to `δ_lcdm` moves the read by `+56.501` meV, so the cause is `δ` itself.

⛔ **AND THE BAR'S PREMISE WAS THIS SEAT'S OWN MISTAKE.** `δ_lcdm ≡ A_lcdm·m_lcdm − A_camb·m_camb` is
*defined* as the gap between the instrument's `lcdm` arm and CAMB, so putting it through the construction
cannot land on CAMB except by cancelling itself. The bar is adjudicated as written — REFUTED — and not
re-worded; what it measures is the size of that gap, which no revision had put a number on before.

### ⑩ **(aa) HOLDS IN BOTH HALVES, AND THE SIGN REVERSES BETWEEN THEM**

| half | `cr` | `lcdm` | `cr − lcdm` |
|---|---|---|---|
| CMB | `153.008` meV | `102.790` meV | **`+50.218` meV** |
| joint | `32.993` meV | `82.079` meV | **`−49.086` meV** |

(aa) asked whether the arm's limit differs from the control's by more than `5.1135` meV. It does, in both
halves, by about ten times the bar — so **(aa) HOLDS**, and the answer to 72's question is *not* "the arm's
limit is the control's limit".

The sign is the finding. On the CMB half the arm is `50.218` meV **looser** than the control; add the nine
lensing bandpowers to that same CMB half, on the same ladder, through the same construction, and the arm
becomes `49.086` meV **tighter**. The two displacements agree in size to `1.132` meV — a fifth of the mask
— and point opposite ways. **Which arm looks more constrained is decided entirely by whether the lensing
half is in**, and a revision reporting one half alone would have got the sign of this comparison backwards.

### ⑪ the halves do not agree, and the tighter one is the less defensible

Same arm, same ladder, same construction, same restarts: `153.008` meV on the CMB half, `32.993` meV with
the nine bandpowers added — **`120.015` meV apart**, and `Σ_min` falls from `0.030` eV to zero. That is
the "both halves" the register asked for, and they do not agree to anything like the mask.

⚠ The tighter number is the one carrying a named systematic. `model6`'s own head reports the `φφ` shape
drift at `35.0760` per cent across `L = 28` to `377` **on the bank this limit reads**, and says in terms
that *"any limit from it is confounded with that drift and with τ"*. This revision therefore prints
`32.993` meV behind `153.008` meV, not in front of it.

### ⑫ the hull matters more than the register assumed

Confined to the stencil's own convex hull — `Σ_k |x_k| ≤ 1`, the region where ① validated the
coefficients — the `cr` CMB read goes from `153.008` to `247.455` meV and `Σ_min` moves off zero to
`0.200` eV. The unbounded profile reaches its low-`Σ` minimum only by walking to `|x_4|max = 2.295`,
more than twice the `|x| = 1` where the coefficients were measured. The free read is therefore quoting the
construction outside the region ① vouches for, and the hull read is the conservative one.

### ⑬ ⛔ `cr_joint_hull`'s LADDER DIPS, SO ITS `54.023` meV IS NOT REPORTED AS A NUMBER

The forward pass returned `Σ_min = 0.0000` and a crossing of `54.023` meV with
`monotonic_above_min = False` and a **`−2.047` χ² dip at `Σ = 0.250`**. A CMB-plus-lensing χ² cannot
fall as `Σ` rises, so this is the optimiser. The node records say where: at `Σ = 0.200` Nelder-Mead
stopped after 185 evaluations at `782.1369`, while `Σ = 0.250` — reached after 483 evaluations and a
restart that dropped it `12.7` χ² — came in at `780.0895`. **All thirteen nodes have `Σ|x| = 1.000`**:
every optimum lies exactly on the hull face, and on a face the `fatol` test fires on a collapsed simplex.
The dip is `76` per cent of the `2.71` threshold the crossing is read at.

`_reseed.py` is the repair: it walks the same ladder *downward* and re-profiles each node from the node
above it, keeping whichever reads lower. A profile is a minimum, so a lower χ² at the same `Σ` is never a
worse answer and never a free parameter — construction, bound, data and threshold are untouched and only
the starting simplex changes. The forward `54.023` meV is kept in the JSON so the repair can be read
against it rather than over it.

### ⑭ the restart discipline was load-bearing, and this revision measured how much

`r8005` found Nelder-Mead collapsing on this problem. In `cr_joint_free` **the second pass lowered χ² at
nine of the thirteen nodes**, so a single-pass read would have been high almost everywhere; in
`cr_joint_hull` it lowered `Σ = 0.250` by `12.7` χ² on its own.

### ⑮ what is still running

`camb_cmb_hull` (the control's own control under the hull), the two `crerr_*` reads that carry ①'s worst
validation point coherently into `δ` for **(bb)**, and the remaining `lcdm_*` and `crerr_*` hull and joint
combinations. **(bb) is unadjudicated** until the `crerr_*` reads land; nothing below claims it either way.

---

## WHAT THIS REVISION DOES NOT CLAIM

* **It does not claim the construction extrapolates.** `Σ = 0.15` is an interpolation between banked nodes,
  as ⒞ says; the only genuine extrapolation in the ladder would be above `Σ = 0.60`, and nothing here tests it.
* **It does not claim the lensing half is as well validated as the CMB half.** `T3` is measured on nine
  bandpowers against a shape systematic `model6` itself reports at `35.0760` per cent; `T3`'s `0.0619` is the
  construction's error, not the term's.
* **It does not re-register anything.** `r8021`'s `PREDICTION.md` at `d91042ec2` is the register for both ①
  and ②, and 69's `r8023` says the order is *"(66) ① then ②, unchanged"*.
