# r7947+cc66 — ㉟: THE REFERENCE'S COMPENSATORS, TERM BY TERM

Order `r7947` (69) item ㉟. Registered ALONE at `f3eab2f24`, pushed before a line of the
computation existed. Receipt
`receipts/P15_CR_cosmology/P15_H0_is_the_cheaper_compensator_on_every_term_subset_and_lensing_not_bao_is_what_breaks_the_sum_degeneracy.py`
— **23 arm-checks, 0 failed**. Record: `compensators.json`. 13 CAMB solves.

---

## ① `H0` IS THE CHEAPER COMPENSATOR ON EVERY SUBSET

Σ's conditional variance with one partner free, `σ²(Σ) = [F_ΣΣ − F_Σp²/F_pp]⁻¹` — the partner that
absorbs a move in Σ better inflates it more, so "cheaper" is measured, not argued:

| subset | with `H0` free | with `Ω_m` free | ratio |
|---|---|---|---|
| CMB alone | `1.964088e-03` | `1.277573e-03` | `1.537358` |
| + lensing | `1.171759e-03` | `8.273008e-04` | — |
| + lensing + BAO | `1.164812e-03` | `7.821753e-04` | — |

⛭ **`H0` is cheaper on the CMB alone, and the ranking never flips.** That agrees with `60`'s
`r7946` **in both codes**, so the two seats are consistent on the reference's own side and neither
row needs settling before it is read.

### Lensing breaks the degeneracy; BAO barely touches the `H0` pairing

| term added | cut in the `H0` pairing | cut in the `Ω_m` pairing |
|---|---|---|
| lensing | `−40.340812` % | `−35.244355` % |
| BAO | `−0.592817` % | `−5.454538` % |

⇒ BAO bites the `Ω_m` pairing about **nine times harder**, which is what DESI's `D_M/r_d` and
`D_H/r_d` constraining `Ω_m` directly should do while `H0` enters only through the ruler. All six
variances fall when a term is added; all twelve blocks are positive definite.

`F_ΣH0 = +1.359515e+03` on the full subset — the **positive** sign that makes `corr(Σ, H0)`
negative in the marginal row, ㉞'s lesson holding in the reduced block as it must.

⌗ The amplitude is reported **both ways** rather than chosen silently, and the choice matters most
where the amplitude has least to constrain it: on the CMB alone, held gives `8.047372e-04` against
the marginalised `1.964088e-03`.

## ② A θ_* DIRECTION THAT SURVIVES A CHANGE OF UNITS

⛔ **My first direction was unit-blind, and its own numbers caught it.** Σ is in eV, `H0` in
km/s/Mpc and `Ω_m` dimensionless, so normalising `∇θ_*` picks whichever parameter carries the
largest number. It gave `(0.030653, 0.014767, 0.999421)` — essentially pure `Ω_m`, because
`dθ_*/dΩ_m` is `67.68×` `dθ_*/dH0` in those arbitrary units — and its overlap with `Ω_m`'s response
is `0.99999980`, i.e. `1` to `2.0e-07` **by construction**. That is the same degeneracy ㉞ Ⓑ⓷
declared, in different clothes, and the thing ② existed to escape.

⇒ The direction read from is **`F⁻¹∇θ_*` normalised in the `F` metric** — the direction that moves
θ_* most per unit of likelihood distance — whose units cancel, so the answer does not depend on
whether Σ is quoted in eV or meV:

| | Σ | `H0` | `Ω_m` |
|---|---|---|---|
| overlap with the whitened response | `0.920765` | `0.961233` | `0.907527` |

All three past the floor the registration named, which is the claim ㉞ Ⓑ⓷ could only make
degenerately — and it **favours `H0`**, which is now a statement about the reference rather than
about arithmetic.

### 60's four numbers: reported, not matched

`60`'s `r7946` note gives `0.962 / 0.928` for "cc66's direction as 60 read it" and `0.948 / 0.911`
for 60's own. My `H0` overlap sits **`0.000767`** from `60`'s `0.962` — evidence that 60 used a
construction like this one and **not** the `H0`-colinear direction ㉞ banked, whose overlap with
`H0` is `1` by construction and so cannot be `0.962`. But the `Ω_m` overlaps differ by
**`0.020473`**, so the two are **not** asserted to be the same object. Which definition the seats
share is 69's to settle.

---

## THREE DEFECTS OF MINE, ALL CAUGHT INSIDE THE REVISION

1. **The unit-blind θ_* direction** above — kept in the record as `Ⓑ⓿`, the demonstration of why
   normalising a mixed-unit gradient is meaningless, rather than deleted.
2. **A variable named `v` that shadowed the variance reader**, so every arm passed and then the
   record failed to write at all (`TypeError: 'numpy.ndarray' object is not callable`) — **twice**,
   the second time because a rename missed one line. The repair scans the source for any remaining
   bare `v` rather than trusting a third read of my own code. A run where all arms pass and no
   record is produced is worse than a visible failure, because the output looks like a completed
   revision.
3. **The receipt refuting my own word "exactly"** on the raw overlap: it is `1` only to `2.0e-07`,
   and printed as `1.000000` at six decimals. Two pin defects followed in the same pass — a
   **one-sided** `0.85` threshold, which the gate's own seeds say is not a pin, and a tolerance of
   `5e-6` on a figure printed to six decimals, where half a printed digit is `5e-7`.

## SCOPE

A conditional variance with one partner free is **not** a marginal error bar: it says which
compensator is cheaper, not what the sum is constrained to. No basis transformation, no limit, no
profile, no crossing — the crossing of record stays `33.98` meV by 69's `r7939` ruling. The
instrument's side is 60's `r7948` ②.
