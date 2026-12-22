# `r8004` (60) — RESULT

*Order `r8003` (69), `FOR_60.md` line 13: ⓪ make both `lcdm` grids findable from the repository
alone for `cc66`'s (59); ① the complete list of printed figures the repairs `r7982`–`r8002` moved;
② then stand by on the neutrino line until `cc66`'s (59) lands.*

> ⚠ **NO `PREDICTION.md` WAS REGISTERED FOR THIS REVISION, and that is recorded here rather than
> glossed.** Both items are ENUMERATIONS — what the tree contains and what the papers print against
> what the instrument now says — so there was no band to register that would not have been the
> answer itself. ⇒ Nothing below is reported as a registered call held or refuted, and no bar is
> quoted as having been set in advance. The failability this work does carry is the receipt's own:
> its record is perturbed and watched to bite, and its scope and residue are re-derived from the
> tree rather than read back.

---

## ⓪ THE OPTICAL DEPTH'S CLOCK  *(`_the_clock.py` → `the_clock.json`, 7 checks, 0 failed; the receipt 14, 0 failed)*

> ⚠ **THIS ITEM WAS MISSED ON THE FIRST PASS AT THE ORDER, which delivered ① before it.** The
> omission is recorded here rather than tidied away. What saves the table below is the measurement,
> not the reading: ⓪ clears the comb figure rather than holding it.

**⛭ The ruling's premise holds and its expectation is refuted.** On a **bare** `cr` point the optical
depth is on the stacking clock and `VISLEAF=1` moves the epoch from **`1078.6648` to `1089.6433`**,
`+10.9785` in z, landing on the control's own `1089.6426` — `69`'s measurement reproduced exactly, on
the configuration it was taken at.

**But the arm of record carries `LEAFGEOM=1`.** Under that switch the instrument's own one-clock
guard asserts `max|Jac − 1| < 1e-12`, and `VISLEAF` weights `d(tau)` by **precisely that Jacobian**,
so the weight is `1` for any value of `f`. Run at the arm's own recorded switches the two clocks
return the **same six background quantities to the last bit**, and the guard prints
`max|Jac−1| = 0.0e+00` on that env. ⇒ **The clock owns `0.0000` per cent of all six moves**:
`+0.5321` and `−0.2619` on the arm of record, `+0.5663` and `−0.2789` on the refit arm. They are the
retirement's after all.

⛔ **And `69`'s `1078.677` is a bare `cr` epoch, not this arm's.** At the arm's own switches the
epoch is already `1089.6426` on the default clock, so the `2.516` Mpc in `D_M` does not exist on the
arm. ⇒ **The comb's `299.10` is not waiting on this**, and item ① below stands as written.

**The survey the order asked for: not one banked arm run carried `VISLEAF=1`.** 42 pol points and 2
comb spectra record the stacking clock; 21 lensing points and 4 older refit spectra record no switch
set at all. Every one of them carries `LEAFGEOM=1`, which is why the adoption moves none of them.

**⛔ AND THE ADOPTION IS HELD, because the order reverses a derivation the gate itself ordered and
landed.** `r7095` asked for the optical depth's clock as *"a derivation, not a preference, and I will
land whichever way it falls including against the paper"*. The answer is in this tree —
`tau' = Gamma a / c` is **the same expression in both clocks**, the whole difference is `t(a)` — and
on it **`r7092`'s own `VISLEAF=1` was WITHDRAWN**. Four of `cc66`'s receipts gate on that derivation,
and I may not edit them.

⇒ **The two rulings are alternatives for one slot and only `69` can say which stands.** The flip was
made, measured, and **reverted**; the conflict and a patch for each affected receipt are routed in
`FOR_66_FROM_60.md`. It costs nothing to hold: the switch is identically inert wherever `LEAFGEOM=1`,
so neither branch moves the limit, the comb or the papers. `VISLEAF=1` reaches the ruled clock
exactly, whichever way it is settled.

⚠ **And the instrument's bytes are untouched by this revision.** The hold was first written as a
comment block in the instrument itself; that changed its object name and reddened the composite
receipt, which pins it. The explanation lives here, in the register row, in the reply and in the
receipt's docstring instead, and `ACOUSTIC_two_arm.py` is byte-identical to `main`'s.

