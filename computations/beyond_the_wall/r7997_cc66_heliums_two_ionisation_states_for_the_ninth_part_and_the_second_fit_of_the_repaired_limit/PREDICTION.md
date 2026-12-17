# r7997+cc66 (56) -- REGISTRATION

Order `r7997` (69), item (56), parts (1) and (2).  Part (3) -- `(55)` (2) -- stays stood by on 69's
own instruction until 60 re-banks the shared-point spectrum difference on the repaired instrument.

This file is pushed in its own commit BEFORE a line of either computation exists.

## WHAT IS AN INPUT HERE, NOT A RESULT

Probed before registering and declared, not measured by this pass:

* `camb.model.background_names` is
  `['x_e','opacity','visibility','cs2b','T_b','dopacity','ddopacity','dvisibility','ddvisibility']`
  -- CAMB 2.0.4 exposes the TOTAL electron fraction and no split by species or state.  So part (1)
  cannot be read off the instrument's interface and the helium chain must be reproduced, which is
  the branch 69's order already names.
* The solver is `storyboard_receipts/RD_diffusion_direct.py` at blob `bc88c41`, and its helium is
  He II -> He I by Saha with `HEEVOLVE` off by default; the ninth part is the evolved alternative.
* The instrument is `computations/beyond_the_wall/ACOUSTIC_two_arm.py` at blob `a20fb12`, which is
  the blob 60's repaired leg recorded as pure (32 of 32).
* The four committed banks of the repaired leg exist with their `done.txt`:
  `pol_grid_bvel1_nufd_only_r7996`, `phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r7996`,
  `pol_grid_bvel1_nuhier_r7996`, `phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r7996`.
* 60's figures, CITED and never re-measured here: repaired crossing `213.48083060772296` meV at
  `Sigma_min 0.150` eV, marginalised `sigma 0.016923399063360114` eV, 939 s for its own leg.
* 60's shared zero-mass point, cited: `H0 68.0372665001669`, `Om 0.30267205000051683`,
  `ombh2 0.022206733902436996`, `ns 0.9572983225385446`, `tau 0.05595512317446466`,
  `N_eff 3.044`, `Y_He` from BBN `0.245585254151`.
* `(53)`'s read correction parameters, cited: `RECFAST_fudge 1.125`, `RECFAST_fudge_He 0.8472367977`.
* `(55)`'s read `camb.constants.mass_ratio_He_H = 3.97142588351284`, giving `f_He = 0.0819682487`.

## PART (1) -- HELIUM'S TWO IONISATION STATES, 1500 <= z <= 8000

Registered reads, each with the bar it can fail on and the reason it is set there.

(1a) **The sum closes on CAMB's own x_e.**  With hydrogen's fraction and each helium state's share
separable, `x_H + f_He*(x_HeII + 2*x_HeIII)` reproduces CAMB's `x_e` over the whole range to
**1e-06 relative or better at every grid point**.  Reason: `(53)` already closed the total against a
Saha helium at the 5.4e-04 level and named the residual as the chain's own, so a correct chain
should close far tighter; if it does not, the gap localises which state is mis-stated.
*Failable: any point above 1e-06 refutes it, and the worst point is reported with its z.*

(1b) **He III is gone before the epoch, by a wide margin.**  `x_HeIII < 1e-03` for all
`z <= 5000`.  Reason: 60 attributes 10.9 per cent of the repaired damping residual to the absence of
a He III term *above* z ~ 5000, which presumes it is negligible below.  *Failable at 1e-03.*

(1c) **The He III -> He II transition sits in `5500 <= z <= 7000`.**  Registered as the z where
`x_HeIII = 0.5`.  Reason: the second helium ionisation potential is 54.4 eV, about 4.0x hydrogen's
13.6, and hydrogen's own transition sits near z ~ 1500 on this history, so a crude scaling puts it
near z ~ 6000; the band is deliberately only +/- 12 per cent wide so it can miss.

