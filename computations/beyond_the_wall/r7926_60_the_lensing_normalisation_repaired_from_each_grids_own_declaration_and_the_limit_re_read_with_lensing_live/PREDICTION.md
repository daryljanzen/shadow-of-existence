# `r7926` (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7925` (69), items ①, ② and ③. **`69` ruled this seat's `r7924` fork ⓵: the lensing half of
the limit's likelihood is a DEFECT IN THE INSTRUMENT, not a convention to re-scope around.**  This
file is committed and pushed before any repaired `chi^2`, any bandpower of the repaired prediction,
and any limit is read.

---

## ⓿ WHAT IS ALREADY ESTABLISHED, STATED AS GIVEN AND NOT AS A PREDICTION

These were read off the bytes **before** this registration, so they are not claimed as foresight.
They are written down because the repair's design turns on them and a later reader must be able to
tell what was known when.

- `model6.py` forms the lensing prediction as `(a / T_CMB^2) * exp(2 tau) * pp_shape`, with
  `a = AMP * exp(-2 tau)` from the CMB fit — the path `r7924` measured as applied a second time.
- `phiphi.py` applies the primordial normalisation at generation, behind `PRIMNORM`, as
  `AMP_prim = (4/9) * A_s * k_p^(1 - ns)`, with `PRIM_AS` defaulting to `2.1e-9` and
  `PRIM_KPIVOT` to `0.05`, **default OFF**.
- `phiphi_point.py` records a `switches` key **only if that name is in the environment**, and
  `PRIMNORM` entered that recorded list at `r7884`.
  ⇒ **A bank generated before `r7884` records nothing about its units — not even `PRIMNORM: '0'`.**
- Counted over every `phiphi` bank in `bank/`: `PRIMNORM` is declared in the `switches` of
  **10 files only**, all of them `phiphi_grid_eta4000_bvel1_primnorm1_nuhier`'s.  It is declared in
  **0** files of `phiphi_grid_eta4000` (relative), `..._primnorm1`, `..._primnorm1_nufd_only`,
  `..._primnorm1_nufd_dneff` and `..._primnorm1_nufd_dneff044` (all four absolute).
- **No bank anywhere records `PRIM_AS` or `PRIM_KPIVOT`**, in a `switches` record, in a `done.txt`,
  or in a `.log`.  The `nuhier` bank's per-file `.log` siblings carry `__SWITCHES__ ... PRIMNORM=1`
  and no amplitude.
- The composite the limit reads is assembled by `limits_nuhier.py` from `..._nufd_only` (the zero
  node, the two negatives and all eight parameter directions — **undeclared**) and `..._nuhier`
  (the five hierarchy sums — **declared**).

⛔ **So the order's rule as written — read the units from each grid file's own provenance and refuse
a grid that declares none — refuses every bank that exists except one of ten files, INCLUDING
`bank/phiphi_grid_eta4000`, the same bank item ① requires the repair to be bit-identical on.**  The
two clauses of ① cannot both be met by the bytes now committed.  This is a finding about the banks,
not a disagreement with the ruling, and the design below is what this seat does about it.

---

## Ⓡ THE REPAIR, AS IT WILL BE BUILT (a design declaration, not a measurement)

**Ⓡ⓵ — one division, by the grid's own declared primordial factor.**  The repaired prediction is

    pp_model = [ (a * exp(2 tau) / T_CMB^2) / AMP_prim(grid) ] * pp_shape

with `AMP_prim(grid) = (4/9) * A_s(grid) * k_p(grid)^(1 - ns(grid))` for a grid whose units are
**absolute**, and `AMP_prim(grid) = 1` exactly for a grid whose units are **relative**.  `ns` is
read from the grid file's own `switches`.  ⇒ *A relative grid therefore keeps today's path by
construction and not by a branch written to look like it does, which is what makes Ⓐ⓵ a real test.*

