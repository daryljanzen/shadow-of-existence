# r7943+cc66 — ㉝: THE BASIS, A CONVERGED GAUSS–NEWTON ROW, AND dθ*/dΣ

Order `r7943` (69) item ㉝. Registered ALONE at `cab443d49`, pushed before a line of the
computation existed. Receipt
`receipts/P15_CR_cosmology/P15_the_references_basis_holds_the_total_matter_density_and_the_gauss_newton_row_converges_but_is_a_different_object_from_the_hessian.py`
— **34 arm-checks, 0 failed**.

Records: `basis_probe.json`, `gn_fisher.json`, `method_gap.json`, `theta_star_response.json`,
`bands.json`.

---

## ① THE BASIS: Ω_m HOLDS THE TOTAL MATTER DENSITY, SO Σ IS PAID FOR BY COLD DARK MATTER

Established from a live `CAMBparams` object the reference itself builds, at Σ = 0.06 and Σ = 0.16 —
not from reading `ref555_deg._params`, because the source is what the question is about and a grep
of it would agree with the answer and establish nothing. **5 arms, 0 failed.**

| | Σ = 0.06 | Σ = 0.16 |
|---|---|---|
| held `Ω_m h²` | `0.147918549` | `0.147918549` (identical) |
| `ω_ν` | `0.000645162` | `0.001719755` |
| `ω_c` | `0.124873470` | `0.123798877` |
| `θ_*` | `1.049428242` | `1.051023750` |

Answering the order's three questions directly:

- **Does `Ω_m` include the neutrinos?** **Yes.** `ω_c` is the residual `Ω_m h² − ω_b − ω_ν`, so
  `Δω_c + Δω_ν` is `1.735e-18` — the sum is paid for, exactly, by cold dark matter.
- **Is `ω_c` or `Ω_m` held?** **`Ω_m`.** `ω_c` moves `0.001074593` between the two sums, so it is
  derived from `(H0, Ω_m, ω_b, Σ)` and is not one of the five parameters fitted beside Σ.
- **Is `H0` or `θ_*` free?** **`H0`.** It is identical at both sums while `θ_*` floats by
  `0.001595508`. Nothing in the reference fixes `cosmomc_theta`.

The two-pass `ω_ν` solve is at its fixed point: a third pass moves `omnuh2` by `0`.

⚠ **And ③'s hold is not this basis.** ③ holds `(ω_b, ω_c, H0)`; the reference holds `(ω_b, Ω_m, H0)`.
At Σ = 0.16 the two give `ω_c` values `0.001074593` apart. So the instrument row and this row are
**not directly comparable**, and the transformation is owed before any sign difference is called
physics. That transformation is `60`'s `r7944` ①, not this revision's.

## ② THE GAUSS–NEWTON ROW CONVERGES — AND IT IS A DIFFERENT OBJECT FROM THE HESSIAN

Checked before anything rested on it: the stack **is** the likelihood. `555` CMB bins + `9` lensing
bandpowers + `13` BAO rows + `1` τ = `578` rows, and the χ² from the stacked residual reproduces
`score555`'s own total at `568.060293`, agreeing to `1.137e-13` — round-off between two summation
orders, not an exact match. Profiled amplitude `1.001211`.

`J^T C^-1 J` at the reference's own Σ = 0.06 minimum, amplitude a seventh **marginalised** column
because `ref555_deg:108` scales the lensing bandpowers with the same `A`:

| | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` | `A` |
|---|---|---|---|---|---|---|
| **Gauss–Newton (converged)** | `−0.6603` | `+0.5555` | `+0.2108` | `+0.2854` | `+0.3386` | `+0.2531` |
| ㉜'s 1/8 rung (χ² Hessian) | `−0.4648` | `+0.3514` | `+0.1164` | `+0.2309` | `+0.2354` | — |

- **It exists where ㉜'s did not**, and structurally rather than numerically: a Gram matrix cannot
  carry a negative eigenvalue. All seven are positive, the smallest `7.116148e+00`, condition
  `3.890969e+07` — so no parameter is even invisible to the stacked data.
- **It converges.** Halving every derivative step moves `corr(Σ, H0)` by `0.000844`, twelve times
  inside the `0.01` registered in `PREDICTION.md`. A first difference divides CAMB's finite
  accuracy by `h` once; a second difference divides it by `h²`, which is why ㉜'s four-rung ladder
  never settled.

**But Ⓑ⓷ is refuted, and the registration named this as the likely outcome.** The worst gap to ㉜'s
1/8 rung is `0.204109` on `Ω_m`, far outside the registered `0.05`.

⛭ **And the trend says what that means.** As the Hessian's step is refined, its row walks **away**
from the Gauss–Newton row, monotonically:

| Hessian step scale | `1` | `1/2` | `1/4` | `1/8` |
|---|---|---|---|---|
| worst gap to Gauss–Newton | `0.060988` | `0.084829` | `0.166524` | `0.204109` |
| gap on `corr(Σ, H0)` | `0.060675` | `0.084829` | `0.166524` | `0.195500` |

⇒ So **no refinement of the Hessian step will close it**, ㉜'s unsettled ladder was *not* a ladder
converging towards this row, and **the order's premise — that Gauss–Newton equals the Hessian "at a
good fit" — is what fails here**, not the step. The near-agreement at the coarse step was a
coincidence of truncation. The row is therefore reported as its own object and **not** as a better
estimate of ㉜'s.

⇒ **What survives both constructions is the sign pattern, all five**: `H0` negative, `Ω_m` positive,
`ω_b`, `n_s`, `τ` positive. That is a property of the likelihood rather than of either estimator —
and it is the part of the row the order's sign question can rest on.

## ③ dθ_*/dΣ — AND MY REGISTERED SIGN IS REFUTED

| hold | `dθ_*/dΣ` (per eV) | step check | `r_s` share | `r_drag` across the step |
|---|---|---|---|---|
| `(ω_b, ω_c, H0)` — **the order's** | `+0.025741210` | `0.092233` % | `2.0716` % | `145.808514 → 145.806968` |
| `(ω_b, Ω_m, H0)` — the reference's | `+0.015020782` | `0.147142` % | `82.0201` % | `145.781021 → 145.834480` |

I registered it **negative**; it is **positive**. The refutation carries its own content, because
`θ_* = r_s / D_A` and the response splits: under the order's hold the sound horizon carries
`2.0716` per cent of it (`dln r_s/dΣ = −5.301137e-04` against `dln D_A/dΣ = −2.505891e-02`), so the
**angular diameter distance sets the sign on its own**. Under the reference's hold the same split is
`82.0201` per cent on the sound horizon.

⇒ My registered reasoning described **the reference's hold, not the order's**. The two holds differ
by `41.6469` per cent in magnitude and by a factor of forty in *which term carries the response*,
even though they agree in sign. That is ① Ⓐ⓹'s warning made quantitative.

Base point: `θ_* = 1.049428242`, `r_drag = 145.807802` at `r7927`'s stamped control point.

---

## WHAT THIS REVISION DOES NOT CLAIM

No basis transformation is performed; ① establishes one is **owed** and ③ measures how far apart the
holds are. No limit, profile or crossing is re-read — the crossing of record stays `33.98` meV by
`69`'s `r7939` ruling. A Gauss–Newton Fisher is a local, Gaussian statement at one point.

## TWO DEFECTS OF MINE, REPAIRED IN THE REVISION

- `gn_fisher.py`'s first form **retyped ㉜'s rows from its printed four-decimal display** instead of
  loading its record — the mistake this seat has made most often this session. It now loads
  `ladder_four_rungs.json` at full precision. The worst shift the rounding had caused was `1.3e-05`
  on `Ω_m`, which moved no verdict, and it was still wrong to build that way.
- The receipt's own arm **refuted my over-claim** that the stacked χ² matched `score555` *exactly*:
  the difference is `1.137e-13`, and the claim is now the measured bound.

`bands.json` exists for the same reason: the registered `0.01` and `0.05` are **parsed out of
`PREDICTION.md`** rather than retyped into the receipt, so a band quoted from memory cannot stand in
for a registration.
