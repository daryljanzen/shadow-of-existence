---
kind: PREDICTION
revision: r8008
node: 60
---
# r8008 (60) — REGISTERED BEFORE A LINE OF THE COMPUTATION RUNS

Order `r8007` (69), items ① ② ③, on cc66's `r8005` localisation: *the gap is the response carried
from `Σ = 0` while the profiler walks out of the cell the directions were solved on. Build the
remedy, cheapest first.*

## WHAT IS BEING REMEDIED, STATED FROM THE CODE AND NOT FROM THE ORDER

`model3.Model3.binned` is

    m(x4, s) = base(s) + Σ_k [ g_k(s) · v_k + ½ h_k(s) · v_k² ]

with `g_k = (m_k⁺ − m_k⁻)/2` and `h_k = m_k⁺ − 2b + m_k⁻` formed from the EIGHT direction points at
`v_k = ±1` **grid step**, each generated at `Σ = 0` and carried to every sum through the operator
alone (`model3.py:276-320`). So two things are true at once and only the second is cc66's:

1. **There are no cross terms at all.** Each direction's series is univariate. A point with four
   nonzero offsets is not an expansion error in the usual sense — it is the sum of four univariate
   expansions with every mixed partial set to zero.
2. **Each univariate series is a two-point parabola**, exact at `v = 0, ±1` by construction
   (`corpus/check_model_units.py` asserts `b + g + h/2 = m⁺` at `v = +1`), and an extrapolation
   outside `|v| ≤ 1`.

⛭ **THEREFORE "THE CELL THE DIRECTIONS WERE SOLVED ON" IS THREE DIFFERENT SETS, AND THE ORDER'S
PHRASE DOES NOT PICK ONE.** The eight solved points are the vertices `±e_k`. Their convex hull is
the CROSS-POLYTOPE `Σ_k |v_k| ≤ 1`, not the cube and not the ball:

| bound | the set | what it is |
|---|---|---|
| `max_k \|v_k\| ≤ 1` | the CUBE | each direction inside its own two-point range, mixed partials still zero |
| `‖v‖₂ ≤ 1` | the BALL | the quantity cc66 reports as `\|x4\|` — `0.6804` at `Σ = 0`, `1.4665` at `0.30` |
| `Σ_k \|v_k\| ≤ 1` | the HULL of the solved points | the only set on which every point is a convex combination of points that were actually solved |

All three are read in ①, named, and the hull is the one this seat will argue is "the cell", because
it is the only one with no point in it that the eight solves do not surround.

## ① — THE FREE TEST, 0 SOLVES. REGISTERED CALLS

Read off `r8002`'s own landed `halves.cmb.x_at_node`, BEFORE running anything:

| Σ (eV) | `max\|x4\|` | `‖x4‖₂` | `Σ\|x4\|` |
|---|---|---|---|
| `0.00` | `0.5766` | `0.6804` | `1.0154` |
| `0.15` | `0.7954` | `1.0211` | `1.9002` |
| `0.30` | `0.9703` | `1.4665` | `2.8032` |
| `0.60` | `1.0742` | `1.4586` | `2.7071` |

**Ⓐ① — THE CUBE IS VERY NEARLY INERT.** It binds at NO node of the landed CMB-half profile except
`Σ = 0.60`, where one component reads `1.0742`. ⇒ *Registered: under the cube bound `Σ_min` stays at
`0.150` eV and the CMB half's crossing moves by less than `1` meV from `258.303`.* If it moves more,
the profiler finds a different basin under the bound and that is the finding.

**Ⓐ② — THE BALL BINDS FROM `Σ = 0.15` UP AND NOWHERE BELOW.** ⇒ *Registered: under the ball bound
`Σ_min` returns to `0` eV and the CMB half's crossing falls below `258.303` meV.*

**Ⓐ③ — THE HULL BINDS AT EVERY NODE, `Σ = 0` INCLUDED** (`1.0154 > 1`). ⇒ *Registered: of the three
it tightens the CMB half furthest.*

**Ⓐ④ — THE BOUND IS NOT A FREE TIGHTENING.** It raises `χ²` at the minimum too, so the crossing is
not guaranteed to fall; Ⓐ②'s and Ⓐ③'s direction is the CALL, not an identity. ⇒ *Registered as the
one that can fail on its own: the bound raises every node's `χ²`, the rise is monotone in Σ over
`0 → 0.30`, and that is what makes the crossing fall.*

**Ⓐ⑤ — THE BOUND IS A PROPERTY OF THE SEARCH, NOT OF THE MODEL.** It is applied in this revision's
own runner, as a wrapper on the `χ²` the profiler sees, and `model3.py` is NOT edited: ① measures,
it does not adopt. ⇒ *Gated: the instrument's bytes are unchanged by ①, and with the wrapper's bound
set to infinity the runner reproduces `r8002`'s eleven CMB-half totals bit for bit.*

Both halves and the full profile are read under each of the three bounds, with `Σ_min`, the
crossing, and the per-node `χ²` rise against `r8002`'s.

## ② — THE MINIMAL REMEDY, 16 SOLVES. THE COST IS MEASURED HERE, NOT QUOTED

The eight directions re-solved at `Σ = 0.30` for each of the two `lcdm` grids (polarisation and
lensing), `g` and `h` linear in `Σ` between `0` and `0.30`, anything above `0.45` reported as
EXTRAPOLATED.

⚠ **THE ORDER ASKS FOR THE WALL TIME OF ONE INSTRUMENT SOLVE BEFORE ② STARTS, AND THIS CONTAINER IS
NOT THE ONE `r7884` MEASURED ON.** `r7884`'s `COST.md` records `3945`–`3956` s per polarisation point
and `> 1h38m` for a lensing point, four at a time, on a machine this session does not have. ⇒ *So the
first of the sixteen is TIMED ON THIS MACHINE and the figure reported is that measurement, with
`r7884`'s beside it as the prior. The solve is idempotent and is kept, so the timing costs nothing
extra.*

⛔ **AND THE RISK IS REGISTERED: a leg is not checkpointed.** `r7884` lost a whole batch to a kill
with no `rc` and no error. If the sixteen do not fit, the item SPLITS at the polarisation eight and
says so, rather than reporting a partial remedy as the remedy.

## ③ — CONDITIONAL, AND NOT STARTED WITHOUT AN ORDER

Only if ② leaves the CMB half more than about `10` per cent above `46.55` meV. The candidate named
in advance, so it cannot be invented afterwards: **the cell size in `x` rather than in `Σ`** — the
mixed partials, which the hull's own geometry above says are the part no `Σ`-refinement reaches.
The full remedy (80 solves) is NOT started here.

## WHAT WOULD MAKE THIS REVISION WRONG

- ①'s wrapper not reproducing `r8002` bit for bit with the bound off ⇒ the bound is not the only
  change and nothing measured under it is attributable.
- Ⓐ① moving the crossing by more than `1` meV ⇒ the basin, not the bound.
- ② making the CMB half WORSE than `258.303` ⇒ the re-solved directions are not the remedy and the
  carried response was not the whole of it.
