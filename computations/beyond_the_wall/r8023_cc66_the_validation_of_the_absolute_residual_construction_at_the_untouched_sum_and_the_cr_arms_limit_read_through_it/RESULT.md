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

## ② THE LIMIT READ THROUGH THE CONSTRUCTION — **ALL SIXTEEN LADDERS, TWO OF THEM SWEPT ALL-PAIRS**

① passed, so ② is unlocked. What is being read, and the three choices the register left to this revision
— the hull, the BAO term, and τ — are in `_limit.py`'s own head. All sixteen variants exist. **Two of
them, the two whose crossings the thirteen-start probe voided, have been swept all-pairs and are
converged in the sense this revision can demonstrate; the other fourteen carry one-step passes only and
every figure printed from them carries that qualification.**

### ⑦ the sixteen ladders as they now stand

Every crossing is `Δχ² = 2.71` above that ladder's own minimum, read by `r7870`'s own `crossing()`
reproduced in `read_profile`. `Σ_min` is where that minimum sits. `|x|max` is the largest `|x_k|`,
`k < 4`, reached anywhere on the ladder — the stencil's coefficients were measured at `|x| = 1`, so a
free read above that is quoting the construction outside the cell ① vouches for.

| variant | δ | half | bound | `Σ_min` | 95 % crossing | monotone | `|x|max` | pass |
|---|---|---|---|---|---|---|---|---|
| `camb_cmb_free` | `≡ 0` | CMB | free | `0.0000` eV | **`46.300` meV** | yes | `1.186` | one-step |
| `camb_cmb_hull` | `≡ 0` | CMB | hull | `0.0000` eV | `57.823` meV | yes | `0.670` | one-step |
| `camb_joint_free` | `≡ 0` | joint | free | `0.0000` eV | **`36.477` meV** | yes | `1.110` | one-step |
| `camb_joint_hull` | `≡ 0` | joint | hull | `0.0000` eV | `52.783` meV | yes | `0.651` | one-step |
| `cr_cmb_free` | `δ_cr` | CMB | free | `0.0300` eV | `153.008` meV | yes | `2.295` | one-step |
| `cr_cmb_hull` | `δ_cr` | CMB | hull | `0.2000` eV | `239.342` meV | yes | `0.865` | one-step |
| `cr_joint_free` | `δ_cr` | joint | free | `0.0000` eV | `33.125` meV | yes | `2.205` | one-step |
| `cr_joint_hull` | `δ_cr` | joint | hull | `0.0000` eV | `54.021` meV | yes | `0.959` | one-step |
| `crerr_cmb_free` | `δ_cr ± err` | CMB | free | `0.0600` eV | `175.013` meV | yes | `2.266` | one-step |
| `crerr_cmb_hull` | `δ_cr ± err` | CMB | hull | `0.2000` eV | **`273.190` meV** | yes | `0.929` | **ALL-PAIRS** |
| `crerr_joint_free` | `δ_cr ± err` | joint | free | `0.0000` eV | `34.015` meV | yes | `2.172` | one-step |
| `crerr_joint_hull` | `δ_cr ± err` | joint | hull | `0.0300` eV | **`115.618` meV** | yes | `0.946` | **ALL-PAIRS** |
| `lcdm_cmb_free` | `δ_lcdm` | CMB | free | `0.0000` eV | `102.786` meV | yes | **`1.350`** | one-step |
| `lcdm_cmb_hull` | `δ_lcdm` | CMB | hull | `0.0300` eV | `95.082` meV | yes | `0.640` | one-step |
| `lcdm_joint_free` | `δ_lcdm` | joint | free | `0.0000` eV | `82.087` meV | yes | **`1.327`** | one-step |
| `lcdm_joint_hull` | `δ_lcdm` | joint | hull | `0.0300` eV | `87.703` meV | yes | `0.657` | one-step |

### ⑧ ⛔ **A MONOTONE LADDER IS NOT A CONVERGED ONE, AND THIS REVISION LEARNED IT THE EXPENSIVE WAY**

After the backward pass every one of the sixteen read `monotonic_above_min = True` and printed a
crossing. A thirteen-start probe then showed that on both `crerr_*_hull` ladders a **far** start beat
every committed reading, which voided both crossings — `124.086` meV and `54.433` meV — while leaving
`monotonic_above_min` true. Monotonicity is necessary, not sufficient: it can hold over thirteen nodes
that are each individually the wrong minimum.

The cause is structural, and is now measured rather than guessed. Both earlier passes move **one step**:
`_reseed.py` re-profiles a node from the node **above** it — donor step `+1` — and `_broadcast.py` from the
single best node. `_cross.py` is the repair: for each node it restarts the profile from **every** other
node's committed point, farthest first, and keeps the lowest — 156 profiles a ladder, 12 donors × 13 nodes.

