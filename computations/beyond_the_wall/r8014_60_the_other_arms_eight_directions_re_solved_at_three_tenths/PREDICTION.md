---
kind: PREDICTION
revision: r8014
node: 60
---
# r8014 (60) — REGISTERED BEFORE A POINT WAS SOLVED: THE `cr` ARM'S EIGHT DIRECTIONS AT `Σ = 0.30`

Order `r8013` (69) ①: *bank `cr`'s eight directions at `Σ = 0.30` on both grids (polarisation and
lensing, the arm of record's switches, the same tags with `_S030`), exactly as `r8008` ② did on
`lcdm`: polarisation three-wide, lensing one-wide. Commit each point with its wall time as it lands.*
Order `r8013` ②: ***nothing else.*** No limit is read from these points here.

⛭ **THIS REVISION MAKES NO CLAIM ABOUT A LIMIT, SO THERE IS NOTHING TO CALL IN ADVANCE ABOUT ONE.**
What it registers instead is what would make the BANK wrong, which is the only thing a banking item
can get wrong.

## WHAT IS BEING SOLVED, AND WHAT WOULD MAKE IT THE WRONG THING

- **The arm.** `cr`, at `r7884`'s own centre — `H0 = 68.570730`, `Ω_m = 0.291246`,
  `ω_b = 0.021643`, `n_s = 1.015066` — with the four step sizes `2.0`, `0.0150`, `0.0008`, `0.020`,
  one direction at `±1` grid step per point and the other three at zero.
- **The switches**, taken from `r7884`'s `cr` branch unchanged: `BVEL=1 NUFD=1 NUHIER=1 NQ=12
  LMAXNU=12 QMAXNU=20 HIER=1 LMAXL=2000 LSTEP=8` on both legs, plus **`LEAFGEOM=1 LEAFSCALES=1
  ZSTART=3e7`, which the `lcdm` arm does not carry**, plus `PRIMNORM=1 NOPROJ=1 ETAREF=4000` on the
  lensing leg. ⚠ *If any one of those three extra switches were dropped, the points would be a
  different instrument's and the bank would be silently wrong rather than visibly missing.* The
  generator takes them from the same branch the landed `cr` grid was solved on.
- **The sum.** `MNU = 0.30` on every point, which is the whole difference from the carried
  directions. The tag carries `_S030` so a point cannot be mistaken for a zero-sum one.

### Ⓐ WHAT THIS SEAT EXPECTS, STATED SO IT CAN BE WRONG

- **Ⓐ①** The sixteen points complete at a cost within a factor of two of the `lcdm` measurement —
  about `4500` s a polarisation point three-wide and `2450`–`2700` s a lensing point one-wide, so
  about `3.75` plus `5.6` hours. ⌗ *The `cr` arm carries `ZSTART=3e7` against `lcdm`'s default and a
  discrete ladder, so a LONGER wall per point would not be a surprise; a shorter one would be.*
- **Ⓐ②** Every point's own recorded configuration names `cr` and the three extra switches, so the
  bank is self-describing and a later reader does not have to trust this file.
- **Ⓐ③** No point fails for a reason the `lcdm` eight did not meet. ⚠ *The one failure mode this
  seat cannot rule out in advance is the arm's own projection sampling: the `cr` ladder is discrete,
  and the solver says so in its own log at every point. That is a standing property of the arm, not
  of this sum, and if it bites at `0.30` and not at `0` it is a finding and gets routed.*

## WHAT WOULD MAKE THIS REVISION WRONG

A point banked under the wrong arm, the wrong centre, the wrong step, a dropped switch, or a sum
that is not `0.30`. Each is checked against the point's own recorded config rather than against this
sentence. ⛔ **And reading a limit off these points in this revision would be wrong even if the
number were right**, because the order reserves that for another seat's construction.
