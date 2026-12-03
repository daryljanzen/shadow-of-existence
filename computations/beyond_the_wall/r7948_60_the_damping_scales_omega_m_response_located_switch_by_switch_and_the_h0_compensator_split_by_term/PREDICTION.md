# r7948 (60) — PREDICTION, registered before the first number

Order `r7947` (69), items ①–③.  **Committed and pushed before any module exists.**

⛔ **WHAT WAS READ DURING SETUP, DISCLOSED SO IT CANNOT BE PASSED OFF AS A PREDICTION.**  Nothing
numeric was computed.  What was read is the instrument's source, and four STRUCTURAL facts off it,
each with its line:

- `A_REC = 1/(1 + Z_REC)` and `RB_REC = 31500 ω_b / (2.7255/2.7)^4 / (1 + Z_REC)` (331–332), and
  `Rb_of = CubicSpline(eg, RB_REC * (ag / A_REC))` (641).  **The two factors of `(1 + Z_REC)`
  cancel**, so the baryon loading the diffusion integral uses carries no `z_*` at all.
- `taup_of` is built from `xe_history(Hrec, OMBH2, _YP, …)` (1020–1034): `z_*` is not an argument.
- `_kD2inv` integrates `(R²/(1+R) + POLC) / (6 (1+R) τ′)` on `_egrid` (1277), and
  `_rD = sqrt(_kD2inv[_gi])` with `_gi = argmax(τ′ e^{-τ})` (1279) — **the value AT the visibility
  peak**, not a weighting over the visibility.
- `D_M = eta_0 - eta_rec` with `eta_rec = interp(A_REC, …)` (643–645), while the damping angle's
  projection is `eta_0 - ETA_LS` with `ETA_LS` the visibility peak (1080).  **Two different
  last-scattering epochs live in the same file, one from the literal and one from the visibility.**
- And from `r7946`'s record, already published: `d ln θ_d/dΩ_m` is `+0.517985` here against CAMB's
  `+0.362126`, `43.0398` per cent apart, where `z_eq` agrees to `0.4368` and `θ_*` to `5.0209`.

Every number below is a PREDICTION about what the measurement will say, not a reading.

---

## ① THE CAUSE OF THE `43` PER CENT, SWITCH BY SWITCH

**Ⓐ⓵ — STRONG, and it contradicts the order's own framing of (a).**  `z_* = 1089.9` is inert for
`θ_d`: it cannot be the cause, because it does not enter `θ_d` at all.  The cancellation above is
exact in the baryon loading, and `τ′`, the visibility and the diffusion integral never see it.  So
switching (a) to its faithful form — the recombination redshift COMPUTED, which this instrument
already has as `1/a(ETA_LS) − 1` — will move `d ln θ_d/dΩ_m` by less than the step check's own
noise, which I register as under `0.5` per cent of the gap.
⌗ **Reachable negative:** any move above that refutes it, and the refutation would mean `z_*`
reaches the diffusion path by a route this reading of the source missed — which is the useful
outcome either way.
⚠ `z_*` is NOT inert for `θ_*`: `r_s` is cut at `a = A_REC` and `D_M` is measured to `eta_rec`.  So
(a) is a fidelity item on the GEOMETRY, which `r7946` ③ measured as agreeing to `5.0209` per cent.
**This registration does not withdraw (a) as a fidelity item; it predicts (a) is not THIS defect.**

**Ⓐ⓶ — WEAK, and the one I expect to carry it.**  (b), the diffusion length read at the visibility
PEAK rather than weighted over the visibility, closes more of the gap than (c) does.  The reason to
expect it: the peak is a single `argmax` index on a grid, so the whole `Ω_m`-dependence of the
visibility's WIDTH and SHAPE is discarded, while (c)'s projection is a smooth background integral
whose `Ω_m`-dependence the instrument already gets right to `5` per cent in `θ_*`.
⌗ I register this WEAK and not strong because the width's own `Ω_m` response is unmeasured here, and
a weighting can move a quantity by less than the thing it weights.

**Ⓐ⓷ — NONE.**  No call on whether any single one of the three closes the gap to under `5` per cent.
The measurement decides, and a partial closure by two of them together is a live outcome I am not
excluding in advance.

**Ⓐ⓸ — STRONG.**  Each switch, in its faithful form, moves `θ_d`'s LEVEL as well as its response, so
the comparison stays on LOG derivatives throughout and no level is compared across the codes.

## ② THE `H0` COMPENSATOR, TERM BY TERM

**Ⓗ⓵ — STRONG.**  On the CMB term alone, `H0` is the cheaper compensator in the instrument — that
is `r7946`'s `Ⓥ⓺` already measured, and this item re-reads it as the first of three nested blocks,
so the nesting has a check on it rather than a fresh claim.

**Ⓗ⓶ — WEAK.**  The term that makes `H0` EXPENSIVE is the BAO term, not the lensing half.  The
reason to expect it: the BAO ratios are distance ratios against the ruler, so they constrain `H0`
directly and sharply, while the lensing half's own `Σ` information was measured at `r7909` to sit in
the unlensed response rather than in the operator.
⌗ **Reachable negative:** if the lensing half alone flips it, the call is refuted and the answer is
better than the call, because `r7942` already measured the lensing half as what BREAKS `Σ`'s
degeneracy with `ω_b` and the tilt.

**Ⓗ⓷ — STRONG.**  Every reduced block is positive definite after the nuisances are removed by the
Schur complement, at every one of the three term sets, and the conditional `σ(Σ)` is identical
between a term set's own two reduced blocks — the control `r7946` used and the thing that says the
reduction is arithmetic rather than a re-fit.

## ③ THE REPAIR

**Ⓡ⓵ — STRONG.**  The switch is byte-identical with it off, on both arms, asserted by a gate that
compares a spectrum rather than by reading the default.

**Ⓡ⓶ — NONE on the crossing.**  I register NO call on where the calibrated crossing lands against
`200.04` meV, and no call on the sign of its move.  A repair that improves the damping response can
move the limit either way, and a registered expectation here would be a wish.

**Ⓡ⓷ — WEAK.**  With the repair on, the `Ω_m` tail cosine between the codes rises above the
`−0.0387` `r7946` measured — but **not** above `+0.5`: the tail carries the polarisation source
terms the instrument is on record as missing, and one scale cannot repair a missing source.

**Ⓡ⓸ — STRONG.**  The GN row's `Σ`-`Ω_m` sign does not flip on this repair alone.  The sign
difference survived the basis, the step, the locus, the function and the acoustic angle at `r7944`;
a damping-scale response is a `43` per cent change in one background scalar's derivative, and that
is not the size of thing that reverses a correlation's sign.
⌗ **Reachable negative:** if it does flip, that is the revision's finding and `r7947`'s standing
default is discharged in one step.

---

## HOW THIS CAN FAIL HONESTLY

- One process per point, each carrying its own switches in its environment, because
  `ACOUSTIC_two_arm` builds its background AT IMPORT — the error `r7946` made and reported.
- A gate asserts each point's background carries the switches that point was asked for, and not the
  defaults.
- Threads pinned to one, so no reading is a timing.
- Every step read with its own halving check, and every derivative reported as a LOG derivative.
