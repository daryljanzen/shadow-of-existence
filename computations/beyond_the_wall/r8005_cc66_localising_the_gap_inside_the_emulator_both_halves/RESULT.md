# r8005 (cc66) — THE GAP IS THE RESPONSE CARRIED FROM Σ = 0, ON BOTH HALVES, AND THE BANK IS SOUND

Order `r8005` (69) item **(60)**. Registered at `2488f2a0e` — `PREDICTION.md` alone, pushed before a
line of the computation existed. `(55)` ② stays stood by on 69's own instruction.

Four runners, none of which changes a line of 60's modules. `r8002`'s own `_leg.py` assembled the
leg, so the emulator read here is the one `202.047` meV came from — confirmed by reproducing
`r8002`'s eleven CMB-half deltas **bit-exactly**, worst miss `0.000e+00`. Every live solve is guarded
against being a second spelling of `profile_likeforlike.score`'s build: each node calls `PL.score`
too and records the relative miss. It is `0.000e+00` at every node of every part.

## ⓪ — THE TWO MASKS ARE REAL AND THEY COST `5.1` meV, NOT A FACTOR OF SIX

Both sides call the same `score_ttteee.chi2_of` over the same data, covariance, blocks, `τ` prior
and five free parameters. They do not score the same bins: the reference covers `613`, the banked
ladder `555`, and `fisher_for(keep)` re-inverts the covariance on what is kept, so the `58` bins
outside the ladder are marginalised rather than dropped. ⇒ **So the `(59)` comparison was not on one
likelihood.** This pass re-scored the reference's own live spectra, at its own CMB-half profile
points, through the instrument's ladder and re-read the crossing.

