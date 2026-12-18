# r8000+60 — REGISTRATION ONLY

Order `r7999` (69), item ①: **rulings 1 and 2 as ONE change** — RECFAST's helium chain as cc66's
`(56)` found it (He III → He II by Saha, He II → He I evolved with the He fudge, **and both extra
channels**: the hydrogen-continuum opacity on the He I 2¹P line and the 2³P triplet), landed default
on and gated with an exact off end, **together with** the second site's loading coefficient
(`storyboard_receipts/RD_diffusion_direct.py`'s own `Rb_rec`, the same rounded literal, twice).

This file is committed and pushed ALONE, before a line of the worker, the edit or the receipt exists.
Every bar below is a bar: if a measurement misses it, the miss is the finding and is reported as a
refutation of **this** registration, restated by what was measured instead.

## WHAT IS BEING CHANGED

The ninth recombination part, `HEEVOLVE`, is declared in the solver and does nothing: helium is
`x_HeII_of`, a one-stage Saha, with no He III term and no evolved branch. `r7996` ① measured that
the opacity carries 100.28 per cent of the repaired damping-scale remainder and that the opacity IS
helium above the epoch in two named states. cc66's `(56)` ① reproduced those states and found that
the chain the order prescribed (singlet only) misses CAMB's own total by `1.666e-02`, while the two
channels RECFAST carries beside it take the miss to `1.166e-03`. **So the part being landed is the
chain with both channels, and the bank is what it is validated by** — the epoch cannot validate it,
because cc66 measured the window where evolved and Saha differ by more than `1e-03` to be
`1746 ≤ z ≤ 2775`, which the epoch (`z ≈ 1090`) never enters.

The second site is the loading coefficient `31500·ω_b/(T_CMB/2.7)⁴/(1+z_rec)` at two places in the
solver's `__main__`, which `r7998` ① repaired in the instrument alone and named here. Ruling 2:
**the two sides must not differ on `R`.**

## Ⓐ — THE CHAIN, AGAINST cc66's BANK

Run on cc66's own grid and at cc66's own shared point, read from
`r7997_cc66_…/helium_for_sixty.npz` and cited, never re-fitted here.

* **Ⓐ①** `x_HeII` per `n_H` agrees with the bank's, worst **absolute** residual over
  `1500 ≤ z ≤ 8000` **below `1e-05`** — ruling 1's own bar, per state.
* **Ⓐ②** `x_HeIII` per `n_H` agrees to the same **`1e-05`**.
* **Ⓐ③** `x_H` agrees to the same **`1e-05`**.
* **Ⓐ④** the total `x_e` against the bank's own `x_e_camb`: worst relative miss **at or below
  `1.20e-03`**, i.e. cc66's measured `1.166e-03` not widened by more than three per cent.
* **Ⓐ⑤** the He II → He I midpoint (`x_HeII = 0.5 f_He`, evolved) lands **within 5 in z of
  `2019.590`**.
* **Ⓐ⑥** the He III → He II midpoint (`x_HeIII = 0.5 f_He`) lands **within 5 in z of `5898.9721`**.
* **Ⓐ⑦** the channel decomposition reproduces cc66's **ordering and share**: singlet-only worst
  `≥ 1.0e-02`, `+continuum` strictly between, `+triplet` lowest, and the two channels carry
  **`≥ 90` per cent** of the singlet-only miss.
* **Ⓐ⑧** the He fudge is load-bearing on this side too: replacing the read `0.8472367977` by `1.0`
  moves the He II midpoint by **between 1 and 200 in z** (cc66 measured `59.68`), without
  relocating the transition outside Ⓐ⑤'s band for the read value.

## Ⓑ — THE OFF END, EXACTLY

* **Ⓑ①** with `HEEVOLVE=0` the solver's returned `(z, x_H)` arrays are **byte-identical** to the
  pre-change file's at the same inputs, on **both** `RECTM` branches.
* **Ⓑ②** with `HEEVOLVE=0`, `xe_total` is **byte-identical** to the pre-change one on a grid of
  `(z, x_H)` spanning the history.
* **Ⓑ③** the solve's **dimension** is part of the off end: with `HEEVOLVE=0` it is what it was
  (1 with `RECTM` off, 2 with it on), and with `HEEVOLVE=1` it is exactly one greater.
* **Ⓑ④** the eight parts landed at `r7996` each still reach their own off end: `ALL_OFF` reproduces
  the pre-change statement and no part's individual off end moved.

## Ⓒ — THE SECOND SITE

* **Ⓒ①** both `Rb_rec` sites take the repair behind one switch; with the switch **off** each is
  **bit-identical** to the literal expression the file codes.
* **Ⓒ②** the coefficient the solver forms and the coefficient the instrument's `og_h2_phys()` forms
  are **bit-identical** — which is the clause ruling 2 reasons from, and is measured rather than
  assumed.
* **Ⓒ③** `R` at recombination **falls** at both sites by the **same relative amount**, and that
  amount reproduces the instrument's `3.20896819e-04` to **`1e-10` relative**.
* **Ⓒ④** what the fall moves in the solver's own output: `r_D` on the control and on the leaf arm
  each move by **less than `0.05` per cent** in magnitude. ⌗ *A band, not a pin: the two legs run on
  different cosmologies and the integrand is not linear in `R`.*

## Ⓓ — WHAT THE NINTH PART MOVES, REPORTED EITHER WAY

* **Ⓓ①** the epoch's own gap: `τ = 1`'s `z` with the ninth part on against off moves by **less than
  `0.05` in z**. ⌗ *This is the disjunction, not a pin: either the move is below `0.05`, which is
  what cc66's window measurement predicts, or it is not and the window claim is wrong on this side —
  and the measurement says which. Nothing below rests on it being small.*
* **Ⓓ②** `x_e` at `z_rec` moves by **less than `1e-03`** absolute with the part on.
* **Ⓓ③** the damping scale `k_D` moves, with the part on and the second site repaired, by **less
  than `1.0` per cent** in magnitude on each leg, reported as a signed number per leg.

## Ⓔ — THE REDS, ENUMERATED THROUGH THE HIERARCHY SOLVER AS WELL

69's instruction of `r7999`, from the red `70`'s nightly caught and `69` repaired on `main`.

* **Ⓔ①** the enumeration's population is produced **by search, not by hand**: every receipt and
  record that imports `RD_diffusion_direct` **or** `ACOUSTIC_two_arm`, directly or through one of
  the hierarchy modules, found by reading the import graph.
* **Ⓔ②** every red found is classified **by execution** against the same tree with `HEEVOLVE=0` and
  the second site's switch off: value-caused, or reachable (source hash, switch census, strip
  reduction).
* **Ⓔ③** the receipts that re-derive a banked control **live through the hierarchy solver** are in
  the population by construction, and are named.

## Ⓕ — THE CENSUS AND THE GATES

* **Ⓕ①** `corpus/check_recombination_change.py`'s arm on the ninth part is restated to the landed
  default, and its switch census still finds every part in the solver.
* **Ⓕ②** the switch-sweep receipt's census takes the new name, and the count it asserts moves by
  exactly one.

## WHAT IS NOT CLAIMED

The residue cc66 left unattributed (`1.166e-03` against CAMB's total) is **not** attributed here
either, and no arm above rests on it being small. The instrument reproduces cc66's reproduction;
where the reproduction itself departs from CAMB's internals, this change inherits that departure and
says so.

The limit of record is **not** re-read in this item. It is `r7999` ③'s carried work and runs after
the re-banked `Δ` of ②.
