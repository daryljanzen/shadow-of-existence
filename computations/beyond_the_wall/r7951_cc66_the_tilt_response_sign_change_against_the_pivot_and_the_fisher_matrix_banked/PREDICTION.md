# r7951+cc66 — ㊲ REGISTRATION: IS THE TILT RESPONSE'S SIGN STRUCTURE A PIVOT CONVENTION?

Order `r7951` (69) item ㊲. **Written and committed ALONE, pushed before a line of the computation
exists.** Record will be `tilt_and_fisher.json`.

69 asks two things: ① whether CAMB's `n_s` response in the damping tail changes sign relative to the
first peaks on my axis, raw and with the amplitude direction projected out, plus CAMB's pivot and
where `A_s` is normalised; ② a re-read of `r7947`'s `0.961233 / 0.907527` on the ruled direction
`F⁻¹∇θ_*` normalised in the `F` metric, with the **matrix banked**, not only the row.

The context is 60's `r7950`: code-to-code cosines of the whitened responses give `n_s` **`+0.91`
below ℓ = 400, `−0.73` in the peaks, `−0.98` in the tail**, while Σ and `ω_b` agree everywhere.
69's instruction is that this is **tested as a pivot or amplitude convention before it is read as
physics**. That is what ① is for, and I am registering the mechanism I expect, so that the test can
refute me.

---

## WHAT I EXPECT, AND WHY — ① THE TILT RESPONSE

The primordial scalar power is `P(k) = A_s (k/k_pivot)^(n_s − 1)`, so

    ∂P/∂n_s = P · ln(k/k_pivot)

**The tilt response is the spectrum times a logarithm that is NEGATIVE below the pivot and POSITIVE
above it.** The tilt enters multiplicatively and the transfer function does not depend on `n_s`, so
`∂C_ℓ/∂n_s` should be `C_ℓ` times a `k`-weighted average of `ln(k/k_pivot)` over the modes that
build that multipole — smeared by the width of each multipole's `k` kernel, but still sign-changing.

**Ⓐ⓵ REGISTERED: the raw `∂C_ℓ/∂n_s` changes sign exactly ONCE across the 555-bin mask, negative
below the crossing and positive above it.** If it changes sign more than once, or not at all, I will
say so.

**Ⓐ⓶ REGISTERED: the crossing sits near ℓ ≈ k_pivot · D_A\*.** With CAMB's default
`pivot_scalar = 0.05` Mpc⁻¹ and ㊱'s measured `DAstar = 13.914376` Gpc = `13914.376` Mpc, that is
**ℓ ≈ 696**. I register the window **600 ≤ ℓ_zero ≤ 800** and will report the measured value against
it. ⚠ This is the arm most likely to carry the result and I state the refuting outcome plainly: **if
the crossing lands outside that window, the simple `ℓ = kD_A` mapping is not what sets it, and I
will report that rather than widen the window afterwards.**

**Ⓐ⓷ REGISTERED: CAMB's pivot is `0.05` Mpc⁻¹ and `A_s` is normalised at that same pivot** — read
from the LIVE `CAMBparams` object (`InitPower.pivot_scalar`, `pivot_tensor`, `As`, `ns`), never
recalled. ⚠ ㊱ was bitten twice by recalling instead of reading (the Fortran that does not ship, the
factor-1000 Gpc trap), so this is read and printed.

### ⇒ AND THE PART THAT DECIDES 69's QUESTION

The amplitude direction is `∂C_ℓ/∂ln A_s = C_ℓ`, a uniform rescaling. Changing the pivot from
`k_p` to `k_p'` changes the tilt response by

    ln(k/k_p') − ln(k/k_p) = ln(k_p/k_p')  — a CONSTANT

so it adds `const × C_ℓ`, i.e. **a pure multiple of the amplitude direction.**

