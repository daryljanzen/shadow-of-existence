---
kind: RESULT
revision: r7984
node: 60
order: r7983 (69), items ① and ②
---

# r7984 — **THE TWO `0.04` PER CENT REMAINDERS ARE NOT ONE QUESTION. THE LITERAL EPOCH REACHES `r_s` AND REACHES `k_D` NOT AT ALL, AND IT IS WORTH A FIFTH OF `r_s`'s REMAINDER. THE HELIUM FRACTION COMPUTED FROM NUCLEOSYNTHESIS CLOSES A FIFTH OF THE OTHER.**

**Twenty-two arms over one module and twenty-nine in the receipt, none failing, none refuted.** Two instrument background runs plus
three cheap helium runs; **zero CAMB solves** — the reference's BBN value is a table read, not a
solve. `PREDICTION.md` went in alone and blind.

⌗ *The order is five items and `r7983` said to take two turns if they need them, reporting ① and ②
first. This revision is ① and ②. ③, ④ and ⑤ are registered in `PREDICTION.md` as the next
revision's, so taking them later is a declared branch and not a retreat.*

---

## ① THE EPOCH — AND THE ITEM'S OWN PREMISE IS WHAT MOVES

The order put the two remainders as **one** question. They are two, and the parse tree says so
before any cosmology does.

- `rs_from` makes exactly one quadrature and its **upper limit is `A_REC`**, the literal
  `Z_REC = 1089.9`.
- `_rD` is `sqrt(_kD2inv[_gi])` — indexed at **`_gi`, the visibility peak**, which is the
  instrument's **own computed** last scattering.

⇒ **So `r_s` stops at a literal and `r_D` already stops at a computed epoch.** That asymmetry is
the item.

**And the literal reaches `rs_from` in exactly one place.** Inside the integrand
`RB_REC · a / A_REC` is `31500 ω_b /(2.7255/2.7)^4 · a`, with no `Z_REC` in it at all — measured at
nine values of `a` to **`1.798e-16`**. ⇒ *The epoch does not set the baryon loading; it sets only
where the integral stops, so ① has one channel and not two.*

### THE THREE EPOCHS, ON ONE BACKGROUND, AT ⒜'s SHARED POINT

| epoch | `z` | `a` | `r_s` [Mpc] | against the literal |
|---|---|---|---|---|
| the literal | `1089.900000` | `9.1667430562e-04` | `145.18343441` | — |
| **the instrument's own computed** | `1090.044460` | `9.1655293335e-04` | `145.17077227` | **`-0.00872148` %** |
| CAMB's | `1089.923740` | `9.1665435753e-04` | `145.18135340` | `-0.00143337` % |

The re-integration **is** `rs_from` at the literal, to `0.000e+00`, so every row is the instrument's
own integral with one limit moved and nothing else.

⇒ **`Ⓔ⓷` HELD: the epoch alone does not close the `r_s` remainder.** It carries **`19.98` per
cent** of the `+0.04365380` per cent `r7982` ① left, in the closing direction. **CAMB's own `z_*` is
much closer to the literal than the instrument's own is** — `3.28` per cent of the remainder — so
the literal is not a bad approximation *to the reference*; it is a bad approximation *to this
instrument's own visibility*.

### AND THE MIRROR READING IS THE ONE WORTH CARRYING

Reading `r_D` at the **literal** epoch instead of at the computed one would move it **`+0.06071756`
per cent** — **more than the whole `+0.04209979` per cent `k_D` remainder.**

⇒ ⛔ **So the epoch convention matters MORE on the damping side, and that is the side where the
instrument already has it right.** The literal epoch is a real defect, it is confined to `r_s`, and
it is worth a fifth of one remainder and none of the other.

### WHAT IS NOT ADOPTED, AND WHY

The order's conditional was *"if it is the literal epoch, the repair is the instrument's own
computed `z_*`: test it against the bank, adopt it, and gate it as you did `N_eff`."* `Ⓔ⓷`
measured that it is **not** the epoch. ⇒ **No epoch repair is adopted here**, and the registered
fork's other arm is taken as a measurement rather than as a retreat. *What a repair would be worth
is now a number rather than a hope: a fifth of one remainder, at the cost of a second change to the
instrument's default output.* ⌗ **That is 69's call, and it is stated as such rather than taken.**

### THE INTEGRANDS, AND WHAT IS OWED

`c_s(z)`, `H(z)`, the sound-horizon integrand and the cumulative diffusion integral are tabulated
from the instrument's own background on `4003` redshift nodes and `40000` conformal-time nodes, and
the integral **re-closes on the tabulation** to `2.094e-07` relative (`r_s`) and `0.000e+00`
(`r_D`). ⇒ *So a redshift-by-redshift statement off that table is a statement about the integral
the instrument actually evaluates.*

⛔ **The comparison against the reference's integrands is OWED, not done:** it is against cc66's
`㊾ ②`, which has not landed. This side's grid is banked as `integrands.npz` so the comparison is
one subtraction when it does.

---

## ② THE HELIUM FRACTION, COMPUTED RATHER THAN CODED

