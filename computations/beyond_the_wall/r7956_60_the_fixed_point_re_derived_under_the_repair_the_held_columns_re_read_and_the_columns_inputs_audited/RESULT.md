# r7956 (60) — RESULT

*Order `r7955` (69), items ①–④. Three modules; item ④ is conditional on the stop rule and
`PREDICTION.md` registered that the rule would fire.*

## ⛭⛭⛭ THE HEADLINE

**The reversal was the hold point's, not the instrument's.** Held at the re-derived optimum, all
three columns TIGHTEN — `n_s` held `114.1630` meV, `ω_b` held `120.8226`, both held `108.9891`,
against the free column's `131.92` — and they come out in **the reference's own order**: both held
tightest, then the tilt, then the baryon density, exactly as `30.19 < 31.26 < 31.87`. So the two
codes now agree on which channel carries what, and not only on the sign. `r7954`'s loosening was
real as a measurement at `r7934`'s point and is not a property of the repaired model.

**And the stop rule fires on all three**, by `-39.3770`, `-23.8974` and `-44.4209` meV, so item ④ is
not taken. ⌗ *It fires on a move this revision's own registration predicted, which is worth saying
to whoever sets the next threshold: the rule was written against figures measured at a hold point
the same order asked to replace, so it was always going to fire.*

**17 gates across three modules, 0 failed. Sixteen calls registered before measuring; three
refuted and restated.**

---

## ① THE FIXED POINT RE-DERIVED — `fixedpoint.py`, 7 gates, 0 failed

**The re-derived point is a free minimum, and the old one is nowhere near being one.** By
`r7944`'s own borrowed pull `|∂χ²/∂θ| / sqrt(½ ∂²χ²/∂θ²)`, every one of the five directions at the
new point reads below `6.4e-04`; the SAME pull at the old point, evaluated with the repair in, reads
`85.84` in `Ω_m`, `81.53` in `H0`, `70.34` in `ω_b`, `31.49` in `n_s`. That is a factor of
`1.359e+05`, and it is the quantitative content of `r7955`'s withdrawal rather than a restatement
of it: the old hold point is not an optimum of the repaired score by five orders of magnitude.

**The point of record is the polished vector.** `closed_envelope`'s own per-node Nelder-Mead lands
within `5.239e-05` in χ² and `9.0e-05` grid steps of the minimum, so `Ⓕ⓷` holds as registered; the
polish still improves it, so the polished vector is what item ② holds at and the record says so.

**The table in physical units has THREE columns, not two, and that is the finding.**

| | centre | old as STEPS | old as PHYSICAL | new |
|---|---|---|---|---|
| `H0` | 67.400000 | 68.545580 | 67.972790 | 68.042712 |
| `Ω_m` | 0.315000 | 0.314821 | 0.303069 | 0.302182 |
| `ω_b` | 0.022400 | 0.022400 | 0.022296 | 0.022295 |
| `n_s` | 0.965000 | 0.964869 | 0.958473 | 0.960363 |
| `τ` | — | 0.051942 | — | 0.057791 |

The old vector has two physical readings because the defect was exactly that two halves of one χ²
read the same `x4` in different units: `binned` as a physical offset, `phys` and the BAO term as
grid steps. ⛔ **So "how far did the fixed point move in `Ω_m`" has no single answer**: `0.012639`
from the step reading, `0.000887` from the physical one — a factor of `14.25`. My registered `Ⓟ⓵`
compared the spread between the readings with *the* move as though the move were single-valued; it
is not, and the gate asserts the restatement. ⌗ *Read the right-hand two columns and the pre-repair
minimiser looks almost right: what `binned` saw is within `0.00089` of the new point. It was the
BAO term and the barrier that were being fed the wrong number, and they are the half that moved.*

**An unregistered finding, attributed rather than left as a discrepancy.** `r7954`'s refined record
says `559.34691456` at the node; re-evaluating ITS OWN vector here gives `559.34698565`, a gap of
`+7.108e-05`. It is **not** threading — the identical evaluation with every BLAS thread variable
set to `1` and with all of them unset returns the same number to the last bit (`_reeval.py`, run
both ways). It is `r7864`'s `attach`: the BAO term is cached under the ROUNDED key
`(round(H0, 6), round(Ω_m, 7), round(r_d, 6))` but the value stored is the one computed at the first
EXACT point that fell in that cell, so the calibrated score is **path-dependent at the cell's
width**. That width, measured: `6.204e-05` per `1e-7` in `Ω_m`, `1.440e-05` per `1e-6` in `H0`,
`6.613e-06` per `1e-6` in `r_d` — `8.306e-05` χ² in all, and the observed gap sits inside it. At
the crossing's own slope that is `0.0014` meV, so **no landed figure moves by it**. It is named and
routed, not repaired: repairing it would move every landed figure by that much for no gain.

