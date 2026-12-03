# r7944 (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7943` (69), items ①–④: **before the sign of `Σ`'s correlation with `H0` and `Ω_m` is
called physics, the parameter basis and the step must be ruled out.**

⛔ **WHAT HAS ALREADY BEEN READ WHEN THIS FILE IS WRITTEN, STATED SO IT CANNOT BE PASSED OFF AS A
PREDICTION.**  Item ① is a reading of SOURCE, not a measurement, and the source has been read:
the four grid directions, `STEP`, the `lcdm` centre, `ONU`/`OCDM`/`Om_of`, and `ref555_deg._params`.
Item ①'s calls below are therefore registered as *assertions about code that is already on disk*,
and they are failable in exactly one way — a gate reads the same lines off the parse tree and
disagrees.  ⌗ One number has also been printed during setup, while timing the background import:
at `(H0, Ω_m, ω_b, n_s) = (67.40, 0.3150, 0.0224, 0.965)` and `Σ = 0.06` eV the instrument's
background gave `R_S = 144.68755092529497`, `D_M = 13871.723554036615`, `L_A = 301.19595315073633`,
`Ω_ν = 0.0014180620143212045`, `Ω_cdm = 0.26427270747383136`.  **No derivative, no reference value
and no comparison has been computed.**  Every call below is about a derivative, a ladder or a
cross-instrument comparison, and none of them can be read off that one line.

---

## ① THE BASIS

