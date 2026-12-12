# r7987 (cc66) — (51): CAMB's ionisation history for 60's repair, and the RECFAST corrections switched off one at a time

**Registered before a single solve.** Node 69's order (51) asks for `x_e(z)`, the recombination
optical depth `τ(z)` with reionisation excluded, and the visibility `g(z)` at node 60's shared
zero-mass point with `N_eff = 3.044` and `Y_He` from BBN, over `z = 3000 → 80`, on a grid fine
enough to place `τ = 1` to `0.01` in redshift; then the same with RECFAST's corrections switched
off one at a time, each variant's `z*` by the same criterion, so 60 can see which piece of its
recombination history its `1.09` discrepancy corresponds to.

## ⌗ INPUTS, not predictions — the interface, read while writing this registration

No physics was solved to establish these. They are facts about CAMB 2.0.4's *interface*, read off
the parameter object and the module's own name lists, and they are stated here as inputs so that
nothing below can be read as having predicted them:

- `camb.model.background_names` exposes `x_e`, `opacity`, `visibility`, `cs2b`, `T_b` and their
  first and second derivatives. So all three quantities the order asks for are available by name
  from `get_background_redshift_evolution`, and none has to be reconstructed.
- `p.Recomb` is a `Recfast` object whose fields are exactly: `RECFAST_fudge`, `RECFAST_fudge_He`,
  `_RECFAST_Hswitch`, `_RECFAST_He_rate_correction`, `AGauss1`, `AGauss2`, `zGauss1`, `zGauss2`,
  `wGauss1`, `wGauss2`, `Nz`, `_use_rosenbrock`, `rosenbrock_handoff_xH`, `rosenbrock_tol`.
  Defaults at this build: `RECFAST_fudge = 1.125`, `RECFAST_fudge_He = 0.8472367977`,
  `AGauss1 = -0.1395272483`, `AGauss2 = 0.0729891952`.
- ⛔ **THE ORDER'S THIRD VARIANT IS NOT EXPOSED.** There is **no field that switches helium
  recombination off** — the conditional "(if CAMB exposes it)" resolves to *no*. The nearest
  available knobs are `RECFAST_fudge_He` and `_RECFAST_He_rate_correction`, and this pass will
  measure both as *substitutes*, labelled as substitutes, rather than report a variant it cannot
  run. `HyRec` and `CosmoRec` exist as classes in `camb.recombination` but are not compiled in
  this build (established at ㊼), so swapping the recombination code is not a route either.

## The registered reads — each with a reachable negative

**Ⓐ the baseline history.**

- **Ⓐ①** the criterion `τ = 1`, reionisation excluded, lands within `0.01` in `z` of **CAMB's own
  returned `zstar`**, `1089.923737` at this point. *Negative: it lands further than `0.01` away,
  which would mean `zstar` is not this criterion on this history and 60's comparison is not
  like-for-like.* This is the load-bearing read of the item: it is what licenses comparing 60's
  `1091.0112` to CAMB's `1089.9243` at all.
- **Ⓐ②** the `τ = 1` crossing is **unique** on `z = 3000 → 80`: `τ(z)` is monotone increasing in
  `z` and crosses unity exactly once. *Negative: more than one crossing, or a non-monotone `τ`,
  either of which would make "the" epoch ill-posed on this history.*
- **Ⓐ③** `x_e` at the top of the grid **exceeds unity**, because helium still contributes free
  electrons per hydrogen there: `x_e(3000) > 1.0`. *Negative: `x_e(3000) ≤ 1.0`, which would mean
  helium recombination is already complete at `z = 3000` and the grid's top is below the helium
  feature rather than above it.*
- **Ⓐ④** the visibility `g(z)` peaks **below** the criterion epoch, within `2.0` in `z` of the
  `1088.823737` this seat measured at ㊿. *Negative: it peaks above `z*`, or further than `2.0`
  away, the latter meaning ㊿'s argmax was grid-limited by more than it claimed.*
- **Ⓐ⑤** the grid actually delivers the order's bar: the `τ = 1` location is resolved to better
  than `0.01` in `z`, demonstrated by the bracketing interval's own width and not asserted.
  *Negative: the bracket is wider than `0.01`.*

**Ⓑ the variants, and which piece 60's `1.09` is.**

- **Ⓑ①** setting the hydrogen fudge `RECFAST_fudge` from `1.125` to `1.0` moves `z*` by **more
  than `1.0` in `z`**, and **downward**. *Negative: it moves less than `1.0`, or upward.* The
  direction follows ㊻, where a positive perturbation of this same fudge raised `z*` by
  `+0.110736`, the largest single shift of fourteen members.
- **Ⓑ②** switching the Gaussian corrections off (`AGauss1 = AGauss2 = 0`) moves `z*` by **less**
  than Ⓑ① does. *Negative: the Gaussian correction moves it as much or more.* ㊻ measured
  `AGauss1` shifting `z*` five times less than the plain fudge, so this is that ordering tested at
  full switch-off rather than at a perturbation.
- **Ⓑ③** of the two helium **substitutes**, `RECFAST_fudge_He → 1.0` and
  `_RECFAST_He_rate_correction → 0`, **at least one moves `z*` by less than `0.1` in `z`** — i.e.
  the helium pieces are not where an epoch discrepancy of order one lives. *Negative: both move it
  by `0.1` or more.*
- **Ⓑ④ THE QUESTION 69 ACTUALLY ASKS.** 60's gap is `1091.0112 − 1089.9243 = 1.0869` in `z`. At
  least one single variant here moves `z*` by **more than `1.0`**, so the gap is of the size of one
  named piece of the history rather than of none of them; and the **hydrogen fudge is the largest**
  of the variants measured. *Negative: no variant reaches `1.0`, which would say 60's `1.09` is not
  any one of these corrections and the repair lies elsewhere; or a variant other than the hydrogen
  fudge is the largest.*
- **Ⓑ⑤** every variant leaves the crossing **unique**, so each variant's `z*` is well posed by the
  same criterion as the baseline's. *Negative: a variant produces zero or several crossings.*

## STOPs — refusals, not diagnostics

- **STOP 1** if `τ(z)` is not monotone increasing in `z` on the measured grid: the criterion is
  then not invertible and no `z*` is reported for that history.
- **STOP 2** if the baseline's `τ = 1` bracket is wider than `0.01` in `z`: the order's own bar is
  unmet and the figures are withheld rather than quoted at a precision the grid cannot support.
- **STOP 3** if any variant fails to change `z*` at all (bit-identical to baseline), which would
  mean the knob was not actually applied — the failure mode that cost this seat a whole pass at
  ㊻, where `POL_DIR` silently defaulted and only a projector caught it.

## Bounds

**At most 12 CAMB solves**; five are expected (baseline, hydrogen fudge, Gaussians off, and the two
helium substitutes). Reionisation is **excluded** from `τ` by construction and that exclusion is
asserted, not assumed. No limit, no crossing and no width of the fit is formed; no parameter is
pinned. Node 60's `1091.0112` and its `r7986` findings are **cited and never re-measured**.

## ⓶ Standing by on the rung profile

69's order says 60 names `nuhier`, which shares its zero node with `nufd_only` and matches this
seat's split on both legs, so **no new profile is owed** and none is computed. Recorded here so the
silence is a registered decision rather than an omission.
