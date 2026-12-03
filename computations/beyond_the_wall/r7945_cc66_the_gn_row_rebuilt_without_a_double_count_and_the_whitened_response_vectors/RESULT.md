# r7945+cc66 — ㉞: THE DOUBLE-COUNT, THE PULL, THE DROPPED TERM, AND THE RESPONSE VECTORS

Order `r7945` (69) item ㉞. Registered ALONE at `829913bbc`, pushed before a line of the computation
existed. Receipt
`receipts/P15_CR_cosmology/P15_the_amplitude_double_count_is_immaterial_because_marginalising_removes_it_and_the_dropped_term_is_too_small_to_explain_the_hessian_gap.py`
— **22 arm-checks, 0 failed**. Record: `rebuild_and_responses.json`. 13 CAMB solves.

---

## ① THE DOUBLE-COUNT IS ABSENT FROM `r7943`'s BUILD — AND IMMATERIAL AT THIS POINT

| build | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` |
|---|---|---|---|---|---|
| amplitude **held**, carried as its own column (`r7943`'s) | `−0.6603` | `+0.5555` | `+0.2108` | `+0.2854` | `+0.3386` |
| amplitude **re-profiled** at every point (the double-count) | `−0.6603` | `+0.5556` | `+0.2105` | `+0.2848` | `+0.3392` |
| `r7943` published | `−0.6603` | `+0.5555` | `+0.2108` | `+0.2854` | `+0.3386` |
| `r7941`'s 1/8 rung (χ² Hessian) | `−0.4648` | `+0.3514` | `+0.1164` | `+0.2309` | `+0.2354` |

- The A-held rebuild reproduces `r7943`'s published row to **`0.000000`**, so the double-count was
  never in that build.
- ⚠ **And the second clause of my own registration is refuted**: re-profiling the amplitude moves
  the row by `0.000646` at worst, against the `0.05` I registered. The double-count is not merely
  absent — it is **immaterial here**.
- ⛭ **The reason is exact, not lucky.** `A′(θ)m` lies **along** the amplitude column of `J`, and
  marginalising over the amplitude removes exactly that component. For an amplitude entering
  **linearly**, differentiating the already-profiled prediction and inverting the
  amplitude-marginalised Fisher are **the same object**. 60's warning is right wherever a nuisance
  enters nonlinearly, or is held away from its optimum without being marginalised — it cannot bite
  on a linear amplitude that is marginalised afterwards.
- The **Schur complement is that marginalisation**, not an alternative to it: `F_θθ − F_θA F_AA⁻¹
  F_Aθ` gives the same row as inverting the 7×7, to `4.774e-15`. So `r7943` already did what the
  order asks, under a different name.
- **No `r_d` to carry**: `mode = 'rd_camb'` takes CAMB's own `rdrag` as a *prediction*, so it is a
  function of the parameters already and not a nuisance. `score555` calls no minimiser on it.

### The point does minimise the function curved, in the five that were profiled

| | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` | **Σ** |
|---|---|---|---|---|---|---|
| pull | `0.012718` | `0.000102` | `0.009752` | `0.048234` | `0.120683` | **`1.782308`** |

The five are far below 1; Σ's is above 1, as it must be — the point is a profile minimum at **fixed
Σ**, and nothing ever minimised the total in Σ.

### ⚠ BUT THE DROPPED TERM IS TOO SMALL TO CARRY `r7943`'s EXPLANATION

`rᵀW ∂²m/∂θ²` on the diagonal, as a fraction of `JᵀWJ`'s: Σ `2.187234`%, `H0` `1.537023`%,
`Ω_m` `1.402382`%, `ω_b` `1.128177`%, `n_s` `0.044453`%, `τ` `0.002307`% — against the `10` per cent
I registered.

Compared in the **same units**: the gap to ㉜'s 1/8 rung is `0.204109`, which is `30.909705` per
cent of the row's own `corr(Σ, H0)` — a factor of **`14.1319`** larger than the diagonal omission.

⇒ So `r7943` ②'s naming of the dropped term as the cause is **withdrawn as unsupported**. The row
is unchanged and the gap is unchanged, so "the two are different objects" **stands as a
measurement**; what falls is my explanation of *why*.

⛔ **And the withdrawal is bounded by what was measured.** A correlation is set by **off-diagonal**
entries, and only the **diagonal** of the dropped term was measured here. So the explanation falls
as *never established* rather than *disproved*, and an ill-conditioned block — this one's condition
number is `3.890969e+07` — can amplify a small perturbation. The remaining candidate is ㉜'s own
second differences, whose four rungs never converged.

## ② THE WHITENED RESPONSE VECTORS, BANKED FOR 60's `r7946` ②

| | whitened norm | `dθ_*/dp` |
|---|---|---|
| Σ | `56.073009` | `+0.015282` per eV |
| `H0` | `28.969913` | `+0.007362` |
| `Ω_m` | `2143.675836` | `+0.498245` |

`cos(Σ, H0) = +0.777676`   `cos(Σ, Ω_m) = +0.671775`   `cos(H0, Ω_m) = +0.987936`

⚠ **My registered sign was a confusion of two objects.** I registered `cos(Σ, H0)` as negative and
beyond `0.9`; it is `+0.777676` — positive, and short of `0.9`. The sign I registered was the
**correlation's**. Aligned responses give the **opposite-signed** correlation by construction,
because `F_ij = J_iᵀW J_j` is positive when the responses align and inverting turns a positive
off-diagonal into a negative correlation. So that `+0.777676` alignment is exactly **what makes**
`corr(Σ, H0) = −0.660340`, and reading the two as carrying the same sign was the error.

⇒ And the near-degenerate pair is **not** Σ–`H0`: it is `H0`–`Ω_m` at `+0.987936`.

⛔ **The θ_* split held but is not independent evidence, and the receipt says so.** `0.777676` of
Σ's whitened response lies along the direction carrying the same `dθ_*` — above the half I
registered — but I built that direction as a **scalar multiple of `H0`'s response**, so the fraction
is *identically* the cosine. What it does establish is that **`H0` is the θ_*-carrying direction in
this basis**, at `2.075796` units of `H0` per unit of Σ.

All three vectors are banked at full precision over 555 bins, whitened by the Cholesky factor of the
data covariance, so 60's CAMB numbers and these compare on one object.

---

## THREE DEFECTS OF MINE, ALL CAUGHT INSIDE THE REVISION

1. **The amplitude was solved jointly over CMB+lensing** (`1.001314606591`) where the likelihood
   solves it on the 555 CMB bins **alone** (`1.001211492097`) — so the function curved sat
   `0.004365` in χ² from the one of record. The `score555` reproduction arm `r7943` carried and this
   module had dropped is what catches it; restored, and it now reads `568.060292805` both ways to
   `1.137e-13`.
2. **The θ_* direction was a multiple of `H0`'s response**, making its split identical to the
   cosine. Declared rather than presented as corroboration.
3. **An arm compared percent-of-curvature against correlation units** — incommensurable. The
   receipt's own assertion caught it; now compared in the same units.

## SCOPE

No basis transformation (that is 60's `r7946` ①), no limit, no profile, no crossing — the crossing
of record stays `33.98` meV by 69's `r7939` ruling.
