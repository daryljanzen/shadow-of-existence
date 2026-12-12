# r7988+60 — the `1.09` located, the epoch still refused, helium adopted alone, ruling 4 refused

**Order `r7987` (69), items ① and ②, with rulings 1, 2 and 4.**  Registered at `559cf716c`, pushed
alone before anything was measured.  **24 arms, 0 failed, 3 refuted, 0 CAMB solves, 6.2 s.**

⛔ **`PREDICTION.md`'s stop S1 fired: the epoch is NOT adopted.**  ⛭ **Helium IS adopted, alone, and
gated.**  ⛔ **Ruling 4's derived conversion is NOT adopted, because the derivation is measurably
worse than the literal it would replace** — reported and routed rather than obeyed.

---

## ① The `1.09` in `z` is the effective recombination rate, and four candidates are excluded

The reconstruction is gated first: it reproduces the module's own `τ = 1` crossing (residual
`−2.277e-04` in `z` against the instrument's own `1091.0187433171`) and its visibility peak exactly.

**The finding.**  The live Peebles solve calls `_alpha_B_simple` — the `2.6e-13 (T/10⁴)^-0.8` power
law.  `alpha_B`, the **Pequignot fit RECFAST encodes**, is defined in the same file and **called
nowhere**.  ⛔ **And as written that dead function is not a better version, it is a broken one:** its
Pequignot parameters are **transposed** — `−0.6166` is used as the denominator's coefficient and the
exponent is assembled as `−0.9052`, where the fit is `t^−0.6166 / (1 + 0.6703 t^0.53)` — so it comes
out **1.6482×** RECFAST's own value where the live one is **1.0189×** it.

| what is wired | `z(τ = 1)` | gap to the reference | move |
|---|---|---|---|
| the live power law (unchanged) | 1091.0185156 | **+1.0941680** | — |
| the file's own `alpha_B` **as written** | 1093.5225562 | +3.5982086 | **+2.5040406** |
| the Pequignot fit **correctly** | 1090.8137298 | **+0.8893822** | **−0.2047858** |
| RECFAST v1.5 (fudge 1.125 + double Gaussian) | 1091.0604797 | +1.1361321 | **+0.0419641** |
| the floor at `z = 20` instead of `80` | 1090.8155952 | +0.8912476 | +0.0018655 |
| the start at `z = 4000` instead of `3000` | 1090.8133681 | +0.8890205 | −0.0003616 |
| the Pequignot shape with the **fudge removed** | 1089.9726696 | **+0.0483220** | −1.0458460 |

**What it is not, each with a number.**

- **Not the two-photon rate.**  `Λ_2s1s` is `8.2245809 s⁻¹` here, RECFAST's own value.
- **Not helium** — and the reason is about **which stretch the integral ranges over**, not about
  helium.  `τ` from today integrates only **below** the locus it is read at, and helium is already
  neutral there: `x_HeII` is `0` at `z = 1090`, `2.0e-09` at `1500`, and reaches `0.94` only by
  `2500`.  ⇒ Helium's electrons live **above** the locus and cannot move it, whatever their
  treatment, which is why four different helium treatments return the same epoch to the last bit.
  *That agreement is asserted from the fractions, not from the coincidence of the four numbers.*
- **Not the solve's floor** (`+0.0019` from `80` to `20`) **and not the Saha start** (`−0.0004` from
  `3000` to `4000`) — and starting where RECFAST starts is **not a change this file admits**: at
  `6000` and `10000` its own solve refuses, *"Required step size is less than spacing between
  numbers."*
- **Not RECFAST v1.5's own further pieces**: the lowered fudge and the double Gaussian move it the
  **wrong way** by `+0.0420`.

**So it is the rate's size.**  The epoch is monotone in the coefficient's overall scale (`×0.9` →
`−0.6480`, `×1.1` → `+0.5346`), and the scale that would land exactly on the reference's crossing is
**`0.8710141`, a `12.9 %` reduction — the fudge's own size with the opposite sign.**

⛔ **S1 fires.**  The correct Pequignot fit closes `18.7 %` of the gap and lands at `+0.8894`, not
within `0.05`.  The one setting that *would* land (`+0.0483`) is the Pequignot shape with the `1.14`
fudge removed, and **that is not adopted**: RECFAST *has* the fudge and the reference runs RECFAST,
so removing it is a knob tuned to the target, not physics — the same refusal as ruling 2's, by
another route.  ⇒ **Nothing of the history is wired into the instrument by this revision**: the live
coefficient is unchanged, so the pre-repair history is not merely reachable, it is what runs.

