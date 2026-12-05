# r7956 (60) — REGISTERED BEFORE ANY MEASUREMENT

*Order `r7955` (69). Four items. This file is committed AND pushed before the first number is taken;
every read that informs a call below is a read of a LANDED RECORD or of SOURCE, and each is named
with its line so the registration can be audited against what I could already see.*

## ⛔ WHAT I HAD ALREADY READ WHEN I WROTE THIS

- `r7954`'s own records: `crossings.json` (coarse) and `refine.json` (refined). From them, verbatim:
  the refined calibrated column's totals, its `min_at = 0.03`, its node-`0.06` delta `0.0640`, and
  its crossing `131.92` meV; the refined held crossings `153.54` / `144.72` / `153.41`; the
  pre-repair fixed point `x_fix_prerepair` and the repaired calibrated column's `x_at_node`.
- `envelope_closed.py`: `_cold(seed=7870)` (deterministic), `_fit` (Nelder-Mead, `xatol 1e-8` then
  `1e-9`, no bounds), `closed_envelope` (cold starts, then cross-seeding from the pool of every
  node's best until none improves by `1e-7`), `SUMS`, `DCHI2 = 2.71`, `MAX_PASSES = 6`, and `_read`'s
  LINEAR interpolation of the crossing between bracketing nodes.
- `r7944`'s `step_and_gn.py:183-224`: `gradient`, `curvature_diag` and `pulls` — the corpus's own
  dimensionless pull `|∂χ²/∂θ| / sqrt(½ ∂²χ²/∂θ²)`. **I borrow that function; I do not write a
  second one.** Its `AT` is the Σ node and is module-level, so this revision sets it rather than
  shadowing it.
- `model3.py:370-374` (`phys`), `:367-374` (`binned`), `:163-164` (the repaired coefficients),
  `ARMS` at `:56-59`, and `refit.py:35-36` (`STEP`, `CENTRE`).
- `r7749_70_leafgeom_refit/distances.py:26-34` — `DESI_ANISO` (6 rows), `DESI_ISO` (1 row),
  `THETA_OBS`, `THETA_SIG` — and `chi2_bao`'s body.
- `r7864`'s `attach` and `Ruler`, and `r7926/limit_split.py:62-67` — the `amp_cmb` halving.

**Nothing below has been run.** No minimiser, no column, no pull.

---

## ① THE FIXED POINT RE-DERIVED — `fixedpoint.py`

The order: *the calibrated column's minimum at its Σ node, with every parameter free; its vector
beside the old one, in physical units, and the pulls at it.* The Σ node is `r7934`/`r7940`'s own
`FIXED_NODE = 0.06`, kept so that the comparison is to the same locus and not to a new convention.
⚠ **The calibrated column's minimum over Σ is at `0.03`, not at `0.06`** (`refine.json`,
`min_at`). The fixed point is the vector at the node, not the column's lowest point, and that
distinction is load-bearing for item ② below, so it is stated here rather than in a footnote.

