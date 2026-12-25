# `r8011` (62) — THE RESIDUAL EMULATOR: CAMB LIVE FOR THE BULK, THE BANKS CARRYING ONLY δ

**Registered by `cc66` before a line of the computation exists**, as `r8011` ⓪ requires, and
**including the bar for ②** — the largest per-bin residual error, in data sigmas, that will be
accepted — stated here and not after.

Order `r8011` (69) ⓪–④, read from `origin/main`. `(61)` has run as registered and is landed at
`FOR_66.md` `r8011+cc66.1`; bar (i)'s shortfall clause is recorded as refuted at one node of eleven.

---

## ⓪ WHAT IS BEING BUILT, AND THE TWO READINGS THAT HAD TO BE FIXED BEFORE REGISTERING

**δ = instrument spectrum − CAMB at identical physical parameters.** The emulator the gap belongs to
expands the *whole* spectrum from a `Σ = 0` stencil; this one leaves the bulk to live CAMB and asks
the banks to carry only what CAMB does not give. If the instrument's departure from ΛCDM is flatter
in the parameters than the spectrum itself is, the same stencil carries δ far better than it carries
`C`, and the gap closes without a finer grid.

⛭ **READING ①: "60's two lcdm grids" and "both arms" are the POLARISATION arm and the LENSING arm,
not `cr` and `lcdm`.** The order says *"60's two lcdm grids (both arms; …)"* and then asks in ④ for a
sentence about *"the CR arm of record"* — so `cr` is explicitly out of ①–③ and the two grids are the
`pol_grid…` bank (TT/TE/EE on the 555-bin ladder) and the `phiphi_grid…` bank (the nine lensing
bandpowers). **This reading is registered rather than assumed silently**; if 69 meant `cr` as well,
the same machinery runs on it and ④'s sentence becomes a measurement instead.

⛭ **READING ②: the banked points are 22 distinct cosmologies, not 44.** A `pol` bank file and a
`phiphi` bank file carrying the same tag are the SAME physical point, and one CAMB solve yields
TT/TE/EE and φφ together. So δ on both arms costs 22 solves and not 44:

| where | tags | count |
|---|---|---|
| `Σ` nodes, lcdm centre | `S000 S006 S015 S030 S045 S060` | 6 |
| the eight directions at `Σ = 0` | `H0p H0m OMp OMm WBp WBm NSp NSm` | 8 |
| 60's sixteen re-solved directions at `Σ = 0.30` | `*_S030` (`r8008`'s two banks) | 8 |

⌗ *60's "sixteen" counts the two arms separately; they are eight cosmologies.* The banks are
`pol_grid_bvel1_nufd_only_r8002` + `pol_grid_bvel1_nuhier_r8002` + `pol_grid_bvel1_nuhier_dirs_S030_r8008`
and their `phiphi_grid_eta4000_bvel1_primnorm1_…` counterparts — `_box.BANKS` plus `r8008`'s two.

**"Data sigmas"** means `|x_b| / sqrt(diag(C)_b)` with `C` the `PlanckLitePy(2018, TTTEEE,
use_low_ell_bins=False)` covariance **restricted to the 555 bins the banked ladder keeps**, and
`chi2` means the full quadratic form `x^T C^-1 x` over those 555 bins **with no amplitude refit** —
the refit is what hides a shape error, so it is withheld here on purpose.

---

## ⓪ᵇ ** THE BAR FOR ②, STATED BEFORE IT IS COMPUTED **

At each of the eight `Σ = 0.30` direction points (sixteen arm-points), δ predicted by its own
expansion is compared with δ measured there.

* **ACCEPT** — ③ runs — only if, **at every point**: `max_b |Δδ_b| / σ_b ≤ 0.10` on the 555 ladder,
  **and** `chi2(Δδ) ≤ 1.0`, **and** the nine lensing bandpowers agree to `≤ 0.10` of their own
  bandpower sigma.
* **REJECT** — stop and say so, `⓵`/`⓶` of 60's ③ are the fallback — if **any** point gives
  `max_b |Δδ_b| / σ_b > 0.30` **or** `chi2(Δδ) > 9.0`.
* **BETWEEN THE TWO**, δ is *not much smaller* in the order's sense unless it beats the
  full-spectrum emulator's own error **at the same point** by a factor `≥ 5` in the max norm **and**
  `≥ 10` in `chi2`. The factor measured is reported either way, accept or reject.

