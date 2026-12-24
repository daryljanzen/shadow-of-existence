---
kind: RESULT
revision: r8008
node: 60
---
# r8008 (60) — THE CELL THE DIRECTIONS WERE SOLVED ON IS THE CROSS-POLYTOPE, AND BOUNDING THE PROFILER TO IT LEAVES 117.86 OF THE 202.05; RE-SOLVING THE RESPONSE AT THREE TENTHS TAKES ONLY 4.72 MORE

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

## ② — THE RESPONSE RE-SOLVED AT `Σ = 0.30`: `5.65` meV OF THE `202.047`, AND THE CELL CARRIES THE REST

The eight directions re-solved at `Σ = 0.30`, `lcdm` polarisation and lensing: **16 solves, all
sixteen landed.**  What is made linear in `Σ` is the CORRECTION, not the coefficient —

    g_k(s)  ->  g_k(s) + w(s) · [ g_k^(0.30) - g_k(0.30) ]        w(s) = clip(s / 0.30, 0, 1)

— and the same for `h_k` and for the lensing half's `pp_g`, `pp_h`, which `model6.pp_shape` forms
ONCE from the `Σ = 0` points and applies at every sum, so the remedy gives that half a
`Σ`-dependence it did not have at all.  Above `0.30` the correction is HELD rather than extrapolated
in `Σ`; `0.500` and `0.600` are marked extrapolated in every read.

**Both registered gates passed.**  At `Σ = 0` the remedy is identically inert —
`540.4924434638` against `540.4924434638`, which is also `cc66`'s own recorded emulated `χ²` there —
and at `Σ = 0.30` the series returns each re-solved point at `v = +1` to `2.857e-15` relative, the
identity `check_model_units` asserts at `Σ = 0` now asserted at the sum the directions were solved
at.

| | unremedied (①) | remedied (②) | taken |
|---|---|---|---|
| the limit of record, unbounded | `202.0466` | `196.3962` | `5.6504` |
| the limit of record, HULL | `117.8625` | `113.1407` | `4.7218` |
| CMB half, unbounded | `258.3031` | `244.1013` | `14.2018` |
| CMB half, HULL | `143.2849` | `129.7156` | `13.5693` |
| lensing half, unbounded | none in range | none in range | — |
| lensing half, HULL | `267.4718` | `280.6481` | `-13.1763` |

`Σ_min` does not move at all: `0.100` unbounded and `0.060` under the hull, before and after.

⛭ **THE CELL, NOT THE SUM THE DERIVATIVES WERE TAKEN AT, CARRIES THE GAP.**  On the same calibrated
column, `①`'s bound is worth `84.1841` meV and `②`'s remedy `4.7218` — a ratio of `17.83` to one.
*So of `cc66`'s one sentence — "a second-order expansion is being used where its second order is no
longer small, with derivatives taken at a sum it is no longer at" — the two clauses are not
comparable in size, and it is the first that carries it.*

### THE POINTWISE TEST, WHICH IS WHY THAT IS A MEASUREMENT AND NOT A COMPARISON OF TWO COLUMNS

`cc66`'s `r8005` credits the carried response with `82` per cent of a `+31.4` shortfall at
`Σ = 0.30`, which is `25.75`.  The remedy is measured at the SAME POINT — `r8002`'s own landed CMB
half point at that sum, whose `2`-norm is `1.4665`, the `1.47` `cc66` reports — with no re-profiling:

| at `r8002`'s own landed point | `Σ = 0.15` | `Σ = 0.30` | `Σ = 0.60` |
|---|---|---|---|
| `Δχ²` the remedy adds, CMB half | `0.4500` | `4.2032` | `9.2769` |
| `Δχ²` the remedy adds, lensing half | `0.0915` | `0.7734` | `1.1104` |

⇒ **The remedy adds `4.2032` where the carried response was credited with `25.75`: `16.32` per
cent of it.**  *The limit's stillness is therefore NOT the profiler re-optimising around the correction —
the correction is small at the point itself.  What is left over is the expansion's ORDER at
`‖x4‖₂ = 1.47`, which is what `①` was bounding and what `③` is for.*

And the reason it is small is visible in the coefficients: the re-solved `g_k` differ from the
carried ones by `1.526` per cent (`WB`) to `7.590` per cent (`H0`) at `Σ = 0.30`, and the lensing
`pp_g_k` by `1.774` per cent (`NS`) to `10.438` per cent (`H0`).

⚠ **The remedy LOOSENS the hull-bounded lensing half, `267.4718 → 280.6481`.**  It is reported
rather than set aside: that half's response had no `Σ`-dependence before, so the remedy is the first
thing to give it one, and it gives it one that is weaker — not stronger — than the constant it
replaces over the range the crossing is read on.

## ③ — THE CONDITION IS MET, AND WHAT IS LEFT IS THE CELL SIZE IN `x`, NOT IN `Σ`

`r8007` ③: *only if `②` leaves the CMB half more than about `10` per cent above `46.55` meV, say
what is left and propose the next step with its cost.*  The remedied, hull-bounded CMB half is
`129.7156` meV — **`178.66` per cent above `46.55`**, not `10` — so the condition is met with room
to spare, and on the unbounded column it is `244.1013`, `424.39` per cent above.

**What is left, named from the measurement rather than guessed:** the quadratic expansion's own
ORDER over the distance the profiler travels in `x`.  `②` has now removed the other candidate —
the derivatives were re-taken at the sum the profiler is actually at, and that is worth `4.72` meV
on the limit and `4.20` in `χ²` at the point where the shortfall is `31.4`.  What remains is that at
`‖x4‖₂ = 1.47`, `Σ|v_k| = 2.80`, a two-term series in four directions with NO cross terms is being
asked for a value nearly three times as far out as the points that built it.

**The next step, with its cost, in increasing order of what it buys:**

- **ⓐ The cross terms alone, 12 solves per arm** (`6` direction pairs × the `2` diagonal signs the
  economical stencil needs, the eight axis points being banked already). `binned` sums four
  UNIVARIATE series, so every mixed partial is currently zero BY CONSTRUCTION — not small, zero.
  ⇒ about `5.0` h for the polarisation twelve at three-wide, `8.5` h for the lensing twelve
  one-wide.
- **ⓑ A second shell at `v = ±2`, 8 solves per arm**, which converts the two-term series into a
  four-point fit in each direction and lets the ORDER be measured rather than assumed. ⇒ about
  `3.8` h polarisation at three-wide, `5.7` h lensing one-wide.
- **ⓒ The full remedy of `r8007`'s own `③` — the directions at every banked sum, 80 solves** — which
  is `38` h of polarisation alone on this machine and does NOT touch the order, only the sum. ⇒ *On
  this measurement it would buy of the order of what `②` bought, and is the worst of the three.*

⌗ *This seat's recommendation, attached in `FOR_66_FROM_60.md`: ⓐ then ⓑ, and not ⓒ.  `②` is the
measurement that says so.*  ⛔ **Nothing of ③ is started without an order.**

## ② — THE COST, MEASURED HERE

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