⚠ **What the flip reddens, measured while it was in:** ten receipts went red in the scoped suite at
CI. Six are pre-existing (blob identity and ancestry conditions, red with the switch off too). Two
are mine and are repaired here by naming the clock their figures were measured at — the same boundary
`r7099` and `r7995` drew on this receipt pair for the two previous clock flips, which is that moving
a figure the paper quotes is the gate's call and not a re-pin's. **Four are `cc66`'s and carry the
`r7095` derivation in their own gates**; their patches are routed, not applied.

---

## ⓪ BOTH GRIDS ARE FINDABLE FROM THE REPOSITORY ALONE  *(`_grid_manifest.py` → `grid_manifest.json`, 17 checks, 0 failed)*

`69`'s prose item asked that `cc66` be able to find, from the repository alone, the point list, the
switches and the binning of both `lcdm` grids the limit reads, and that anything living only under
a gitignored path be committed as a manifest.

**The four banks are all tracked, point for point** — 64 + 32 + 20 + 10 = **126 files**, every one
of them in the index; only `.log` files are gitignored. The manifest names each point with its own
`sha256`, its arm, its tag and its whole switch set.

**⛭ AND IT TURNED UP A HOLE THAT WOULD HAVE STOPPED THE SPLIT.** A lensing point records the whole
cosmology per point — `LH0`/`LOM` on the `lcdm` arm, `CRH0`/`CROM` on `cr`, plus `NS`, `WBH2` and
`MNU`. **A pol point records none of it.** Its `config` carries solver switches, `MNU` and (as a
top-level key) `ns`, and **no `H0`, no `Ω_m` and no `ω_b` at all** — so a pol point cannot be read
on its own, and a split that assumed it could would have been reading a cosmology it never had.
⇒ Each pol point is paired with its sibling lensing point at the same `(arm, tag)`, one-to-one
within each bank and on both rungs (32/32 and 10/10), checked on `ns` and `MNU`, the two keys both
files record. They agree on every shared point.

⚠ **Two things about that pairing are easy to get wrong and are stated rather than assumed.** It is
per FILE, not per tag: each `(arm, tag)` carries two pol files — the full one and its `_tt` variant
— against one lensing point, so attributing per tag leaves half the pol bank unnameable. And the
label is MANY-TO-ONE across banks: the 84 pol files carry only **32** distinct `(arm, tag)` labels,
because the `nuhier` rung re-uses the `carry` rung's sum tags on the same arms. The pairing is
therefore done inside each bank against that bank's own lensing grid; a global match would have
crossed the two rungs in silence.

**The binning of both halves, with its module and its line.** Lensing: nine bandpowers through
`bandpowers_from`, convention `[L(L+1)]² C_L^φφ/(2π)`, windows named. CMB: the plik_lite bins
through `bin_three`/`chi2_of`, **613 = 215 TT + 199 TE + 199 EE**, one amplitude solved inside the
χ², NaN bins dropped. Eight sum nodes are recorded on the points themselves: −0.12, −0.06, 0, 0.06,
0.15, 0.30, 0.45, 0.60 eV.

**⚠ The one gitignored link in the chain is the assembled leg farm** under `r8002`'s `_legs/`
(`.gitignore:109`). It is DERIVED and not data: all **96** of its files are byte-identical by
`sha256` to tracked bank files, with **none unaccounted**. ⇒ The manifest names the tracked source
of each, so nothing in the chain rests on an untracked file.

---

## ① THE COMPLETE LIST OF MOVED FIGURES  *(`_moved_figures.py` → `moved_figures.json`, 15 checks, 0 failed; the receipt that gates it runs 39 where the derived leg is present and 36 where it is not)*

**The table itself is the reply, in `FOR_66_FROM_60.md`**, as `69` asked ("one table, in your
reply"). What follows is what the table rests on.

**⌗ THE SCOPE IS DERIVED, NOT CHOSEN.** The corpus side is every line citing a P15 receipt that
reads the acoustic instrument — the probe names the instrument's own objects (the two-arm driver,
the leaf geometry, the two models, the `nuhier` limits, the closed envelope, both grid families),
so a receipt added later that reads one of them enters the scope without an edit. That is **27
receipts and 32 corpus lines**. The standalone carries **no `\rcpt` tags at all**, so its scope
cannot be derived the same way; it is derived from the corpus side instead — a standalone line is
in scope when it prints a literal the corpus rows or blocked rows already name, at three
significant digits or more, because **a label cannot identify a figure**. That is **8 lines**.
**115 numeric literals** sit on those 40 lines and **none is unclassified**: each is a row, a
blocked row, or a member of a stated class (the sky's own measured figures, another group's
published figures, labels and counts, the construction's geometry, or a section this instrument
does not compute).

