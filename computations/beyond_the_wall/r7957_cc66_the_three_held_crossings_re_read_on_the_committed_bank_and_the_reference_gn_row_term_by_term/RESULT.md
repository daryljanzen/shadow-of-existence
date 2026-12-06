# r7957+cc66 — ㊵, THE UNGATED HALF: THE CHANNEL TEST RE-DERIVED, AND MY OWN POINT'S TRUE HESSIAN

Order `r7957` (69) item ㊵. Registered ALONE at `897176604`, pushed before a line of the
computation existed. Script `channel_and_minimum.py` (`0878efaf1`), record `held_and_blocks.json`
(`82d8ad231`) — **10 evaluable arm-checks, 0 failed; 5 NOT EVALUABLE**. 73 CAMB solves, 277.6 s.

⚠ **THIS IS NOT THE ROW'S ANSWER.** ① and ②'s `Ⓑ⓶` are gated on `60`'s `r7958`, which has not
landed: `computations/beyond_the_wall/r7958_60_*` does not exist, `FOR_66_FROM_60.md` has zero
mentions, and the only `r7958` in `FOR_60.md` is `69`'s own order heading. So `Ⓐ⓵`–`Ⓐ⓸` and `Ⓑ⓶`
carry `evaluable: false` in the record with the reason named, and **no number was read off the
untracked `_legs/` path to get one out.** `Ⓑ⓵` and `Ⓑ⓷` are gated on nothing, so they are measured
here rather than left waiting.

---

## Ⓑ⓵ THE CHANNEL TEST IS UNCHANGED, RE-DERIVED AND RE-WALKED

**Ⓑ⓵a HELD at difference exactly `0.000e+00`.** Not a re-read of the summary — all four crossings
and all three channel moves are rebuilt from the record's own `16` raw per-(configuration, sum)
files in `r7939/channel_out/`, with my own `Δχ² = 2.71` reader, each file's SHA-256 banked:

| configuration | banked | mine | difference |
|---|---|---|---|
| `free` | `33.980256063514` | `33.980256063514` | `0.000e+00` |
| `ns_held` | `31.262440762885` | `31.262440762885` | `0.000e+00` |
| `wb_held` | `31.874605967534` | `31.874605967534` | `0.000e+00` |
| `both_held` | `30.189485187385` | `30.189485187385` | `0.000e+00` |

The moves stand too: `−2.717815300628` / `−2.105650095980` / `−3.790770876128`.

**Ⓑ⓵b HELD.** All four readings are upcrossings out of the **same** minimum node (`Σ = 0`) and all
four bracket `2.71` inside the **same** `0.03`–`0.05` segment, so none interpolates across the wide
`0`–`0.05` gap that `r7939` corrected my published `30.5579` for. ⚠ **And I state what this does
not show, as ㊴ did**: my reader implements the rule of record, so the agreement tests the
extraction's arithmetic and **not** the choice of rule.

**Ⓑ⓵c HELD.** The import-graph walk re-run over four entry chains — `r7939`'s three and the
Gauss–Newton row's own `ref555_deg.py` — reaches `model3` and `limits_nuhier` **zero** times, and
the module sets are identical element-for-element to ㊳'s banked census. So neither the record nor
the walk has moved, and `60`'s units defect cannot reach either object.

⛔ **A DEFECT OF MY OWN, CAUGHT BY THE ARM ITSELF.** The first run of this comparison keyed the
banked census by its **label** and reported `+6 / +1 / +5` newly-added modules on three of four
chains — ㊳ labelled those entries with a glyph (`r7939 ㉛: …`) and my lookup wrote `(31)`, so every
one missed and the whole module set read as new. Re-keyed on the **entry path**, which is the real
identity, all four match. The arm now also checks that all four entries were *found* in the banked
census, so a silent lookup miss cannot pass as agreement again.

## Ⓑ⓷ MY POINT IS A TRUE MINIMUM — AND TWO THINGS THE ORDER DID NOT ASK FOR

