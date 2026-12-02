# r7934 (60) — the self-computed ruler wired, anchored, and the control's limit re-read with it on

Order `r7933` (69), items ① and ②. Registered in `PREDICTION.md`, pushed before the first number.

---

## ⓿ THE CORRECTION OWED UPWARD, AND IT IS THE MOST IMPORTANT THING IN THIS REVISION

**The order prices information that the limit of record was never missing.** `69` ordered this
switch because the control's ruler was taken to be frozen, and because `r7926`'s split showed the
BAO term almost flat in the sum — `14.484 → 14.463` from `0` to `0.30` eV. Both halves of that
ground are this seat's error, and `split_by_ruler.py` measures each.

**⓵ Neither column of the limit of record evaluates a frozen ruler.** `RDFIX` — the frozen mode —
is absent from all three modules that assemble and read the limit. **What was searched:** the whole
source text of `r7884/limits_nuhier.py`, `r7870/envelope_closed.py` and `r7864/limits.py`, read in
full as a string for the identifier itself — not for a phrase about it — in the receipt's `Ⓕ⓵`,
which reports per file which of the three names it; and the companion arm `Ⓕ⓶` reads
`r7842/model3.py` the same way and finds the identifier there, so the search is shown to find the
token when the token is present. The mode is also unset in the limit's environment, since no module
in that chain sets it and the gate reads it from `os.environ` at class-definition time. ⌗ *The
claim is an absence and it is only as good as the reading behind it: three files read end to end,
with a positive control on a fourth.* The two columns take their rulers from somewhere else
entirely:

- the **minimised** column minimises `χ²` over `r_d` at every point, through
  `model3.chi2_bao`'s spline over `bao_direct`;
- the **calibrated** column takes `r7864`'s banked `rd_grid_nufd.npz`, which is
  `r_d(ω_m, ω_b, Σ)` on a `17×9×7` grid — **already a function of the sum and of the parameters** —
  and across every point `split_by_ruler.py` reads it at, its own clip counter stays at `0`, so it
  is interpolating and not saturating. `limits_nuhier.py` builds that `Ruler` once and `attach`es it once, both read
  off the parse tree.

**⓶ `r7926`'s split read a model with no ruler attached at all.** `limit_split.py` makes **0**
`attach` calls and **5** `mod.chi2` calls, so its BAO column is the *unattached* model's. On the
attached model — the one the limit of record actually scored — the BAO term spans **`0.959285`**
across the four nodes where the unattached one spans **`0.021161`**: a factor of **45**. *The number
that made the switch look necessary is a number about a model the limit never used.*

**⓷ And the banked grid is a good ruler, not a placeholder.** At the control's fixed point its own
sum trend is `+0.532181` per cent over `0.30` eV against the reference's `+0.530739` — agreement to
**`0.2717`** per cent of the trend, against the self-computed ruler's `0.9448` per cent. Its level
sits inside **`0.1220`** per cent of the reference's at every node, **with no anchoring at all**,
where the self-computed ruler needs a `2.585` per cent anchor to get there.

⇒ **So the defect is mine and not the order's, and the switch is an improvement to a different
column than the one the order names.** What `RDSELF` can reach is settled next.

---

## ⓵ THE SWITCH REACHES ONE COLUMN, AND IT IS NOT THE CALIBRATED ONE

`r7864/limits.py`'s `attach(mod, ruler, M3, DI)` **assigns** `mod.cmb.chi2 = chi2_cal`, and
`chi2_cal` calls `DI.chi2_bao(...)` on its own ruler's `r_d`. `model3.chi2_bao` — where `RDSELF`
lives — is never reached on that column. *So the calibrated column cannot see this switch, and the
registered `Ⓐ⓷` (a move of `1` to `30` meV in the calibrated crossing) is refuted by construction
rather than by a reading: the move is exactly zero, and `limit_rdself.py` measures it as a control
on the switch's inertness rather than asserting it.*

And on the column the switch does reach, it does not price a frozen ruler either: that column was
**minimising** over `r_d`, so a computed ruler can only raise its `χ²`. **With `RDSELF` on, the
minimised column stops being a minimised column and becomes a third thing — a computed-ruler
column** — and the direction its limit moves is a question about the SHAPE of that rise, not about
information being restored.