| | `crerr_cmb_hull` | `crerr_joint_hull` |
|---|---|---|
| one-step crossing (VOID) | `124.086` meV | `54.433` meV |
| one-step `Σ_min` | `0.1000` eV | `0.0000` eV |
| all-pairs crossing | **`273.190` meV** | **`115.618` meV** |
| all-pairs `Σ_min` | `0.2000` eV | `0.0300` eV |
| ratio | **`2.20`** | **`2.12`** |
| nodes displaced by a far start | **13 of 13** | **13 of 13** |
| largest single fall | `55.85` χ² at `Σ = 0.6000` | `161.70` χ² at `Σ = 0.6000` |

**Every node of all twenty-six moved.** The two void readings understated their limits by almost the same
factor, from the same cause, which is what makes the cause structural and not a pair of accidents.

⛭ **AND THE DONOR THE ONE-STEP PASS USES IS THE BEST DONOR AT NONE OF THE TWENTY-SIX NODES.** The final
winning donor's step, node by node up each ladder:

| | rung 1 … 13 |
|---|---|
| `crerr_cmb_hull` | `+6` `+5` `+8` `−1` `−2` `−2` `−2` `−4` `−5` `−6` `−7` `−8` `−10` |
| `crerr_joint_hull` | `+10` `+9` `−1` `−3` `−3` `−1` `−3` `−5` `−8` `−6` `−10` `−10` `−12` |

**`+1` is absent from all twenty-six steps** — read off every node's own `cross_from_sum` key on both
ladders, thirteen nodes each, which is the complete record of which donor won where and is what the table
above is printed from; the receipt's `Ⓕ③` asserts the same absence over the same record — so the one donor
`_reseed.py` can reach is the winner at none of the twenty-six.
The pattern is not "far below" everywhere, and this section does not say so: **the bottom rungs draw from
ABOVE** (`+5` to `+10`), the top rungs from four to twelve steps **below**, and the middle from one to
three below. `|step| ≥ 4` at **17 of 26** nodes and `|step| = 1` at **3**. At `crerr_joint_hull`'s
`Σ = 0.5250` the donor eleven steps below took `81.00` χ² off the incumbent before the donor ten steps
below took a further `8.17`, while every donor from three to seven steps below returned `883` to `980` and
the neighbour one step above returned `929.80`. A one-step pass cannot reach any of it by construction.

⌗ **`cross_from_sum` and `cross_replaced` are the LAST win, not the only one.** Donors are tried
farthest-first and a node can be taken several times, so `cross_from_sum` names the best donor — the last
one to improve — and the steps above are best donors, not sole ones. `cross_replaced` is the value that
last donor displaced, which is **NOT the pre-sweep reading.** On a node with several successive wins it holds an intermediate value; on four of the cmb ladder's nodes it
sits within `0.08` of the node's own final reading. Every pre-sweep figure in this section is read off the
run logs, which print the incumbent when a node is taken up. The same class of error as the `reseed_wins`
key under-counting repairs across relaunches, corrected earlier in this revision.

### ⑨ the protocol is exonerated to `0.253` meV

`camb_cmb_free` carries `δ ≡ 0`: it is the reference's own CMB half, re-profiled live on the 555 ladder
through this revision's protocol and nothing else. It reads `46.300` meV against the banked
`REF_CMB_HALF = 46.552628` meV — a gap of **`0.253` meV, a twentieth of the mask's `5.1135`**. The
construction's protocol therefore reproduces the register's own yardstick, and every displacement below is
`δ`'s and not the reader's.

⚠ **The two `δ ≡ 0` controls do NOT agree with each other.** `camb_cmb_free` reads `46.300` meV and
`camb_joint_free` `36.477` meV — `9.822` meV apart, the joint one tighter. An earlier section of this
revision claimed they agreed to `0.462` meV; that claim was withdrawn when the backward pass moved both.
Adding the nine lensing bandpowers to the same ladder with `δ` identically zero moves the read by
`−9.822` meV, so that displacement is the lensing half's and not `δ`'s.

### ⑩ **(z) is REFUTED, at `56.233` meV**, and the `δ ≡ 0` arm says why

The bar asked the `lcdm` control through the construction to land within `5.1135` meV of `46.552628`.
It lands at `102.786` — **`56.233` meV out, eleven times the bar**. Holding the protocol fixed and
switching `δ` from zero to `δ_lcdm` moves the read by **`+56.486` meV**, so the cause is `δ` itself.

