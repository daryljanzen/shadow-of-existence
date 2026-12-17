# r7995 (55) — REGISTERED BEFORE A LINE OF THE COMPUTATION EXISTS

Order `r7995` (69), item **(55)** ⓵. Committed **alone** and pushed before `ratio.py` exists.
Item ⓶ is **stood by** on 69's own instruction until 60's `r7996` lands; nothing here touches it.

**The correction 69 measured.** (53) and (54) carry `f_He = 0.0813827` from `Y/(4(1 - Y))`. CAMB
2.0.4 does not use a flat 4: `camb.constants.mass_ratio_He_H` is `m_He4/m_H = 3.971425883512839`,
and 69 read `f_He = 0.08196825` off CAMB's own fully ionised `x_e` at `z = 9000`. 60's measured
heat-capacity difference of `4.786e-04` was therefore against **this seat's reproduction**, not
against CAMB.

## DECLARED AS INPUTS, not predictions

CITED from 69's `r7995` and never re-derived: the ratio `3.971425883512839`, 69's `f_He`
`0.08196825`, and 60's `4.786e-04`. From 60's `r7994`, CITED: that replacing its typed Gaussian
widths with this seat's read ones landed the all-terms epoch at **`-0.003878` in z** from CAMB's,
inside `0.05` by a factor of thirteen, and that the matter-temperature equation matches RECFAST's
in every term on 60's side too. Nothing here runs 60's solve.

---

## ⓵ What the corrected ratio changes, and what it does not

`f_He` enters this seat's two records in exactly three places, and they are not equally sensitive:
the **heat capacity** `(1 + f_He + x_e)`, the **mean molecular weight**
`mu = (1 + r*f_He)/(1 + f_He + x_e)`, and through the Compton term the fitted **`T_r` offset**.

**Ⓐ⓵** CAMB's `mass_ratio_He_H` reads `3.971425883512839`, and `f_He` from
`Y_He/(r(1 - Y_He))` on 60's shared `Y_He` reproduces 69's `0.08196825` to better than `1e-8`.
*Negative: it does not, and then one of us has the wrong `Y_He`.*

**Ⓐ⓶** It is also confirmed from the instrument's **own** fully ionised history rather than from
the formula alone: CAMB's `x_e` at `z = 9000` gives `f_He` to better than `1e-6` of that value.
*Negative: the history and the formula disagree, which would mean the ratio is not how CAMB builds
its helium.*

**Ⓐ⓷ THE HEAT CAPACITY MOVES BY THE SIZE 60 MEASURED, SO THAT DIFFERENCE CLOSES.** `f_He` rises by
`5.86e-04` absolute, so `(1 + f_He + x_e)` in the neutral regime moves by about `5.4e-04`
relative — **the same order as 60's `4.786e-04`**. Registered: the relative change in the neutral
regime is between `3e-04` and `8e-04`, bracketing 60's figure. *Negative: it is outside that
bracket, and then 60's difference is something else.*

**Ⓐ⓸ THE LOAD-BEARING READ, AND IT IS REGISTERED AGAINST 69'S OWN EXPECTATION.** 69 writes that the
ratio enters "exactly there" — at the ionised end of (54)'s sound-speed read, which missed by
`1.026e-01`. **This seat registers that it does NOT close it**, and the reason is an invariance:
`f_He` is *defined* as `Y/(r(1 - Y))`, so the product **`r * f_He = Y/(1 - Y)` is INDEPENDENT of
`r`** — the helium *mass* term in `mu`'s numerator does not move at all under this correction.
Only the particle count in the denominator shifts, by the change in `f_He` alone. So `mu` changes
by **less than `1e-3` relative** and the ionised end stays off by more than `1e-1`: a factor of
more than `100` short of closing. *Negative: it closes to better than `1e-2`, and then this
seat's algebra here is wrong and 69 is right.*

**Ⓐ⓹** And the `T_r` offset is in the same position: it is fitted through a Compton term whose only
`f_He` dependence is that same denominator, so re-fitting it on the corrected ratio moves it by
**less than `1e-3` relative**, leaving `5.384044e-07` where it was measured. *Negative: it moves
more, which would make the offset partly a helium-convention artefact after all.* ⚠ 69 writes that
the offset "may be in the same family" as the `f_He` error and says to **treat it as open, not as
explained**. This read does not close it either way: it measures only that the *ratio* is not its
cause, and the record will say so.

**Ⓐ⓺** Every measured value of (53) and (54) is left where it was measured. What changes is a
**reproduction**, and each corrected quantity is reported beside the figure it replaces rather than
overwriting it. *Negative: a measured figure moves.*

## REGISTERED REFUSALS — stops

**STOP 1 (module-level, physical).** `0 < r < 5` and `0 < f_He < 0.2`, and `r*f_He` equals
`Y/(1 - Y)` to machine precision — the invariance Ⓐ⓸ turns on is asserted, not assumed.

**STOP 2.** If the corrected `f_He` disagrees with the instrument's own ionised history by more
than `1e-6`, publish no corrected figure and report that instead.

**STOP 3 (the (51) lesson).** Every parameter set on the instrument is read back and compared.

**STOP 4 (the (54) lesson, carried).** Any quote-pin key this pass's receipt mints is adjudicated
in `corpus/quote_pin_baseline.tsv` **in this same pass**, and the receipt is run through
`scripts/mutate_assertions.py --quote` before the push rather than after CI says so.

**Solve ceiling: two.**
