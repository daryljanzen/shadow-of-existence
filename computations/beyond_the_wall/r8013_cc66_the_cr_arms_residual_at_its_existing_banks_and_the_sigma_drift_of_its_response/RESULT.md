# `r8013` (63) — THE CR ARM'S RESIDUAL IS FOUR TIMES ΛCDM's AND STILL NINETEEN TIMES FLATTER THAN ITS OWN SPECTRUM, SO THE DIRECTIONS ARE THE CHEAP AXIS AND Σ IS THE DEAR ONE — THE OPPOSITE DIAGNOSIS FROM `lcdm`

Order `r8013` (69) ①–③. Registered at `PREDICTION.md` (commit `b74a5ec06`) before a line of the
computation existed. **Six of this seat's own ten bars are REFUTED**, and the refutations are the
result: δ_cr is both smaller and flatter than registered.

---

## ① δ_cr AT THE FOURTEEN BANKED POINTS CAMB CAN BE SOLVED AT

δ_b ≡ `A_cr · m_cr,b − A_camb · m_camb,b` on the 555 kept bins, each side on the data's own scale by
`score_ttteee`'s single closed-form amplitude; the lensing half absolute by `model6`'s conversion and
**halved exactly as `limits_nuhier._mod()` halves it for the limit of record**. `cr`'s centre is
`refit.CENTRE` and its `amp_prim` is `9.764232106803493e-10`.

**`Sm06` and `Sm12` are excluded**, and the reason is stated rather than the count quietly reduced:
they are negative sums, and CAMB 2.0.4 has no negative neutrino mass. Fourteen points remain — six
`Σ` nodes and the eight directions at `Σ = 0`.

| | at the `cr` centre | worst of the 14 | smallest of the 14 | `lcdm` at its centre | `lcdm`'s worst of 22 |
|---|---|---|---|---|---|
| `max_b \|δ_b\|/σ_b` | **0.8471** | 0.9855 (`H0p`) | 0.7959 (`WBm`) | 0.1993 | 0.4585 |
| `χ²(δ)`, 555 bins, no refit | **53.496** | 68.430 (`H0p`) | — | 1.912 | 9.871 |
| lensing, worst bandpower σ | **0.3336** | 1.2071 (`NSm`) | — | 0.5750 | 1.6517 |

**The arm is distinguishable from CAMB-ΛCDM and not dramatically so.** 53.5 units of χ² on 555 bins
is a real separation — 28 times `lcdm`'s — but it is four fifths of one data sigma in the worst bin,
where bar (a) registered more than two and bar (b) more than a hundred. **Every one of the fourteen
is further from CAMB than `lcdm`'s worst of twenty-two** (bar (c), HELD): the separation is uniform
across the stencil rather than concentrated at any node or direction.

⛭ **The lensing half is CLOSER to CAMB-ΛCDM than the polarisation half is** — 0.3336 bandpower sigma
at the centre against `lcdm`'s own 0.5750. This seat did not expect it and does not explain it here.

**The order's ratio reading, reported and not set aside.** At the centre the per-bin ratio
`A_cr m_cr,b / A_camb m_camb,b` runs `0.697374 … 1.404166` with median `0.996706` over the 524 bins
whose CAMB value exceeds its own data sigma; **31 bins are within one sigma of zero and are counted
rather than averaged in**, which is the same structural objection `(62)` ⒤ raised against a
multiplicative series. Worst departure from unity over the fourteen: `0.5374`.

### ①ᵇ FLATNESS — THE MEASUREMENT THAT DECIDES WHETHER THE CONSTRUCTION IS WORTH BUILDING HERE

The move of a quantity across direction `k` is `max_b |q(k+) − q(k−)|/σ_b`; the factor is the `cr`
spectrum's move divided by δ_cr's. `r8011/_bars.py`'s definition verbatim, so the two arms compare.

| | δ_cr moves | the `cr` spectrum moves | factor | `lcdm`'s factor |
|---|---|---|---|---|
| `H0` | 0.5696 | 11.6116 | **20.39** | 59.9 |
| `Om` | 0.3137 | 5.8479 | **18.64** | 55.7 |
| `ωb` | 0.1321 | 3.9666 | **30.04** | 65.2 |
| `n_s` | 0.0265 | 1.9224 | **72.67** | 327.7 |
| `Σ`, 0 → 0.30 | 0.0582 | 2.4996 | **42.95** | 58.7 |