| the reference's CMB half, re-scored | bins | 95 % crossing | Σ_min |
|---|---|---|---|
| its own axis, `lmax` 2600 (reproduces `r7999`'s `41.439087`) | `613` | `41.439095` meV | `0` eV |
| **the instrument's banked ladder, `l = 100 … 1996`** | **`555`** | **`46.552628`** meV | `0` eV |

**(a) HELD** — `46.55` meV is below `100`: the mask is not where the factor of six lives. It moves
the reference's CMB half by `5.1135` meV, which is `2.3579` per cent of the `216.8641` meV
between `41.439` and `258.303`.
**(b) HELD, both clauses** — at `Σ = 0` the two masks' `χ²` are `584.6308` and `541.2515`, apart by
`43.3793`; the fitted amplitude moves `0.994287 → 0.994203`, by `0.0085` per cent, far inside `1`.

## ① — THE EMULATED `χ²` SITS BELOW THE LIVE `χ²` AT EVERY ONE OF THE ELEVEN POINTS

At each node of `r8002`'s `halves/cmb/x_at_node`, the grid offsets were converted through
`Model3.phys` (`refit.STEP` on the `lcdm` centre), CAMB was re-solved live there, and `chi2_of` was
formed on both masks.

| Σ (eV) | emulated | live, `555` | live, `613` | shortfall `live − emulated` |
|---|---|---|---|---|
| `0.00` | `540.4924` | `540.8319` | `583.7793` | `+0.3396` |
| `0.03` | `539.9299` | `545.0309` | `588.2379` | `+5.1010` |
| `0.06` | `539.0666` | `545.6379` | `589.2517` | `+6.5713` |
| `0.10` | `538.4929` | `545.7809` | `589.9317` | `+7.2880` |
| `0.15` | `538.5484` | `551.3928` | `596.4194` | `+12.8444` |
| `0.20` | `539.3814` | `558.3951` | `604.4240` | `+19.0137` |
| `0.25` | `541.0800` | `566.2780` | `613.4477` | `+25.1980` |
| **`0.30`** | `543.6640` | `575.0405` | `623.5001` | **`+31.3765`** |
| `0.40` | `538.9707` | `565.8878` | `613.2830` | `+26.9171` |
| `0.50` | `543.9250` | `583.0900` | `632.8823` | `+39.1650` |
| `0.60` | `552.7690` | `605.1110` | `657.9083` | `+52.3419` |

**(c) HELD** — at `Σ = 0` the miss is `0.3396`, inside `1.0`. The emulator is built at that point and
it is right there.
**(d) HELD, at `11.578` times its bar** — the shortfall at `Σ = 0.30` is `+31.3765` against `2.71`, and
it is positive at every node, so the emulator is OPTIMISTIC, not pessimistic. The order's
"manufacturing compensation" is now a number.
**(e) HELD** — the live `555` `χ²` rises monotonically across `0.0 → 0.3`: `540.83, 545.03, 545.64,
545.78, 551.39, 558.40, 566.28, 575.04`, with no fall at all, let alone one above `0.05`.

⛭ **AND THE EMULATED PROFILE HAS THE WRONG SIGN OVER THE FIRST FIVE NODES.** Where the live `χ²`
climbs `34.209` from `0.0` to `0.3`, the emulated one climbs `3.172` — a tenth — and over
`0.0 → 0.15` it does not climb at all: it FALLS by `1.944`, which is why `r8002`'s CMB half puts its
minimum at `Σ = 0.15` and reads `258.303` meV.

**The same eleven points, re-read live, do not support a loose limit.**

| the CMB half at the emulator's own points | 95 % crossing | Σ_min |
|---|---|---|
| emulated (reproduces `r8002` bit-exactly) | `258.303` meV | `0.15` eV |
| live `555`, the instrument's own BAO ruler | **`19.654`** meV | `0` eV |
| live `555`, CAMB's `r_drag` | `26.593` meV | `0` eV |
| live `613`, CAMB's `r_drag` | `24.511` meV | `0` eV |

⛔ *Read as a bound these three are LOWER bounds and nothing more:* the emulator's points are not the
live minimum at each Σ, so the live `χ²` there is an upper bound on the live profile's and its
crossing is a lower bound on the live profile's crossing. `41.439 ≥ 26.593` is consistent, and
closing that interval is exactly what ①'s second part is for.

## ② — THE NINE BANDPOWERS DEPART BY A FEW PER CENT, GROWING WITH Σ, AND THAT IS ENOUGH

⛔ **THE LIMIT OF RECORD RUNS `_mod()` AND A RUN THAT FORGETS IT MEASURES A FACTOR OF TWO THAT IS NOT
THERE.** `limits_nuhier.py:406-410` halves `amp_cmb`, and `pp_model` calls `self.amp_cmb`, so the
halving reaches the bandpowers. A first run here omitted it, measured `pp_model ≈ 2 ×` the data and a
`χ²` of `1608.5` against `1614.2` for a prediction of zero — the mirror image of a vacuous fit, with
the same residual magnitude and so the same `χ²`. **That was this seat's omission, not a defect in
60's instrument**, it was caught by checking the reading against `r8002`'s own recorded lens-half
totals of `≈ 17.7`, and the halving is now asserted linear in `pp_model` at every node
(`0.000e+00`). Everything below is the halved path, which is the path `202.047` was read from; the
raw numbers are carried in `lens_half.json` as a labelled control.

Bars are adjudicated on the CMB half's eleven points, because ② says "at the same points" and the
points ① names are `halves/cmb/x_at_node`. The lensing half's own points and the full calibrated
profile's are reported beside them and never swapped in.

| Σ (eV) | `pp_model / CAMB`, mean | worst window | `χ²` lens, emulated | `χ²` lens, live |
|---|---|---|---|---|
| `0.00` | `1.0008` | `3.22 %` | `8.4213` | `8.9182` |
| `0.06` | `1.0115` | `3.74 %` | `7.8767` | `9.2934` |
| `0.15` | `1.0215` | `4.85 %` | `9.7346` | `14.8836` |
| **`0.30`** | **`1.0448`** | `6.88 %` | `20.3618` | `36.9089` |
| `0.60` | `1.0541` | `7.82 %` | `47.4632` | `75.2488` |

**(i) HELD** — at `Σ = 0` the ratio is `1.0008`, `0.08` per cent from one. The normalisation is
right where the response is expanded about.
**(h) HELD** — the departure is monotone over `0.0 → 0.3`: `1.0008, 1.0065, 1.0115, 1.0137, 1.0215,
1.0294, 1.0372, 1.0448`, with no reversal at all.
**(g) REFUTED** — the departure stays INSIDE `10` per cent at every `Σ ≥ 0.3`: `4.48` per cent on the
mean at `0.30` and `6.88` per cent in the worst window, `5.41` per cent at `0.60`. ⇒ *The bandpowers
are not grossly mis-sized, and the refutation is the useful half: a few per cent is enough. The
lensing half's Σ-response from `0.0` to `0.3` is `+27.9907` live and `+11.9405` emulated, so the
emulator carries `42.66` per cent of it and loses `16.0502`.*

**On the lensing half's own profile points the same ratio runs `0.9136 → 1.5290`** and the `χ²` is
flat to `0.5624` across the whole sweep where the live one ranges `193.0971` — a factor of `343.35`.
That is `r8002`'s flat lensing half explained: its profiler walks to a point whose bandpowers are `8.6` per
cent LOW at `Σ = 0` and `52.9` per cent HIGH at `0.6`, and `pp_model` follows the CMB fit's own
amplitude there instead of the sum.

## ⛭ THE ONE CAUSE, SEPARATED — AND IT IS NOT THE BANK

Both halves are a banked interpolation in Σ times a response measured at `Σ = 0` and carried. At
`x4 = 0`, the arm's own centre, the response factor is exactly `1` by construction, so one extra
solve per node separates them.

| at the arm's centre | over `Σ = 0 → 0.6` |
|---|---|
| `φφ` bandpowers, emulated / live | `1.0034 → 0.9935` — inside `0.7` per cent throughout |
| worst `φφ` window | `3.57 % → 2.16 %`, FALLING with Σ |
| CMB `555` `χ²`, live | `546.26 → 1485.99`, a rise of `939.73` |
| CMB `555` `χ²`, emulated − live | `−5.97 … +3.14`, never outside `±7.97` |

**The banked sum interpolation reproduces a `940`-unit rise to within `8`, and the `φφ` grid to
better than one per cent, with no feature whatever at banked versus between-node sums** (`0.03`, a
between-node sum, sits at `1.0061`; `0.06`, a banked one, at `1.0062`; `0.30`, banked, at exactly
`1.0000`). The spline and the base are innocent.

What is left is the carried response, and it is nearly all of the gap:

| Σ (eV) | CMB shortfall at the centre | CMB shortfall at the profile's point | the response's share |
|---|---|---|---|
| `0.00` | `−5.9657` | `+0.3396` | `6.3053` |
| `0.15` | `+1.7289` | `+12.8444` | `11.1155` |
| **`0.30`** | `+5.5366` | `+31.3765` | **`25.8399` = `82.35 %`** |
| `0.60` | `+3.1361` | `+52.3419` | **`49.2058` = `94.01 %`** |

And the mechanism is in one number: **the profiler walks to `|x4| = 1.47` at `Σ = 0.30`** — outside
the unit cell the `±` direction solves measure `g` and `h` on, in four directions at once — from
`0.68` at `Σ = 0`. The response is a second-order expansion applied where its own second order is no
longer small, and it is applied with derivatives taken at a sum it is no longer at.

| Σ (eV) | `0.00` | `0.10` | `0.20` | `0.30` | `0.40` | `0.60` |
|---|---|---|---|---|---|---|
| `\|x4\|` | `0.6804` | `0.8866` | `1.1649` | `1.4665` | `0.9504` | `1.4586` |

The `0.40` row is the registered basin jump (`x4[0]` flips `+0.3997 → −0.4781`), which is why `(e)`
excluded it rather than straddling it.

## ① SECOND PART — THE REFERENCE'S OWN LIVE PROFILER, RESTARTED FROM THE EMULATOR'S POINTS

All eleven nodes landed. Nelder-Mead on `profile_likeforlike.score`'s CMB half with `r7999`'s own
`xatol`, `fatol` and `maxfev` and nothing changed but the start.

| Σ | re-profiled | `r7999` warm | apart | `nfev` |
|---|---|---|---|---|
| 0.00 | 595.887018 | 595.884110 | `+2.9078e-03` | 276 |
| 0.03 | 597.684678 | 597.684683 | `-4.8335e-06` | 262 |
| 0.06 | 600.134677 | — | — | 262 |
| 0.10 | 602.905399 | 602.905106 | `+2.9339e-04` | 170 |
| 0.15 | 608.244746 | 608.243681 | `+1.0653e-03` | 180 |
| **0.20** | **614.635966** | **614.626273** | **`+9.6929e-03`** | 251 |
| 0.25 | 621.946498 | — | — | 201 |
| 0.30 | 630.054858 | — | — | 231 |
| 0.40 | 648.687925 | — | — | 214 |
| 0.50 | 670.351404 | — | — | 218 |
| 0.60 | 694.412006 | — | — | 255 |

⛔ ** BAR (f) IS FAILED. **  Four of the five common nodes hold; Σ = 0.20 misses by `+9.6929e-03`
against a `5e-03` bar, and no node ran out of evaluations. The bar is adjudicated against its own
words and this seat does not soften it after the fact.

⛭ **BUT THE BAR'S OWN READING OF ITS FAILURE IS ALSO REFUTED.** `(f)` registered what a high miss
would mean — *"the emulator's points are outside the reference's basin"* — and that is **not** what
is there. `_tighten.py` re-ran Σ = 0.20 on the same likelihood at `fatol` `5e-04`, ten times finer,
from two starts:

| start | total | against `r7999` |
|---|---|---|
| the emulator's point again | 614.635966 | `+9.6929e-03` |
| where the coarse run stopped | **614.625280** | **`-9.9316e-04`** |

Two things follow, and the first is the one this seat guessed wrong. **A finer tolerance alone
changes nothing**: from the emulator's point the tightened run returns `614.635966`, identical to
the coarse run in every printed digit. So the cause is not a loose stopping rule but **a collapsed
simplex at that start**, which a smaller `fatol` cannot cure and one restart does. And the restart
descends *below* `r7999`, so by `(f)`'s own second clause — *"lower means `r7999`'s warm path was
stuck"* — the reference's own warm-started profile is itself about `1e-03` above the better minimum
at that node.

⇒ The emulator's point at Σ = 0.20 **is** inside the reference's basin. What failed is the
registered protocol: a single pass with no restart, adjudicated at a threshold equal to the
minimiser's own `fatol`, which cannot separate a surface difference from its own convergence. The
monotonicity of all eleven totals and the unremarkable `nfev` of 251 (range 170–276) point the same
way: a search in a different basin would be expected to break the monotone run or exhaust `maxfev`,
and it does neither.

⚠ `_tighten.py` is **not** bar `(f)` and cannot adjudicate it — `_reprofile.py`'s docstring is right
that a different tolerance is a different profile. Whether `(f)` should be re-registered at a
threshold wider than the two runs' combined `fatol`, and with a restart in the protocol, is `69`'s
ruling and not this seat's. It is asked in `FOR_66.md`, not decided here.

## ③ — THE REMEDY, PROPOSED WITH ITS COST, AND NOT BUILT

69 ruled that 60 builds it. The bank holds, per arm, **eight direction points** (`H0±, OM±, WB±,
NS±`) all at `Σ = 0`, and **eight sum points** (`−0.12, −0.06, 0, 0.06, 0.15, 0.30, 0.45, 0.60`).
The measurements above say the sums are enough and the directions are not.

* **The full remedy — `g` and `h` at every banked sum.** Re-solve the eight directions at each of the
  five positive sums beyond zero and spline the response in Σ as the base already is: `8 × 5 = 40`
  instrument solves per arm, **`80` for both arms**. It removes the carried-response error by
  construction at every banked sum and leaves only the same interpolation already measured sound to
  one per cent.
* **The minimal remedy — one extra sum, recommended.** Re-solve the eight directions at `Σ = 0.30`
  alone and make `g` and `h` linear in Σ between the two measurements: `8` solves per arm, **`16`
  for both arms**. The departure is monotone in Σ on both halves and measured at every node, so a
  linear response is exact at `0` and at `0.30` — the node the `2.71` bar is read near — and
  interpolated between, and the `0.45`/`0.60` nodes are extrapolated and must be reported as such.
* **The free control, which is a test and not a remedy.** Restrict the profiler's box so `|x4|` never
  leaves the cell the response was measured in. `0` solves. It costs limit quality, not CPU, and it
  would say how much of the `202.047` survives when the expansion is only used where it is valid.

⛔ *What none of these buys: the `555`-bin mask. ⓪ measured that at `5.1` meV and it is a separate
repair, needing the ladder extended to `l = 30` and `l = 2508` — which is a re-bank of every sum and
every direction, not a response fix.*

## WHAT THIS PASS DID NOT DO

Not one line of 60's modules changed, nothing was re-banked, no row was minted in
`bank/PHIPHI_UNITS.tsv`, and the remedy is proposed with a cost and not built. The CAMB leg lives
under a gitignored `_legs/` and regenerates from `r8002`'s own `_leg.py`.