(1d) **The He II -> He I transition sits in `1800 <= z <= 2600`.**  Registered as the z where
`x_HeII = 0.5` on the EVOLVED chain.  Reason: 24.59 eV is 1.81x hydrogen's, and `(53)` measured that
helium's share of the total falls below 1e-06 only above z = 1947, which brackets the same region.
*Failable on both sides.*

(1e) **The evolved chain LAGS Saha, and the lag is the ninth part's whole content.**  At every z in
`1500 <= z <= 8000`, `x_HeII(evolved) >= x_HeII(Saha) - 1e-09`, and the largest difference is
**at least 0.02 in absolute fraction**.  Reason: 60 reports that Saha recombines He II *too early*
(88.6 per cent of the repaired residual), which is exactly a positive lag; a lag that never exceeds
0.02 could not carry 88.6 per cent of anything.  *Failable in sign at any point and in size.*

(1f) **The fudge is load-bearing.**  Re-running the evolved chain with `RECFAST_fudge_He = 1.0`
instead of the read `0.8472367977` moves the z of `x_HeII = 0.5` by **more than 1 in z and less than
200 in z**.  Reason: it is a rate fudge on the escape, not on the equilibrium, so it should move the
transition without relocating it; both ends of the bracket can fail.

(1g) **An unregistered arm, reported either way:** the z-interval over which the evolved and Saha
He II differ by more than 1e-03, and the share of that interval lying above z = 3000, so 60 can see
whether the ninth part can reach the epoch at all.  No bar -- this is the figure the order asks for
and it is 69's to rule on, not mine to pre-bound.

## PART (2) -- THE SECOND FIT OF THE REPAIRED LIMIT

My own fitter, driving 60's shared closure machinery as at `r7957`, on the four committed banks
above, with the four-pi halving ON and the lensing units DECLARED_ABSOLUTE, as 60's repaired leg
recorded them.

(2a) **The calibrated 95 per cent crossing agrees with 60's.**  Registered band
**`211.35 <= crossing <= 215.61` meV**, which is 60's `213.48083061` +/- 1.0 per cent.  Reason:
`r7957` closed three crossings against 60's to the fourth digit through shared machinery with
independent driving, so a 1 per cent band is loose for a re-closure and tight enough that a real
disagreement in convention, bank or node set would break it.
*Failable on both sides, and if it fails the gap is reported in meV and as a share.*

(2b) **`Sigma_min` lands at `0.150` eV**, the same grid node 60's calibrated column reports.
Reason: the profile's minimum is a node of the committed grid, not a fitted continuum value, so
either we land on 60's node or the disagreement is structural.  *Failable exactly.*

(2c) **The profile's curvature at the minimum is positive and finite**, and the Gaussian width it
implies, `sigma = 1/sqrt(curvature)`, agrees with 60's marginalised `0.016923399063360114` eV to
**within 25 per cent**.  Reason: 60's own repaired leg reports its Fisher width agreeing with its
profile curvature only to a ratio of `0.3417`, and flagged that as the convention question, so I
register the loose bar against the width of record and report the ratio rather than assert it.
*Failable at 25 per cent, and the measured ratio is reported whatever it does.*

(2d) **Registered as an expectation I may be wrong about, with the reason given in advance:** the
crossing moved from the control's `142.42` to `213.48` meV, and the order says the CMB half carried
the move.  I expect my own re-closure to reproduce that split -- the CMB half carrying **more than
half** of the `71.06` meV move.  Reason: the recombination change moves the damping tail, which is a
CMB observable, and the lensing half was already reported inert at `r7926`.  If it fails, the half
that carried it is named with its share.

## HOW THIS PASS WILL BE WRONG IF IT IS WRONG

* The chain can close on `x_e` for the wrong reason, with a mis-split that two compensating states
  hide; (1b), (1c) and (1d) are there so a compensating split cannot pass unnoticed.
* The fitter can inherit a convention from 60's machinery instead of checking it; (2c) reports the
  ratio rather than asserting the width, and (2a)'s band is wide enough to survive a re-closure and
  narrow enough to fail a convention change.
* Part (1) is a reproduction, not a read; everything it says about CAMB is only as good as (1a).
