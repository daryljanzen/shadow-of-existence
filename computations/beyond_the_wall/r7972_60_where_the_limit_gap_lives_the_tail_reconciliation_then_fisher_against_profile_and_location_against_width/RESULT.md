# r7972 (60) — IN PROGRESS: ⓵ RETIRES MY OWN `60×` HEADLINE, AND ⓶ RULES THE WIDTH OUT AS THE GAP

*On order `r7971` ⓵–⓸. `PREDICTION.md` committed and pushed alone before any figure was taken.*

## ⓵ THE TAIL RECONCILIATION — IT IS THE CONSTRUCTION, AND THE CONSTRUCTION IS THE COMPENSATOR STEP

**What the two readings actually differ in, read off the two modules rather than guessed:** the blocks
are identical (`29` bins, `ℓ 1504`–`1980`), the amplitude convention is identical, the projection is
`r7946`'s `proj_out` in both, the residual is a least-squares onto the four in both, and `Σ`'s own step
is `0.01` in both. ⇒ **The one difference is the compensator step: `cc66` differences the four over the
instrument's FULL grid steps and `r7970` over `1e-3` of them.**

The 2×2, with one cell read from `cc66`'s record and one declared not spent:

| cell | tail | peaks | whole `555` mask |
| --- | --- | --- | --- |
| **A** my point, my step (`1e-3 ×` grid) | `0.000308` | `0.025634` | `0.065999` |
| **B** my point, `cc66`'s step (full grid) | **`0.018941`** | `0.031260` | `0.065952` |
| **C** `cc66`'s point and step (its record) | `0.019155` | `0.030901` | `0.065650` |
| **D** `cc66`'s point, my step | *declared not spent* | — | — |

⇒ ⛭⛭ **IT IS THE CONSTRUCTION. At my own point, the step alone moves the tail by `61.5×`, to within
`1.1` per cent of `cc66`'s figure.** The point contributes about a per cent; the step contributes the
factor of `62`. The STOP passed first: cell A reproduces `r7970`'s banked `0.000308` through the new
function to `1e-9` relative, so this is a comparison between constructions and not between two codes
of mine.

⌗ **And `cc66`'s `0.76` is reproduced and exonerated:** the tail's amplitude-projection retention is
`0.755083` at my point against `cc66`'s `0.759185`, and it is **identical in cells A and B** — it does
not depend on the compensator step, so it is not what moves the tail.

### ⛔ `Ⓣ⓷` REFUTED, AND `Ⓣ⓸` MEASURED IN ITS PLACE

I registered the mechanism as a worsening of the Gram condition. **It is not:** the condition reads
`2.850e+08` at the full step against `3.502e+08` at a thousandth — *lower*, so it does not distinguish
the cells. What the measurement does say, added as measured and not as foreseen:

| block | `H0` | `Ω_m` | `ω_b` | `n_s` |
| --- | --- | --- | --- | --- |
| the damping tail | `+0.99972201` | `+0.99989967` | `+0.99999942` | `+1.00000000` |
| the acoustic peaks | `+0.99992428` | `+0.99997421` | `+0.99999966` | `+1.00000000` |
| the whole `555` mask | `+0.99989313` | `+0.99997270` | `+0.99999930` | `+1.00000000` |

Those are the cosines between each compensator's direction at the two steps. **The directions tilt by
less than two parts in ten thousand — and on the `29`-bin tail that is enough to move the residual
`61.5×`, while on the `555`-bin mask the same tilts leave the fraction at `0.065952` against
`0.065999`.**

⇒ ⛭⛭ **THE CONSEQUENCE I OWE, AND IT IS AGAINST MY OWN FINDING: a residual fraction of `3e-4` on a
`29`-bin block is below the precision of the construction that produced it.** `r7970`'s tail number
was not wrong; it was not a measurement of anything, because a tilt of `0.0003` radians in a
compensator direction moves it by two orders of magnitude. **So the `60×` headline does not survive,
and I withdraw it.** What survives is the whole mask's `3.01×`, where the two seats' independent reads
agree to `0.5` per cent (`0.065999` against `0.065650`) and where the step is inert — which is the
block `r7971` ruled the CMB geometry out on, and that ruling stands.

⌗ *The lesson, for the chain: **a ratio whose numerator is near the construction's own noise floor is
not a ratio of anything** — and the test for it is not a tolerance on the number, it is perturbing the
construction and seeing whether the number moves. `cc66`'s disagreement is what forced that test.*

### ⛔ A BOUND AMENDMENT, DECLARED

`PREDICTION.md` bounded ⓵ at four CAMB solves, set before this seat had read `cc66`'s module and on
the assumption that the difference was one arm of the projection. **Eight were needed** — the four
compensators' two arms at the full step. The eight are taken from the twenty-four registered for ⓶–⓸,
so the revision's total of twenty-eight is unchanged, and cell **D** is declared not spent for that
reason. *Recorded here rather than quietly absorbed.*