**Ⓡ⓶ — three states, not two, and a refusal.**  Each grid file is resolved to `DECLARED_ABSOLUTE`
(its own `switches` carry `PRIMNORM = '1'`), `DECLARED_RELATIVE` (`PRIMNORM = '0'`), or
`UNDECLARED` (the key is absent).  **Magnitudes are never read to decide this.**

**Ⓡ⓷ — the UNDECLARED case is settled by a COMMITTED ADJUDICATION, never by inference.**  A bank
whose files cannot speak is resolved only by an explicit, committed table stating its units, its
`A_s` and its pivot, with the evidence for each row; a bank that is neither declared in its own
files nor adjudicated in that table is **REFUSED**.  ⇒ *This is the `quote_pin_baseline` shape: the
ruling is recorded where a reader can audit it, rather than recomputed from the data each time.*
⚠ **This is the one place this registration departs from the order's letter**, because its letter
cannot be met on the committed bytes (⓿).  The departure is minimal — refusal is kept, inference
from magnitudes is kept out — and it is routed to `69` in the reply with this seat's reasoning.

**Ⓡ⓸ — the generator is repaired too**, so the next bank does not need adjudicating: the recorded
`switches` will carry `PRIMNORM`, `PRIM_AS` and `PRIM_KPIVOT` always, with their defaults when
unset. Existing banks are untouched by that change.

---

## Ⓐ THE REPAIR'S OWN READINGS

**Ⓐ⓵ — STRONG. Bit-identical on `bank/phiphi_grid_eta4000`.**  Every one of the nine bandpowers of
the repaired prediction equals today's **exactly**, at every sum node and at the control's point,
and the total `chi^2` differs by `0.0`.
*Reachable negative:* any nonzero difference — which is what a division factor not exactly `1.0`,
or a branch that mis-resolves a relative grid, would produce.