The point is `r7923`'s `Σ = 0.06` profile minimum, `(68.398611536, 0.301316597, 0.022526822,
0.968718454, 0.058107579)`, which is what `r7943` published the GN row at and `r7945` rebuilt.

**Ⓑ⓷a HELD. The full 5×5 second-difference Hessian of the reduced objective is positive definite**,
smallest eigenvalue `25.2794`, condition `2.1658e+07`. ⛭ **This is the measurement `r7945` did not
make.** It read the *diagonal* curvature per parameter, and the Gauss–Newton `JᵀWJ` — which is
positive semi-definite **by construction** and so could not have failed. A true second-difference
Hessian can, and does not.

**Ⓑ⓷g HELD, and it is what lets `Ⓑ⓷a` stand.** The smallest eigenvalue is `25.2794` at the step of
record and `25.1877` at half of it — a move of `0.3628` per cent — so positive-definiteness is
*resolved*. Curvature is a second difference of a function that genuinely curves. The gradient is a
first difference of a near-stationary one, and is the opposite case, below.

### ⛔ Ⓑ⓷b — MY REGISTERED CLAIM IS NEITHER TAKEN NOR REFUTED. IT IS NOT RESOLVABLE AT THESE STEPS

I registered that *"the gradient is at round-off"*. One step would have answered that wrongly in
either direction, and my own first reading did: at the step of record the χ² still available is
`1.1257e-03`, `21.2×` `r7923`'s re-polish gain, which I first wrote up as the claim **refuted**.
At half the step it is `6.9377e-05` — a factor of `16.23`, and **`16` is exactly what pure `h²`
truncation predicts for a quantity going as `g²`.** So the number was measuring its own truncation
error, not a residual gradient. Per component the ladder separates them:

| | step of record | half the step | Richardson | ratio | reading |
|---|---|---|---|---|---|
| `H0` | `−7.583861e-01` | `−2.320412e-01` | `−5.659285e-02` | `3.2683` | truncation-dominated |
| `Ω_m` | `−7.175941e+01` | `−1.971832e+01` | `−2.371294e+00` | `3.6392` | truncation-dominated |
| `ω_b` | `+1.326085e+02` | `+1.408645e+02` | `+1.436164e+02` | `0.9414` | stable, genuinely nonzero |
| `n_s` | `−6.501325e-01` | `+2.586246e-02` | `+2.511941e-01` | `−25.1381` | zero to within noise |
| `τ` | `−6.937533e-01` | `−7.310578e-01` | `−7.434926e-01` | `0.9490` | stable, genuinely nonzero |

Richardson-extrapolated the residual is `4.9479e-05`, which is **`0.934` of `r7923`'s own measured
re-polish gain at this very node** (`5.2999e-05`) — a number of record, not a bar chosen after
seeing the measurement. ⇒ So the upper bound falls *to* the minimiser's own measured noise floor
and the true gradient is smaller than these differences can see. ⛭ **What the comparison actually
needs holds at every step**: the residual is under `r7923`'s own tolerance on χ² (`5e-03`) and under
the rule of record's `2.71` by a factor of at least `2407`, so it cannot move a crossing.

### ⛭ Ⓑ⓷e — `r7945`'s BANKED PULLS DO NOT CURVE THE REDUCED OBJECTIVE

`r7945`'s `chi2_at` built every perturbed residual with `model_vec(xp, A0)` — the amplitude **held
at the base point's** `A0`. So it curved the amplitude-held χ², not the function `r7923` minimised.
Identified by arithmetic, not by argument: holding the amplitude at `A0` reproduces its banked
`grad` **and** `curv` for all five parameters to `3.897e-10` and `2.570e-14`.

| | amplitude HELD (`r7945`'s) | amplitude PROFILED (of record) | curvature ratio |
|---|---|---|---|
| `H0` | grad `−0.367546`, curv `1670.3779` | grad `−0.758386`, curv `1473.4871` | `1.1336` |
| `Ω_m` | grad `+0.218778`, curv `9142989.55` | grad `−71.759411`, curv `7305461.51` | `1.2515` |
| `ω_b` | grad `+160.684246`, curv `5.42931e+08` | grad `+132.608534`, curv `5.42886e+08` | `1.0001` |
| `n_s` | grad `−16.237784`, curv `226656.84` | grad `−0.650133`, curv `196478.99` | `1.1536` |
| `τ` | grad `+155.399213`, curv `3316162.56` | grad `−0.693753`, curv `52552.61` | **`63.1018`** |

The mechanism is read off the table, not asserted: `τ`'s curvature falls by `63×` because the
amplitude absorbs `τ` through `A e^{−2τ}`, while `ω_b`'s ratio is `1.0001` because the amplitude
barely couples to it. ⇒ **`r7945`'s `Ⓐ⓸` is not wrong** — *"the function I curve"* is literally what
it said — **but it is a narrower claim than it reads**, and `Ⓑ⓷` needs the wider one. Both forms put
all five pulls below `1`, so its conclusion is unchanged; on the function actually minimised the
point is the *closer* to stationary of the two.

### Ⓑ⓷c — THE ASYMMETRY ② HAS TO BE READ AGAINST

**My point is a minimum AT FIXED `Σ` and not a free minimum.** `Σ`'s own pull is `1.8277`, above
`1`, while all five profiled parameters are below it (`H0` `0.0279`, `Ω_m` `0.0375`, `ω_b` `0.0080`,
`n_s` `0.0021`, `τ` `0.0043`). `60`'s `r7956` point is a **free** minimum. So the two sides of the
`Ω_m` sign comparison are minima of *different functions* — mine of the profile at `Σ = 0.06`,
`60`'s of the total. ⛭ That asymmetry is structural and is neither side's defect, but `Ⓑ⓶` must be
tabulated knowing it.

**Ⓑ⓷d HELD**: the objective curved here reproduces `r7945`'s banked `score555` total at the point to
`0.000e+00`, so this Hessian and that GN row are measurements of one function at one point.

**Ⓑ⓷f HELD**: not one of the `73` evaluations hit `score555`'s refused-build sentinel of `1e9`. One
refused build anywhere in the stencil would put `~1e9/h²` into a Hessian entry and make the
positive-definiteness above meaningless, so it is checked and not assumed.

---

## WHAT REMAINS, AND WHAT IT WAITS ON

| arm | state |
|---|---|
| `Ⓐ⓵` my reader on `60`'s banked totals, all three to `< 0.01` meV | NOT EVALUABLE — `r7958` ① |
| `Ⓐ⓶` independent re-closure inside the registered bands | NOT EVALUABLE — `r7958` ① |
| `Ⓐ⓷` the ordering `both < ns < wb` on my own re-closure | NOT EVALUABLE — `r7958` ① |
| `Ⓐ⓸` the bank-hash check, two-sidedly | NOT EVALUABLE — `r7958` ① |
| `Ⓑ⓶` the term-by-term blocks in `60`'s `r7958` ③ form | NOT EVALUABLE — `r7958` ③, whose form is `60`'s to set |

The registered bands are fixed and unchanged — `both_held` `106.99`–`110.99`, `ns_held`
`112.16`–`116.16`, `wb_held` `118.82`–`122.82` meV — and `Ⓐ⓶` will be read against them as
registered, not against a band widened afterwards.
