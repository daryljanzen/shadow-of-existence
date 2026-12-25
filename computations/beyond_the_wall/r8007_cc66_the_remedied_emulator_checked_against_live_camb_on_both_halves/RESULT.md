---
kind: RESULT
revision: r8007
node: cc66
---
# r8007 (cc66) — THE REMEDY IS INERT WHERE IT WAS BUILT AND THE UNBOUNDED PROFILER SPENDS IT BY WALKING FURTHER OUT: AT ITS OWN `Σ = 0.30` NODE THE SHORTFALL RISES `31.3765 → 37.0852` WHILE `Σ|v_k|` GOES `2.80 → 3.08`. BOUNDED TO THE HULL IT FALLS TO `13.1945` AND EVERY MONOTONICITY BAR HOLDS

Order `r8007` (69) item **(61)**, triggered by 60's `r8008` ② landing, re-stated by `r8009`
(*"on both the unbounded and the hull-bounded profile points"*) and by `r8011` (*"your (61) runs as
registered"*). `PREDICTION.md` was committed **ALONE** at `2754b80e3` and pushed before a line of
this computation existed and **before 60 had landed anything of `r8008`**. The nine bars (a)–(i)
are adjudicated below against their own words. **Not one is re-worded, widened or re-set after its
result was seen.** `(55)` ② stays stood by.

## ⓪ — WHAT MAKES THESE NUMBERS THE REMEDY'S AND NOT A SECOND SPELLING OF IT

`_r61.py` imports 60's own `_box.py` and `_remedy.py` and calls `_remedy.remedy()` on a
`limits_nuhier._mod()`-wrapped `Model6`, so the emulator read here **is** the one 60 read
`244.1013` and `129.7156` from. Five gates, all passing:

| gate | what it asserts | measured |
|---|---|---|
| Ⓖ① | the remedy is identically inert at `Σ = 0` (60's own `Ⓡᵃ`) | `540.4924434638` both sides |
| Ⓖ② | and at the arm's centre at **every one of the eleven sums, on both halves** | `0.000e+00` |
| Ⓖ③ | and the remedied centre reproduces `r8005`'s own banked `centre_emulated` | `0.000e+00` |
| Ⓖ④ | the emulated totals reproduce 60's own `remedy.json` **and** `box.json` at every node of every column | `0.000e+00` over **66** nodes |
| Ⓖ⑤ | every live solve reproduces `profile_likeforlike.score`'s own build on the full axis | `0.000e+00` |

⌗ **Ⓖ④ named a real thing before it passed.** 60's recorded `totals` are what the PROFILER saw,
which on a bounded column is the half's score **plus** `_box.PENALTY · violation²`. The hull's
optimum sits ON the boundary, so `Σ|v_k|` lands at `1` only to the simplex's own tolerance —
`1 + 2.857e-05` at the worst node — and `1e6 · (2.86e-05)²` is the `7.5e-04` a comparison that drops
the penalty misses by. *Reported rather than absorbed into a looser bar: the penalty is part of the
number 60 recorded.*

**66 live CAMB solves**, four column sets × two halves' own points × eleven sums: 60's remedied
profile unbounded and hull-bounded (②), and 60's **unremedied** hull-bounded profile (①), which is
the column bar (i) names.

## ① — THE CMB HALF: THE SHORTFALL AT EACH COLUMN'S OWN PROFILE POINTS

`shortfall = live(555) − emulated`, on the instrument's own banked ladder.

| `Σ` (eV) | `r8005` baseline (none) | ① box, hull | ② remedy, none | ② remedy, hull |
|---|---|---|---|---|
| `0.00` | `0.3396` | `0.3095` | `0.3396` | `0.3095` |
| `0.03` | `5.1010` | `4.9876` | `4.9996` | `4.9061` |
| `0.06` | `6.5713` | `5.7096` | `6.5042` | `5.6054` |
| `0.10` | `7.2880` | `4.7448` | `7.2909` | `4.4728` |
| `0.15` | `12.8444` | `6.5306` | `13.3650` | `5.7151` |
| `0.20` | `19.0137` | `7.0667` | `20.6581` | `6.4612` |
| `0.25` | `25.1980` | `11.1984` | `28.5550` | `9.9565` |
| **`0.30`** | **`31.3765`** | **`15.5711`** | **`37.0852`** | **`13.1945`** |
| `0.40` | `26.9171` | `25.5216` | `24.8050` | `21.3469` |
| `0.50` | `39.1650` | `38.9411` | `36.7116` | `30.4392` |
| `0.60` | `52.3419` | `54.8640` | `49.2756` | `41.9377` |

⛭⛭ **THE REMEDY DOES NOT IMPROVE POINTWISE FIDELITY UNBOUNDED — IT MAKES IT WORSE, AND THE REASON IS
IN THE WALK.** At `Σ = 0.30` the unbounded shortfall rises `31.3765 → 37.0852` while the profiler's
offset goes `Σ|v_k| = 2.80 → 3.0791` (`‖v‖₂ = 1.4665 → 1.6060`). *A corrected response is a cheaper
response, and an unbounded profiler spends the correction on distance rather than on fidelity. That
is the same mechanism 60 measured as `4.7218` against `84.1841` meV, read at the points instead of
on the column.*

⛭ **BOUNDED, IT DOES IMPROVE IT, AT EVERY NODE.** `15.5711 → 13.1945` at `0.30`, and the hull's own
walk never leaves the solved cell: `‖v‖₂` stays in `[0.5838, 0.6827]` at every node while `Σ|v_k|`
rests on `1`.

### THE EXCURSION, WHICH IS THE MECHANISM

| `Σ` | `0.00` | `0.10` | `0.20` | `0.30` | `0.40` | `0.60` |
|---|---|---|---|---|---|---|
| `Σ\|v_k\|`, ② none | `1.0154` | `1.5895` | `2.3148` | **`3.0791`** | `2.0308` | `2.9189` |
| `‖v‖₂`, ② none | `0.6804` | `0.8919` | `1.2199` | `1.6060` | `1.0462` | `1.4839` |
| `Σ\|v_k\|`, ② hull | `1.0000` | `1.0000` | `0.9302` | `1.0000` | `1.0000` | `1.0000` |
| `‖v‖₂`, ② hull | `0.6745` | `0.6226` | `0.5988` | `0.6115` | `0.5843` | `0.6286` |

## ② — THE LENSING HALF, AT THE CMB HALF'S OWN POINTS (THE SET THE BARS ARE READ ON)

| `Σ` | ② none: emulated | live | `pp/CAMB` | ② hull: emulated | live | `pp/CAMB` |
|---|---|---|---|---|---|---|
| `0.00` | `8.4213` | `8.9182` | `1.0008` | `8.4342` | `8.9248` | `1.0009` |
| `0.15` | `9.8116` | `14.9655` | `1.0212` | `10.1059` | `12.8234` | `1.0063` |
| **`0.30`** | `20.9931` | `38.0011` | `1.0452` | `17.6113` | `20.5307` | `1.0028` |
| `0.60` | `44.8304` | `68.4504` | `1.0464` | `70.6181` | `75.9818` | `1.0045` |

⛭ **INSIDE THE CELL THE NINE BANDPOWERS ARE RIGHT TO BETTER THAN ONE PER CENT AT EVERY NODE** — the
hull column's mean ratio stays in `[1.0009, 1.0065]` and its worst window in `[2.79, 3.56]` per cent
with no growth in `Σ` at all, against `1.0464` and `7.15` per cent unbounded at `Σ = 0.60`. *So `r8005`'s "a few per cent is enough" is now
split: the few per cent is the excursion, not the bank and not the sum.*

⚠ **And the remedy itself buys this half almost nothing.** Its `0 → 0.3` emulated `Σ`-response goes
`11.8077 → 12.5718` unbounded (`+0.7641`) and `8.9835 → 9.1772` on the hull (`+0.1937`), against
live's `29.0829` and `11.6059`. *`model6.pp_shape` forms `pp_g`/`pp_h` once at `Σ = 0`, so the
remedy is the first thing to give that half any `Σ`-dependence at all, and what it gives is small.*

**On the lensing half's OWN points, reported beside and never swapped in**, the unbounded profiler
walks to `Σ|v_k| = 19.21 … 25.69` — an order of magnitude outside the cell — with `pp/CAMB` running
`0.9136 → 1.5795` and its emulated `χ²` FALLING `7.1624 → 4.6696` where the live one climbs
`20.2640 → 232.3585`. Bounded to the hull the same half reads `7.8373 → 18.5710` against
`8.7283 → 28.8606`, with the ratio inside `2.7` per cent throughout.

## ⛭ THE NINE BARS, AS REGISTERED

**Three HELD, five REFUTED, one split.** Where a bar names no column it is adjudicated on BOTH the
columns `r8009` ordered and a split verdict is printed as a split verdict.

- **(a) REFUTED unbounded, HELD on the hull.** `37.0852` against `≤ 15.69` unbounded — and LARGER
  than the `31.3765` it was asked to halve; `13.1945` on the hull. ⇒ *By the bar's own registered
  reading — "it would mean the cell in `x4`, not the carry in `Σ`, is the dominant term, which is
  exactly what 60's ③ is held in reserve for" — the refutation is the useful half and it points at
  ③.*
- **(b) HELD on the unbounded column, which is the column it names.** `0.3395756761905204` against
  the registered `0.3395756761905204`, apart by `0.000e+00`. On the hull the bound binds at `Σ = 0`
  too (`Σ|v_k|` `1.0154 → 1.0000`), so that column stands at a different point and reads `0.3095`;
  that is the bound's doing, and Ⓖ①–Ⓖ③ assert the remedy's inertness directly at `0.000e+00`.
- **(c) REFUTED on both columns.** The carried response is `85.07` per cent of what remains at
  `Σ = 0.30` unbounded (it was `82.35`) and `58.04` per cent on the hull. ⇒ *By the bar's own second
  clause, "still above half would mean the `Σ`-linear interpolation of `g` and `h` is itself the
  carry, one rung up." It is.*
- **(d) REFUTED on both columns.** Shortfall over the live `Σ`-response is NOT larger above `0.45`:
  unbounded the largest ratio at or below `0.30` is `1.4097` against `0.9770` and `0.8737` above;
  on the hull `1.4757` against `0.4316` and `0.3778`. ⌗ **And the bar was posed badly, which is said
  rather than fixed:** the maximum at or below `0.30` is taken where the denominator is smallest
  (`0.03`–`0.10`, live response `4.2`–`5.2`), so the comparison is against a ratio inflated by a
  small divisor. The bar stands as registered and refuted; a later pass that wants this question
  registers it against a fixed node, not a maximum.
- **(e) REFUTED unbounded, HELD on the hull.** The dip at `0.40` SURVIVES unbounded — `37.0852` at
  `0.30`, `24.8050` at `0.40`, a fall of `12.2802`, with the same basin jump beside it
  (`Σ|v_k|` `3.0791 → 2.0308`). On the hull the shortfall is strictly increasing above `0.30`:
  `13.1945, 21.3469, 30.4392, 41.9377`.
- **(f) REFUTED on both columns.** `12.5718` unbounded and `9.1772` on the hull against `≥ 19.59`.
  Against each column's own live response the share recovered is `43.23` per cent unbounded (it was
  `42.66`) and `79.07` per cent on the hull. ⇒ *By the bar's own registered reading, "below it, the
  nine bandpowers' own `4.4821` per cent mean departure is the next thing to read, not the
  response" — and on the hull that departure is `0.28` per cent at `Σ = 0.30`.*
- **(g) HELD, at `0.000e+00`.** The remedied emulator at `x4 = 0` reproduces `r8005`'s banked
  `centre_emulated` at all eleven sums on both halves, so the `939.7295` live rise to the same
  `7.9665` (`0.8477` per cent) carries over unchanged. `g` and `h` multiply `x4`; `pp_shape`'s
  factor is `1` there.
- **(h) HELD, both clauses, on both columns.** `244.1013` meV with `Σ_min` `0.100` and `129.7156`
  with `0.060`, both inside `[46.552628, 258.303]` and both `Σ_min` below `0.150`.
- **(i) the limit clause was recorded REFUTED at `r8009+cc66.1`; the SHORTFALL clause is measured
  here and is REFUTED at one node of eleven.** On ①'s own bounded run the shortfall is smaller than
  the unbounded run's at the same `Σ` at ten nodes and LARGER at `Σ = 0.60` (`54.8640` against
  `52.3419`). Every node is inside the box (`Σ|v_k|` is `1` to `2.9e-05` at ten and `0.8754` at
  `0.20`), so the exception is not a node outside it. ⇒ *The bound is where the expansion in `x` is
  valid and says nothing about the sum: at `Σ = 0.60`, where the correction is held rather than
  continued, the error the bound cannot reach is already the larger one.*