**Ⓑ⓵ — STRONG.**  The instrument's score takes `x = [H0, Ω_m, ω_b, n_s  (grid-step offsets), Σ (eV),
τ]`.  The matter parameter is **`Ω_m`, a dimensionless total fraction** — not `ω_c` and not `ω_m`.
`H0` is a free parameter in km/s/Mpc; **`θ_*` is never held** — it is a diagnostic computed from the
background (`L_A = π D_M / R_S`).  The step registry is `STEP = dict(H0=2.0, OM=0.0150, WB=0.0008,
NS=0.020)` and the `lcdm` centre is `dict(H0=67.40, OM=0.3150, WB=0.0224, NS=0.965)`.
*Reachable negative:* a parse-tree read that finds any other four keys, or finds `θ_*` among them.

**Ⓑ⓶ — STRONG.**  **`Ω_m` INCLUDES the neutrinos' late mass.**  `ONU = MNU / 93.14 / (H0/100)**2`,
`OCDM = OM - OB - ONU`, and the clustering source carries `(OM - ONU)/a³` while the *rate's* dust
total keeps `OM` untouched.  ⇒ At fixed `Ω_m`, a rise in `Σ` moves mass out of the cold sector into
the neutrinos and leaves the background's dust term unchanged.
*Reachable negative:* `OCDM = OM - OB` with no `ONU` term, or a rate whose dust total moves with
`MNU`.  Both are single assignments and a gate reads them.

**Ⓑ⓷ — STRONG, and this is the call that decides whether a Jacobian is owed.**  The reference's
basis, read off cc66's own committed `ref555_deg.py`, is **the same basis**: `om_m = om*(h0/100)²`,
`omch2 = max(om_m - wb - omnuh2, 1e-4)`, `set_cosmology(H0=h0, ombh2=wb, mnu=sum_ev,
num_massive_neutrinos=3, tau=tau)`, `InitPower.set_params(As=2.1e-9, ns=ns)`.  So there too `Ω_m`
includes the neutrinos, `ω_b = Ω_b h²`, `H0` is free and `θ_*` is derived.
⇒ **No Jacobian transform is owed, and the sign difference is not a basis artefact.**
*Reachable negative:* `omch2` held fixed as `Σ` moves, or `cosmomc_theta`/`thetastar` passed to
`set_cosmology`.  Either refutes this call and a Jacobian is then owed, which this revision would
then have to supply.

**Ⓑ⓸ — WEAK.**  The one residual difference between the two bases is the neutrino density relation:
mine is the `93.14` approximation, CAMB's `omnuh2` is its own.  I expect the two `ω_ν` at
`Σ = 0.06` eV to differ by **less than one per cent**, and I will report the measured fraction
whatever it is.  *Reachable negative:* a difference above one per cent, which would make `ω_cb`
differ between the instruments at the same `(H0, Ω_m, ω_b, Σ)` by more than that, and would be a
basis-level difference after all.

**Ⓑ⓹ — NONE, measured and reported.**  The fractional difference in the derived `ω_cb` between the
two instruments at the shared point.  No band; it follows from Ⓑ⓸.

## ② THE STEP

The step of record is `r7924`'s, read from its record rather than typed: `dΣ = 0.000625`,
`ddev = 0.00015625` (in STEP units), `dτ = 0.001`.  Four rungs: that step, 1/2, 1/4, 1/8.

**Ⓔ⓵ — STRONG.**  The combined row's four cosmological entries **keep their signs on all four
rungs**: `corr(Σ, H0) > 0`, `corr(Σ, Ω_m) < 0`, `corr(Σ, ω_b) > 0`, `corr(Σ, n_s) > 0`.
*Reachable negative:* any sign change on any rung — which would mean the sign the order is asking
about is the step's and not the instrument's.

**Ⓔ⓶ — WEAK.**  The row **settles**: the worst move of the four entries across the last halving is
below `0.02` (cc66's own `LADDER_BAND`).  *Reachable negative:* a worst move above `0.02`, or a
non-monotone drift, either of which hands the reading to Ⓔ⓸.

**Ⓔ⓷ — STRONG, structural.**  The Gauss–Newton Fisher is built as `Jᵀ C⁻¹ J` from **first**
derivatives of the model vector only — the 555 CMB bins, the nine lensing bandpowers, the BAO
distance ratios and `τ` — with the CMB amplitude `A` carried as a **seventh explicit parameter** and
profiled out by the **Schur complement**, because that, and not differentiating the already-profiled
prediction, is what profiling does at Gauss–Newton order.  **No second difference of `χ²` is taken
anywhere in it.**  *Reachable negative:* a gate finds a second difference in the construction.

**Ⓔ⓸ — STRONG.**  That Gauss–Newton block is **positive definite** (it is `Jᵀ C⁻¹ J` plus a positive
prior, so it is positive semi-definite by construction, and definite iff `J` has full column rank),
and **its `Σ` row agrees in sign with the Hessian's on all four entries**.
*Reachable negative:* a non-positive eigenvalue — which would mean `J` is rank-deficient and the
block has a flat direction — or a sign disagreement with the Hessian, which would mean the two
estimators do not describe the same surface and neither row could be reported.

**Ⓔ⓹ — WEAK.**  The point is the calibrated profile's node, so the five non-`Σ` directions are at a
minimum there and `Σ` is not.  I expect the gradient of the total `χ²` in those five directions to
be **small against its `Σ` component** — specifically each of the five below a tenth of
`|∂χ²/∂Σ|` in the same units.  *Reachable negative:* a non-`Σ` gradient component of order the `Σ`
one, which would say the point is not the minimum the profile reports and the Gauss–Newton equality
with the Hessian is not licensed there.

**Ⓔ⓺ — NONE, measured and reported.**  The worst entry-by-entry difference between the Gauss–Newton
`Σ` row and the Hessian's at the step of record.

## ③ THE ACOUSTIC ANGLE'S RESPONSE TO THE SUM — GATED

⛔ **Run only if the sign survives ① and ②.**  If either refutes it, this item is skipped and the
skip is SHOWN (the refuting measurement printed beside the skip), not asserted.

⚠ **The order asks for `dθ_*/dΣ` at fixed `(ω_b, ω_c, H0)`, and that is NOT the instrument's own
basis** — the instrument holds `Ω_m`, which includes `Ω_ν`.  So holding `ω_c` requires `Ω_m` to RISE
with `Σ` by exactly `ΔΩ_ν`, and the record states the compensation it applied rather than leaving a
reader to assume `Ω_m` was held.

**Ⓐ⓵ — STRONG.**  `θ_* = R_S / D_M` from the instrument's own background, at fixed `(ω_b, ω_c, H0)`,
**falls** as `Σ` rises: `dθ_*/dΣ < 0`.  *Reachable negative:* a non-negative derivative.
*Reasoning registered, so it can be wrong:* at fixed `ω_c` and `H0` a larger `Σ` adds matter, so
`Ω_m` rises, `Ω_Λ` falls, `D_M` grows less — while `R_S` is set before recombination where the
species is still relativistic, so it moves little.  The two effects push `θ_*` opposite ways and I
am registering that `D_M` wins.

**Ⓐ⓶ — WEAK.**  CAMB's `100 θ_*` at the same configuration has the **same sign** of response, and
the two `dθ_*/dΣ` agree to within **ten per cent of the instrument's own value**.
*Reachable negative:* a sign disagreement, or an agreement worse than ten per cent.  ⌗ `r7932`
measured this instrument's background responses against CAMB's at under three per cent on the ruler,
so ten per cent is a band this can fail.

**Ⓐ⓷ — STRONG, the step check.**  Both derivatives are read at two steps in `Σ` and the derivative
moves by **less than one per cent** on halving.  *Reachable negative:* a move above one per cent.

**Ⓐ⓸ — NONE, measured and reported.**  The same derivative at fixed `Ω_m` — the instrument's own
basis — beside the `ω_c`-held one, so the record says how much of the response is the compensation
and how much is the sum.

## ④ THE TOLERANCE FLOOR'S ONE CHECK

69 ruled the quadrature floor **⓶**: carry the measured `1.845e-03` / `1.802e-03` per-bandpower
systematic as a stated one, and check **once** whether any landed conclusion rests on a lensing
difference smaller than it.

**Ⓣ⓵ — STRONG.**  **No landed conclusion of this line rests on a lensing difference below the
floor.**  The check is a CENSUS, not an opinion: every landed lensing-difference reading this line
has published is listed with its size, and each is compared against the floor by arithmetic.
*Reachable negative:* one reading inside the floor — in which case ⓵ becomes owed and this revision
says so rather than carrying it.

**Ⓣ⓶ — WEAK.**  Every such reading is at the **per-cent** level or larger, so the margin is at
least a factor of **ten** on the smallest of them.  *Reachable negative:* a smallest margin under
ten, which would be reported as a narrow pass rather than a comfortable one.

**Ⓣ⓷ — NONE, measured and reported.**  The smallest landed lensing difference of this line, with the
revision that published it and its ratio to the floor.

---

⌗ **Threads pinned to one per process** in every module here, as `r7941` ③ instructed.
⌗ Every banked point is committed as soon as it exists.
