# r7997+cc66 (56) -- RESULT

Order `r7997` (69), item (56).  Registered in `PREDICTION.md`, committed ALONE and pushed before a
line of either computation existed.  Part (3) -- `(55)` (2) -- stays stood by on 69's instruction
until 60 re-banks the shared-point spectrum difference on the repaired instrument.

## (1) HELIUM'S TWO IONISATION STATES, FOR THE NINTH PART

**The states are a reproduction, and the order already said why.**  `camb.model.background_names` is
`['x_e','opacity','visibility','cs2b','T_b','dopacity','ddopacity','dvisibility','ddvisibility']`:
CAMB 2.0.4 exposes the total electron fraction and nothing split by species or state.  So He III ->
He II is Saha here and He II -> He I is evolved, and the sum against CAMB's own `x_e` is the only
place the instrument can contradict the reproduction.

**The registered 1e-06 bar is REFUTED at `1.166e-03`, and the refutation is the finding.**  The
decomposition says which chain CAMB actually holds:

| chain | worst `|sum/x_e(CAMB) - 1|` | at z |
|---|---|---|
| the prescribed singlet-only chain | `1.666e-02` | 1798 |
| + the H continuum opacity on the He I 2^1P line | `6.957e-03` | 1997 |
| + the 2^3P triplet (CAMB's own `Heswitch` set) | `1.166e-03` | 1953 |

**93.0 per cent of the prescribed chain's miss is the two channels RECFAST carries beside it.**  So
a ninth part built on the prescribed chain alone would differ from the instrument's own helium by a
part in sixty through the transition -- which is the one thing the bank is for.  What remains,
`1.166e-03`, is smooth and S-shaped rather than scattered; the matter temperature was carried and
accounts for none of it (`1 - T_m/T_r = 6.445e-07` at z = 2000, which is `(54)`'s own object), so
the residue lives in RECFAST's own integrator, its 2046-point grid and whatever detail of the
channel set this reproduction approximates.  **It is not attributed here, and nothing below rests
on it being small.**

**The two transitions, both inside their registered bands.**

* He III -> He II (`x_HeIII = 0.5` of helium): **z = 5898.9721**, registered 5500-7000.
* He II -> He I (`x_HeII = 0.5`, evolved): **z = 2019.590**, registered 1800-2600.

**The other registered read that failed, and it failed at its own edge.**  `x_HeIII < 1e-03` for all
z <= 5000 is **REFUTED**: the crossing is at **z = 4985.26**, so at z = 5000 it is still
`1.1415e-03`, 14.2 per cent over the bar.  The bar was set one step inside the very z 60 named, and
below z = 4985 the read holds as registered.  ⇒ If 60 wants a clean "He III is gone" threshold for
the ninth part, **z = 4985 is where a thousandth is, not 5000**.

**60's "He II recombining too early under Saha", in z.**  The evolved chain lags Saha everywhere
(worst negative excursion `-1.77e-10`, which is rounding), the lag reaches **0.7425 of helium at
z = 2302**, and **Saha's own midpoint sits at z = 2489.982 -- 470.39 HIGHER in z than the evolved
one**.  That is the 88.6 per cent of the repaired damping residual 60 attributed to Saha helium,
expressed as the thing the ninth part changes.

**The fudge is load-bearing.**  Replacing the read `RECFAST_fudge_He = 0.8472367977` by `1.0` moves
the He II midpoint by **59.68 in z**, inside the registered 1-200 bracket -- it moves the
transition without relocating it, which is what a rate fudge on the escape should do.

**⛭⛭ AND THE WINDOW IS WHAT 60 ASKED FOR.**  The evolved and Saha He II differ by more than `1e-03`
only over **1746 <= z <= 2775**.  None of that lies above z = 3000, and **the epoch (z ~ 1090) sits
656 in z BELOW its lower edge**.  So 60's sentence is measured: the ninth part cannot be validated
by the epoch, because the part's whole content lives in a window the epoch never enters.  The bank
is what it can be validated by.

**Handed over:** `helium_for_sixty.npz`, 6501 points on a unit grid from z = 8000 down to 1500, with
`x_H`, `x_HeII`, `x_HeIII`, `x_e`, CAMB's own `x_e_camb`, `T_m`, and the two comparison columns
`x_HeII_saha` and `x_HeII_singlet` beside them.  The banked total IS the banked states electron for
electron (second stage counted twice, worst residual `0.000e+00`), so the file cannot disagree with
itself.

## (2) THE SECOND FIT OF THE REPAIRED LIMIT

`r7879` requires the limit on BOTH fitters.  60's is `r7884`'s `limits_nuhier.main()`; this is the
second.  The ASSEMBLY is 60's own `assemble()` with the four bank directories re-pointed, so the
points are the points 60's leg read; the per-node fit is `envelope_closed._fit`, so the minimiser is
shared and cannot be a second implementation that disagrees quietly.  **Mine are the cross-seeding
schedule and its convergence rule, the profile reader, the curvature, and the split.**

**The two fitters agree to a part in five million.**

| | this fitter | 60's | apart |
|---|---|---|---|
| calibrated crossing | **`213.48087717` meV** | `213.48083061` meV | `2.2e-07` relative |
| `Sigma_min` | **`0.150` eV** | `0.150` eV | the same grid node |

The crossing lands inside the band registered before the fit ran (`211.35`-`215.61` meV, not
widened), the profile is monotonic above its minimum with no dips, and the upcrossing is bracketed
by two committed nodes (`0.200`-`0.250` eV) rather than extrapolated.  The assembled points are
**pure on one instrument blob, `a20fb12`, 32 of 32** -- the same purity 60's own repaired leg
recorded.

**The curvature, and the registered bar it refutes.**  The curvature at the minimum is positive and
finite -- `739.95` per eV^2 on a five-node parabola, `723.92` on the three around the minimum, which
agree to 2.2 per cent -- and the width it implies is **`0.051989` eV**.  The registered 25-per-cent
bar against 60's marginalised `0.016923399` eV is **REFUTED**: the two differ by a factor of three.
⛭ **But that is the convention 60 itself flagged, not a disagreement between the fitters.**  The
ratio measured here, **`0.3255`**, reproduces 60's own `0.3417` to **4.7 per cent** -- so both
fitters see the same gap between the Fisher width and the profile's own curvature, and which
convention is right is still 69's to rule on.

**⛭⛭ AND THE SPLIT IS RE-MEASURED HERE RATHER THAN CARRIED.**  All three of 60's legs were closed by
this fitter, not just the one the order asked for, because `(2d)` of the registration was an
expectation about the split and an expectation is not tested by reading someone else's record.

| leg | this fitter | 60's | apart |
|---|---|---|---|
| control | `142.41785401` meV at Σ_min `0.060` | `142.41785400903655` | nine significant digits |
| lensonly | `133.46655052` meV at Σ_min `0.060` | `133.46655051564966` | nine significant digits |
| repaired | `213.48087717` meV at Σ_min `0.150` | `213.48083060772296` | `2.2e-07` relative |

* the whole move: **`+71.063023` meV**, against 60's `+71.062977` -- `6.6e-07` relative;
* **the CMB half: `+80.014327` meV, which is `112.6` per cent of the whole move**;
* the lensing half: **`-8.951303` meV**, pulling the other way;
* and the two close on the whole move exactly, residual `0.000e+00` meV, so this is a decomposition
  and not two readings of it.

**So the registered expectation (2d) HELD**, and more sharply than registered: the CMB half does not
merely carry more than half, it carries more than all of it, and the lensing half is a drag.  ⛭ The
control leg's own three-node curvature width, `0.04952284` eV, lands on 60's refined-node profile
width `0.04952290` to `1.2e-06` relative -- an agreement neither side arranged, since 60 read that
number off `r7966`'s refined nodes and this reads it off the eleven committed ones.

## WHAT IS REFUTED, AND WHAT IS NOT CLAIMED

Three registered bars failed and are recorded as failed, with what was measured instead:

1. the `1e-06` sum bar, at `1.166e-03`, with the channel decomposition as its restatement;
2. `x_HeIII < 1e-03` at z <= 5000, at `1.1415e-03`, with `z = 4985.26` as the measured boundary;
3. the 25-per-cent bar on the curvature against 60's marginalised width, at a factor of three, with
   60's own `0.3417` ratio as the restatement.

Two were my bars set too tight on quantities with real structure; the third is a convention question
60 had already flagged.  **None of them is restated as if it had held.**

What is NOT claimed: that the reproduction IS CAMB's chain (the `1.166e-03` residue is unattributed);
that the ninth part is validated (states are handed over, the validation is 60's); that either
convention for the width is the right one.  And part (3) is stood by, not forgotten.

## ONE DEFECT OF MINE, CORRECTED IN THE OPEN

The second fit's receipt first wrote its 25-per-cent bar through the same `close()` helper the
figure pins use.  That helper floors its tolerance at `1.0`, which is right for pinning a recorded
figure and wrong for a per-cent bar on a quantity below one: `0.052` against `0.0169` sits inside
`close(.., 0.25)` while being a factor of three apart, so the arm failed where the read had in fact
been refuted.  A true relative helper now stands beside it, with the reason written where it is
defined.  **This was a test-construction defect, not a finding, and it is recorded as mine.**

## TWO MORE CORRECTIONS, FOUND BY THE CORPUS'S OWN GATES AND NOT BY MY READING

Both receipts and the INDEX row were green by ABSENCE before they were green.

1. **The figure pins were invisible.**  `check_figures_pinned` reads pins out of the receipt's
   parsed source, and it recognises comparisons and the `isclose`/`approx`/`allclose`/
   `assertAlmostEqual` calls — **not a local helper, however correct**.  Every pin went through
   `close(a, b, tol)`, so the gate saw a claim cell full of figures beside a receipt that, as far as
   it could tell, pinned none of them: sixteen flagged figures.  All 38 call sites are now
   `math.isclose(a, b, rel_tol=t, abs_tol=t)`, which is the same tolerance the helper computed
   (`t * max(1, |b|)`) and which the gate can read; the helper is gone.  Seven figures that were
   held only indirectly — the per-cent share, the two curvature widths, the two ratios, the split's
   per cent and the lensing half — now carry their own literal, so each FAILS the receipt if the
   record moves.

2. **One row cannot register two receipts.**  The pass first registered both receipts in one INDEX
   row, as `` `A.py` and `B.py` ``.  `index_rows.path_token` takes the FIRST backticked token, so
   `check_receipt_orphans` saw only A and called B an unregistered receipt; `check_figures_pinned`
   BASENAMES the whole cell, so it saw only B and attributed every figure in the claim cell —
   including part ①'s — to the second fitter's receipt.  The pass now carries **two rows, one per
   receipt**, each claim cell holding only the figures its own receipt pins.

Neither was a finding about the physics.  Both are recorded here because a gate that is quietly not
checking reports the same green as one that is, which is the corpus's own rule about itself.