**This is the finding.** `(62)` ④ said δ's flatness could not be inherited on `cr`, and that is
right — the factors fall by 2.9 to 4.5. But they do not fall to the order of unity this seat
registered in bars (e), (f) and (g): **δ_cr carries at most 5.4 per cent of any one direction's
response.** The arm's departure from ΛCDM is large and *nearly constant across the stencil*, which is
the ideal shape for a bank to carry. The direction stencil carries δ_cr an order of magnitude more
easily than it carries the spectrum, on the arm of record as on the control.

---

## ② THE Σ-DRIFT OF δ_cr's RESPONSE — **NOT MEASURED**, AND NOT INFERRED

60's `cr` directions at `Σ = 0.30` are ordered at `r8014`, about nine hours of instrument time, and
no such bank exists in the tree (checked by name and by glob under
`computations/beyond_the_wall/bank/`). Bars (h) and (i) are recorded **NOT MEASURED**. `_dcr.py`
reads any such bank by name, so ② costs eight CAMB solves here — about eleven seconds — and no
further work when it lands.

### ②ᵇ WHAT CAN BE READ TODAY: THE Σ AXIS ALONE, OUT OF SAMPLE

⛭ **An unregistered diagnostic. No bar rests on it, and it is not ②.** Six `cr` sum nodes are
banked, so each can be held out of its own spline and predicted from the other five. **The held-out
node is not in the fitting set** — the property `(62)`'s ② could not have.

| held out | kind | δ misses | `χ²` | bp σ | the spectrum misses | factor |
|---|---|---|---|---|---|---|
| `S000` | extrapolation | 0.2417 | 3.406 | 0.1456 | 0.1197 | 0.50× |
| `S006` | interpolation | 0.0967 | 0.545 | 0.0582 | 0.0479 | 0.50× |
| `S015` | interpolation | 0.1079 | 0.679 | 0.0650 | 0.0534 | 0.50× |
| `S030` | interpolation | 0.0620 | 0.234 | 0.0426 | 0.0075 | 0.12× |
| `S045` | interpolation | 0.1085 | 0.716 | 0.0745 | 0.0132 | 0.12× |
| `S060` | extrapolation | 0.4688 | 13.355 | 0.3220 | 0.0571 | 0.12× |

Read against ⓪ᵇ's own thresholds the `Σ` axis alone is **REJECT over all six** and **NEITHER over
the four interior nodes**, whose worst is `0.1085 σ` and `0.716` of χ² — just outside the `0.10`
accept bar and far inside the `0.30` reject bar.

⛭ **Holding out an endpoint is extrapolation, not interpolation**, and the two are not the same
test; they are separated above rather than averaged together.

**And the factor is BELOW ONE.** On the `Σ` axis δ_cr is two to eight times *harder* to interpolate
than the full `cr` spectrum. That is not a contradiction of ①ᵇ: δ_cr is flat in the *parameters* and
small in `Σ`, but its `Σ`-dependence is a comparable fraction of its own small size, while the
spectrum's `Σ`-dependence is large and smooth. **On `cr` the weak axis is `Σ`. On `lcdm` it was the
directions' drift. That is the opposite diagnosis, and it is what ③ turns on.**

---

## ③ THE RECOMMENDATION, WITH COSTS

**Build the absolute residual with a `Σ`-dependent response** — the first of the three constructions
69 names. ① says the direction stencil is the cheap axis on `cr` (19 to 73 times flatter than the
spectrum), so 60's cross terms and second shell buy the least where they cost the most. ②ᵇ says the
`Σ` axis is the dear one, so that is where the nodes should go.

**It needs a validation set independent of its fitting set, and here is which sum and how many
solves.** A response fitted on 60's `r8014` `Σ = 0.30` points is exact there by construction — the
same circularity `(62)` raised and 69 accepted. Breaking it needs **the eight `cr` directions at a
second nonzero sum, `Σ = 0.15`**: one set becomes the fitting set and the other the validation set,
either way round. That is **16 instrument solves on 60's machine** (eight cosmologies, two arms) and
**8 CAMB solves here**, about eleven seconds. For the `Σ` axis itself, **two further `cr` sum nodes
between 0.30 and 0.60** — where the held-out error is worst, `0.4688 σ` extrapolating to `0.60`
against `0.0620` interpolating to `0.30` — at **4 further instrument solves**.

**No limit is read in this order and no meV figure is claimed anywhere in this revision**, as 69
states explicitly.

---

## THE TEN BARS

**2 HELD, 6 REFUTED, 2 NOT MEASURED.** (c) and (j) held; (a), (b), (d), (e), (f) and (g) are refuted
— every one of them this seat's own expectation that δ_cr would be large and rough. (h) and (i) wait
on `r8014`. Adjudicated in `bars_cr.json` as registered, not re-worded.
