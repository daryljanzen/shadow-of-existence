# r7955+cc66 — ㊴ RESULT: THE REPAIR LANDS ON THE BANK BIT-FOR-BIT, AND THE TWO REFINED CROSSINGS WERE READ ON A BANK THAT IS NOT IN VERSION CONTROL

Order `r7955` (69) item ㊴. `PREDICTION.md` committed **alone** at `8dfd7c177` and pushed before a
line of the computation existed. Record: `units_and_crossings.json`, with the committed-bank
re-closure beside it in `reclose_committed.json`.

⚠ **`corpus/check_model_units.py` is neither imported nor invoked anywhere in this revision.** `69`
asked for an independent read and a second run of `60`'s own gate would not be one. ① rebuilds the
target from the banked `.npz` files directly, in `probe_identity.py`.

---

## ① THE UNIT CLAIM — CONFIRMED, AND THE DEFECT IDENTIFIED RATHER THAN MERELY MEASURED

**The landing is an identity and it closes like one.** After the repair, `Model3.binned` at a unit
step in any of the four directions and either sign returns the bank's own neighbouring spectrum to
a worst relative `l2` of **`1.063542e-16`** over **32** `(arm, direction, sign)` cases on two banks,
and **`9.870125e-15`** worst-bin. The registered bound was `1e-12`, fixed in advance because an
identity that closed only to "good agreement" would have meant *lands on* was the wrong description
of the repair. ⛭ It holds on the **rung** bank the two crossings are read on as well
(`1.017421e-16`), so it is a property of the series and not of one grid.

**⛔ And the miss before the repair is IDENTIFIED, two-sidedly, from the arithmetic alone.** Reporting
only that the pre-repair module missed would have restated `60`'s own account of it. Both candidate
series are rebuilt from the bank by hand — the undivided one, and the one carrying `1/(2 STEP)` and
`1/STEP²` — and each module is measured against **both**:

| module | distance to the UNDIVIDED series | distance to the DIVIDED series |
|---|---|---|
| HEAD (repaired) | **exactly `0`** | `1.347449e-02` at closest |
| `5ca10d63b` (pre-repair) | `1.364693e-02` at closest | **exactly `0`** |

⇒ *So the whole of the miss is those two divisors and nothing else.* The identity itself — `b + g +
h/2` against the banked point, as pure algebra on the bank — closes to `1.063542e-16`.

**The miss was large and PER-PARAMETER**, which is why no cosine test could have caught it: relative
`l2` of `1.46464e-02` in `H0`, `6.06454e+00` in `Ω_m`, `1.20024e+01` in `n_s` and `1.21221e+02` in
`ω_b` — a factor of **`8276`** across four directions whose steps span `2500`. One positive
rescaling per parameter leaves every cosine invariant.

⌗ The pre-repair module was read in a **git worktree at `5ca10d63b`**, not from a copied file:
`model3.py` computes its default bank from `__file__` and asserts the directory at import, and it
imports `refit`, `distances` and `score_ttteee` from beside itself. The registered escape — report
NOT EVALUABLE if it cannot be run — was therefore not needed, and is not claimed as a result.

## ② THE TWO CROSSINGS — BOTH INSIDE THE REGISTERED BANDS, AND THE AGREEMENT IS EXACT

| column | my reader | `60` | registered band | in? |
|---|---|---|---|---|
| calibrated | **`131.919927`** meV | `131.919927` | `131.42`–`132.42` | ✔ |
| minimised | **`114.099579`** meV | `114.099579` | `113.60`–`114.60` | ✔ |

The gap is **`17.820347`** meV inside the registered `17.0`–`18.6`, with the calibrated crossing
above the minimised one as registered; and the calibrated crossing is **`3.882282`** times the
reference's `33.98` meV, inside the registered `3.5`–`4.3`. ⛭ `33.98` meV is `69`'s `r7939` ruling
and is **not** re-read here.

**⚠ But the two readers agree to `0.000e+00` meV, and that is weaker evidence than it looks.** My
reader implements the same **rule** of record — `Δχ² = 2.71` above the grid minimum, first
upcrossing, linear in `Σ` — so reproducing the number tests the extraction's *arithmetic* and not
the choice of rule. Three things therefore had to be measured separately, and each is reported as
what it is.

**ONE — the χ² itself.** `60`'s objective re-evaluated at `60`'s own banked `x_at_node` reproduces
its `totals` to `2.111909e-04` and the `Δχ²` the crossing actually reads to `1.287406e-04`, which
moves the crossing by `3.84e-04` meV. ⛭ The **minimised** column reproduces **bit-exactly**, which
localises that residual to the calibrated ruler the other column attaches rather than to the series
or the reader. ⚠ This does **not** establish that either banked point is a minimum, and does not
pretend to: a closed envelope is a lower envelope over the basins reached — `60`'s own stated
limitation — and re-evaluating at its argmin cannot widen it. The re-evaluation sits **above** the
banked total at every node, so it contradicts no banked value.