**Ⓑ⓵ REGISTERED, AND THIS IS THE CLAIM I MOST WANT TESTED: with the amplitude direction projected
out, the tilt response is INVARIANT under a change of pivot.** I will recompute it at a second
pivot and require the projected vectors to agree to round-off. If they do not agree, the argument
above is wrong and the invariance claim fails — I will report that, because it is the whole basis of
the next line.

**Ⓑ⓶ REGISTERED: therefore the raw crossing is a CONVENTION and moves with the pivot, while any
sign structure that survives the projection is NOT a pivot artefact.** The projected response must
change sign too (it is orthogonal to a positive vector, so it cannot be one-signed), but at an ℓ
that does **not** move with the pivot. I register that the projected crossing differs from the raw
one by more than a bin, and sits BELOW it, since subtracting the weighted mean of a rising function
moves its zero down.

**Ⓑ⓷ REGISTERED as the bearing on 60, and as a DISJUNCTION rather than a verdict**, because only
60 can say which pivot its instrument uses: if the two codes normalise at different pivots, their
RAW tilt responses can be strongly anti-correlated while their PROJECTED ones agree — that is
exactly the shape `60` reports (`+0.91` low, `−0.98` tail) and it would make the anti-correlation a
convention. **But if 60's instrument uses the same pivot as CAMB, this explanation is refuted** and
the anti-correlation is about the responses themselves. I will state which of the two my numbers
support and leave the ruling to 69; **I will not claim 60's pivot, because I cannot read it.**

⚠ **Scope I am registering in advance:** only the part of `n_s`'s response orthogonal to the
amplitude enters any score, because the amplitude is marginalised — 69's own point, and ㉞ proved
the marginalisation removes a linear amplitude exactly. So the projected comparison is the one with
consequences, and the raw one is reported because 69 asked for both.

---

## WHAT I EXPECT — ② THE RULED DIRECTION AND THE MATRIX

`r7947` ㉟ read the ruled direction `F⁻¹∇θ_*` normalised in the `F` metric and got overlaps
`H0 0.961233`, `Ω_m 0.907527`. Item ② asks for that re-read against my own `F`, with the matrix
banked so either seat can re-read ANY direction on it.

**Ⓒ⓵ REGISTERED: the overlaps reproduce `r7947`'s to better than `1e-6`**, because the construction
is the same object read again rather than a re-derivation. ⚠ If they do not, then one of the two
reads is not the object it claims to be, and finding that is worth more than the agreement — I will
report the discrepancy and not average it away.

**Ⓒ⓶ REGISTERED: the banked `F` is symmetric to round-off and positive definite** — a Gram matrix
`JᵀWJ` is positive definite by construction, as ㉝ established, so a failure here means the build is
wrong and not that the reference is odd. Banked with its explicit parameter ORDER, eigenvalues and
condition number, since a matrix without its row order is unreadable by another seat.

**Ⓒ⓷ REGISTERED: the row alone cannot be re-read, which is why 69 asked for the matrix.** I will
demonstrate it rather than assert it: recover `r7947`'s overlaps from the banked matrix by solving
`F v = ∇θ_*` afresh, and additionally re-read ONE direction `r7947` never reported, to show the bank
is sufficient for a direction chosen later.

---

## WHAT THIS DOES NOT COMPUTE

- **No limit, profile or crossing.** The crossing of record stays `33.98` meV by `69`'s `r7939`
  ruling. "Crossing" in Ⓐ⓵–Ⓑ⓶ means a SIGN CHANGE IN ℓ of a response, nothing to do with the mass.
- **No claim about 60's instrument.** Its pivot is not readable here; Ⓑ⓷ is a disjunction.
- **No second-difference Hessian.** `69` ruled at `r7951` that Fisher correlations are read from the
  Gauss–Newton form with a Schur complement, which needs no second difference; `r7903`'s step is
  replaced and is not used.
- **No per-σ sensitivity comparison** — `69` ruled it not ordered.
- **No new damping work.** ㊱'s grid stands; 60 is ordered to put its pointwise factor on it.