## ② Helium from nucleosynthesis, adopted alone and gated (ruling 1)

`YHE` now defaults to `bbn`.  Measured at the gate's own point, across four settings:

| setting | `Y_P` | `r_s` | `k_D` |
|---|---|---|---|
| unset | 0.2456699686 | 144.3102601566 | 0.1408339512 |
| `YHE=literal` | 0.2454000000 | **144.3102601566** | 0.1408508255 |
| `YHE=bbn` | 0.2456699686 | **144.3102601566** | 0.1408339512 |
| `YHE=0.2454` | 0.2454000000 | **144.3102601566** | 0.1408508255 |

`r_s` is **identical to the last bit** across all four — the claim that made this adoptable alone.
At ⒜'s own point the move on `k_D` is `−0.00827752 %`, reproducing `r7984`'s figure exactly.

**The gate.**  `check_radiation_content` gains four arms and is now **nine**, and what they assert is
the **pre-repair row's reachability** — the clause the adoption reasons from — not the new default's
presence.  `YHE=literal` and `YHE=coded` reach the coded `0.2454` by **name**, so a historical row is
reproducible without retyping its value.  ⌗ *The gate's name is unchanged because renaming a
registered gate means editing `.github/workflows/gates.yml`, which this seat does not do; the file
says so in terms.*

**Ruling 2's line is in the file**, beside the literal it describes: `Z_REC = 1089.9` is a stand-in
calibrated to the reference's epoch and not a computed quantity.

## Ruling 4 — the conversion derived, and refused

Derived from the instrument's **own** neutrino temperature `T_ν0 = 1.67638916046818e-04 eV`, the
degeneracy it carries and the Fermi–Dirac number integral (which reproduces `3ζ(3)/2` to `2.2e-16`),
with **no literal from the reference** anywhere in the derivation:

| construction | `eV` per `ω_ν h²` | against the reference's `92.98510750` |
|---|---|---|
| instantaneous decoupling, three flavours | 94.064375 | **+1.160689 %** |
| the instrument's own `N_eff` on the **number** density | 92.704706 | **−0.301555 %** |
| **the coded `93.14`** | 93.14 | **+0.166578 %** |

**The reference sits between the two constructions the instrument admits**, so it carries
non-instantaneous decoupling in the **energy** density but **not** as a proportional enhancement of
the **number** density — and neither construction here is that.  ⛔ **The derived value is therefore
`1.81` times further from the reference than the literal it would replace, so it is not adopted.**
Ruling 4's premise — that the derivation is at least as good — fails, and that is reported and
routed rather than obeyed or quietly skipped.

## What the flip reddened, and what is routed

The flip moved the instrument's object name to `08ebef63481d`.  **No sixth receipt** appeared, so
`Ⓦ③`'s bound held; the two enumerations built at `r7986` absorbed it with **one name** and **one
table row**:

- the shared strip machinery takes `_yhe_k` into its by-name set (**an eleventh class, one name**);
- the composite record's `REVERSIONS` table takes an `r7988` row — and the row needed a **new
  mechanism**, a `rewrites` entry naming the target and the expression one revision earlier carries,
  because the flip **rewrote** the binding's conditional rather than inserting a branch into it.
  ⛔ *And the rewrite must not short-circuit the rows below it: the reversion is a **composition**,
  so r7984's branch removal still has to run on the expression r7988's row restores.*

Green here on the flipped bytes: the census receipt **35** arms, the composite **15**, the
recorded-parameter-widths **21**, and `check_radiation_content` **9**.  ⛔ **Two of 69's own receipts
are red and are ROUTED, not edited** — the `1p57` receipt's `⓿⓿` and the fitted-comb receipt's
`r7779 ②`, both of which pin the instrument's **source hash / blob literal**.  The patch is a
re-baseline to `08ebef63481d`, and it is in `FOR_66_FROM_60.md`.

## Owed, declared

cc66's `㉿⓵` bank of CAMB's `x_e(z)`, `τ(z)` and `g(z)` **has not landed**, so the
redshift-by-redshift `x_e` comparison the order asks for is **owed**.  This side's two histories —
the live one and the correctly-fitted one — are banked as `histories.npz` so it is one subtraction
when the bank arrives.  Item ③ of the order is the next revision's.

## Files

`PREDICTION.md` (pushed alone at `559cf716c`), `_history_worker.py`, `_conversion_worker.py`,
`history_and_helium.py` (24 arms), `history_and_helium.json`, `histories.npz`.
