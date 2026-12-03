# r7944 (60) — RESULT

Order `r7943` (69), items ①–④.  Fifty-six gates across four modules, nothing failing.
**Six registered calls refuted, every one reported as the finding and asserted by the gate that
would otherwise have carried the wish.**

---

## ① THE BASIS — THE TWO INSTRUMENTS HOLD THE SAME SIX, SO NO JACOBIAN IS OWED

`basis.py`, 16 gates, 0 failed.  Read off the **parse tree**, not off the prose: which names enter
which assignment, and which keywords reach `set_cosmology`.

- **The instrument** takes `[H0, Ω_m, ω_b, n_s]` as grid-step offsets, plus `Σ` in eV and `τ`.
  `STEP = (2.0, 0.0150, 0.0008, 0.020)`, the `lcdm` centre `(67.40, 0.3150, 0.0224, 0.965)`.  The
  matter parameter is the dimensionless **`Ω_m`** — not `ω_c`, not `ω_m`.  `H0` is free; **`θ_*` is
  never held**, it is assigned FROM the background's own `D_M` and `R_S` and no environment knob
  sets it.
- **`Ω_m` includes the neutrinos' late mass.**  `ONU` is formed from `MNU` and `H0` alone;
  `OCDM = OM − OB − ONU`; the clustering source carries `(OM − ONU)`.  Measured, not read: doubling
  the sum at fixed `Ω_m` moves the cold sector by exactly minus the neutrinos' gain —
  `ΔΩ_ν = +1.418062014321e-03`, `ΔΩ_cdm = −1.418062014321e-03`, closing to `4.12e-18`.
- **The reference's basis is the same.**  Off cc66's own `ref555_deg.py`: `om_m = om·(h0/100)²`,
  `omch2 = max(om_m − wb − omnuh2, 1e-4)`, `set_cosmology(H0=…, ombh2=…, mnu=…)` with neither
  `cosmomc_theta` nor `thetastar` among its keywords.
  ⇒ **No Jacobian transform is owed and the sign difference is not a basis artefact.**
- The one residual difference is the neutrino density relation: `ω_ν` mine `6.441915396e-04`
  against CAMB's `6.451616715e-04`, **0.1504 per cent**; the derived `ω_cb` `0.142452748` against
  `0.142451778`, **0.0007 per cent**.

**⛔ `PREDICTION.md`'s `Ⓑ⓶ᵉ` REFUTED.**  I registered that the dust total at `a = 1` is unchanged by
the sum at fixed `Ω_m`.  It is not.  Under `NUFD` the dust total is `(OM − ONU_EARLY) + Onu_of(a)`,
which at `a = 1` is `Ω_m + (Ω_ν,FD − Ω_ν,93.14)` — the file's own documented gap between its
Fermi-Dirac late density and the `93.14` rule it subtracted.  So it **does** move with the sum, by
`5.4003e-05` of the total, and the rate by up to `1.0144e-03` over `a = 0.01` to `1`.  The gate now
asserts that identity (residual `2.7e-17`).  What the basis question needs survives: the cold sector
carries the whole of the clustering budget's change, and the residual background motion is a stated
convention systematic below one part in ten thousand.

## ② THE STEP — IT SETTLES, AND ONE OF THE TWO SIGNS WAS THE FUNCTION AND THE LOCUS

`step_and_gn.py`, 24 gates, 0 failed.  `r7924`'s `hessian`, `_inv` and `widths` taken off its parse
tree (`9c38671e30b2f89d`, `61b2c6ecda58d8ba`, `57caf591797d69c4`) and its step of record read from
its record.

**The ladder on the block of record settles.**  Four rungs of `(dΣ, ddev, dτ) = (6.25e-04,
1.5625e-04, 1e-03)` and its halves:

| rung | `corr(Σ,H0)` | `corr(Σ,Ω_m)` | `corr(Σ,ω_b)` | `corr(Σ,n_s)` | `corr(Σ,τ)` |
|---|---|---|---|---|---|
| 1 | +0.178465 | −0.339698 | +0.321749 | +0.460132 | +0.133070 |
| 1/2 | +0.178523 | −0.339726 | +0.321803 | +0.460133 | +0.133036 |
| 1/4 | +0.178534 | −0.339731 | +0.321815 | +0.460133 | +0.133032 |
| 1/8 | +0.178534 | −0.339731 | +0.321817 | +0.460133 | +0.133032 |

