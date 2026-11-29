# r7922 (60) — THE LOCAL RESPONSE ABOVE `0.06` IS **FLAT AND FULL-STRENGTH**, SO THE HALVING IS NOT ABOVE THE LOWEST SUM — IT IS IN THE STRETCH BELOW IT

Order `r7921` (69) item ①. `PREDICTION.md` committed **and pushed** before the first number existed
and before `cc66`'s `㉔ ②` was read. **Outcome `Ⓐ⓵ + Ⓐ⓶`** — both registered expectations HELD, the
**STRONG** one and the WEAK one. One module at **19** gates, **0 failed**.

## ① THE TWO SECANTS, WITHIN THE HIERARCHY RUNG ALONE

| interval (eV) | per-eV secant information | the width it alone would give | against the from-zero number at the upper end |
|---|---|---|---|
| `0.06 → 0.15` | `3830.470143` | `0.01615749` eV | `1.300050` |
| `0.15 → 0.30` | `4027.572725` | `0.01575717` eV | `1.163000` |

**`C₂/C₁ = 1.051456`.** ⇒ *The local response per eV is FLAT above `0.06` to five per cent, while the
from-zero secants at the same endpoints are `2946.402106` and `3463.089266` — lower, and lower
because each averages over a stretch that includes `[0, 0.06]`.*

**And it is one direction growing in length, not a turn.** In the instrument's own metric the two
secants subtend `cos = 0.999203970`, and the from-zero secant at `0.06` against the first of them
`cos = 0.992021385`. ⌗ *That is why the registration's own aligned-secant arithmetic — `3821.1` and
`4021.5`, written down from the published from-zero numbers before anything ran — landed within
`2.460e-03` of the measurement. The alignment was a guess there and is a measurement here.*

## ② ⇒ WHERE THE `0.06` DEFICIT SITS

| Σ (eV) | mine, from zero | CAMB, from zero | mine / CAMB |
|---|---|---|---|
| `0.06` | `1847.255256` | `3454.6` | **`0.534723`** |
| `0.15` | `2946.402106` | `3282.6` | `0.897582` |
| `0.30` | `3463.089266` | `3869.2` | `0.895040` |

**CAMB's from-zero information is nearly flat** — spread `1.178700` across the three sums, and it
even dips at `0.15` — **while mine grows**, spread `1.874722`. *A flat from-zero curve is what an
instrument whose local response does not change with Σ produces, at every sum including the lowest.*

⇒ **MY LOCAL RESPONSE ABOVE `0.06` SITS INSIDE CAMB's OWN BAND** (`3830.5` and `4027.6` against
`3282.6`–`3869.2`), and against CAMB's reading at `0.06` it is **`1.108803`**.

⛔ **So the halving is not a deficit of response. It is localised to `[0, 0.06]`.** *If my first
interval's response ran down to zero the way it runs above `0.06`, I would read slightly ABOVE CAMB
at `0.06` rather than at `0.534723` of it.*

## ⚠ WHAT THIS DOES **NOT** SEPARATE, AND WHY THAT IS ITEM ②

Inside `[0, 0.06]` there are two candidates and neither secant here touches that interval:

1. **the ZERO NODE** — mine is the carried rung, with the Fermi–Dirac integral OFF by the
   instrument's own condition (`r7916`, `r7920`), while CAMB's `Σ = 0` is the massless configuration;
2. **the hierarchy's own low-mass response** being genuinely weaker between `0` and `0.06`.

⇒ *That is exactly item ② of the order, and it is **not begun** — it gets its own registration before
any limit is read.*

## ⛭ THE REGISTRATION NAMED TWO CHANNELS AND MEANT ONE, AND ITS OWN BINDING CONTROL DECIDED

`PREDICTION.md`'s prose says **unlensed** and its formula line wrote `operators_at(Σ)`, which is the
**lensed** construction — the operator's own response to the sum rides in it. `r7910` split those
two, and the published from-zero numbers this had to reproduce were formed through the operators at
**zero**. **Both were measured by one code path:**

| interval (eV) | unlensed (operators held at zero) | operators at the sum |
|---|---|---|
| `0.06 → 0.15` | `3830.470143` | `3003.111337` |
| `0.15 → 0.30` | `4027.572725` | `3182.643550` |

and from zero at `0.06`, `1847.255256` against `1462.140057`. **The gap between the channels is
`2.160e-01`, so they are not the same measurement** and the ambiguity could not be read past.

⇒ **`Ⓑ⓵` is what settled it:** the unlensed column reproduces `r7918`'s three published values at
`0.000e+00` relative difference, so the mask, the Fisher form, the operators and the projection here
**are** that instrument. *The verdict is read on the unlensed column, which is also the channel the
order names.*

## ⛔ AND THE PROJECTION REFERENCE IS **NOT** INERT — BUT IT DOES NOT REACH THE ORDER'S TEST

The hierarchy bank carries **only** the five nonzero sums: no zero node, none of the four parameter
directions. So the secants are the rung's alone while the mask, `F`, `d` and the projection reference
are the established instrument's — **named in the registration before it was measured**, with the
control the registration required:

| interval (eV) | reference at zero | reference at `S006` | relative |
|---|---|---|---|
| `0.06 → 0.15` | `3830.470143` | `4051.688658` | `5.775e-02` |
| `0.15 → 0.30` | `4027.572725` | `4260.198706` | `5.776e-02` |

**It fails the per-cent inertness the registration asked for, so the quantity is a two-to-one label
and both readings stand.** ⇒ *But the two intervals move by the same relative amount to four
figures, so the shift is a COMMON FACTOR and not a change of what is measured:* `C₂/C₁` is
`1.051456499` at one reference and `1.051462505` at the other, a relative `5.71e-06`. **Every ratio
the order's test is read on survives the label.**

## WHAT WAS PROVED ABOUT WHAT WAS READ

- **By blob, not by assertion:** all three secant files come from the tracked hierarchy bank and name
  one instrument blob, `661b45d3ec4e`, the new rung `r7916` identified; the composite carries the
  **same** blob at those tags; the zero node the projection reads names `0421f6877f93`, the carried
  rung.
- **Reading the tracked bank is not a change of input:** the rows are **bit-identical** to the
  composite's at those three tags, `max |difference| = 0.000e+00`.
- **The form is not vacuous:** it annihilates its own reference (`P[m] = 0.000e+00`), so every figure
  above is a SHAPE statement, and it is exactly quadratic in the response (`4.000000000000` for a
  doubled secant), so it is not saturating.
- **The mask is the `555`-bin mask** the order names.

## WHAT IS NOT CLAIMED

- ⚠ **`Ⓑ` is UNREAD, not guessed.** The order's reading is against `cc66`'s `㉔ ②` between-sum
  numbers, which this seat has not seen. `Ⓗ` uses only `cc66`'s **already-published** from-zero
  informations, recorded in `r7918`'s own record and quoted by the order itself.
- ⚠ **No limit.** `r7888`'s `193.545` meV is untouched, and nothing here says whether the profile
  should start from `S006` — that is item ②.
- ⚠ **No derivative.** `C₁` and `C₂` are secants over stated intervals. No spline is fitted through
  them, and no node outside `{0.06, 0.15, 0.30}` enters either of them.
- ⚠ **Nothing about CAMB's own zero node.** `cc66`'s `㉔ ①` tests that.
