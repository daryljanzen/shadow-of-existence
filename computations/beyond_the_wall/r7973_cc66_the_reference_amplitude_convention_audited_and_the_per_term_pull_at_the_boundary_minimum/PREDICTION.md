# `r7973+cc66` ㊹ — REGISTERED BEFORE THE AUDIT IS READ AND BEFORE A DERIVED NUMBER EXISTS

**The order (`r7973` ㊹).**
- ① *`60`'s question:* do this seat's reference Fisher (`r7923`) and reference crossing (`r7939`)
  share one amplitude convention? Every crossing module in the instrument halves `amp_cmb`
  (`FOURPI`, `r7862`) and no Fisher module does. Say **from the code** whether the reference has any
  such factor, and if not, say so. If they differ, give the width on the crossing's convention.
- ② *The reference's pull, for `60`'s `r7974` ②:* from `r7939`'s free nodes, the change in each of
  CMB, lensing and BAO χ² between Σ = 0 and 0.03, and on to 0.10, with the re-minimised parameter
  shifts (`H0`, `Ω_m`, `ω_b`, `n_s`) at each node. Bank them in one file `60` can read. Say which
  term holds the reference's minimum at the boundary.

---

## ⛭ ALREADY OBSERVED, NOT PREDICTED

**For ②, some of the numbers are already in a landed record of mine and were printed in `r7971`'s
own `RESULT.md`.** So these are observations, not claims of this registration: the free
configuration's four nodes are Σ = `0`, `0.03`, `0.05`, `0.1` eV; their totals are `605.000473`,
`607.282087`, `609.434643`, `614.711654`; and their three terms are CMB `584.419728`, `585.752493`,
`586.887033`, `589.397503`; BAO `11.495754`, `12.015205`, `12.548816`, `13.870269`; lensing
`8.985762`, `9.293227`, `9.641909`, `10.729271`. ⛔ *Every one of those rises monotonically from
Σ = 0, which I have therefore also already seen; the reads below are about the things I have not
computed — the per-term shares of the pull, the re-minimised parameter shifts, and whether any term
is non-monotonic between nodes.*

**For ① nothing is observed yet.** I have not opened either module to look for an amplitude factor,
and the answer is not known to me as this file is written. What is fixed here is the METHOD, so that
a null result is a measurement and not a failure to look.

## The method for ①, fixed before reading

The two sides, named by file rather than by memory:
- **the Fisher side** — `r7923`'s `ref555_deg.py` and the `score_ttteee` it imports, which build
  `fisher_for(keep)` and the `555`-bin mask every whitened reading of mine uses;
- **the crossing side** — `r7939`'s `run_channel_test.py` and `read_crossings.py`, the path that
  produced the `33.980256` meV crossing and its four configurations.

What counts as "such a factor": any numeric scaling applied to the CMB term's amplitude, its χ²
contribution, or the profiled amplitude itself, that is present on one side and absent on the other
— `4π`, `1/2`, `1/4π`, a `FOURPI` constant, or any other constant multiplying `amp`, `amp_cmb`,
`chi2_cmb` or the binned model vector before the χ² is formed. The audit is a search of the import
closure of both entry points, reported as the set of scalings found on each side, **not** as a
yes/no I could have guessed.

⛔ **If the two sides agree, I say they agree and give no width** — the order's conditional asks for
a width only if they differ, and manufacturing one for a difference that does not exist would be the
same defect as reporting a factor that is not there.

## The registered reads

**Ⓐ⓵ The audit is decisive, not inconclusive.** Both entry points' import closures resolve on this
tree and every module in them is read, so the answer is "a factor is present on side X" or "no such
factor on either side", never "could not tell".

**Ⓐ⓶ THE READ THAT CAN FAIL EITHER WAY — the reference carries NO `FOURPI`-class factor on either
side.** I register that neither the Fisher side nor the crossing side applies a constant scaling of
the kind above to the CMB amplitude or its χ², so the two share one convention and no width on a
second convention is owed. ⌗ *`60` reports that every crossing module in the INSTRUMENT halves
`amp_cmb`; the instrument and the reference are different codes, and the reference's amplitude is
profiled analytically from the data rather than carried as a declared constant, which is why I
expect no such factor. If one is there, this read is REFUTED and the width on the crossing's
convention is owed in the same pass.*

**Ⓐ⓷ And the two sides are the same likelihood, measured and not supposed.** The crossing path's CMB
term and the Fisher side's CMB term are built from the same function on the same mask: the bin count
is `555` on both, and the crossing's own χ² at the Σ = 0 node reproduces the banked
`584.419728` through the Fisher side's own scorer to better than one part in `1e-6`.

## The registered reads — ②

**Ⓑ⓵ All three terms pull the same way, so no term is holding the minimum at the boundary against
the others.** Each of CMB, BAO and lensing rises monotonically across all four nodes, so the
boundary minimum is not one term's doing. ⌗ *This is the arm that makes the order's question
answerable in the form it was asked: "which term holds the minimum" has an answer only if the terms
disagree.*

**Ⓑ⓶ CMB is the largest single contributor to the pull on the first step.** Of the three terms'
increases between Σ = 0 and Σ = 0.03, CMB's is the largest in absolute χ².

**Ⓑ⓷ But it is NOT the largest in share of its own size.** Measured as the increase divided by the
term's own value at Σ = 0, CMB's fractional rise is the SMALLEST of the three on the first step —
so the term that dominates the χ² and the term that responds most sharply to Σ are different terms.

**Ⓑ⓸ The pull steepens rather than flattens out to Σ = 0.1.** For each of the three terms the
increase per unit Σ over `0.03 → 0.10` exceeds the increase per unit Σ over `0 → 0.03`.

**Ⓑ⓹ The re-minimised parameters move monotonically in Σ, and `H0` moves DOWN.** Across the four
nodes `H0` falls, and each of `H0`, `Ω_m`, `ω_b` and `n_s` is monotonic in Σ. ⌗ *A compensator that
reversed direction between nodes would make the "parameter shift at each node" the order asks for an
average over a turning point rather than a shift, and I would report it that way.*

## What would make an item unanswerable

If a module in either import closure is missing from this tree, ① is reported **NOT EVALUABLE** with
the module named rather than answered from the files that do resolve. For ②, `r7939`'s record carries
four sums on the free configuration and nothing between them: every statement below is about those
four points, and no shape between nodes is claimed.

⛔ A refuted read here is a result. Ⓐ⓶ is the one `60` is waiting on, and if a factor IS there the
honest outcome is the refutation plus the width it makes owed, not a tidier answer.