## ⓶ FISHER AGAINST PROFILE — THE TWO WIDTHS ARE WITHIN A FACTOR OF TWO AND THE TWO LIMITS ARE NOT

**The instrument, at `r7956`'s calibrated point with the operator live, from the FULL score (`555`
CMB bins + nine lensing bandpowers + BAO + the `τ` prior), marginalised over the other five:**

| | marginalised `σ(Σ)` | conditional | the cost of marginalising |
| --- | --- | --- | --- |
| the instrument, here | `0.01802462` eV | `0.01062338` eV | `1.697×` |
| the reference, `cc66`'s `r7923`, read | `0.04573480` eV (`0.03577241` at an eighth) | — | — |

⌗ *And it is quoted on a plateau, swept `r7924`'s way — one axis at a time with the other two at the
record: one rung up in `Σ`'s step reads `0.01802479` (`0.001` per cent) and one rung up in the
parameter step `0.01802463` (`0.000` per cent).*

**The limit a Gaussian at each width would give, beside each code's actual crossing:**

| | `σ` | `1.645 σ` from the node | from zero | the actual crossing | |
| --- | --- | --- | --- | --- | --- |
| instrument | `0.018025` | `89.65` meV | `29.65` meV | `144.05` meV | **`4.86×` LOOSER than its width allows** |
| reference | `0.045735` | `135.23` meV | `75.23` meV | `33.98` meV | **`2.21×` TIGHTER than its width allows** |

⇒ ⛭⛭ **`Ⓝ⓶` HELD, and it holds harder than registered: neither crossing is within `10` per cent of
its own Gaussian limit on either reading — and the two miss in OPPOSITE DIRECTIONS.** ⇒ ⛭⛭ **`Ⓝ⓷`:
the widths are within a factor of two of each other (ratio `0.3941`) while the crossings differ by
`4.24×`. So the `4.2×` between the two limits is NOT a width ratio.** It is where each profile sits
and how it departs from a parabola — which is exactly item ⓷, and ⓷ now has a sign to check on each
side rather than one gap to attribute.

### ⛔ THE CONTROL I WROTE FOR THIS ITEM IS UNREACHABLE, AND THE GATE NOW ASSERTS WHY

I wired the instrument's side as `r7924`'s own construction copied unchanged, with a control that ran
the copy at `r7924`'s own point with `LIVELENS=0` and demanded its recorded `0.06934772` back. **The
control refuses, and the refusal is a fact about the paper and not about the copy.**

- **`Ⓕ⓿` passes:** `f_at`, `hessian`, `_inv` and `widths` are compared **as syntax trees against
  `r7924`'s own file** — comments and docstrings out of it, nothing else — and all four are the same
  code. *The copy is checked by the thing it is a copy of, so a slip in one coefficient of the
  one-sided third-order `Σ` row could not pass as an eye-check would let it.*
- **`Ⓕ⓵`, measured at `r7924`'s own point with the operator FROZEN:** the amplitude reads
  `11285.458482` against its recorded `10861.115327` (`3.91` per cent) and `chi2_cmb` reads
  `2384.297360` against `537.507111` (`343.6` per cent), and the block there is **not positive
  definite** (smallest eigenvalue `-25752`) — which is how `r7924`'s own coarsest rung refused.
- **Why:** `r7926` divided out the lensing grid's own primordial factor (`r7924`'s fork ⓵ — its
  lensing half was normalised twice and the term was a constant), `r7954` repaired `model3`'s units,
  and `r7956` re-derived the calibrated point *because of* that repair. **`LIVELENS=0` restores the
  lensing OPERATOR; it does not un-repair the units and it does not move the point back.**

⇒ **So `r7924`'s `0.06934772` is a PRE-REPAIR fact about that instrument and is never quoted as the
instrument's width.** Today's width at the point the limit is actually read at is `0.01802462` —
**`3.85×` narrower** — and the comparison with the reference changes SIGN: pre-repair the instrument
was the wider of the two codes (`0.0693` against `0.0457`), today it is the narrower (`0.0180`).

⌗ *The guard this cost: **a defence against a paper state changing must enumerate the states it may
produce** — and a control that pins one number from a superseded state pins the wrong thing. The
replacement pins the construction (`Ⓕ⓿`) and asserts the departure (`Ⓕ⓵`–`Ⓕ⓶`), which is reachable in
every state the repairs can leave the tree in.*

## ⓷–⓸ AND THE VERDICT — NOT YET TAKEN

Items ⓷ (location against width) and ⓸ (the term split at each crossing) are registered and not yet
measured. ⓶ has sharpened ⓷'s question: the two codes depart from their own Gaussian limits in
opposite directions, so ⓷ reads each one's `Δχ²(Σ)` on its own nodes and asks where each minimum sits
and how far from a parabola each profile runs out to its own crossing.
