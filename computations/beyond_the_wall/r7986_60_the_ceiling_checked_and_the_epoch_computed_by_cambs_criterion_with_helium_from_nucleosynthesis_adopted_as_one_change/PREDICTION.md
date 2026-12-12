# r7986 — REGISTRATION ONLY

**Order `r7985` (69), items ① and ② and ruling 3.**  This file is committed and pushed ALONE,
before any measurement of this revision is taken.  Nothing below is a result.

Written against: `computations/beyond_the_wall/ACOUSTIC_two_arm.py` as merged at `75ab3e3e1`,
`computations/beyond_the_wall/r7983_cc66_cambs_neutrino_settings_the_resolved_integrand_with_diffusion_and_y_hes_dependence/`
(cc66's ㊾ bank), and this line's own `r7984` record.

## What the order asks, and what this revision takes

- ① **the ceiling on this side**: where `rs_from` starts, and — if that start is finite — the r_s it
  loses against a ceiling of `z = 1e9`.
- ② **the epoch and Y_He repairs tested against cc66's bank before adoption**, then adopted as
  defaults and gated the way `check_radiation_content` gates `DNEFF`, with the literal kept exactly
  reachable.
- **ruling 3** — which of this line's rungs is built as CAMB builds the neutrino split, or what it
  needs.

Items ③ (the redshift-by-redshift comparison of `c_s(z)`, `H(z)`, `r_s(z)` against ㊾ ②'s grids),
④ (the one enumeration of every receipt and every corpus figure `r7982` and `r7986` move, the two
standalone papers included) and ⑤ (the limit of record on the repaired instrument and the matching
rung, with the Fisher σ per bank; and the cr arm's pin re-fit) are **registered here as the NEXT
revision's**, not this one's.

## The numbers this revision is read against (prior record, not measured here)

From `r7984`, at ⒜'s shared point (cc66's own: H0 68.0372665001669, Ω_m 0.30267205000051683,
ω_b h² 0.022206733902436996, n_s 0.9572983225385446, Σ 0):

| quantity | value | remainder against the reference |
|---|---|---|
| `r_s` at the literal `Z_REC = 1089.9` | 145.18343441 Mpc | **+0.04365380 %** |
| `r_s` at the instrument's own visibility peak (z = 1090.0444597451) | 145.17077227 Mpc | −0.00872148 % move = **19.98 %** of it |
| `k_D` | — | **+0.04209979 %** |
| `k_D` under `YHE=bbn` | — | −0.00827752 % move = **19.66 %** of it |
| `r_D` read at the literal instead of the peak | — | +0.06071756 %, **more than the whole** `k_D` remainder |

From cc66's ㊾: `z*_camb` 1089.923737170305; `z` at recombination optical depth one with
reionisation excluded 1089.9243475779326; `r_star_camb` 145.1200839817595; `r_s` converged on a
`1e9` ceiling 145.12008981415832 (relative gap 4.019e-08); `r_s` on the order's `1e7` ceiling
145.0967808606203 (relative gap **1.6058e-04**); `k_D_camb` 0.13995210915690492.

## Ⓒ — the ceiling (item ①)

- **Ⓒ① STRONG.**  The control arm's default call is `rs_from(1e8)` (`ACOUSTIC_two_arm.py:971`,
  `R_S = rs_from(Z_START) if _rsfrom == 'start' else rs_from(1e8)`), so **the ceiling in z is
  finite at 1e8** and the integral's lower limit in `a` is `1/(1+1e8)`, not zero — the comment on
  that line ("default: from a ~ 0") is an approximation, not the limit.
  *Negative:* the default call passes some other ceiling, or the lower limit is literally 0.
- **Ⓒ② STRONG.**  The deficit at a finite ceiling `z_c` scales as `1/z_c`, because in radiation
  domination `H ∝ a^-2` makes the integrand `C/(a² H √3(1+R_b a/A_rec))` tend to a constant as
  `a → 0`, so the missing piece is proportional to `a_lo = 1/(1+z_c)`.
  *Negative:* the measured ratio of the deficits at `1e7` and `1e8` falls outside `[8, 12]`.
- **Ⓒ③ STRONG.**  The default ceiling `1e8` loses **less than 0.005 %** of `r_s` against a ceiling
  of `1e9` — an order of magnitude below the `+0.04365380 %` remainder — so on this side the
  ceiling is **not** the remainder.
  *Negative:* a loss of `0.005 %` or more, which makes the ceiling part of what `r7982`–`r7984`
  attributed to physics, and is then the first thing reported.
- **Ⓒ④ WEAK.**  That loss lies in `[0.0010, 0.0025] %` (cc66's `0.0161 %` at `1e7`, divided by ten).
  *Negative:* outside that band.
- **Ⓒ⑤ STRONG.**  The CR arm does **not** share this ceiling: its lower limit is `Z_START`, solved
  from `LATARG` by `brentq` (`:999`, `R_S = rs_from(Z_START)`), so the ceiling question is a
  different question on that arm and the control's answer does not transfer to it.
  *Negative:* the CR arm also calls `rs_from(1e8)`.

## Ⓔ — the epoch by CAMB's criterion (item ②)

- **Ⓔ① STRONG.**  This instrument carries **no reionisation**: `xe_history` is a Peebles
  three-level atom integrated from `z = 3000` to `z = 100` with no late ionisation source, and the
  string `reion` occurs zero times in `ACOUSTIC_two_arm.py`.  So `_tau` is already the
  **recombination** optical depth alone, and CAMB's criterion reduces here to `τ(η) = 1` with no
  reionisation term to subtract — the `1 + τ_reion` offset cc66 needed does **not** apply here.
  *Negative:* any reionisation contribution in the opacity, in which case the subtraction applies
  here too and the criterion must carry it.
- **Ⓔ② STRONG.**  `τ` is strictly monotonic in `z` across the recombination range, so `τ = 1` has
  exactly one solution and the epoch is well defined without a bracket choice.
  *Negative:* more than one crossing on the module's own η grid.
- **Ⓔ③ WEAK.**  That redshift lies in `[1050, 1130]`.  *Negative:* outside.
- **Ⓔ④ STRONG.**  It sits **above** the literal `1089.9`, so reading `r_s` there **shortens** it
  and closes part of the `+0.04365380 %` remainder rather than widening it.
  *Negative:* a `τ = 1` redshift below `1089.9`.  That widens the remainder, and it is then
  reported as the ruling's premise failing on this side, and routed to 69 before anything is
  adopted — see **S1**.
- **Ⓔ⑤ WEAK.**  The epoch repair closes between `10 %` and `40 %` of `r_s`'s remainder.
  *Negative:* outside that band.
- **Ⓔ⑥ STRONG.**  The repair moves `D_M` as well as `r_s`, because `eta_rec = interp(A_REC, ag, eg)`
  and `D_M = eta_0 - eta_rec` (`:669`, `:671`) both read the epoch.  So `θ* = r_s/D_M` moves from
  numerator and denominator together and **by less, in relative terms, than `r_s` alone**.
  *Negative:* `|Δθ*/θ*| ≥ |Δr_s/r_s|`.
- **Ⓔ⑦ STRONG.**  Reading `r_D` at `τ = 1` instead of at the visibility peak (`_rD =
  sqrt(_kD2inv[_gi])`, `:1334`, `_gi` the argmax of `g = τ' e^{-τ}`) moves `k_D` in the direction
  that **widens** its `+0.04209979 %` remainder, because `r7984` measured the move toward the
  literal as `+0.06071756 %` on the side that was already correct.
  *Negative:* the move closes `k_D`'s remainder, which would make the two-epoch defect a `k_D`
  defect as well and not a defect confined to `r_s`.
- **Ⓔ⑧ WEAK.**  On `k_D`, the epoch's move and `YHE=bbn`'s move are additive to within `10 %` of
  the smaller of the two.  *Negative:* outside.
- **Ⓔ⑨ STRONG.**  With both repairs in, `k_D`'s remainder is still **closed on net**: `YHE=bbn`'s
  `−0.00827752 %` beats the epoch's cost on `r_D`.
  *Negative:* a net widening on `k_D`, which stops the adoption and is routed — see **S2**.
- **Ⓔ⑩ STRONG.**  Against cc66's ㊾ bank the computed `z*` agrees with
  `z_at_optical_depth_one_plus_tau_reion = 1089.9243475779326` to better than `0.5` in `z`, since
  the two are the same criterion on two codes' recombination histories.
  *Negative:* a gap of `0.5` or more in `z`, which makes the criterion's agreement a claim about the
  recombination history rather than about the definition, and is reported as such.

## Ⓖ — the adoption and its gate

- **Ⓖ① STRONG.**  With both new defaults off (the literal epoch; `YHE` unset) the instrument is
  **byte-identical** to the merged tree on the control arm's reporting path.
  *Negative:* any difference.
- **Ⓖ② STRONG.**  The historical row stays **exactly** reachable: the literal epoch together with
  `YHE` unset and `DNEFF=0` reproduces `r7982`'s `r_s = 145.18343441` and its `k_D` to every
  printed digit.  *Negative:* not reproduced.
- **Ⓖ③ WEAK.**  The enumeration of what the change ranges over has a non-empty "executes the
  background" set and a non-empty "reads its bytes" set, and the byte set is exactly the two
  shared receipts 69 named (the `1p57` receipt and the `fitted_comb` receipt) plus this line's own
  receipts and records that pin the instrument's blob or its line loci.
  *Negative:* a third blob-reduction receipt outside this line, which is routed, not edited —
  see **S3**.
- **Ⓖ④ STRONG.**  The gate this revision adds asserts **the clause its argument reasons from**: not
  "the defaults are on" but *that the historical row is reachable and reproduces its own figures*,
  which is what makes the flip safe to have made.
  *Negative:* a gate that only checks the new default's presence.

## Ⓚ — the rung (ruling 3)

- **Ⓚ① WEAK.**  Neither banked rung is built as CAMB builds the split (all `3.044` massless at
  `Σ = 0`; one eigenstate of degeneracy `3.044`, `ω_ν = Σ/92.9851 eV`, at every nonzero sum):
  `pol_grid_bvel1_nufd_only` and `pol_grid_bvel1_nuhier` each differ from it in at least one of the
  two legs.  *Negative:* one of them matches on both legs, in which case it is named and the
  ruling's rung of record is already banked.
- **Ⓚ② STRONG.**  Whatever the answer, the `Σ = 0` node's construction is read **off the rung's own
  source**, not off its file name, and the answer states which of the two legs (the massless count
  at zero, or the eigenstate structure at nonzero sums) each rung gets right.
  *Negative:* an answer resting on the directory name.

## Stops

- **S1.**  If **Ⓔ④** fails — the `τ = 1` epoch sits below the literal — stop before adopting
  anything, report it, and route it to 69: the ruling's premise was that CAMB's criterion removes
  the two-epoch defect, and on this side it would then widen `r_s`.
- **S2.**  If **Ⓔ⑨** fails — a net widening on `k_D` — do not flip the defaults; report and route.
- **S3.**  If a blob-reduction receipt outside this line is reddened by the change, route a patch in
  `FOR_66_FROM_60.md` and do not edit the receipt.
- **S4.**  If **Ⓒ③** fails — the ceiling loses `0.005 %` or more — that is reported **first**, ahead
  of the epoch, because the remainders `r7982`–`r7984` reasoned from would then include a
  quadrature artefact.

## Carried forward, declared

- ①'s **redshift-by-redshift** comparison against ㊾ ②'s grids is now unblocked: cc66's
  `integrand_resolved.npz` has landed with `z`, `c_s`, `R`, `H_km_s_Mpc`, `opacity_per_Mpc`,
  `cumulative_r_s_Mpc`, `diffusion_integrand`, `cumulative_kD_minus2_Mpc2` on 300 nodes and a
  10 000-node converged leg to `z = 1e9`.  This side's grid was banked at `r7984` as
  `integrands.npz`.  **It is item ③ of `r7985` and is registered as the next revision's.**
- Items ④ and ⑤ of `r7985` are the next revision's, as above.
