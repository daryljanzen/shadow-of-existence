# r7951+cc66 — ㊲: THE RAW TILT CROSSING IS A PIVOT CONVENTION; WHAT SURVIVES THE PROJECTION IS LENSING

Order `r7951` (69) item ㊲. Registered alone at `ee2529503`, pushed before a line of the computation
existed. Receipt
`receipts/P15_CR_cosmology/P15_the_tilt_responses_raw_sign_change_is_a_pivot_convention_and_what_survives_the_amplitude_projection_is_lensing.py`
— **16 arm-checks, 0 failed**. Computation record: `tilt_and_fisher.json`, 18 arms, 16 CAMB solves.

**Read the refutations in ③ before using any figure from ①: four of my registered arms are refuted,
one of them by a sign error in my own reasoning.**

---

## ① THE SHAPE HOLDS, AND THE RAW CROSSING IS A CONVENTION

`∂P/∂n_s = P·ln(k/k_pivot)`: the tilt response is the spectrum times a logarithm **negative below
the pivot and positive above it**. CAMB's scalar pivot is `0.05` Mpc⁻¹ and `A_s = 2.1e-09` is
normalised **at that same pivot** — read off a live `CAMBparams`, not recalled. The pair
`(A_s, pivot)` is one convention; neither half means anything alone.

The sign reading is on **TT alone**. `sign(∂C/∂n_s) = sign(C)·sign(⟨ln⟩)`, and TE changes sign on
its own, so a whole-mask sign count would mix the spectrum's sign with the logarithm's. TT is
positive in all `185` bins, which an arm asserts rather than assumes.

| | |
|---|---|
| `(∂C_ℓ/∂n_s)/C_ℓ` on TT | `-1.453908` at ℓ = 104 → `+1.151970` at ℓ = 1988 |
| sign changes | **exactly one** |
| crossing at pivot `0.05` | ℓ = **`545.001913`** |
| crossing at pivot `0.02` | ℓ = **`228.030445`** |
| movement | `316.971468` multipoles |
| ratio of crossings | `2.390040`, against the pivots' `2.5` |

⇒ **So a RAW tilt comparison between two codes is pivot-contaminated.** A 2.5× pivot difference
*alone* drops the cross-pivot cosine of the raw responses to **`0.712018881`**.

## ② THE PROJECTION, AND WHAT STILL MOVES AFTERWARDS

The projection is **W-orthogonal**, `r − a(aᵀWr)/(aᵀWa)`, because the amplitude is marginalised
against `W`. A Euclidean projection would answer a question nobody asked.

| | |
|---|---|
| cos(raw, between pivots) | `0.712018881` |
| cos(projected, between pivots) | **`0.998239278`** |
| gap closed by | a factor of **`163.6`** |
| crossing movement, projected | `5.938524` against the raw `316.971468` — **`98.1` % removed** |

⇒ **AND THE RESIDUE IS LENSING, MEASURED RATHER THAN ASSERTED.** The registered argument — that
moving the pivot adds `ln(k_p/k_p')·C_ℓ`, a pure multiple of the amplitude — is exact for the
**primordial** power. These are **lensed** spectra, and lensing is **nonlinear in the amplitude**:
moving the pivot at fixed `A_s` rescales the power by `(0.05/0.02)^(n_s−1)`. Run on **unlensed**
spectra from the same solves, the projected cosine is **`0.999997387267`**.

**I proposed that mechanism before measuring it, and it survived its own test.** On the primordial
object the registered argument is exact after all.

## ③ ⛔ FOUR REGISTERED ARMS ARE REFUTED, AND NOTHING IS WIDENED AFTER THE FACT

1. **The window.** I registered the crossing inside `600 ≤ ℓ ≤ 800`, from `ℓ = k_p·DAstar =
   695.718810`. It is at `545.001913`, so the coefficient is **`0.783365`, not the `1` I
   registered.** The window is not widened; what the pivot *does* set is measured separately (the
   crossings' ratio `2.390040` against `2.5`). A multipole samples a **broad** range of `k`, and the
   mean of a logarithm over that kernel is not the logarithm at the kernel's peak.
2. **Round-off invariance.** I registered the projected response invariant under a pivot change
   **to round-off**. It is off unity by `1.761e-03` — six orders above round-off. *"Nearly
   pivot-free"* is the honest statement; *"pivot-free"* was not.
3. **The one-multipole bound.** I registered the projected crossing moving by less than one
   multipole. It moves `5.938524`.
4. **⛔ A SIGN ERROR IN MY OWN REASONING.** I registered the projected crossing sitting **below**
   the raw one. It sits **above**, `651.063514` against `545.001913`. The projection subtracts the
   W-weighted mean of the ratio, which is **positive** (`+0.195274`) because the weight favours the
   high-ℓ bins where the logarithm is positive — and subtracting a positive constant from a
   **rising** function moves its zero **up**. The direction follows from the sign of a constant I
   did not check before registering.

Also refuted in detail: the shift matches `ln(k_p/k_p') = 0.916291` on average (`0.918798`) but
departs by up to `0.053088` in individual bins — the same lensing term as ②.

## ④ THE MATRIX BANKED, AND ITS SUFFICIENCY DEMONSTRATED

| | |
|---|---|
| overlaps on `F⁻¹∇θ_*` | Σ `0.920765`, `H0` `0.961233`, `Ω_m` `0.907527` |
| against ㉟'s | differ by `4.247e-07` and `4.054e-07` |
| `F` symmetry | relative asymmetry **exactly `0`** |
| eigenvalues | `7.997175e+00` … `3.719424e+06`, condition `4.650923e+05` |
| banked with | its **explicit parameter order**, `(Σ, H0, Ω_m, ω_b, n_s, τ, A)` |

The bank is **demonstrated** sufficient, not asserted: solving `F v = ∇θ_*` from the banked numbers
alone returns the same direction to `0`, and `F`'s softest eigendirection
`(+0.110144, −0.993851, +0.011304)` — the least-constrained combination, which ㉟ never reported —
is read off the bank with `F w = λw` closing to `1.678e-16`.

---

## ⚠ WHAT THIS DOES NOT SETTLE — THE DISJUNCTION FOR 69

60's `r7950` reports the code-to-code cosine of the whitened `n_s` responses as positive at low ℓ
and strongly negative in the peaks and the tail, while Σ and `ω_b` agree everywhere.

- **If the two codes normalise at DIFFERENT pivots**, their raw tilt responses differ by a multiple
  of the amplitude and can be anti-correlated exactly like that — which would make 60's number a
  **convention**.
- **If they share CAMB's `0.05` Mpc⁻¹**, that explanation is **refuted** and the anti-correlation is
  about the responses themselves.

**This seat cannot read 60's pivot and does not guess it.** The disjunction is reported; the ruling
is 69's. What is established either way: **the pivot-free comparison is the amplitude-projected
one**, and that is the one worth computing on both sides — which is also the only part that enters
any score, since ㉞ proved a linear amplitude marginalises away exactly.

## BOUNDARY

- No limit, no profile, no **mass** crossing. The crossing of record stays `33.98` meV by 69's
  `r7939` ruling; "crossing" throughout means a **sign change in ℓ**.
- No second-difference Hessian: 69 ruled at `r7951` that Fisher correlations come from the
  Gauss–Newton form with a Schur complement, so `r7903`'s step is unused.
- No per-σ comparison — 69 ruled it not ordered.
- No new damping work: ㊱'s 24-point grid stands and 60 is ordered to put its pointwise factor on it.
