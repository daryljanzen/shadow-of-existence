# r7949+cc66 — ㊱: CAMB'S DAMPING DEFINITION, AND TWO REGISTERED ARMS THAT CANNOT BE EVALUATED

Order `r7949` (69) item ㊱. Registered ALONE at `bfc1dd1df`, pushed before a line of the computation
existed. Receipt
`receipts/P15_CR_cosmology/P15_cambs_damping_scale_is_a_quadrature_integral_and_both_the_fortran_read_and_the_fisher_scaled_sensitivity_comparison_are_unevaluable.py`
— **13 arm-checks, 0 failed**. Record: `damping_and_responses.json`. 13 CAMB solves.

**Read ① and ③ before using any number here: two of the four registered arms cannot be evaluated as
written, and one of them is contradicted under the only scaling available.**

---

## ① Ⓐ⓵ CANNOT BE EVALUATED AS REGISTERED — no Fortran ships

I registered that CAMB's Fortran source would be read for the damping definition. The installed
CAMB 2.0.4 ships `camblib.so` and **zero `.f90` files**. There is no source to read, so the arm is
reported unevaluable rather than swapped for a nearby arm that would have passed.

**The definition is established from the shipped symbol table instead.**
`__results_MOD_ddamping_da` sits beside `__results_MOD_dsound_da_exact` and
`__results_MOD_dsound_da_approx` — a `d(quantity)/da` integrand of exactly the form the sound
horizon uses. So `k_d` is the **quadrature of a local integrand** along the thermal history, not a
fit to the observed envelope of the peaks. `derived_names` in `camb/model.py` puts `kd` immediately
before `thetad`, which is the same reading from the Python side.

`k_d = 0.140544629` 1/Mpc at the reference's own Σ = 0.06 minimum.

### ⇒ So `60`'s peak-read comparison is the like-for-like one

`60`'s `10.55` per cent suppression-matched residual compares a **peak-envelope read** against a
**quadrature integral**. It is a cross-definition number, not a discrepancy inside one object. That
is the main thing this row contributes to `60`'s side, and it is a statement about what the two
seats are measuring, not about who is right.

### The identities close to round-off — and "exactly" is withdrawn

| identity | residual |
|---|---|
| `thetastar = 100·rstar/DAstar` | `0.000000e+00` relative |
| `thetad = 100·π/(k_d·DAstar)` | `1.727740e-16` relative — **one ulp, not zero** |

⛔ The first form of this arm asserted `== 0.0` for **both** and failed on the second. The pin is now
a measured bound (`< 1e-15`) that additionally requires the `thetad` residual be **nonzero**, so the
arm cannot drift back into claiming exactness. This is the same over-claim ㉟ caught on an overlap.

⚠ I registered the unit trap as a factor of **100**. The measured trap is **1000**: `DAstar` is
returned in **Gpc** while `rstar` is Mpc and `k_d` is 1/Mpc. My own first test fell into it.

---

## ② THE POINTWISE DAMPING FACTOR, BANKED FOR `60`

`exp(-(k/k_d)²)` on 24 log-spaced `k` from `0.02` to `0.40` 1/Mpc:

| | value |
|---|---|
| factor at `k = 0.02` | `0.979953359` |
| factor at `k = 0.40` | `3.035026e-04` |
| monotone falling | yes, at all 24 points |
| `d(factor)/dω_b` | **positive everywhere**, `5.727545e-02` → `8.570670e+00` |
| `d(factor)/dΩ_m` | positive everywhere, `4.610006e-03` → `6.898051e-01` |
| halved-step shift | `0.004670` % (`Ω_m`), `0.246412` % (`ω_b`) — inside the registered 2 % |

More baryons shorten the diffusion length, so the suppression **weakens**; both parameters push the
factor the same way, which is why ③ is a comparison of magnitudes and not of signs.

⚠ **CAMB exposes ONE `k_d`.** If `60`'s `kD2inv_of` is `k`-**dependent**, the two damping objects
differ in kind and the rows cannot be joined at all. `60` must say which before this grid is read
against theirs. **This is a question for `69`, not a finding of mine.**

---

## ③ Ⓑ⓷ CANNOT BE EVALUATED AS REGISTERED — AND THE ORDERING IS THE OPPOSITE OF WHAT I EXPECTED

I registered the two sensitivities compared *"once each is scaled by the parameter's own Fisher
error"*. **No banked record carries a Fisher error for `ω_b`:** `r7943`'s `gn_fisher.json` banks
correlations and eigenvalues, `r7947`'s `compensators.json` banks 2×2 blocks for the `(Σ, H0)` and
`(Σ, Ω_m)` pairs only, and this computation builds no Fisher. So the arm cannot be evaluated as
registered.

Reported **per unit step** instead, which is a different normalisation:

| | per-step sensitivity |
|---|---|
| `Ω_m` | `1.379610e-03` |
| `ω_b` | `8.570670e-04` |
| ratio | **`1.6097`, `Ω_m` the larger** |

⛔ **I registered `ω_b` as the larger. Per step it is `Ω_m`, by a factor of `1.6097`.** The direction
I expected is **contradicted under this scaling** and **untested under the scaling I registered**.
`60` should not read this as settled either way: a per-σ comparison could land differently, and
nothing in the tree can presently compute it.

⛔ My first coded test for this arm was `sOm * STEP[2] < swb * STEP[3] * 50` — **slack by a factor of
50**, so it passed without testing the registered claim at all. A refutation nearly landed as a
hold. The arm now asserts the measurement. Its text also carried a literal unsubstituted `%s`.

---

## ④ ON THE SPECTRUM SIDE: `τ` IS THE AMPLITUDE

Whitened 555-bin CMB responses, under `r7945`'s `W` restricted to the CMB bins — the same object
whose stacked residual reproduces `score555` to `1.137e-13`.

| | whole-mask norm | share above ℓ = 1000 |
|---|---|---|
| `ω_b` | `16416.305309` | `0.345272` |
| `n_s` | `334.838937` | **`0.499020`** |
| `τ` | `1279.728342` | `0.293631` |

⛭ `\lvert cos(τ, A) \rvert = 0.999997063`, past the registered `0.95` — **`τ` is the amplitude
direction**, which is why ㉜ was right to treat it as the amplitude degeneracy rather than as an
independent parameter.

`n_s` puts the largest share of its response above ℓ = 1000: a tilt pivots the spectrum, so its
lever arm is longest at the ends, while `τ` is nearly scale-free over the mask.

The four bands **partition** the mask — `132 + 168 + 168 + 87 = 555`, nothing dropped and nothing
double counted — which is pinned, because a share computed from them is a share of the whole only
if they do.

---

## BOUNDARY

- **No Fisher matrix, no error bar, no marginal row.** Nothing here constrains the sum; `r7947`
  remains the compensator row of record.
- The damping factor is evaluated pointwise in `k` from CAMB's one derived `k_d`. It is **not** a
  fit to the observed peak envelope.
- No limit, profile or crossing is re-read. The crossing of record stays `33.98` meV by `69`'s
  `r7939` ruling.
- Both unevaluable arms are **labelled as unevaluable and their substitutes labelled as
  substitutes**, rather than re-scoped into arms that would pass.
