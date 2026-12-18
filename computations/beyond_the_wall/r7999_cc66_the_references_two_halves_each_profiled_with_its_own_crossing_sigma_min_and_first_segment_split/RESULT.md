# r7999 (cc66) — THE REFERENCE'S TWO HALVES: THE 33.98 IS ITS CMB HALF'S LIMIT

Order `r7999` (69) item **(57) ①**. Registered at `d524030b8` — `PREDICTION.md` alone, pushed before
a line of the computation existed. Item ② (`(55)` ②) stays stood by on 69's own instruction.

Sixteen nodes, 3298 CAMB solves, 4092 s and 5187 s of wall on the two halves in parallel. Every node
converged on its own tolerances (largest `nfev` 381 against a cap of 500); nothing was re-tuned.

## THE ANSWER TO THE ORDER'S QUESTION

| | 95 % crossing | × the reference | Σ_min | vertices 4/5/6 (meV) |
|---|---|---|---|---|
| the reference, whole (`r7939`, cited) | `33.980256` meV | 1 | 0 | — |
| **CMB half** (lensing switched off) | **`41.439087`** meV | `1.2195` | `0` eV | `−56.2493` / `−417.1767` / `−140.7060` |
| **lensing half** (TT/TE/EE off) | **`383.826654`** meV | `11.2956` | `0.100` eV | `−196.9098` / `+138.7626` / `+147.4587` |

**The reference's `33.98` is set by its CMB half.** The CMB half alone lands `7.4588` meV from the
whole reference; lensing alone lands `349.8464` meV away. That is the direction 60's `+80.0 / −9.0`
instrument split predicted, and it is now measured on the reference's own likelihood rather than
inferred from the instrument's.

⛭ **AND THE LENSING HALF IS NOT A LIMIT OVER THE RANGE THAT MATTERS.** Across `0 → 0.200` eV its
whole `Δχ²` range is **`0.073701`** against a `2.71` bar — flat — and its minimum node sits at
`Σ = 0.100` eV, not at zero. Its `383.83` meV is where that flatness ends, not where a constraint
bites. Its minima also wander to a FULL total of `6920.1643` (CMB `χ² ≈ 6893`), which is precisely
the freedom that dropping TT/TE/EE from the objective buys, and it is recorded rather than hidden.

## THE FIRST SEGMENT, PER TERM (0 → 0.010 eV, `r7975`'s convention)

| half | term | change | share |
|---|---|---|---|
| CMB | CMB | `+0.392257` | `0.8423` |
| CMB | BAO | `+0.073543` | `0.1579` |
| CMB | tau | `−0.000078` | `−0.0002` |
| lensing | lensing | `−0.006337` | `0.6787` |
| lensing | BAO | `−0.003105` | `0.3325` |
| lensing | tau | `+0.000104` | `−0.0112` |

The CMB half's first segment is a **rise** and the CMB term supplies `0.8423` of it. The lensing
half's first segment is a **FALL** — its minimum is at `0.100`, so it is still descending at `0.010`
— and the words "supplies the rise" do not fit it; the lensing term is nonetheless the largest of
its three in absolute value, at `0.6787` of the summed change. The tau prior is the smallest of the
three in both halves, as it was on the full profile at `r7975`.

## WHAT IS REFUTED, AND WHOSE FAULT IT IS

* **(e) refuted at its own edge.** The registered band was "Σ_min = 0 or interior **below** 0.10 eV";
  the lensing half's minimum node is **AT** `0.100` eV — the edge, not below it. Its positive
  vertices, `+138.7626` and `+147.4587` meV, are above `0.10` eV too, so that clause fails as well.
* ⛔ **(h) refuted at exactly one node, and the bar was mine, not the data's.** The read said each
  half's `Δχ²` is at most the full profile's plus `0.05` at every common node. The lensing half at
  `Σ = 0` reads `0.073701` against the full profile's `0.000000`, over by `0.023701`. **The read
  presumed a common minimum.** `Δχ²` is measured from each profile's own minimum, and this half's is
  at `0.100` eV, so at zero it stands above its own floor while the full profile sits on its. The CMB
  half, whose minimum IS the full profile's, satisfies the same bar at every common node with a
  largest excess of `+0.000000` — which is what shows the refutation belongs to the bar. It is
  recorded as refuted, not reinterpreted. This was the arm `PREDICTION.md` named as the one most
  likely to be refuted and registered anyway.

The eight remaining registered reads — (a), (b), (c), (d), (f), (g), (i), (j) — all hold.

## WHAT IS NOT CLAIMED

The two halves **double-count `chi2_tau + chi2_bao`** by construction, registered before the run, so
their `Δχ²` do not add to the whole's and no arm here says they do. The vertices are EXTRAPOLATED
parabolic vertices, not solves below zero, reported with their signs and never clipped. Nothing here
moves the limit of record (`213.48` meV) or the reference's own `33.980256`, and the lensing half's
crossing is reported as the end of a flat stretch, not as a measurement of a constraint.

**Receipt:** `receipts/P15_CR_cosmology/P15_the_references_crossing_is_set_by_its_cmb_half_and_lensing_alone_is_eleven_times_looser_and_nearly_flat.py` — **24 arms, 0 failed.**

## A THIRD CORRECTION, FOUND BY CI AND NOT BY MY READING

The receipt was **the assertion census's 1-of-1373**: `ASSERTION CENSUS: 1 of 1373 registered
receipt(s) carry NO check at all (baseline 0)`, and the fast tier failed on it.

It was not a receipt that could not fail — it collected failures and exited non-zero on them. It was
a failure path **the corpus's own rule could not SEE**. `corpus/acting_check.py` accepts an explicit
`assert`, a bare `SystemExit(1)`, or a collection matching `fail\w*\.append(` together with a
non-zero exit. This receipt collected into `_bad` and ended `raise SystemExit(1 if _bad else 0)`,
which matches neither the COLLECT name nor the bare-`SystemExit(1)` form — so the census counted it
as carrying no check, and the local batch could not catch it because `check_receipts` is one of the
twelve gates `turn_gates.sh` defers to CI.

The list is now `_failed` and the exit is a bare `raise SystemExit(1)` on the failure branch, with
the reason written where the list is defined. The census, reproduced locally with the gate's own
`index_stems` construction rather than with resolved globs, reads **`0 of 1373` against a baseline of
`0`**, and `check_receipts` runs green end to end (`No hollow assertions`, rc 0). The arms, their
count and every figure are unchanged.

⌗ *Three passes, three corrections of this shape: a pin a gate cannot read, a row that registers one
receipt of two, and now a failure path a rule cannot see. The figures were right each time; what was
wrong each time was the receipt's legibility to the corpus's own instruments.*
