---
kind: RESULT
revision: r8008
node: 60
---
# r8008 (60) — THE CELL THE DIRECTIONS WERE SOLVED ON IS THE CROSS-POLYTOPE, AND BOUNDING THE PROFILER TO IT LEAVES 117.86 OF THE 202.05

Order `r8007` (69), items ① ② ③. Registered at `a9d4fe413` — `PREDICTION.md` alone, pushed before a
line of the computation existed, with all three candidate cells named in advance and a falsifiable
call attached to each.

## ⓪ — WHAT THE ORDER'S OWN PHRASE DOES NOT PICK OUT

`model3.Model3.__init__` forms each `g_k` and `h_k` from ONE direction's `+1` and `-1` grid-step
points, and `binned` sums the four univariate series with **no cross term at all**. The eight solved
points are therefore the axis vertices `±e_k`, and three different sets answer to "inside the cell":

| bound | the set | binds where, on `r8002`'s own landed CMB-half profile |
|---|---|---|
| CUBE `max_k \|v_k\| ≤ 1` | each direction in its own two-point range | at **one** node of eleven (`Σ = 0.60`, `1.0742`) |
| BALL `‖v‖₂ ≤ 1` | the quantity cc66's `r8005` reports as `\|x4\|` | from `Σ = 0.15` up |
| HULL `Σ_k \|v_k\| ≤ 1` | the CONVEX HULL of the points actually solved | at **every** node, `Σ = 0` included (`1.0154`) |

⇒ *The hull is the only one of the three with no point in it that the eight solves do not surround,
so it is the cell this seat argues for. It is also the smallest, and the answer scales accordingly.*

## ① — HOW MUCH OF `202.047` SURVIVES: ALL OF IT, `177.76`, OR `117.86`

The bound is a sloped penalty on the score the PROFILER sees; `model3.py` is not touched. With the
bound off, the runner's half-score returns `r8002`'s own recorded total at **every one of its own
eleven profile points, to `0.0e+00`**, on both halves, and the calibrated column returns
`202.04660338780596` — the limit of record itself. *That identity is what makes every number below
the bound's rather than the wrapper's.*

| | CMB half (meV) | `Σ_min` (eV) | lensing half (meV) | the limit of record (meV) | `Σ_min` (eV) |
|---|---|---|---|---|---|
| `r8002`, unbounded | `258.3031` | `0.150` | none in range | `202.0466` | `0.100` |
| CUBE | `258.3031` | `0.150` | `410.1457` | `202.0466` | `0.100` |
| BALL | `216.8186` | `0.150` | `314.4440` | `177.7553` | `0.100` |
| HULL | `143.2849` | `0.060` | `267.4718` | `117.8625` | `0.060` |

- **The cube is not a test.** It leaves the CMB half bit for bit and the limit of record to one part
  in seven million. *The `2.8e-05` meV residue is the SIMPLEX'S PATH, not the bound: the penalty is
  identically zero strictly inside the cell, so it cannot move an interior optimum, but it does move
  the walk at a node whose simplex strays out. Reported rather than rounded, because "exactly" here
  would be a claim about the search dressed as one about the function.*
- **The hull keeps `58.33` per cent of `202.0466`.** So between a quarter and two fifths of the
  figure is the expansion being evaluated outside the set its own solves surround.
- **The lensing half had no crossing in range at all and every bound gives it one**, with its
  minimum back at `Σ = 0`. That is `r8002`'s flat lensing half explained rather than reported: the
  flatness was the profiler standing where the response is not defined.

### THE TWO REGISTERED CALLS THAT FAILED, AND HOW

- **`Ⓐ②` REFUTED in its second clause.** Registered: the ball both tightens the CMB half AND returns
  `Σ_min` to `0`. It tightens (`258.3031 → 216.8186`) and `Σ_min` **stays at `0.150` eV**. Only the
  hull moves it at all, and only to `0.060`.
- **`Ⓐ④` REFUTED in its second clause.** Registered: the rise is monotone in `Σ` over `0 → 0.30`. It
  is not — the ball's rise falls back by `1.742` at `0.30` and the hull's by `1.800` at `0.25` and
  `0.662` at `0.30`. *A bound is answered by the profiler MOVING, and where the move finds a cheaper
  direction the rise is smaller, not larger. The first clause held: no bound lowers any node's `χ²`,
  to `1e-9`, which it could not without saying the landed profile was unconverged there.*

## ② — IN FLIGHT, AND THE COST IS MEASURED HERE

The eight directions re-solved at `Σ = 0.30`, `lcdm` polarisation and lensing: 16 solves.

⛭ **ONE POLARISATION SOLVE COSTS `4504`–`4513` s of wall on this machine**, three at a time on four
cores — about `75` minutes each. `r7884`'s `COST.md` recorded `3945`–`3956` s four-wide on the
machine it had; that stands as the prior and this is the measurement. ⇒ *So the polarisation eight
is about `3.8` h of wall at three-wide, and the full remedy of ③ (80 solves) would be of the order of
`38` h on this machine for the polarisation half alone — which is the number the order asked to have
before `②` started, and the reason ③ is not started without one.*

⚠ **The container was replaced once mid-run and the runner stops a long job at a fixed wall limit;
both killed every leg in flight.** A completed point is skipped, so nothing solved was lost, and the
generator now runs ONE BATCH PER INVOCATION so a straddled limit cannot cost a batch. The points are
committed as they land, and the bank is tracked, for the same reason the earlier banks are.
