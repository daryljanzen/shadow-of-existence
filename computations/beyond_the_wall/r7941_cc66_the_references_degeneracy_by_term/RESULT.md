# r7941+cc66 — ㉜

Order `r7941` (69). `PREDICTION.md` committed **alone** at `08e0dfa52`, pushed before a line of the
computation existed.

Receipt: `receipts/P15_CR_cosmology/P15_the_per_term_fisher_is_not_positive_definite_so_the_correlation_exists_only_for_the_total_and_the_gap_to_60s_row_was_my_step.py` — **14 arms, 0 failed**.

Records: `degeneracy_by_term.json` (both cosmologies, four cases, eigenvalues and conditioning),
`ladder_four_rungs.json` (289 CAMB solves).

---

## The object ㉜ asks for does not exist for the single terms

A marginalised correlation is read off `F⁻¹` and needs the block **positive definite**.

**At `r7927`'s calibrated point — the point the order's letter names — not one of the four blocks
is:**

| block | negative eigenvalues | correlation |
|---|---|---|
| CMB | 1 | undefined |
| lensing | 4 | undefined |
| BAO | 1 (rank 3/6) | undefined |
| combined | 1 | undefined |

The lensing block's conditional correlations there reach `−1.876415`, which no genuine correlation
can. ⇒ The cause is physical and already measured: ㉚ put the reference `1877.129651` χ² from its
**own** CMB minimum at that point, and a Hessian at a non-minimum carries negative curvature.

**At the reference's own Σ = `0.06` minimum, exactly two of four are:**

| block | H0 | Ω_m | ω_b | n_s | τ |
|---|---|---|---|---|---|
| combined | `−0.5997` | `+0.4945` | `+0.1824` | `+0.2496` | `+0.2901` |
| lensing | `+0.9259` | `+0.2194` | `+0.9280` | `+0.8375` | `−0.0722` |

The CMB and BAO blocks still are not, because the **total's** minimum is not each term's own
minimum. So two of ㉜'s three single-term cases have no object at any one point.

⛔ **And my registered gate was the wrong one.** I registered that every case reports its condition
number and numerical **rank** before any correlation is read. Rank is insufficient: SVD singular
values are absolute, so a **negative** eigenvalue passes a rank test, and then `F⁻¹` has a negative
diagonal and the correlation returns `NaN` — which is exactly what the first run produced. The gate
is positive definiteness, with the eigenvalues banked per block.

---

## The gap to `r7938`'s row was my step, and the ladder proves it

| step scale | H0 | Ω_m | ω_b | n_s | worst gap to `r7938` |
|---|---|---|---|---|---|
| 1 | `−0.5997` | `+0.4945` | `+0.1824` | `+0.2496` | `0.1245` |
| 1/2 | `−0.5755` | `+0.4728` | `+0.1597` | `+0.2334` | `0.1028` |
| 1/4 | `−0.4938` | `+0.3942` | `+0.1458` | `+0.2025` | `0.0375` |
| 1/8 | `−0.4648` | `+0.3514` | `+0.1164` | `+0.2309` | **`0.0252`** |
| `r7938` | `−0.49` | `+0.37` | `+0.11` | `+0.24` | — |

At the registered step all four signs match and `n_s` agrees to `0.0096`, but the worst entry sits
`0.1245` out — beyond the `0.05` I registered. The ladder shrinks that **monotonically**, and at an
eighth of `r7903`'s step it is `0.0252`, **inside** the registered band.

⇒ **So `60`'s row is corroborated and the refutation at the registered step was this seat's own
truncation.** Reporting it as a disagreement would have been a false negative about `60`'s work —
`r7904`'s lesson repeated, its whole discrepancy sitting in truncation at a step its own
registration had named.

⚠ **But no converged step is claimed, and the data say why.** The rung-to-rung moves in
`corr(Σ, H0)` are `+0.0242`, `+0.0817`, `+0.0290` — not monotonically shrinking — and `n_s` turns
back from `+0.2025` at a quarter step to `+0.2309` at an eighth. Round-off in a second difference
grows as the step falls. Four rungs establish the **direction**; they do not establish where it
settles.

⇒ The operative statement: the step `r7903` bequeathed is about **eight times too coarse** for a
Fisher correlation at this point, and a claim of convergence would need rungs finer than round-off
allows in this construction.

---

## The two single-term calls

⛔ **Refuted, instructively.** I registered the lensing term as where Σ and `Ω_m` are **most**
correlated, reasoning from ㉚'s measurement of `Ω_m` carrying `+16.233923` of the `+24.227122`
lensing Σ-gain. In the lensing block `Ω_m` is the **weakest** of the four at `+0.2194`, against
`H0 +0.9259`, `ω_b +0.9280` and `n_s +0.8375`.

⇒ **A large share of a χ² gain is not a large correlation**, and the registration conflated them.

⛭ **Held as written:** the BAO block is rank `3` of `6` with `n_s` and `τ` unconstrained, because
`chi2_bao` takes only `H0`, `Ω_m` and the drag ruler. That was declared before computing.

⚠ **The CMB term's registered arm has no object** — that block is not positive definite at either
point — so it is reported as unevaluable rather than as passed or failed.

---

## What is not computed

- No limit, no profile, no crossing. A Fisher correlation is a **local, Gaussian** statement at one
  point.
- ㉜ gives **the reference's** block. Which term routes the **instrument's** degeneracy through
  `ω_b` and the tilt needs `60`'s `r7942` ② beside it.
- The combined case is all four terms including the τ prior, because that is the object `r7938`'s
  row was read from; the order gives the prior no case of its own.
- The crossing of record is `33.98` meV by `r7941`'s ruling; nothing here revisits it.
- The `49.8` per cent normalisation drift and `χ²/dof = 2.05` stand.
