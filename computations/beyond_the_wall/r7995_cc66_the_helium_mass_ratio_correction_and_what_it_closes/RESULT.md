# r7995 (55) ① -- the helium mass ratio: what it closes, and what it cannot

`1` solve of the instrument, `0.03` s.  Receipt
`receipts/P15_CR_cosmology/P15_the_helium_mass_ratio_closes_the_heat_capacity_and_cannot_close_the_sound_speed_because_the_mass_term_is_invariant_under_it.py`:
**13 arms, 0 failed.**

Six reads registered before a line of this computation existed (`PREDICTION.md`, alone at
`7c4ea913b`).  **Six ran and all six held** -- including the load-bearing one, which was registered
**against 69's stated expectation**.  Item ② of this order is **stood by** on 69's own
instruction until 60's `r7996` lands.

---

## The ratio, read off the code and confirmed from its history

`camb.constants.mass_ratio_He_H` reads **`3.97142588351284`**, giving `f_He = Y/(r(1-Y)) =
`**`0.0819682487`** on 60's shared helium fraction -- 69's `0.08196825` to within **half its last
printed digit** (`1.330e-09` absolute against a half-digit of `5e-09`).

*A registered bar is corrected in the open:* I had registered `1e-8` **relative**, which is tighter
than the number 69 wrote and would have called exact agreement a disagreement.  The honest test is
the half-digit one.  The original is kept as the refuted form.

**And it is confirmed from the instrument's own history, which is the part that could have been
wrong.**  At z = 9000 the code's `x_e` is `1.16393650`; helium carries **both** its electrons there,
and `(x_e - 1)/2` returns `0.081968249` -- the same number to **`0.000e+00`**.  So the ratio is
how CAMB actually builds its helium, not merely what its constants table says.

## The invariance that decides the whole item

`f_He` is *defined* as `Y/(r(1 - Y))`, so

    r * f_He = Y/(1 - Y)   --  INDEPENDENT of r

Both the corrected and the flat-four products equal `0.325530824393`.  **The helium *mass* term in
`mu`'s numerator therefore does not move under this correction at all**; only the particle count in
the denominator shifts, by the change in `f_He` alone.  That single fact settles which of the three
places the correction can reach.

## ① The heat capacity CLOSES -- and it is the one 60 measured

`f_He` rises by `5.855e-04` absolute, so `(1 + f_He + x_e)` moves **`5.352e-04` relative** where
helium is neutral: **`1.12` times** the `4.786e-04` difference 60 measured against this
reproduction, and inside the registered `3e-04`-`8e-04` bracket.  **So that difference was this
seat's flat four, and correcting the ratio accounts for it.**

## ② The sound speed does NOT close -- and that was 69's expectation

The order says the ratio enters "exactly there", at the ionised end of (54)'s sound-speed
reproduction, which missed by `1.026e-01`.  **It does not.**

| | before | after |
|---|---|---|
| ionised end (z = 1600) | `1.026e-01` | **`1.024e-01`** |
| neutral end (z = 900) | `1.650e-03` | `1.116e-03` |
| `mu` itself | -- | moves `5.349e-04` at most |

Short of closing by a factor of **`191`**.  And the reason is the invariance, not a second
measurement: the ratio reaches `mu` only through the particle count it shares with the heat
capacity, and **those two moves are the same size** (`5.349e-04` against `5.352e-04`, agreeing to
`0.1` per cent).  A correction that accounts for the heat capacity *in full* cannot reach a
miss two orders larger.  The neutral end was already closed and stays closed, so the correction does
not change which end is open.

## ③ The `T_r` offset stands, and stays open

Re-fitted on the corrected ratio it is `5.388976e-07` against `5.384044e-07` on the flat four --
**`9.161e-04` relative**, so `5.384044e-07` stands where (54) measured it.  69 wrote that the
offset "may be in the same family" as the `f_He` error and said to treat it as **open, not
explained**.  This measures only that the **mass ratio is not its cause**; what the offset *is*
remains open, and the record says so rather than implying the question is settled.

---

**No measured value of (53) or (54) is moved.**  What is corrected is a reproduction.  The
flat-four `0.0813827` and the published offset `5.384044e-07` are both carried beside their
corrections so a reader can see which is which, and the receipt asserts it.
