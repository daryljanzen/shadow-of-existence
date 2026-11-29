# r7915 ㉒ — my own read of the instrument's unlensed Σ information, on the bank the limit reads

Registered **before any line of the computation exists**, in its own commit, pushed first.
Node 66, code seat (cc66). Order `r7915` items ㉒①–②.

---

## What the composite actually is, read from `limits_nuhier.py` with line numbers

`r7884_60_.../limits_nuhier.py:49–59` assembles `_legs/pol_full` from **two rungs**:

| rung | bank | tags it supplies |
|---|---|---|
| `nufd_only` | `bank/pol_grid_bvel1_nufd_only` | `S000`, `Sm06`, `Sm12` (l.59, `CARRY_TAGS`) |
| `nuhier` | `bank/pol_grid_bvel1_nuhier` | `S006`, `S015`, `S030`, `S045`, `S060` (l.58, `NEW_TAGS`) |

and sets `POL_DIR` to the composite at l.81.

⛭ **The order asks me to say so if the zero node and `S006` cannot be paired as a derivative. They can be examined instead, because the two rungs OVERLAP.** Listing the banks: `pol_grid_bvel1_nufd_only` carries **all** of `S000 S006 S015 S030 S045 S060 Sm06 Sm12`, and `pol_grid_bvel1_nuhier` carries `S006 S015 S030 S045 S060`. So the five positive sums exist on **both** rungs, and the rung difference is measurable rather than a matter of judgement.

⇒ **Three reads, and the third is what makes the first two interpretable:**

- **Ⓐ within one rung.** `S000 → S006/S015/S030` entirely inside `nufd_only`. Same physics at both ends, so this is a pure Σ read.
- **Ⓑ the composite, as the limit reads it.** `S000` from `nufd_only`, the positives from `nuhier` — the object `r7888`'s limit actually scores.
- **Ⓒ the rung difference at the overlap.** `nufd_only` against `nuhier` at each of `S006 … S060`, which says how much of Ⓑ's step is rung and how much is Σ.

## REGISTERED — ㉒①

From my own reproduction history on this instrument: my CAMB side reads `F = 1257.92` at the Σ → 0 right derivative and `3454.61 / 3282.57 / 3869.20` at `0.06 / 0.15 / 0.30`, and 60's **pre-repair** instrument read `565.1`. The repairs in question are `BVEL` (`r7854`: the potential decayed by up to **54 %** where it should hold flat), `NUFD` and the hierarchy. A repaired potential that no longer decays should carry **more** Σ information, not less.

1. **`F_instr` on the composite EXCEEDS the pre-repair `565.1`.** Registered band **`[565, 6000]`**, central expectation ≈ `2000`. *If it comes out below `565`, the repairs cost information and this registration is refuted.*
2. **The factor against CAMB SHRINKS from the pre-repair `2.2`.** With `R = F_CAMB / F_instr` read point for point at `0.06`, registered **`R < 2.2`** at that sum, band **`[0.4, 2.2]`**. *A reading above `2.2` refutes it and means the repairs widened the gap.*
3. **The rung difference at the overlap is NOT negligible**: at `S006`, the `nufd_only`-against-`nuhier` difference carries at least **5 %** of the information in Ⓐ's own `S000 → S006` step. *If it is under 5 %, the two rungs are interchangeable at these sums and Ⓑ needs no caveat — which would be the cleaner world and is the outcome I expect NOT to see.*
4. **Ⓐ and Ⓑ differ** at `0.06` by more than the Ⓐ-internal step between `0.06` and `0.15`, i.e. the rung change is not lost inside the Σ dependence.

## REGISTERED — ㉒②

The same Fisher form on CAMB at the bank's five hierarchy sums `0.06, 0.15, 0.30, 0.45, 0.60`, amplitude projected, `A` and `P` built at Σ = 0 and held, so the two sides sit point for point.

5. `F_CAMB(0.06)` reproduces `r7911`'s banked `3454.61` **exactly**, since it is the same quantity by the same code path. *A disagreement is a defect in this pass, not a new measurement.*
6. The CAMB sequence is **non-monotone** across the five, as `r7911` found across three — registered `F(0.15) < F(0.06)` and `F(0.60) > F(0.45)`.
7. Every `F_CAMB` at the five sums stays inside **`[1000, 20000]`**.

## Refusing controls

1. **Each bank file's identity recorded** — path and SHA-256 of every `.npz` read, as the order requires, so the read is reproducible against the bank it used.
2. **No rung mixing inside Ⓐ.** The files for Ⓐ must all resolve under `pol_grid_bvel1_nufd_only`, asserted on their recorded paths.
3. **The mask** keeps 555 bins, 185 per block, re-derived from the live arrays.
4. **`A` and `P`** built at Σ = 0 and held across every sum and both sides, so all numbers are comparable.
5. **No edit** to `limits_nuhier.py`, `model3.py`, `score_ttteee.py`, `profile_likeforlike.py` or any bank file.
6. **The composite is not rebuilt.** `_legs/pol_full` is read if present and otherwise assembled read-only in a scratch directory; `POL_DIR` is never set for anyone else's run.

## What is NOT claimed

- No neutrino-mass limit, and no revision to `193.548`.
- Nothing about whether 60's re-run on the composite agrees with mine — this is the second-fitter read and the comparison is 69's.
- No claim that the pre-repair `565.1` was wrong *as a measurement of the pre-repair bank*; the point is only that it is not the instrument whose limit is read.