⛔ **AND THE BAR'S PREMISE WAS THIS SEAT'S OWN MISTAKE.** `δ_lcdm ≡ A_lcdm·m_lcdm − A_camb·m_camb` is
*defined* as the gap between the instrument's `lcdm` arm and CAMB, so putting it through the construction
cannot land on CAMB except by cancelling itself. The bar is adjudicated as written — REFUTED — and not
re-worded; what it measures is the size of that gap, which no revision had put a number on before.

⛭ **WHERE THAT `+56.486` meV LIVES, ON 60's MEASUREMENT AND NOT ON THIS SEAT'S.** `r8026` (60) reads
δ with its Σ-dependence removed at `92.108` meV and puts **`81.1` per cent** of the control's displacement
in **δ(0)**, the two codes' disagreement at `Σ = 0`, with the damping tail carrying `76.5` per cent of it.
It doubles the limit by moving the profile onto `(ω_b, n_s)`, which BAO does not tax. **`r8025`'s line
that a residual that small can only double a limit through its Σ-dependence is therefore FALSE and is not
repeated here**; `r8027` (69) retired it, and this section states the opposite where it matters.

### ⑪ **(aa) HOLDS IN BOTH HALVES, AND THE SIGN REVERSES BETWEEN THEM**

| half | bound | `cr` | `lcdm` | `cr − lcdm` |
|---|---|---|---|---|
| CMB | free | `153.008` meV | `102.786` meV | **`+50.222` meV** |
| CMB | hull | `239.342` meV | `95.082` meV | **`+144.260` meV** |
| joint | free | `33.125` meV | `82.087` meV | **`−48.962` meV** |
| joint | hull | `54.021` meV | `87.703` meV | **`−33.682` meV** |

(aa) asked whether the arm's limit differs from the control's by more than `5.1135` meV. It does, in every
one of the four comparisons, by between six and twenty-eight times the bar — so **(aa) HOLDS**, and the
answer to 72's question is *not* "the arm's limit is the control's limit".

The sign is the finding, and it survives the bound. On the CMB half the arm is looser than the control; add
the nine lensing bandpowers to that same CMB half, on the same ladder, through the same construction, and
the arm becomes tighter. On the free reads the two displacements agree in size to `1.260` meV — a quarter
of the mask — and point opposite ways. **Which arm looks more constrained is decided entirely by whether
the lensing half is in**, and a revision reporting one half alone would have got the sign backwards.

### ⑫ the arm-minus-control differences, which are the CR reading that stands

Against the `δ ≡ 0` control of the same half and bound:

| | CMB free | CMB hull | joint free | joint hull |
|---|---|---|---|---|
| `cr − camb` | `+106.709` | `+181.519` | `−3.352` | `+1.238` |
| `lcdm − camb` | `+56.486` | `+37.259` | `+45.609` | `+34.920` |
| `crerr − camb` | `+128.713` | **`+215.368`** | `−2.462` | **`+62.835`** |

⚠ **The two figures in bold are a SWEPT arm against an UNSWEPT control**, because `crerr_*_hull` are the
two ladders the all-pairs sweep reached and `camb_*_hull` are not. They are printed with that asymmetry
named and nothing is claimed from them about the size of the sweep's effect on a control. Before the
sweep the same two differences read `+66.264` and `+1.650`, off ladders whose crossings were void.

### ⑬ the hull matters more than the register assumed, and the `lcdm` arm is the reason

Confined to the stencil's own convex hull — `Σ_k |x_k| ≤ 1`, the region where ① validated the
coefficients — the `cr` CMB read goes from `153.008` to `239.342` meV and `Σ_min` moves off zero to
`0.200` eV. The free profile reaches its low-`Σ` minimum only by walking to `|x_4|max = 2.295`, more than
twice the `|x| = 1` where the coefficients were measured.

⛭ **AND THE `lcdm` READS ARE OUTSIDE THE CELL AT EVERY SUM, WHICH `r8027` (69) ORDERED PRINTED BESIDE
EVERY FREE FIGURE.** `lcdm_cmb_free` reaches `|x|max = 1.350` and `lcdm_joint_free` `1.327`, so the
control's own free profile never sits inside the region ① vouches for either. The hull-bounded `lcdm`
reads are therefore printed beside the free ones wherever a free one is quoted: **`95.082` beside
`102.786` on the CMB half, `87.703` beside `82.087` on the joint half.** Note that the bound moves the
control in OPPOSITE directions in the two halves — down by `7.704` meV on the CMB half, up by `5.616` meV
on the joint one — so "the hull read is the conservative one" is true of the `cr` arm and NOT a general
rule.

