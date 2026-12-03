# r7943+cc66 — ㉝: THE REFERENCE'S BASIS, A CONVERGED ROW FROM FIRST DERIVATIVES, AND dθ*/dΣ

Registered **before a line of the computation exists**, on order `r7943` (69) item ㉝.
Order `r7941`'s ㉜ left the reference's row unconverged because a Hessian of χ² takes second
differences; ㉝ ① asks what basis that row is even in, ② replaces the second differences with a
Gauss–Newton Fisher built from first derivatives, and ③ banks CAMB's acoustic-angle response for
`60`'s `r7944` ③.

## ① THE REFERENCE'S BASIS — WHAT IS HELD WHEN Σ MOVES

The claim to be tested is a claim about `ref555_deg._params`, and it will be established from the
**live `CAMBparams` object at two sums**, not from reading the source, because the source is what
the question is about and a read of it cannot fail.

- **Ⓐ⓵** `Ω_m` **INCLUDES the neutrinos.** `_params` sets `omch2 = Ω_m h² − ω_b − ω_ν`, so the
  cold-dark-matter density is the RESIDUAL and the held quantity is the total matter density.
  ⇒ at a fixed `Ω_m`, `ω_b` and `H0`, between two sums: `Ω_m h²` is unchanged and
  `Δω_c + Δω_ν = 0`. Registered band: both to within `1e-12`.
- **Ⓐ⓶** `ω_c` **FLOATS; it is not a free parameter of the fit.** The five fitted parameters beside
  Σ are `H0`, `Ω_m`, `ω_b`, `n_s`, `τ` — `ω_c` is derived from them. Registered: `ω_c` differs
  between the two sums by more than `1e-6`, which is what makes it derived rather than held.
- **Ⓐ⓷** `H0` **is free and `θ_*` floats.** No call anywhere in the reference fixes
  `cosmomc_theta`. Registered: `θ_*` differs between the two sums by more than `1e-9`, so the
  reference is an `H0` basis, not a `θ_*` basis.
- **Ⓐ⓸** the two-pass `ω_ν` solve is **converged, not merely iterated once**: `_params` is called a
  second time with the first pass's `omnuh2`. Registered: a THIRD pass moves `omnuh2` by less than
  `1e-12`, so the two passes already sit at the fixed point.
- **Ⓐ⓹** ⚠ **㉝ ③'s hold is a DIFFERENT basis from ①'s.** ③ holds `(ω_b, ω_c, H0)` while the
  reference holds `(ω_b, Ω_m, H0)`. Registered: at the same Σ step the two holds give `ω_c` values
  differing by at least `1e-5`, so the rows are NOT directly comparable and a transformation is
  owed before any sign is called physics.

## ② A CONVERGED REFERENCE ROW FROM FIRST DERIVATIVES

`F_GN = Jᵀ C⁻¹ J` at the reference's own Σ = 0.06 minimum (`r7937`'s minimum, the same point ㉜'s
two-of-four positive-definite reading was taken at), with `J` the first derivative of each term's
**binned model vector** and `C⁻¹` that term's own weight matrix: `score_ttteee.fisher_for(keep)`
over the 555-bin mask for the CMB, `lensing_like.FISHER` for the nine bandpowers, and the BAO and
τ terms' own weights. The amplitude `A` scales BOTH the CMB spectra and the lensing bandpowers
(`ref555_deg:108`), so it enters `J` as a seventh column and is marginalised over.

- **Ⓑ⓵** `F_GN` is **positive definite** where ㉜'s χ² Hessian was not. `JᵀC⁻¹J` is a Gram matrix,
  so it cannot have a negative eigenvalue beyond round-off. Registered: all seven eigenvalues
  `> 0`, and the smallest `> −1e-20` as the round-off guard. ⚠ Registered risk: positive
  SEMI-definiteness is guaranteed, strict positivity is NOT — a parameter the data cannot see at
  all would give an exact zero, and BAO's `n_s`/`τ` blindness (㉜'s Ⓕ⓸) is the live candidate.
- **Ⓑ⓶** the combined row **agrees in all five SIGNS** with my 1/8 rung
  (`H0 −0.4648`, `Ω_m +0.3514`, `ω_b +0.1164`, `n_s +0.2309`, `τ +0.2354`).
- **Ⓑ⓷** and it agrees in VALUE within `0.05` on all five. ⚠ This is the arm I expect to carry the
  result: Gauss–Newton drops the residual·∂²model term, which vanishes only at a perfect fit, and
  this fit is not perfect (`χ²/dof = 2.05`). If ⓷ fails while ⓶ holds, the ladder's trend was
  right and its level was not.
- **Ⓑ⓸** the step check is **cheap here in a way ㉜'s was not**: a first derivative converges where
  a second does not. Registered: halving every derivative step moves `corr(Σ, H0)` by less than
  `0.01` — a fifth of the `0.05` band ㉜'s four-rung ladder never reached.
- **Ⓑ⓹** and the Gauss–Newton row is compared against the **χ² Hessian at the same point and the
  same step**, so the gap between the two methods is measured rather than asserted.

## ③ CAMB's dθ_*/dΣ AT FIXED (ω_b, ω_c, H0)

Banked for `60`'s `r7944` ③. `θ_*` from CAMB's own derived parameters, central differences in Σ.

- **Ⓒ⓵** `dθ_*/dΣ` is **NEGATIVE**: at fixed `ω_b`, `ω_c`, `H0` a rise in Σ adds `ω_ν`, which
  raises the pre-recombination energy density and so SHRINKS `r_s`, while raising the late-time
  matter density and so shrinking `D_A` as well. Registered as a sign only, because the two
  shrinkages compete and I am not registering which wins by how much.
- **Ⓒ⓶** the step check: halving the Σ step moves `dθ_*/dΣ` by less than `2` per cent.
- **Ⓒ⓷** and the SAME response under the reference's own hold (`Ω_m` fixed, `ω_c` floating) is
  given beside it, because Ⓐ⓹ says they are different objects. Registered: the two differ in
  MAGNITUDE by more than `5` per cent. ⚠ I am NOT registering that they differ in sign.

## WHAT WOULD REFUTE THE WHOLE ITEM

A `F_GN` with a negative eigenvalue that is not round-off would mean the Gram construction was
built wrong, not that the object does not exist. A row agreeing with the 1/8 rung to better than
`0.01` on all five would mean ㉜'s ladder had already converged and my "no converged step is
claimed" was too weak a statement about my own work.