### ⌗ And one departure from the order's letter, registered before the first number

Order `①` asks for a **splined** evaluator with its tabulation error measured the way `bao_error`
measures the existing BAO spline's. There is no spline in the parameters the limit scans: the
evaluator rebuilds the instrument's own rate branch for branch and integrates it, so `r_s` and
`r_d` come out of the same quadrature the direct import uses. The one interpolated object is the
massive species' Fermi–Dirac shape, which depends on the species' **mass alone** — one tabulation
per sum, not a grid over the scan. ⇒ *There is no tabulation error in `H0`, `Ω_m` or `ω_b` to
measure, because nothing is tabulated in them.* The interpolation's own error is `2.220e-16` — one
ulp — inside the drag integral's support against `1.232e-13` outside it, and the integral is
bit-identical. `wire_check.py`'s three registered controls all return `0.000e+00`, over fourteen
arms with none failed.

---

## ⓶ THE LIMIT RE-READ, AND BOTH REGISTERED DIRECTIONS ARE REFUTED

`limit_rdself.py`, seventeen gates. The two columns of the closed envelope, both re-read with
`RDSELF = 1`, against the control's own stamped record:

| column | crossing now | was | minimum now | was |
|---|---|---|---|---|
| **calibrated** | `200.0354` meV | `200.0354` | `0.100` eV | `0.100` |
| **minimised** | `209.6792` meV | `200.8163` | `0.100` eV | `0.100` |

**The calibrated column comes back node for node at `0.000e+00`.** That is the control on `⓵`: the
switch is live, the two rulers differ by `1.433658` Mpc at the control's own point, and the column
still does not move — because `attach` replaced its `chi2`. ⇒ **`Ⓐ⓷` is refuted by construction**,
and its registered move of `1` to `30` meV is exactly zero on the column it was registered about.

⛔ **And on the column the switch does reach, the registered DIRECTION is refuted: the limit
LOOSENS, by `+8.8629` meV.** The band held — the move is inside the `1`-to-`30` meV registered at
`Ⓐ⓷` — and the direction did not. The mechanism is not subtle once `⓿ ⓵` is in hand: *that column
was **minimising** over `r_d`, so a computed ruler can only cost it `χ²`*, and it costs most at the
zero node. The split by term, at each column's own re-read nodes:

```
    MINIMISED (with RDSELF on):
         Σ         total           CMB       lensing           BAO           tau        r_d used
      0.00    564.460052    538.285633      9.846619     16.032548      0.295252    145.565487
      0.06    561.961482    537.564340      9.126307     15.160381      0.110454    145.726259
      0.15    561.627293    538.743849      8.357439     14.523059      0.002946    145.966031
      0.30    570.851287    546.510283      9.139496     14.743157      0.458350    146.428242

    CALIBRATED (on r7864's banked grid, unreached by the switch):
      0.00    563.448363    538.079671      9.678650     15.434798      0.255243    145.818027
      0.06    561.324888    537.444020      9.002603     14.791839      0.086426    145.984734
      0.15    561.543158    538.724758      8.334290     14.475519      0.008591    146.229531
      0.30    571.485584    546.560985      9.304674     15.108051      0.511874    146.699799
```

Both splits reconstruct their totals at `0.000e+00`, so each is a decomposition and not a set of
differences that happen to be near the total.

⛔ **`Ⓐ⓶`'s direction is refuted too, and its mechanism is measured rather than guessed.** The ruler
does rise with the sum — `145.565487 → 146.428242` Mpc — but the BAO term **falls** over the first
three nodes, `16.032548 → 15.160381 → 14.523059`, and turns up only at `0.30`. The reason is the
gap between the ruler the BAO data themselves prefer at each node — the bounded minimisation over
`r_d`, taken at that node's own point — and the one the anchored ruler supplies:

```
         Σ      0.00      0.06      0.15      0.30
  preferred
  minus used  +0.4787   +0.3177   +0.0878   -0.2055   Mpc
```

**It shrinks monotonically with the sum and changes sign between `0.15` and `0.30` eV — and the BAO
term is least at exactly the node where it is smallest in magnitude.** *So the sum's effect on the
ruler buys `χ²` rather than costing it, and a responsive ruler rewards a larger sum.* That is the
whole of the `+8.8629` meV.