- **Ⓤ⓵ — control, not a call.** `binned` at `v = ±1` lands on the bank for all eight banked pairs
  (`r7954`'s `Ⓤ⓵`, worst `9.770e-15`), so everything below is read on the repaired units.

- **Ⓕ⓵ STRONG.** The re-derived point is a free minimum: every one of the five pulls (`H0`, `Ω_m`,
  `ω_b`, `n_s`, `τ`), computed by `r7944`'s borrowed `pulls`, is **below `0.10`**.
  *Reachable negative:* any pull at or above `0.10`. *Why I expect it:* `r7944`'s `Ⓔ` measured the
  calibrated node's worst pull two orders below the plain score's (which exceeded 1), and `_fit`
  already polishes each node twice.

- **Ⓕ⓶ STRONG.** The OLD fixed point is **not** a minimum of the repaired score: its worst pull,
  evaluated with the repair in, exceeds the new point's worst pull **by a factor of at least 10**.
  *Reachable negative:* a factor below 10 — which would mean the old point survives the repair as a
  near-minimum and `r7955`'s withdrawal of the held reading rests on less than it appears to.

- **Ⓕ⓷ WEAK.** The polish (`r7944`'s `refine`: Nelder-Mead, Powell, Nelder-Mead at `1e-12`/`1e-14`)
  improves the envelope's node-`0.06` vector by **less than `1e-3` in χ²** and moves **no component
  by more than `0.05` grid steps**. *Reachable negative:* a larger improvement or move. ⛔ If the
  negative lands, the POLISHED vector is the fixed point of record and item ② holds at it; the
  record says which was used either way, and the gap is carried into Ⓗ⓶.

- **Ⓕ⓸ STRONG.** The coarse and refined runs name ONE point, not two: at every Σ node the two runs
  share, the refined run's total is **≤** the coarse run's. *Why:* `_cold` is seeded, `_fit` is
  deterministic, and the refined run's cross-seeding pool is a superset at every pass, while a
  node's best is replaced only when it improves — so the refined totals cannot be higher.
  *Reachable negative:* a shared node where the refined total exceeds the coarse one by more than
  `1e-7`, `_fit`'s own improvement threshold — which would mean the envelope is not the
  deterministic object this argument treats it as.

- **Ⓟ⓵ STRONG.** *Before the old and the new point are set side by side in physical units, how
  many-to-one is the label?* The old fixed point has **two** physical readings — `binned` read its
  `x4` as physical offsets, `phys` and the BAO term read the same `x4` as grid steps — and the two
  readings of its `Ω_m` differ **by more than the re-derived point's own move in `Ω_m`**.
  *Reachable negative:* the two readings differ by less than the move, in which case a single
  physical old vector may be quoted and the comparison is one subtraction. ⛔ The physical table
  therefore carries THREE columns, not two: old-as-steps, old-as-physical, and new.

---

## ② THE THREE HELD COLUMNS AT THE NEW POINT — `held.py`

*The direction is registered here, before the columns run, as the order requires.*

- **Ⓗ⓵ STRONG — THE DIRECTION.** Holding **TIGHTENS** at the new point: each of the three held
  crossings (`n_s` held, `ω_b` held, both held) is **below** the free column's `131.92` meV of
  record. *Reachable negative:* a held crossing at or above `131.92`. *The argument:* a hold at the
  free column's own optimum is a restriction of the same minimisation, so the held total is ≥ the
  free total at every node and EQUAL at `Σ = 0.06`; a pointwise-larger Δχ² crosses `2.71` earlier.

- **Ⓗ⓶ STRONG — THE PREMISE THAT ARGUMENT REASONS FROM, GATED AND NOT ASSUMED.** At every Σ node
  the held column's total is **≥ the free column's refined total minus the polish gap measured in
  Ⓕ⓷**, and at `Σ = 0.06` the held total equals the fixed point's own total to within `1e-6`.
  *Reachable negative:* a node where a held total falls below that bound — which would mean the
  free column is not minimised there, and any difference between the columns is a minimiser
  difference and not the hold. ⛔ This is the gate that can turn Ⓗ⓵ into a measurement of
  `closed_envelope` instead of a measurement of the hold, so it runs on the same node set.

- **Ⓗ⓷ WEAK — THE BOUND.** The loosening a hold can produce is bounded by the gap between the free
  column's node-`0.06` total and its minimum at `Σ = 0.03`, which `refine.json` gives as `0.0640`
  in χ²: **no held crossing exceeds `134.0` meV.** *Reachable negative:* a held crossing above
  `134.0`. ⚠ If the polished node-`0.06` total falls below the `Σ = 0.03` total the gap closes, the
  minimum moves to `0.06`, and the bound becomes `131.92` exactly; the record states which branch
  held.

- **Ⓗ⓸ STRONG — THE STOP RULE, SPLIT.** Against `r7954`'s refined `153.54` / `144.72` / `153.41`:
  **`n_s` held and both held each move more than `20` meV, and `ω_b` held moves less than `20`**
  — so the rule fires on two of three and this revision reports before item ④.
  *Reachable negative:* fewer than two over the threshold, or `ω_b` held over it.

- **Ⓗ⓹ WEAK — THE ORDERING, AGAINST THE REFERENCE'S.** The reference holds `31.26` (`n_s`),
  `31.87` (`ω_b`), `30.19` (both) against its free `33.98`: holding tightens, both held is the
  tightest, `n_s` held is tighter than `ω_b` held. The instrument's three at the new point come out
  in **that same order — both < `n_s` < `ω_b`**. *Reachable negative:* any other ordering of the
  three.

---

## ③ THE COLUMN'S OTHER INPUTS, AUDITED — `inputs.py`

*The order: every node, constant or vector the calibrated column takes that was itself found by a
fit under the old units, re-derived; and each one that was NOT fit-derived named, so the audit is an
enumeration and not a search that stopped when it found nothing.*

- **Ⓐ⓵ STRONG.** **Exactly ONE** input of the calibrated column was found by a fit that used
  `model3`'s `x4` convention: the hold point of item ①. Every other input is published data, a
  background tabulation, a fixed convention constant, or a deterministic seed.
  *Reachable negative:* a second fit-derived input — in which case it is re-derived here and named.

- **Ⓐ⓶ STRONG.** There is nevertheless a second **unit-dependent** input, not fit-derived, whose
  MEANING the repair changed: `envelope_closed._cold`'s twelve random starts, whose four `x4`
  components are drawn `N(0, 1)` and were read by `binned` as physical offsets before the repair
  and as grid steps after. *Reachable negative:* `_cold`'s `x4` components are all zero, or
  `binned` never sees them. ⌗ *A start is not a result, so this is not a defect; it is a change in
  which basins the envelope can enter, and it belongs in the audit for that reason.*

- **Ⓐ⓷ STRONG.** `refit.CENTRE` = (`68.570730`, `0.291246`, `0.021643`, `1.015066`) **is**
  fit-derived — but it is the `cr` arm's centre, and the calibrated column is the `lcdm` arm, whose
  centre is four literals (`67.40`, `0.3150`, `0.0224`, `0.965`). So the one fit-derived constant in
  the parameter basis is **not read by this column**. *Reachable negative:* the `lcdm` arm reads
  `CENTRE`, directly or through `ARMS`.

- **Ⓐ⓸ STRONG.** The BAO term's data are published literals and nothing in them was fit here: six
  anisotropic DESI DR2 rows, one isotropic row, and Planck's `THETA_OBS`/`THETA_SIG`.
  *Reachable negative:* any element of them derived inside this corpus.

- **Ⓐ⓹ WEAK.** The ruler bank `rd_grid_nufd.npz` carries no fitted quantity, and the calibrated
  column never clips against its bounds at the new point: `Ruler.clipped` is `0` after the column's
  pulls are taken. *Reachable negative:* a clip, or a fitted quantity in the bank.

---

## ④ THE DAMPING SHARE — CONDITIONAL, AND EXPECTED NOT TO BE REACHED

The order defers ④ behind the stop rule. **Ⓗ⓸ registers that the rule fires**, so ④ is expected not
to be taken in this revision; if Ⓗ⓸'s negative lands, ④ runs with cc66's ㊳ FWHM cut as primary and
the three redshift cuts beside it, and the cut is stated in the result rather than implied.

---

## ⛔ WHAT WOULD MAKE THIS REVISION WRONG RATHER THAN SURPRISING

1. Ⓗ⓶ failing — the columns would then differ by minimiser luck and Ⓗ⓵'s direction would be
   unreadable, whatever its sign came out as.
2. Ⓕ⓸ failing — the envelope would not be the deterministic object both items treat it as.
3. Ⓕ⓵ failing — a point with a pull above `0.10` is not a fixed point, and item ② would be holding
   at something that is not the free fit's optimum, which is the very defect `r7955` withdrew a
   reading over.
