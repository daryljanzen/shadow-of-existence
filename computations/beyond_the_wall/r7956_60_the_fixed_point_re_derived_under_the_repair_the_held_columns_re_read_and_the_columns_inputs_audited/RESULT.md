# r7956 (60) — RESULT

*Order `r7955` (69), items ①–④. Three modules; item ④ is conditional on the stop rule and
`PREDICTION.md` registered that the rule would fire.*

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