### The ruler at each node — unanchored, anchored, and the banked grid

```
         Σ    unanchored      anchored    banked grid   anchored/unanchored
      0.00    149.428195    145.565487    145.741030        0.974150071389
      0.06    149.593234    145.726259    145.904163        0.974150071389
      0.15    149.839368    145.966031    146.146882        0.974150071389
      0.30    150.313844    146.428242    146.612726        0.974150071389
```

The ratio is **one constant to `1.110e-16`**, so the anchor is a pure level shift and the ruler's
shape in the parameters is the unanchored integral's. The `2.6536` per cent the anchor removes is
the borrowed drag epoch's level error, reported here and **not repaired**.

---

## ⇒ WHAT THE WHOLE RULER LINE OF INQUIRY WAS WORTH, AND WHERE THE GAP ACTUALLY LIVES

**Three rulers, three crossings: `200.0354`, `200.8163`, `209.6792` meV — a spread of `9.64` meV
against a distance of `146.04` meV to the reference's `54.00`.** `r7931` through `r7934` built,
validated, anchored and wired a ruler, and the limit it produces is the same limit to within six
per cent of its own distance from the reference's. ⇒ **The ruler is not what separates the two
limits.**

**The negative named at registration is where the gap is, and it is now quantified.** Across the
same four sums the reference's lensing term gains **`+14.11`** of `χ²` — `8.98 → 9.73 → 12.85 →
23.09` — where this instrument's gains **`-0.71`** — `9.846619 → 9.126307 → 8.357439 → 9.139496`.
The difference, **`14.82`**, is **`5.5` times the `2.71` that a limit is**, and it is in the half
this instrument computes with `model6.py`'s separable approximation, a `49.8` per cent
normalisation drift and `χ²/dof = 2.05` on the nine bandpowers.

⌗ *The two comparisons are kept inside their own units: the lensing halves against `Δχ² = 2.71`,
and the rulers' reach against the gap in meV. A `χ²` is not a meV and they are not divided.*

---

## ⌗ WHAT THE RECEIPT MAY AND MAY NOT READ

`.gitignore` excludes both `computations/beyond_the_wall/*/limits_nuhier.json` — the limit's own
record, rewritten on every run — and the assembled grid directory the limit reads. **So the receipt
reads neither.** A first form of it read the control record directly and would have gone red under
the runner-read sweep at CI while its own header claimed it read only tracked bytes; that is the
same class of defect `r7916` had to repair, and this is the second time, so the check is now
mechanical rather than remembered.

What replaced it is stronger than what it replaced. The control's stamp and its two crossings are
attested through **`r7926`'s tracked record**, written by a module that refuses to report off an
unstamped one — and the receipt asserts that the two independently written records, from the same
source on different days, quote both crossings identically: `200.0353780409416` and
`200.8163087691798`. `Δχ² = 2.71` is read off `envelope_closed.py`'s own assignment on the parse
tree rather than retyped from a record that quotes it. A trackedness probe over the receipt's own
`open` calls reports **nine in-repo files, nine tracked, zero untracked**.

---

## ⛭ CAVEAT, APPENDED 2026-12-02 AT `r7938` — ON `cc66`'s READING AT `r7935`

**Carried, as `69` asked, and not re-run.** `cc66`'s third read of this revision's own crossing
reports that **the interpolation through the eleven nodes is worth about `2.3` meV**: read with a
monotone cubic through the same eleven sums rather than this line's spline, the **minimised** RDSELF
crossing moves `2.34` meV, while the **calibrated** one moves `0.012` meV because it sits on a node.

⇒ **So the `209.6792` meV above carries about `2.3` meV of interpolation systematic**, and the
`+8.8629` meV move this revision measured is about four times that. ⚠ *The DIRECTION survives — the
limit still loosens — and that is the whole of what this revision concluded from the move. The
third digit of `209.6792` does not survive, and nothing here rests on it.* ⌗ *`69` ordered no
re-run for this, and none was made: the number above is this revision's own reading and the caveat
sits beside it rather than replacing it.*
