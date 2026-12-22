# r8005 (cc66) — PREDICTION, REGISTERED BEFORE THE COMPUTATION

Order `r8005` (69) item **(60)**. This file is committed ALONE and pushed before a line of the
computation exists. Four parts are ordered: ⓪ a like-for-like confirmation read, ① the CMB half at
the emulator's own profile points re-solved live, ② the lensing half the same way, ③ a remedy
proposed with its cost in instrument solves. `(55)` ② stays stood by.

## ⛭ WHAT ⓪ ALREADY FOUND, BY READING CODE BEFORE REGISTERING — SO IT IS A READ, NOT A BAR

The order asks ⓪ to be settled "by reading code rather than names", and it was. What the read found
is stated here as a MEASUREMENT already taken, not registered as a prediction, because registering
something already known would be registering nothing.

⛔ **THE TWO SIDES DO NOT SCORE THE SAME BINS.** Both call the same `score_ttteee.chi2_of`, over the
same `planck_lite_py` 2018 `TTTEEE` data at `use_low_ell_bins=False`, the same `.cov` file, the same
three blocks and the same `lensing_like.chi2_tau` prior, with the same five free parameters
(`H0, Om, omega_b, n_s, tau`) and the sum fixed per node. **But the kept-bin masks differ:**

| | bins scored | TT | TE | EE |
|---|---|---|---|---|
| the reference's CMB half (`r7999`, live CAMB to `lmax` 2600) | **`613`** | `215` | `199` | `199` |
| 60's profile (`Model3`, the banked ladder) | **`555`** | `185` | `185` | `185` |

`613` is `chi2_of`'s own `dof_cmb`, recorded in every one of `r7999`'s seven CMB-half node files and
every one of `r7853`'s eight full-profile files; `555` is what `Model3`'s own docstring calls itself
("the 555-bin model and its chi^2"), and the arithmetic of the two masks is the ladder's reach: the
`plik_lite` bins run `30 <= l <= 2508` on TT and `30 <= l <= 1996` on TE and EE, while the banked
ladder covers `100 <= l <= 1996`, so **`58` bins are outside it** — TT's `30-99` low end and its
`1996-2508` high end (`30` bins), and TE's and EE's `30-99` low end (`14` each).

⛭ **AND THE DIFFERENCE IS NOT A DROP, IT IS A MARGINALISATION.** `fisher_for(keep)` inverts the
covariance RESTRICTED to the kept bins, so the `58` bins the instrument cannot reach are not
down-weighted, they are integrated out, and every kept bin's weight changes with them. ⇒ The two
numbers compared at `(59)` — the reference's CMB half at `41.439` meV and 60's at `258.303` — are
**not scored on one likelihood**, and that is a finding that comes before ①, exactly as the order
says it would.

## ⛭ THE BARS, REGISTERED AND NOT TO BE WIDENED

**⓪, the consequence of the mask, which IS a bar:** re-score the reference's own live spectra at its
own CMB-half profile points through the instrument's `555`-bin mask and re-read the crossing.

* **(a)** The `555`-bin re-score leaves the reference's CMB half **below `100` meV** — the mask is
  not where the factor of six lives. ⛔ *Refuted if the restricted crossing lands at or above `100`
  meV, which would move the gap into the bins and make ① a different question.*
* **(b)** At `Sigma = 0` the two masks' `chi2` differ by **more than `20`** in absolute value, since
  `58` bins and a re-inverted covariance cannot be free; the FITTED AMPLITUDE moves by less than
  `1` per cent. ⛔ *Either half refutes it.*

**①, the CMB half at the emulator's own points.** For each of the eleven nodes of `r8002`'s
`halves/cmb/x_at_node`, convert the grid offsets to physical parameters through `Model3.phys`
(`refit.STEP` on the `lcdm` centre), re-solve CAMB live there, and form `chi2_of`.

* **(c)** At `Sigma = 0` the emulated and live `chi2_cmb` agree to within **`1.0`** absolute. The
  emulator is built at that point, so a larger miss would be a defect in the bank, not in the
  expansion. ⛔ *Refuted by a miss above `1.0`.*
* **(d)** ⛭ **THE LOAD-BEARING BAR.** The emulated `chi2` sits **BELOW** the live `chi2` at the
  large nodes, and at `Sigma = 0.3` the shortfall `live - emulated` exceeds **`2.71`** — the same
  bar the profiler reads a crossing at. This is the order's "manufacturing compensation", made a
  number. ⛔ *Refuted if the shortfall at `0.3` is below `2.71`, and refuted in the OPPOSITE
  DIRECTION if the emulated value sits above the live one there — in which case the emulator is
  PESSIMISTIC and the gap is not an invented compensation at all.*
* **(e)** The live `chi2_cmb` at those eleven points rises monotonically with `Sigma` across the
  eight nodes `0.0` to `0.3`. ⛔ *Refuted by any fall of more than `0.05` between consecutive nodes.*
  The two nodes at `0.4` and above are excluded from this bar BY REGISTRATION, because the recorded
  `x_at_node` shows the profiler jumping basins there (`x4[0]` flips from `+0.40` to `-0.48`), and a
  bar that straddles two basins measures the jump and not the response.
* **(f)** The reference's own live profiler, restarted from the emulator's points on the CMB half,
  lands at a total **no higher than** `r7999`'s own warm-started total at every common node, to
  `5e-3` (its own `fatol`). ⛔ *Refuted either way, and both ways are findings: higher means the
  emulator's points are outside the reference's basin, lower means `r7999`'s warm path was stuck.*

**②, the lensing half.** `Model6.pp_model` at the same points against CAMB's `C_L^phiphi` re-solved
at the same physical parameters, node by node, over the nine bandpower windows.

* **(g)** The ratio `pp_model / CAMB` departs from `1` by **more than `10` per cent** at
  `Sigma >= 0.3`. ⛔ *Refuted if it stays inside `10` per cent there.*
* **(h)** That departure is monotone in `Sigma` over `0.0` to `0.3`. ⛔ *Refuted by a reversal
  bigger than one per cent.*
* **(i)** At `Sigma = 0` the same ratio is within **`2` per cent** of `1`, since that is the point
  the response is expanded about. ⛔ *Refuted by a larger miss, which would put the defect in the
  normalisation rather than in the response.*

**③, the remedy.** No bar. A proposal with a cost in INSTRUMENT solves, which is what 60 pays, and
nothing built: 69 ruled that 60 builds it, on 69's order.

## ⛔ WHAT THIS PASS WILL NOT DO

It will not change one line of 60's modules, will not re-bank anything, will not mint a row in
`bank/PHIPHI_UNITS.tsv`, and will not build the remedy. It imports `Model3`, `Model6`,
`score_ttteee`, `lensing_like`, `distances` and `profile_likeforlike` and calls them as they stand.
Any CAMB leg it writes lives under a gitignored `_legs/` and regenerates from its own script.