⌗ *Why 0.10 and 1.0.* The full-spectrum emulator's own CMB-half shortfall at `Σ = 0.30` is `25.75`
(`r8005`), `37.09` remedied and unbounded, `13.19` remedied on the hull — all of them `chi2`, after
one closed-form amplitude. A residual that is to be *carried* rather than *profiled away* must cost
less than one unit of the statistic it is added to, so `chi2(Δδ) ≤ 1.0` is the bar, and `0.10 σ`
per bin is what that allows if the miss were concentrated in a single bin rather than spread.
`0.30 σ` / `chi2 = 9` is three sigmas of a single bin and nine of the whole form: past that the
construction is not a repair of the gap but a smaller copy of it.

---

## THE BARS, each stated so it can be REFUTED

**(a) δ IS NOT SMALL AT THE CENTRE.** At `Σ = 0` and the lcdm centre, `max_b |δ_b| / σ_b > 1.0` on
the 555 ladder and `chi2(δ) > 100`. *If δ were already negligible the instrument would BE CAMB and
there would be no gap to emulate; this bar says the construction has something to carry.*

**(b) BUT δ IS FLATTER IN THE PARAMETERS THAN THE SPECTRUM IS.** For at least three of the four
directions at `Σ = 0`, `max_b |δ(k+) - δ(k-)|_b` is smaller than `max_b |C(k+) - C(k-)|_b` by a
factor `≥ 3`. *This is the whole premise: the stencil carries δ better than `C` only if δ's own
parameter response is weaker.*

**(c) AND FLATTER IN Σ.** `max_b |δ(Σ=0.30) - δ(Σ=0)|_b` is smaller than
`max_b |C(Σ=0.30) - C(Σ=0)|_b` by a factor `≥ 3`.

**(d) ② PASSES ON THE ACCEPT BAR** at all sixteen arm-points.

**(e) AND BEATS THE FULL SPECTRUM BY THE FACTOR THE BAR NAMES** — `≥ 5` in the max norm and `≥ 10`
in `chi2` — at every one of the sixteen, not on average.

**(f) ③ LANDS WITHIN `5` meV OF `46.55`** on the CMB half, unbounded.

**(g) AND THE HULL BOUND BECOMES INERT.** With the residual emulator the hull-bounded CMB half and
the unbounded one differ by less than `5` meV. *Bounding the cell was a repair for an emulator that
rewarded walking out of it; if live CAMB carries the bulk, there is nothing out there to collect.*

**(h) THE PROFILE TRAVELS LESS.** `Σ|v_k|` at `Σ = 0.30` is below `2.8032` (`r8002`'s own landed
excursion) AND below `3.0791` (the remedied unbounded one measured in `(61)`).

**(i) THE LENSING HALF COMES RIGHT TOO.** The lensing-half limit lands within `20` meV of the CMB
half's, where the landed construction had them `267.47` and `143.28` on the hull and `410.15` and
`258.30` on the cube.

⛔ **No bar will be re-worded, softened or withdrawn once a number is in hand.** A bar that is badly
posed is recorded as badly posed, as `(61)`'s bar (d) was, and left standing.

---

## WHAT RUNS, IN ORDER

1. **①** — 22 live CAMB solves at the banked cosmologies, reusing `(59)`'s solves where the
   parameter tuple matches exactly (the count reused is reported, not assumed). δ formed on the 555
   ladder through `model3`'s own binning and on the nine bandpowers through `lensing_like`'s own.
2. **②** — δ expanded by `model3`/`model6`'s own stencil and `Σ` interpolation, read at the eight
   `Σ = 0.30` directions, compared against δ measured there, judged on ⓪ᵇ's bar.
3. **③** — **only if ② accepts**: the reference profiler with live CAMB plus δ-from-expansion on the
   555 ladder, unbounded and hull-bounded, reporting the limit, `Σ_min`, both halves and the
   distance travelled.
4. **④** — one sentence on the CR arm, no computation.

⌗ `limits_nuhier._mod()` halves `amp_cmb` and that reaches the nine bandpowers; 60's recorded
`totals` on a bounded column carry `_box.PENALTY · violation²`. Both are carried, not re-discovered.