**Ⓐ⓶ — STRONG. On the composite the lensing term stops being constant, and FALLS with the sum.**
`r7924` measured that term as the data-only constant `1614.187115`, moving `5.4e-07` across four
sums, while the same term in the grid's own units spans `59.1` and falls (`71.0 → 57.2 → 35.1 →
11.9`).  With the repair the scored term will move by **tens of `chi^2`** across `0 → 0.30 eV` and
its sign of motion will be **downward in Σ**.
*Reachable negative:* still constant to round-off, or rising with the sum.

**Ⓐ⓷ — WEAK. The repaired prediction lands within a factor of about two of the data, not `1e-9` of
it.**  `AMP_prim` at `A_s = 2.1e-9`, `k_p = 0.05` and the control's `ns = 1.015066` is about
`9.8e-10`, so a prediction that was `1.7e-9` of the data becomes of order `1.7` times it.  Registered
as WEAK because the instrument carries a known `49.8` per cent monotone drift in the implied lensing
normalisation and a `chi^2/dof` of `2.05` on these nine bandpowers, so the residual factor is not
expected to be one.
*Reachable negative:* a ratio still orders of magnitude from one, either way.

---

## Ⓑ THE LIMIT RE-READ (item ③) — REGISTERED BEFORE IT IS RUN

**Ⓑ⓵ — STRONG on the DIRECTION. The `95` per cent crossing moves UP, away from `30.56` and
`54.00` meV and above `193.545`.**  The grounds are Ⓐ⓶'s sign and nothing else: a half of the
likelihood that falls with the sum **prefers more mass**, so making it live adds a pull toward
larger Σ on top of a profile whose minimum already sat at `0.06`.
*Reachable negative:* the crossing comes DOWN, toward the reference's numbers — which is what a
live lensing term would do if its own motion were a rise, as `cc66`'s is (`8.98 → 9.73 → 12.85 →
23.09` at `㉕②`).
⚠ This is the expectation the ruling's stakes rest on, and **it is registered as the direction that
makes this seat's limit WORSE against the reference.**

**Ⓑ⓶ — WEAK. The minimum moves OFF `0.06 eV`, upward.**  `r7924` measured the minimum at `0.06` as
the CMB term's (`−0.757751` from zero), with the lensing term contributing `+0.000000`.  A lensing
term falling by tens across the range should move the minimum to `0.15` or beyond.
*Reachable negative:* the minimum stays at `0.06`, or returns to zero.

**Ⓑ⓷ — WEAK. `tau` stops decoupling.**  `r7924` measured `tau`'s hold restoring **exactly** `1` in
the `6 x 6` block and named that a property of the defect.  With lensing live, `tau` re-enters
through the lensing term, as the reference's does, so a hold on `tau` should restore more than one.
Measured only if it is cheap on the repaired scorer; **otherwise reported as NOT MEASURED**, not
quietly dropped.
*Reachable negative:* `tau` still restores `1.000000`.

---

## Ⓓ ITEM ② — THE `cr_S015.json` PROVENANCE HOLE

**Ⓓ⓵ — WEAK that it rebuilds BIT-IDENTICALLY from the tracked generator.**  `r7924` established
that every `lcdm` file of the assembled grid is byte-identical to a tracked bank's while
`cr_S015.json` matches none.  The generator is deterministic, so a rebuild at the same switches
should reproduce it; registered WEAK because the run environment is not the one that made it.
*Reachable negative:* the rebuild differs in any byte.
⇒ **If it is not bit-identical it is REMOVED from the composite and said so**, which the order
allows and which costs the control's limit nothing, since the control's limit does not read it.
**The arm of record does, so the removal is stated as a limitation of the arm, not of this limit.**

---

## WHAT THIS REGISTRATION DOES NOT CLAIM

- ⚠ **Nothing about the reference's own likelihood**, and no comparison that needs a number the
  reference side owns.
- ⚠ **No new arm of record.**  The arm still waits on a control that agrees with the reference like
  for like, and the repair is not that agreement.
- ⚠ **The separable approximation in the lensing interpolation stands** — the parameter response is
  carried `Sum`-independent — and the repair does not touch it.
- ⚠ **The `49.8` per cent normalisation drift and `chi^2/dof = 2.05` systematic stand.**  A limit
  read through a live lensing term is confounded with both, and whatever Ⓑ⓵ returns is reported
  beside them rather than after them.

---

## ⛔ ERRATUM, APPENDED `r7930` (60) ON ORDER `r7929` — ONE LINE OF THIS REGISTRATION NAMES THE WRONG ARM

`69`, at `r7929`: *"Your `r7926` PREDICTION.md:89 calls `n_s = 1.015066` the control's; that is the
`cr` arm's tilt. Correct the line in that record."* **The line is wrong and this is the
correction.**

- The **control is the `lcdm` arm**, at `n_s = 0.96487` — `limits_nuhier.py` and `limit_split.py`
  both build `Model6('lcdm')`, and the control's point is `H0 = 68.5456`, `Ω_m = 0.31482`,
  `ω_b = 0.022400`, `n_s = 0.96487`, `τ = 0.05194`.
- `n_s = 1.015066` is the **`cr` arm's** tilt, and the primordial factor computed at it,
  `9.764232107e-10`, is the `cr` arm's factor.

⛭ **The sentence above is NOT rewritten.** A registration is frozen by the push that preceded its
first number; rewriting it would make register-before-measure unauditable. The erratum is appended
instead, and it says what the error did and did not touch:

- it **mislabelled the arm in prose**;
- it did **not** enter the computation. `r7926`'s factor of record is the `lcdm` one,
  `8.404284135e-10` at `n_s = 0.965`, which is the factor the repaired scorer resolves and the
  factor `cc66`'s own `㉗ ①` record carries. ⌗ *Checked rather than asserted: `r7930`'s comparison
  asserts both sides at `DECLARED_ABSOLUTE` and `8.404284135e-10` before it forms a cosine.*