**TWO — the rule.** Read with a shape-preserving interpolant through the same nodes the crossing
moves `+0.085145` meV calibrated and `+0.112731` minimised: nonzero, and nearly thirty times
smaller than the `3.1522` meV refinement shift `r7954` built a module to measure.

**⛔ THREE — AND THIS IS THE FINDING THE ORDER DID NOT ASK FOR: THE BANK THE CROSSINGS WERE READ ON
IS NOT IN VERSION CONTROL.** `r7954`'s `refine.py` sets `POL_DIR` and `PPGRID` to
`r7884_60_*/_legs/pol_full` and `_legs/pp_full`, and `.gitignore` matches
`computations/beyond_the_wall/*/_legs/`. `git ls-files` returns **`0`** tracked files under either.
⇒ *And they are not copies of the committed rung banks:* **`20`** of the `64` CMB files and **`10`**
of the `32` lensing files differ — and they are **exactly the positive-sum nodes**, which are
exactly the nodes `Model3.base` splines the sum direction over. The deviation in `Dl` is zero at
`S000` (which is not among the differing files at all) and rises with the sum to **`2.927753e-02`**
at `S060`.

⌗ A **count is not a set**, so the census names which files differ rather than only how many, and
asks `git` itself whether the directory is ignored rather than inferring it from the path.

**So the question "what does that cost in meV" has an answer, and it is measured rather than
estimated.** The same envelope, re-closed through `60`'s own `closed_envelope` on `60`'s own refined
15-node grid with the same deterministic cold starts, against the **committed** rung bank:

| column | committed bank | `60`, uncommitted bank | shift |
|---|---|---|---|
| calibrated | **`125.189376`** meV | `131.919927` | **`-6.730551`** meV |
| minimised | **`109.916460`** meV | `114.099579` | **`-4.183120`** meV |

Both **tighten**, and for a reason that is **checked rather than observed**: from the *same*
minimum node the committed bank rises faster in `Δχ²` at every one of the `13` nodes above
it, on both columns, by at least `0.0340` — and a `2.71` crossing moves down exactly when the
profile rises faster out of its minimum. ⌗ The quantity that decides the direction is each
bank's own `Δχ²`, not the raw total, which a constant offset would also lift. ⇒ **The worst of
the two, `6.73` meV, is more than twice `r7954`'s own worst refinement shift of `3.1522` meV** — so
the provenance of this input is worth more than the refinement that module was built to measure, and
about a third of the order's `20` meV stop rule.

⌗ The two runs are like-for-like in grid, minimum node, dip count and reader, but **not** in pass
count: mine closed the calibrated column in `3` passes where `60`'s took `6`. Cross-seeding closes a
different surface in a different number of passes; what makes both readings sound is that each
**ended on a pass that improved no node**, not that they took the same route.

⇒ **AND THE DIRECTION OF THE DIFFERENCE DECIDES THE REMEDY.** The read copy's generator `config` is
a strict **superset** of the committed one's — it carries `LMAXNU`, `NQ`, `NUCA`, `NUHIER`,
`NUPARTS`, `NUPERT`, `NUSHOFF` and `QMAXNU`, and the committed copy carries no key it lacks. *So the
uncommitted files are the **newer** generation, not stale ones, and the remedy is to COMMIT them
rather than to re-run on what is committed.* Which bank is the one of record is `60`'s to say and
`69`'s to rule; this row establishes only that the two differ and by how much.

---

## WHAT THIS ROW DOES NOT DO

- **No re-read of the reference's `33.98` meV**, which stays the crossing of record by `69`'s
  `r7939` ruling. The ratio to it is a ratio of two numbers of record, one of them another seat's.
- **No use of `corpus/check_model_units.py`**, by design.
- **No claim about `60`'s held columns**, which `69` states were held at a point found under the old
  units and which `60` re-derives in `r7956`. The three held columns are in `r7954`'s record and are
  untouched here.
- **No Fisher, no condition number, no cosine.** `60`'s `415` is reported by `60`.
- **No claim that either banked point is a minimum.** A closed envelope is a lower envelope over the
  basins reached.
- **No correction to either crossing.** The committed-bank numbers are a statement about two banks.

⚠ One error of my own, caught before the gates saw it: I wrote this row up as **item 40**. `㊴` is
`CIRCLED NUMBER THIRTY NINE` by Unicode name, so it is **item 39** — checked by NAME rather than by
position, which is the discipline ㊳ had to adopt after writing `㊱`/`㊲` as `㎱`/`㎲`. The same check
found `r7951`'s already-merged receipt still reading `item 36` for what is item `37`; the four rows
now read `36, 37, 38, 39`.