`_YP = 0.2454` is a literal with `5` references on the parse tree, and it sits **`-0.07543374` per
cent below** the reference's `0.2455852542`.

**`YHE=bbn` computes it instead**, from `ω_b h²` and the departure of `N_eff` from the Standard
Model's value, through `Y_He_bbn` — a quadratic **fitted to CAMB's own BBN table**:

- worst case **`4.4988e-05`** relative over `ω_b h²` in `[0.019, 0.025]` and `ΔN_eff` in
  `[-0.6, 0.6]`;
- **`4.1572e-06`** at the shared point.

⇒ *So the relation is right across the range the corpus uses and not only where it was checked — a
relation right at one point and wrong beside it is not a relation.* ⌗ *And the instrument gains no
runtime dependency: the table is read once, here, to measure the fit.*

**What it costs and closes.** `Y_P` goes `0.2454` → **`0.2455862751`**, and `k_D` moves
**`-0.00827752` per cent** — **`19.66` per cent of the `+0.04209979` remainder**, in the direction
that reduces it. *That is `r7982`'s `19.5` per cent attribution re-derived from the repair rather
than from the perturbation, which is the stronger form of the same statement.*

**`r_s`, the epoch and `η_rec` move by exactly zero**, because the epoch they are built on is the
literal and nothing in `rs_from` reads `_YP`. **Unset, or set to the literal, the instrument is
byte-identical** on `Y_P`, `k_D` and `r_s` — so every configuration banked under `0.2454` stays
reproducible from the command that made it.

⇒ **The two fifths are in different channels.** The epoch carries `19.98` per cent of the `r_s`
remainder; the helium fraction carries `19.66` per cent of the `k_D` one. *Neither reaches the
other's, and together they are a fifth of each — so whatever is left is a third thing.*

---

## THE THREE CORRECTIONS THIS REVISION OWES, AND ONE IS MINE

1. ⛔ **⒜'s shared point is cc66's own, not `r7946`'s physical point.** They differ in `ω_b h²`
   (`0.0222067` against `0.0224`), and the reference's `Y_He = 0.2455852542` is its value at
   **cc66's**. *Reading the reference's helium at the other locus compares two cosmologies, which
   is the trap this revision walked into once and the arm `Ⓐ⓷` now closes by reproducing `r7982`
   ①'s own `r_s` before anything else is read.*
2. ⛔ **The two deltas are over different baselines.** This file's `DNEFF` is a delta on the
   `N_eff` its own `FNU` codes (`2.9996276551`); CAMB's `delta_neff` is a delta on the **standard**
   value. So the relation's argument is `N_EFF - NEFF_DEFAULT`, formed from this file's own two
   numbers, and **not** `DNEFF`. *The same word over two baselines is the many-to-one-label trap in
   a variable name.*
3. ⛔ **One of my own registration's reasons was wrong, and the correction is in the arm.** `Ⓨ⓹`
   listed `η_LS` among the quantities that cannot move under a changed `Y_P`, "because the epoch
   they are built on is the literal". That is right for `r_s` and `η_rec` and **wrong for `η_LS`**:
   helium reaches the ionisation history, which is what the visibility is built from. It is unmoved
   because the visibility peak is an **argmax over a grid** and has not crossed a node — a
   **quantisation**, not an independence. *The call held; the reason I gave for it did not, for one
   of its four members, and a finer grid would move that one.*  ⌗ *Which is why the arm that
   carries it asserts the measured reason rather than the registered one: a gate must assert the
   clause its argument reasons FROM.*

---

## TWO GATES CAUGHT THIS REVISION AND BOTH WERE RIGHT

1. **`check_figures_pinned`** flagged eleven figures the citing row prints that the receipt held only
   as inequalities and shares. Each is now pinned within its own allowance, written out as its own
   comparison. ⌗ *And the first form of one pin was too tight: the allowance is the COARSER of half
   a unit in the last printed digit and `0.05` per cent of the figure, and for `3.28` that is the
   half-digit.*
2. **`check_quote_pins`** flagged four keys, and the flag was the right one: two arms asserted that a
   PHRASE appears in this revision's own files — the registration's "OWED", this module's "argmax
   over a GRID". ⇒ *The claim was never that a word appears; it was that the owed half was declared
   in the registration and that the measured reason is on the record.* So the MODULE now does the
   reading and the record carries the result as booleans, which is what the receipt asserts. ⛭ *A
   pin on wording is not a pin on the claim, and the gate exists to say so.*

---

## WHAT THIS LEAVES

- **①'s redshift-by-redshift comparison**, on cc66's `㊾ ②`. The grid is banked.
- **③, ④ and ⑤** of order `r7983`, registered as the next revision's.
- **The epoch repair is a decision, not a debt:** its size is measured (`19.98` per cent of one
  remainder, nothing of the other) and the question of whether a second change to the instrument's
  default output is worth a fifth of `r_s`'s remainder is 69's.
- **`YHE=bbn` is implemented and inert unless asked for.** Whether it becomes the default is the
  same kind of decision, with the same blast radius to enumerate — and `r7982` taught this line
  exactly how wide that is.