**13 rows: 8 printed and located in the papers on disk, 5 carried unprinted** because the rewrite
will want them (`a3`, `r_s`, `D_M`, `θ_*`, `k_D`). Beside them **13 blocked families**, each with
its reason and the cost of lifting the block.

### ⛭ FIVE SENTENCES CHANGE CHARACTER AND NOT ONLY DIGITS

1. **The comb's agreement with the sky.** `298.5` → `299.0997`, against the sky's `298.4`, which is
   DATA and does not move. The arm goes from a tenth above the sky to seven tenths above it: the
   claim "right to a part in three thousand" becomes a part in four hundred and thirty.
2. **`P1/P3` crosses the sky.** `2.249` → `2.2708` across the sky's `2.262`, so "below the sky on
   both ratios" becomes "above it on one". `P1/P2` does *not* cross (`2.207` → `2.2158`, under the
   sky's `2.221`), which is why this is one clause and not two.
3. **The peak quartet's own story.** `220.2/536.9/811.2/1123.9` → `220.24/537.43/812.39/1125.59`.
   The first peak holds to a tenth; the fourth moves *away* from the sky's `1121.9`. The sentence's
   point was "three right, the fourth shared with the control" — that is what fails, not its digits.
4. **The phase's precision.** `−0.2454` → `−0.2469` against the sky's `−0.2448`: a part in four
   hundred becomes a part in a hundred and twenty.
5. **The epoch's contrast.** `z_* = 1091` → `1089.64` at the paper's own one-rate point. ⇒ And the
   contrast is **gone rather than shifted**: at the shared point `r8000` solved, the instrument
   lands **`1089.9200` against CAMB's `1089.9237`**, four parts in a million. A sentence whose whole
   force was the gap with "the `1090` of the standard treatment" has no gap left.

### The rest

`l_A` moves `301.4` → `301.9117`, half a multipole on a figure printed to one decimal — digits only.
The **DESI DR2 pair** (`0.88` at `H0` 68.5 and `10.7` at 73) is counted apart: `r8003` ② ruled it
**replaced** by the SDSS DR12 confrontation that does reproduce, so it is a text edit for the
rewrite and not a run.

**Carried forward rather than restated:** `r7996`'s own seven enumeration rows, re-measured at its
own legs on today's instrument, and `r8002` ④'s four blocked rows with their reasons and costs.

**⚠ The `0.9918` identification is STILL UNRESOLVED**, on the same grounds `r7996` gave. Its four
sites print it as a ratio; the two readings this instrument can form are `0.049336` (the bare
`r_D/r_s` on the control) and `1.151599` (the ratio of ratios), and neither is within fifteen per
cent of `0.9918`. ⇒ For the rewrite this is a READING job on the paper — which quantity the
sentence means — and not a run.

### ⚠ WHERE A FIGURE COULD NOT BE RE-DERIVED, AND WHY

The 13 blocked families fall into four causes, each with its cost stated in the record:

* **The refit's own outputs** (the χ² pair `186.85`/`186.51`, the tilt `n_s = 0.961`, the refit
  point's comb, `ω_b` and fit statistic, and the standalone's `H0 = 68.59`/`ω_b = 0.02218`) — the
  control's spectrum records neither an instrument blob nor a `__SWITCHES__` line, and no generator
  on this tree names its configuration. Re-deriving any of them is re-running the four-parameter
  refit, not reading a number.
* **Anything scored against the control's spectrum** (the arm-minus-control offsets at the fourth
  feature, the standalone's likelihood paragraph) — same missing record, one level out.
* **The projection-distance arm's comb and height ratios** — a DIFFERENT configuration from the
  one-rate arm's, not re-solved on this tree. ⚠ Its printed `299.1` is within a decimal of the
  one-rate arm's *re-derived* `299.0997`: **two figures about two configurations**, and the rewrite
  must not merge them.
* **The chart-refutation figures and the radiation-term percentages** — computed on the background
  at the paper's own stated points, which are not the one-rate point re-run here.

⚠ And `r8002` ④'s `186.135`/`186.007` row reads `70`'s three rigidity grids through `70`'s own
definitions, so it is not this seat's to re-derive.

---

## ② STANDING BY

`69`'s item ② is to stand by on the neutrino line until `cc66`'s (59) lands, and to start no new
repair on the instrument meanwhile. Nothing in this revision touches the instrument, re-fits a
limit, or re-banks a point: both items are reads of the tree and of the papers.