Worst last-halving move `1.538e-06`; worst span over the whole ladder `6.957e-05`.  The first rung
reproduces `r7942`'s combined row to `0.0`.  **So the step is not the explanation** — and cc66's own
ladder failing to settle is about the reference's object, not this one.

**⛔ AN ERRATUM ON `r7924`, AND THEREFORE ON `r7938` AND `r7942`.**  That block is the curvature of
`Model6.chi2` **as it stands**, read at `r7888`'s banked node.  The limit's *calibrated column* —
the column 69's table says the row belongs to — runs neither.  `envelope_closed` **halves**
`amp_cmb` (`r7860`: `FOURPI` doubles all three blocks, so the amplitude the CMB solves for halves,
which scales the LENSING prediction by a half) and `r7864`'s `attach` replaces the minimised ruler
with the banked one.  Measured:

| | `χ²` at `r7888`'s node | `χ²` at `r7934`'s node |
|---|---|---|
| `Model6.chi2` as it stands | 2305.381747 | 2250.269708 |
| the calibrated column's own score | 561.631770 | **561.324898** |

The last entry reproduces the limit's banked total `561.324888` to `9.9e-06`, so the score built
here *is* the column's.  The two functions differ by **1688.944810** `χ²` at the same point.  And in
units of each direction's own width the record's node is nowhere near a minimum of the function
being curved there — pulls `H0` 15.96, `Ω_m` 4.71, `ω_b` 0.12, `n_s` 46.34, `τ` 55.42 — where the
calibrated node's pulls on its own score are `0.0018`, `0.0086`, `0.0455`, `0.00023`, `0.00046`.
A fresh refinement from the calibrated node gains `8.4e-06` of a `χ²`, so **that** locus is right.
`r7864`'s BAO cache is ruled out as a cause: with the cache removed every number comes back
identical.

**⛔ `PREDICTION.md`'s `Ⓔ⓹` REFUTED — and it was my own units error.**  I registered the five non-`Σ`
gradient components as "under a tenth of the `Σ` one in the same units".  They are not in the same
units: `∂χ²/∂H0` is per km/s/Mpc and `∂χ²/∂ω_b` is per `Ω_b h²`.  The restatement is the
dimensionless one, `|∂χ²/∂θ| / σ⁻¹`, and it is what the table above reports.

**On the column's own score at its own minimum the Hessian ladder does NOT settle.**  It is positive
definite on rungs 1 and 1/2 only (least eigenvalue `−1.59e+03` on the finest), and the two readable
rungs differ by up to `0.0876`.  ⇒ The reading passes to the **Gauss–Newton** block, exactly as the
order provides for.  `F = Jᵀ C⁻¹ J` from FIRST derivatives of the model — 555 CMB bins, 9 lensing
bandpowers, 13 BAO ratios, `τ` — with the nuisances the score solves internally removed by the
**Schur complement**; positive definite before (`+5.54e-05`) and after (`+1.55e+01`) it, and
converged on halving every first-difference step (`2.0e-05`).

**⛔ `PREDICTION.md`'s `Ⓔ⓵` SURVIVES ON THE RECORD'S OBJECT AND IS REFUTED ON THE COLUMN'S OWN.**
I registered that all four signs are the instrument's.  One flips, and it is one of the two 69 asked
about.

**THE ROW OF RECORD FOR 69** — Gauss–Newton on the calibrated score at the calibrated `Σ = 0.06`
node:

| | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` |
|---|---|---|---|---|---|
| instrument, Gauss–Newton, calibrated | **−0.065630** | **−0.547194** | +0.643487 | +0.771402 | +0.279715 |
| instrument, Hessian rung 1, calibrated | −0.028793 | −0.747049 | +0.682500 | +0.770220 | +0.275413 |
| instrument, Hessian rung 1/2, calibrated | −0.018450 | −0.834636 | +0.746911 | +0.818960 | +0.319484 |
| instrument, the block of record (`r7942`) | +0.178465 | −0.339698 | +0.321749 | +0.460132 | +0.133070 |
| reference (cc66's 1/8 rung) | −0.46 | +0.35 | +0.12 | +0.23 | +0.29 |

- **`corr(Σ, H0)` is NEGATIVE on all three readable readings and under `0.07` in magnitude.**  The
  instrument's `+0.18` was the function and the locus, not the instrument.  And what it restores is
  `r7938`'s own reading: `Σ` is nearly **orthogonal** to `H0` (`+0.05` there).  So the instrument
  does not have the reference's `−0.46`; it has no `H0` degeneracy to speak of.
- **`corr(Σ, Ω_m)` is NEGATIVE on every reading, at every locus, on both functions and on every
  rung**, where the reference's is `+0.35`.  **That sign difference survives ① and ②.**
- `ω_b` and `n_s` keep their positive signs throughout, so the two channels `r7940` priced are
  untouched by any of this.

## ③ THE ACOUSTIC ANGLE'S SUM RESPONSE — AGREES TO 1.2 PER CENT, SO THE SURVIVING SIGN IS NOT THE GEOMETRY

`theta_star.py`, 8 gates, 0 failed.  ③ is owed for **`Ω_m`** and not for `H0`, read off item ②'s own
record rather than asserted.

The order's condition — fixed `(ω_b, ω_c, H0)` — is **not** this instrument's basis, so `Ω_m` is
compensated by the neutrinos' own density at each sum.  With the compensation applied the derived
`ω_c` is one number at every sum (`0.120052748460`, spread `2.8e-17`); without it `ω_c` falls with
the sum (`0.120374844 → 0.120052748 → 0.119730653`).

| | `d ln θ_*/dΣ` per eV, `ω_c` held | `Ω_m` held |
|---|---|---|
| this instrument | +0.024879 | +0.013579 |
| CAMB | +0.025185 | +0.014407 |
| apart | **1.2180 per cent** | 5.7437 per cent |

Each converged to `0.59` per cent on halving the step in `Σ`.  Absolute: `+2.594981e-04` against
CAMB's `+2.622085e-04` per eV.

**⛔ `PREDICTION.md`'s `Ⓐ⓵` REFUTED.**  I registered `dθ_*/dΣ < 0`, reasoning that a larger `Ω_m`
makes `D_M` "grow less".  `D_M = ∫dz/H(z)`, so a larger `Ω_m` **raises** `H(z)` at every `z > 0` and
makes `D_M` **smaller** — and `θ_* = R_S/D_M` therefore **rises**.  Measured: `D_M` falls
`13881.991415 → 13860.877047` Mpc across the step.  The registration had `D_M`'s own response
backwards; both instruments agree that `θ_*` rises.

⇒ **The textbook route by which the sum couples to `Ω_m` is reproduced to a couple of per cent.  So
the surviving sign difference in `corr(Σ, Ω_m)` is NOT the geometry.**

## ④ THE TOLERANCE FLOOR'S ONE CHECK — THE CENSUS IS NOT EMPTY, SO ⓵ IS OWED

`floor_census.py`, 8 gates, 0 failed.  The floor is read from `r7942`'s record:
`1.844893e-03` (`NSp`) and `1.801864e-03` (`S000`), per bandpower, relative.

**The floor is a LEVEL error, and three different things follow — they must not be run together.**

- ⒜ **In a `χ²` it does not cancel.**  Maximised over the `2⁹` sign patterns on the nine
  bandpowers its footprint at the calibrated node is **0.345953** `χ²` (the lensing `χ²` there is
  `9.002603`); taken fully coherent, `0.083157`.
- ⒝ **In `d ln C/dΣ` through the four-sum log spline a perfectly coherent level error cancels
  EXACTLY**, because the spline's derivative weights sum to zero — measured at `1.24e-14`, not
  assumed.  What survives is only the part that VARIES ACROSS SUMS.  `Σ|w|` is `71.11`, `17.00`,
  `34.72`, `97.78` at `Σ = 0, 0.06, 0.15, 0.30`.
- ⒞ **`r7942` measured the floor at `Σ = 0` only** — its two points are `S000` and the tilt offset
  `NSp`.  Their per-bandpower patterns differ by at most `2.036089e-04`, a ninth of the floor, so
  the error is largely coherent **between points that differ in the tilt**.  That is incoherence
  across the TILT, not across the SUM, and the sum is the axis every shape conclusion of this line
  is read along.

So each reading is reported against three bounds — the floor fully incoherent across sums (worst
case), at `r7942`'s measured incoherence (optimistic), and zero (perfect coherence):

| | worst case | optimistic | coherent |
|---|---|---|---|
| `Σ = 0` | 0.131192 | 0.014479 | 0 |
| `Σ = 0.06` | 0.031363 | 0.003461 | 0 |
| `Σ = 0.15` | 0.064059 | 0.007070 | 0 |
| `Σ = 0.30` | 0.180389 | 0.019908 | 0 |

**⛔ `PREDICTION.md`'s `Ⓣ⓵` REFUTED: the census does NOT come back empty.**

- Inside **even the optimistic** bound: `r7936`'s least adjacent step in `|d ln C/dΣ|`
  (`3.130872e-03`), its least adjacent step in the `d ln C/dΣ` ratio at the nonzero sums
  (`3.148385e-03`), and its own already-disclosed zero-sum rise (`7.168317e-04`, which `r7936`
  had itself excluded from the conclusion by restating it as end-to-end at every sum and monotone
  at every NONZERO one).
- Between the optimistic bound and the worst case: the least `|d ln C/dΣ|` itself
  (`1.014293e-01`) and the least end-to-end fall of the ratio (`1.191574e-01`).
- Inside the `χ²` footprint: `r7940`'s `chi2_moved.NS` (`2.538716e-04`) and `.WB`
  (`7.354949e-06`).  ⌗ *`r7940`'s CONCLUSION — that the frozen tilt response is not load-bearing
  against the `7.4274` the refit absorbs — is unharmed, because `0.35` is also small against
  `7.4274`.  What is not resolvable is the VALUE.*
- **What stands:** no LEVEL comparison is inside the floor at all.  `r7936`'s `3.1` per cent level
  ratio and `r7940`'s per-bandpower departures clear it outright.
- **⛔ `PREDICTION.md`'s `Ⓣ⓶` REFUTED too:** the smallest level margin is a factor of **3.60**, not
  the registered ten.  The pass is narrow and is reported as narrow.
- Two readings are **classified and excluded with the reason** rather than counted: `r7926`'s
  byte-identity control (`0.0`) and its `S015` provenance comparison (`2.121426e-09`) compare two
  runs or two copies of the SAME integration, so the floor is present in both and cancels exactly.

**⛭ AND ⓵ AS 69 FRAMED IT IS NOT WHAT THE ARITHMETIC CALLS FOR.**  The three bounds differ only
through the floor's incoherence ACROSS SUMS, and that is **ONE tightened point at a NONZERO sum,
against its banked twin** — not a re-bank of every lensing grid and not a re-read of every limit.
Routed to 69 with the three bounds and the one measurement.

---

## WHAT THIS REVISION LEAVES

- **For 69's table:** the row of record is the Gauss–Newton row on the calibrated score at the
  calibrated node.  `H0` is not a sign difference, it is near-orthogonality on this side against
  the reference's `−0.46`.  `Ω_m` is a real sign difference and it is not the geometry.
- **An erratum to carry:** `r7924`'s block, and the rows `r7938` and `r7942` read from it, curve
  `Model6.chi2` as it stands at a node that does not minimise it.  Nothing published from them is
  withdrawn by this revision except the `+0.18` for `corr(Σ, H0)`; the errata `r7942` already
  recorded stand.
- **Owed:** the floor's incoherence across sums, one point.

---

## ONE CORRECTION, MADE AT CI's OWN FINDING

The receipt's first form asserted **bit identity** on its six re-derivations of a correlation row.
That held on this seat's tree — `0.0` on all six — and **failed on the runner**, at `1.665e-16` to
`6.106e-16`.  Every one of the six goes through `np.linalg.inv`, whose last bits are the BLAS
build's and not the arithmetic's: a re-derivation through a matrix inverse is reproducible to
machine precision and no further.  The six are now asserted inside `1e-12` — four orders above what
was seen, twelve below any claim made of them — with the worst departure printed beside each, so a
drift that mattered would be visible rather than merely inside a band.  Nothing the revision
concludes moves; the INDEX row's own wording is corrected with it.