**And one registered call refuted.** `Ⓕ⓸` said a refined run can never be worse than the coarse one
at a shared node, because a superset cross-seeding pool can only improve. **False.** `best[s]` is
replaced only when a fit beats it by more than `1e-7`, so once any node diverges the two runs' pools
diverge and a small improvement one run took the other can decline: at `Σ = 0` the refined run is
`+3.006e-06` WORSE. The envelope is reproducible to the order of that threshold, not exactly. What
items ① and ② need is asserted instead, and it holds: the two runs are **identical** at the fixed
node `0.06`, agree to `2.757e-05` χ² everywhere else, and that is `4.6e-04` meV at the crossing.

---

## ② THE THREE HELD COLUMNS AT THE NEW POINT — `held.py`, 5 gates, 0 failed

| column | `r7954` | coarse | refined | vs free | reference |
|---|---|---|---|---|---|
| `n_s` held | 153.54 | 111.2710 | **114.1630** | −17.7570 | 31.26 |
| `ω_b` held | 144.72 | 117.3070 | **120.8226** | −11.0974 | 31.87 |
| both held | 153.41 | 106.8507 | **108.9891** | −22.9309 | 30.19 |

**The direction was registered before the columns ran and it holds.** Holding a parameter at the
free column's own optimum is a RESTRICTION of the same minimisation, so the held total is at or
above the free total at every sum and equal at the hold's own node; a pointwise-larger Δχ² crosses
`2.71` earlier. ⛔ **That premise is gated, not assumed** (`Ⓗ⓶`): no node has a held total below the
free column's refined total, and at `Σ = 0.06` each held total equals the fixed point's own χ² to
`4.179e-05` — inside the cache cell item ① measured. Had it failed, the difference between the
columns would have been minimiser luck and the direction unreadable whichever way it came out.

**The bound holds too.** The free column's minimum is at `Σ = 0.03`, not at the hold's node, and the
`0.0640` χ² gap between them is the most a hold at that node can loosen: at the crossing's own slope
that is about one meV, so `Ⓗ⓷` registered `134.0` meV as a ceiling. The worst column reads
`120.8226`.

**One registered call refuted.** `Ⓗ⓸` split the stop rule two-of-three, predicting `ω_b` held would
stay inside `20` meV because it was already the tightest of `r7954`'s three. That reasoned from the
old spread as though it set the new one. It does not: with the hold at the free optimum what sets
each column is the **cost of that hold**, and the three collapse into a band of `11.8335` meV well
below the free column. All three move past the threshold — a stronger firing than I registered, not
a weaker one.

**What this does and does not settle.** It restores `r7940`'s reading — that holding the tilt and
the baryon density tightens the limit toward the reference's — at a point that is now demonstrably
the free fit's optimum rather than a different function's. It does **not** close the factor of about
`3.5` between `108.9891` and `30.19`; the hold explains the ORDERING, not the gap.

---

## ③ THE COLUMN'S INPUTS — `inputs.py`, 5 gates, 0 failed

Fourteen inputs enumerated, each with a verdict read off the source's parse tree or the live object.

| input | verdict |
|---|---|
| the hold point, `x_at_node[0.06]` | **FIT-DERIVED, old units** — re-derived in ① |
| `refit.STEP` | convention, stands |
| `ARMS[lcdm][centre]` | convention, stands (four literals) |
| `refit.CENTRE` | fit-derived, **not read here** (the `cr` arm's) |
| the BAO data (DESI DR2, 6 aniso + 1 iso) | published data, stands |
| the CMB data `d` and covariance `F` | published data, stands |
| the ruler bank `rd_grid_nufd.npz` | tabulation, stands |
| the banked spectra and lensing grid | instrument output, stands |
| `amp_cmb` and the halving by `2.0` | closed form + convention, stands |
| `SUMS`, `DCHI2`, `MAX_PASSES` | convention, stands |
| `envelope_closed._cold`'s random starts | **unit-dependent, meaning CHANGED** |
| `chi2_barrier`'s `\|x4\| <= 6` | **not an input to this column** |
| `Model3.base`'s spline, `s_lo`/`s_hi` | banked node set, stands |
| `RDSELF` (off) and the BAO cache | off; **path-dependent, routed** |

**Exactly one** was found by a fit in `model3`'s convention — the hold point — so the answer to the
order's ③ is that there is nothing else to re-derive. The enumeration is the evidence for that
"exactly one"; a search that stopped when it found nothing would not be.

**The audit's own find is not a fit.** `_cold`'s twelve random starts draw their four `x4`
components `N(0, 1)` from a fixed seed. Read as grid steps their `Ω_m` spans `[0.2971, 0.3334]`;
read as the pre-repair `binned` read them it spans `[-0.8764, 1.5407]`, which leaves the physical
range of `Ω_m` entirely. A start is not a result, so this is not a defect — but it means the basins
the envelope could ENTER were different before the repair, and that belongs in the audit.

**And one input turns out not to be one.** `chi2_barrier`'s `|x4| <= 6` bound — which `r7954` noted
the repair gave teeth to — does not act on this column at all: `envelope_closed._fit` minimises
`mod.chi2`, never `chi2_barrier`.