## ⛭ WHAT (61) SAYS, IN ONE PARAGRAPH

The remedy is exact where it was built and cannot move the arm's centre, and 60's two gates and
these five reproduce that to the bit. What it does **not** do is make the emulator more faithful at
the points the limit is read from: unbounded, the corrected response is a cheaper response and the
profiler spends it on distance, so the pointwise shortfall at `Σ = 0.30` gets **worse** by `5.71`
while the limit tightens by `14.20` meV. Bounded to the hull, fidelity improves at every node and
the lensing bandpowers come right to half a per cent — but the carried response is still `58.04`
per cent of what remains at `0.30` and `92.52` per cent at `0.60`, which is bar (c)'s own second
clause: the `Σ`-linear interpolation of `g` and `h` is itself the carry, one rung up. ⇒ **On this
measurement, what is left is the expansion's ORDER and its missing cross terms inside the cell, not
more sums** — 60's ③ⓐ and ③ⓑ, not ③ⓒ, which is the recommendation 60 already attached, now with a
pointwise measurement behind it.

## ⛔ WHAT THIS PASS DID NOT DO

Not one line of 60's modules changed, nothing was re-banked, no grid point and no
`bank/PHIPHI_UNITS.tsv` row was written, and no limit is read from the live `χ²` at these points —
they are not the live minimum at each sum, so a crossing read off them is a LOWER bound, exactly as
`r8005` recorded. `(f)` of `r8005` stays closed on 69's ruling and is not restated, re-run softer or
re-registered. The leg lives under a gitignored `_legs/` and is `r8002`'s own.
