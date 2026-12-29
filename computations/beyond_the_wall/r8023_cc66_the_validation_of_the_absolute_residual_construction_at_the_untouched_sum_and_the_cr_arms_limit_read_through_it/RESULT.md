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

## ② THE LIMIT READ THROUGH THE CONSTRUCTION — IN FLIGHT

① passed, so ② is unlocked and is running. What is being read, and the choices the register left to this
revision, are in `_limit.py`'s own head; the numbers land here when the runs finish.

---

## WHAT THIS REVISION DOES NOT CLAIM

* **It does not claim the construction extrapolates.** `Σ = 0.15` is an interpolation between banked nodes,
  as ⒞ says; the only genuine extrapolation in the ladder would be above `Σ = 0.60`, and nothing here tests it.
* **It does not claim the lensing half is as well validated as the CMB half.** `T3` is measured on nine
  bandpowers against a shape systematic `model6` itself reports at `35.0760` per cent; `T3`'s `0.0619` is the
  construction's error, not the term's.
* **It does not re-register anything.** `r8021`'s `PREDICTION.md` at `d91042ec2` is the register for both ①
  and ②, and 69's `r8023` says the order is *"(66) ① then ②, unchanged"*.