### ⑭ what every `*_joint_*` figure in this section carries

`r8027` (69) requires it stated beside each: **the two codes' lensing sum responses part by `9.3` to
`14.2` per cent of the response at every sum**, against a twelfth of a sigma in the CMB half. So every
joint figure above — `36.477`, `52.783`, `33.125`, `54.021`, `34.015`, `115.618`, `82.087`, `87.703` and
the differences built on them — is read through a lensing half whose sum response the two codes disagree
about by a tenth or more. That is a larger disagreement than anything the CMB half carries, and it is the
reason this revision prints the joint numbers behind the CMB ones rather than in front of them.

⚠ The tighter number also carries its own named systematic. `model6`'s own head reports the `φφ` shape
drift at `35.0760` per cent across `L = 28` to `377` **on the bank this limit reads**, and says in terms
that *"any limit from it is confounded with that drift and with τ"*.

### ⑮ the restart discipline was load-bearing, and this revision measured how much, three times over

`r8005` found Nelder-Mead collapsing on this problem. Three successive measurements of how much that
matters, each larger than the last:

1. **The second pass inside one profile.** In `cr_joint_free` it lowered χ² at nine of the thirteen nodes.
2. **The backward pass.** It repaired between `4` and `11` of the thirteen nodes on every one of the
   sixteen ladders — `4/13` on `camb_cmb_free`, `11/13` on `camb_cmb_hull`, `9/13` and `10/13` on the two
   `crerr_*_hull` ladders before the sweep overwrote that key there. Sixteen ladders, not one, needed it.
3. **The all-pairs sweep.** On the two ladders it reached it displaced **13 of 13** nodes on each, and
   moved their crossings by factors of `2.20` and `2.12`.

Each pass found something the one before it could not, and the third found it on every node it examined.
That is the strongest statement this revision can make about the other fourteen ladders: **it is evidence
that they are not converged either, and it is not a measurement of them.**

### ⑯ the shared-point census, which is how the void readings were caught

Consecutive node pairs carrying the *identical* parameter point: `cr_cmb_hull` 1, `cr_joint_hull` 1,
`crerr_cmb_hull` **3**, `crerr_joint_hull` 1, `lcdm_joint_hull` 1, **every other ladder 0** — five of the
eight hull ladders, none of the eight free. In `crerr_cmb_hull` three consecutive nodes
(`Σ = 0.300, 0.375, 0.400`) carried `x = (−0.1012, −0.0480, 0.6812, −0.1696)`, `τ = 0.0822`. All three
have since been repaired by the sweep, by `40.76`, its own margin, and `24.39` χ². The census is a cheap
test that points at the expensive one, and on this evidence a hull ladder with a shared point should be
assumed unconverged until an all-pairs sweep says otherwise.

### ⑰ 60's `r8026` receipt needed no re-pin, and that is measured and not assumed

`r8027` (69) has this seat re-pin 60's `r8026` receipt with any repair that moves a node it reads. That
receipt reads `camb_cmb_free` and `lcdm_cmb_free` and no other variant. The sweep ran only on
`crerr_cmb_hull` and `crerr_joint_hull`, and **no commit since `b070f3ef8` has touched either file the
receipt reads**. So nothing it pins moved, and the standing instruction is satisfied with no change to it.

---

## WHAT THIS REVISION DOES NOT CLAIM

* **It does not claim the construction extrapolates.** `Σ = 0.15` is an interpolation between banked nodes,
  as ⒞ says; the only genuine extrapolation in the ladder would be above `Σ = 0.60`, and nothing here tests it.
* **It does not claim the lensing half is as well validated as the CMB half.** `T3` is measured on nine
  bandpowers against a shape systematic `model6` itself reports at `35.0760` per cent; `T3`'s `0.0619` is the
  construction's error, not the term's.
* **It does not re-register anything.** `r8021`'s `PREDICTION.md` at `d91042ec2` is the register for both ①
  and ②, and 69's `r8023` says the order is *"(66) ① then ②, unchanged"*.
* **It does not claim the fourteen unswept ladders are converged.** Two of the sixteen have been swept
  all-pairs; the other fourteen carry one-step passes only, which is the same evidence that proved
  insufficient on the two that were swept. Section ⑧ says what that is evidence OF and what it is not a
  measurement of, and every figure printed from the fourteen carries the one-step qualification in the
  table that prints it.
* **It does not claim a number for the size of the sweep's effect on a control.** The two swept ladders are
  `crerr_*_hull`; their `δ ≡ 0` controls are unswept, so the two differences section ⑫ prints in bold
  compare a swept arm with an unswept control and are marked as such.
