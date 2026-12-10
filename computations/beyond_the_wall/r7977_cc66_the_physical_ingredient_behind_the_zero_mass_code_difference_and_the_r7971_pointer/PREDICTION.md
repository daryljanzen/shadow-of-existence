# r7977 (cc66) — ㊻: what physical ingredient the zero-mass code difference looks like, and the r7971 pointer

Order: `FOR_CC66.md` ⚑ `r7977` (69), item ㊻, two items. **Registered before a line of either
instrument exists.**

## What I have ALREADY OBSERVED, stated so the registration is honest

I have read `r7976`'s `RESULT.md` and `project.json` before writing this. So the following are
**inputs, not predictions**, and no call below is about them:

- `Δ = A·m_instrument − A_ref·ref` at the one shared cosmology (Σ = 0, `H0 = 68.0372665`,
  `Ω_m = 0.30267205`, `ω_b = 0.0222067339`, `n_s = 0.9572983225`, `τ = 0.0559551232`), with
  `|Δ|_F = 7.33148292` against the residual's `|r|_F = 23.21674301`.
- Δ's projection on the surviving Σ direction is `−0.70424672`, **opposite** in sign to the
  residual's `+0.79143453` and `88.98` per cent of it.
- Δ's additive table: largest block **TT** (`−0.52180476`), largest range **ℓ < 800**
  (`−1.12352216`); TE `+0.12430899`, EE `−0.30675094`.
- 60 reports the open question I am being asked about: the residual's pull is largest in TE while
  Δ is largest in TT, and `r7976` names no cause for it.
- `camb_zero_mass.npz` carries `ref_full` (613 bins) and `point` (6), so the reference side of Δ
  costs **no solve**; the instrument side is rebuilt from the instrument's own module.

## The STOP, spent before any fit

**If my reconstruction of Δ does not reproduce `r7976`'s own two banked figures, nothing else in
this item runs.** `|Δ|_F` must match `7.331482922268149` and Δ's projection `−0.7042467151104972`,
both to `1e-9` relative. A fit of a vector I cannot first rebuild is a fit of a different vector,
and the whole of item ① is a statement about 60's Δ and not about one of my own making.

## ① The templates, and what I register about them

Δ whitened, restricted to **ℓ < 800 in TT and TE** (the order's window). Templates are CAMB
derivatives at that same cosmology, each one built by my own caller, which must first reproduce
`ref_full` from `camb_zero_mass.npz` to `1e-12` relative so that the templates and Δ's reference
side come from one configuration. The parameter set: `H0`, `Ω_m`, `ω_b`, `n_s`, `τ`, `Σ`. The
ingredients outside it: the acoustic angle `θ*` at fixed physical densities; the recombination
history, as the model switch AND its fudge factor, with the visibility width I actually obtain
reported rather than assumed to be an independent knob; `Y_He`; `N_eff`; the lensing amplitude
`A_L`; and the reionisation history at fixed `τ` (the width, `Reion.delta_redshift`).

- **Ⓐ⓵** The six-parameter span alone takes **less than half** of Δ's norm in that window. *Weak
  negative: if a parameter shape explained it, the two codes would agree after a refit, and the
  whole code-difference question would already have been closed by one.*
- **Ⓐ⓶** Among the non-parameter ingredients, the **recombination** pair (model switch and fudge)
  takes the largest single fraction. *This is the registered guess at the answer and the one most
  likely to be wrong.*
- **Ⓐ⓷** `θ*` alone takes a larger fraction than any single one of the six parameters.
- **Ⓐ⓸** The joint fit over every template leaves **less than 30 per cent** of Δ's norm unexplained.
- **Ⓐ⓹** `A_L` takes **under 5 per cent** alone, the window being below where lensing bites.
- **Ⓐ⓺** `Y_He` and `N_eff` each take **less** than the recombination pair.
- **Ⓐ⓻** The window's TT and TE halves are NOT explained by one template in common: the
  best single template for TT alone and for TE alone are **different** templates. *This is the
  shape of 60's open TE-against-TT question, and a negative here would be the cleaner answer.*

Reported for each template: the fraction of Δ's norm it takes alone, its fraction in the joint fit,
and what is left over. Fractions are of the **whitened** norm in the window, and a template's
"alone" fraction is a one-template least squares, so the alone-fractions are NOT a partition and
will not be summed as one.

## ② The r7971 pointer, as 69 ruled

One line added to the landed `r7971` INDEX row pointing forward to the `r7975` row, **with every
figure in it left exactly as measured**. No recomputation, no restatement of its conclusion in
place: the row stays a record of what was measured then, and the pointer sends a reader to the
correction.

## Budget and idempotency

**At most 30 CAMB solves**, one closed run. Each solve is cached to `templates.npz` keyed by its
ingredient and step, and a re-run skips a cached key, so an interrupted run resumes rather than
restarts. Steps are declared in the module and recorded in the output; derivatives are one-sided
unless the record says otherwise.

**No limit, no crossing and no width is formed.** Nothing of 60's is recomputed except Δ itself,
and that only to reproduce 60's own two figures before using it.
