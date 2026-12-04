# r7952 (60) — THE ANTI-CORRELATION WAS THE PIVOT; AND THE HUNT FOR THE FRESH STEP FOUND A UNITS DEFECT IN THE LIMIT'S OWN MODEL

Four modules, 43 gates, 0 failed. Registered in `PREDICTION.md` before a line of computation existed;
eleven calls, of which **five are refuted and each gate now asserts its refutation**.

## ① THE TILT'S ANTI-CORRELATION IS A CONVENTION, AND THE CONVENTION IS THE PIVOT

`pivot.py`, 15 gates, 0 failed.

The instrument's primordial weight is `P = k**(n_s - 1) / k * dk` at all three of its sites
(`ACOUSTIC_two_arm.py:1979`, `:2611`, `:2954`), written in `Mpc^-1` with **no pivot literal and no
amplitude literal**. So its implicit pivot is `k_p = 1 Mpc^-1` exactly. CAMB's, read from the live
object rather than from documentation, is `0.05 Mpc^-1`. The two differ by `ln(1/0.05) = 2.995732`.

**Rebuild CAMB's `n_s` response at the instrument's own pivot and the disagreement is not there.**

| CAMB pivot | whole | below 400 | the peaks | beyond 1500 |
|---|---|---|---|---|
| `0.05 Mpc^-1`, as published at `r7950` | −0.2483 | **+0.9147** | **−0.7268** | **−0.9822** |
| `1 Mpc^-1`, the instrument's own | +0.9979 | **+0.9995** | **+0.9982** | **+0.9872** |

A local builder reproduces `ref555_deg.spectra` **bit for bit** at the default pivot, so the pivot is
the only thing that moved.

**Located, in `ell`, before it was read.** The tilt multiplies the `k`-integrand and nothing inside
the ODE solve: `P` enters as the linear weight of `|Delta_ell(k)|^2` in a `np.sum(P * ...)` at lines
`2004`, `2649`, `2695`, `2698`, `2964`, and `P` is loaded at no site inside `evolve` and at no power
other than one — so `dC/dlnA = C` identically on this side. With `ell = k D_M` and
`D_M = 13644.826 Mpc`, the tail `ell = 1500-1996` is `k = 0.1099-0.1463 Mpc^-1`, where
`ln(k/k_p)` is `−2.208 .. −1.922` for the instrument and `+0.788 .. +1.074` for CAMB: **opposite
signs at every `ell` in the tail.** CAMB's pivot sits at `ell = k_p D_M = 682` and its response's
first sign change on the mask lands at `ell = 523`; the instrument's pivot sits at `ell = 13645`, off
the mask, and its response changes sign nowhere on it.

**⛔ My Ⓐ⓷ is refuted, and the refutation is the more interesting half.** Projecting the SPECTRUM out
is *not* pivot-invariant: the projected tail cosine moves `+0.4608 → −0.1406` when the pivot moves.
The reason is measured, not argued: **CAMB's amplitude direction is not its spectrum.** Its measured
`dC/dlnA` has `cos(dC/dlnA, m) = 0.99712` in the tail against `0.99996` below 400 — a factor `79.7`
— because its spectrum is `lensed_scalar` and lensing is not linear in the primordial amplitude,
while the instrument's binned CMB term is unlensed (`model3.py` names lensing nowhere; the lensing
half is its own term). The identity the pivot algebra predicts is then measured rather than assumed:
`dC/dn_s|k_p + ln(k_p) dC/dlnA|k_p` is parallel to `dC/dn_s|1` at cosine `0.999975`.

Restated on the direction the measurement names, the invariance holds by a factor the arithmetic
supports rather than a bound asserted: the worst move across the pivot is `2.567e-02` against
`6.014e-01` on the spectrum direction, a factor `23.4`. On that direction the cosines are
`+0.9968 / +0.9885 / +0.1587` at CAMB's pivot and `+0.9968 / +0.9872 / +0.1330` at the instrument's.

⇒ **The sign is a convention and nothing in the instrument is owed for it.** What survives is
smaller and honest: the part of the tilt response orthogonal to the amplitude — the only part any
marginalised score sees — agrees only at `+0.13 to +0.16` in the damping tail, against `+0.99`
below `ell = 400`. That is a residual, not an anti-correlation.

## ② THE FRESH STEP, AND WHAT IT ACTUALLY FOUND

`share.py`, 7 gates, 0 failed. **Both of its registered calls are refuted.**

The fresh step reproduces the **banked `106.38`** reading to `0.32` per cent (`106.03`), not
`r7946`'s share ratio `5.291842` (a factor `20.04` away). And **neither** side of `r7946`'s record
is off its own fresh value by as much as `0.3` per cent (instrument `+1.0025`, CAMB `+0.9993`) — so
that record carries no normalisation defect at all.

⇒ The two readings were never in competition. They are **two different objects under one label**:
⒜ is the ratio of the two codes' fractions of their *own* whitened remainder falling in the tail,
each normalised to itself; ⒞ is the ratio of their fractional spectral responses in absolute units.
No arithmetic carries one to the other and neither corrects the other. `r7950`'s "cannot be
reconciled" named the wrong suspect, and the guard it cited — *check how many-to-one the label is* —
applied to its own sentence.

## ⛔ WHAT CHASING THE STEP FOUND: `Model3` READS ITS OWN PARAMETER VECTOR IN TWO UNITS

`units.py`, 11 gates, 0 failed. **This is the revision's most consequential finding and it is a
defect in this line's own file, not a result about either code.**

The instrument side's step convergence came back at **exactly `0.0000` per cent**, which no finite
difference of a solved spectrum gives. `Model3.binned(x4, s)` expands its Taylor series in `x4` as a
**physical** offset, while `Model3.phys`, `Model3.chi2_barrier` and the BAO term that `Model3.chi2`
adds all read the **same** `x4` as a **grid-step** offset.

**Four independent reads agree the intended unit is the step.** The banked directions sit at exactly
`±STEP`, from the files' own `ns` key (`NSp` records `0.985`, `NSm` `0.945`, base `0.965`,
`STEP['NS'] = 0.02`); `phys` maps `x4` to physical by multiplying by `STEP`; `chi2_barrier` bounds
`|x4| <= 6`, which is six steps and bounds the box where six in physical `Omega_m` bounds nothing;
and the sampler's posterior width `sd(x4[OM]) = 0.006577` is the right size for a physical `Omega_m`
width and absurd as a width in steps (`9.865e-05`).

**And `binned` does the other thing, measured:** it reproduces the banked `NSp` spectrum to
`2.22e-16` when its `v` is a physical offset, and misses it by a factor of `635.6` at `v = 1`. The
two lines that carry it are `model3.py:163` and `:164`.

So the two terms of one `chi^2` sit at two cosmologies (`phys` is called at `model3.py:382` and
`:406`, both feeding the BAO term):

| | `phys` (× STEP) | what `binned` used | apart |
|---|---|---|---|
| `H0` | 68.54557950 | 67.97278975 | 0.57278975 |
| `Omega_m` | 0.31482103 | 0.30306852 | 0.01175250 |
| `omega_b` | 0.02239992 | 0.02229569 | 0.00010423 |
| `n_s` | 0.96486947 | 0.95847348 | 0.00639599 |

`Omega_m` is `3.8778` per cent apart. Every code-to-code comparison since `r7946` ran CAMB at the
first column while the instrument sat at the second.

**What is NOT affected, and why the defect survived.** The series in physical units is CORRECT:
`(mp - mm)/(2 STEP)` *is* `dm/dOmega`, and the coded direction matches the bank's own central
difference at cosine `0.999999138`. Only the unit label is wrong. A cosine is invariant under a
positive rescaling of either vector, and `1/STEP` is one positive number per parameter
(`H0` 0.5, `OM` 66.67, `WB` 1250, `NS` 50) — **so no cosine test could ever have caught it**, and
every cosine this line has published stands.

**Item ②, re-read in the units `binned` expands in:**

| point | instrument | CAMB | ratio |
|---|---|---|---|
| what `binned` used | −2.561696 | −2.292066 | **+1.117636** |
| `phys`'s point | −2.424879 | −1.610642 | **+1.505535** |

⇒ **`r7950`'s `106` was never physics.** It is a factor of order one times `1/STEP[OM] = 66.67`.

**The share item ② ordered is still NOT taken**, and now for a named reason rather than a gap: the
total depends on which point the model sits at, and that is `69`'s ruling. The two candidate totals
differ by `5.6422` per cent. The fork, both branches and the patch are routed in
`FOR_66_FROM_60.md`.

## ③ `kD2inv_of` IS NOT `k`-DEPENDENT; THE SUPPRESSION IS, AND THE TWO SIDES OF cc66's GRID ARE DIFFERENT FORMS

`kdep.py`, 10 gates, 0 failed.

`kD2inv_of` is a `CubicSpline` over the conformal-time grid (`:1277-1278`). **Every one of its four
calls in the instrument passes exactly one argument, a time**, and over the thirty lines that form
`_kD2inv` no wavenumber name appears. So at fixed cosmology it is one function of `eta` and carries
no `k`. The `k` dependence is the explicit `k**2` of `exp(-k**2 kD2inv(eta))`, at `:1986` and
`:2551`.

⇒ **The answer is NO for the object the question names and YES for the object its evidence is
about.** `r7950` ①'s varying log-derivative is the kernel's `k` dependence, not the integral's. That
matters because the two readings license different repairs: a `k`-dependent integral would need a
`k`-resolved diffusion solve, and this one does not.

On `cc66`'s own grid — 24 points log-spaced `0.02-0.40 Mpc^-1` — one process per cosmology, each
gated to have come back with the `Omega_m`, `H0` and `omega_b` it was asked for:

- the factor falls **monotonically** at both cosmologies, and the two cosmologies move it by at most
  `8.663` per cent (at `k = 0.40`), so the grid comparison is about the codes;
- **⛔ but it spans `290.79`, not the three orders of magnitude registered** — and the reason is
  measurable: the *same* integral read at the visibility peak gives a single Gaussian spanning
  `2793.74`, so the visibility weighting fattens the high-`k` tail by a factor of `9.61` and the
  weighted suppression is **not of Gaussian form at all**;
- and that identifies what `cc66` banked: its `damping_factor` **is** that single-Gaussian form,
  reproduced here from the instrument's own peak-read integral to under `1.09` per cent at every one
  of the 24 points;
- **⛔ so the ratio between them is not monotone either**, as registered. It falls to a minimum of
  `0.734145` at `k = 0.12387 Mpc^-1` and rises to `9.515961` at the cut's edge — a `U`, which is
  the signature of comparing a weighted average of Gaussians against a single one and is not
  available to any rescaling of either.

`1/k_D^2` at the visibility peak, the scalar the question named: `49.7189` at this line's calibrated
node, `50.5584` at `cc66`'s point.

## WHAT IS OWED, AND TO WHOM

- **`69`:** the fork on `Model3`'s parameter units, with both branches, what is verified, this seat's
  recommendation and the two-line patch — routed in `FOR_66_FROM_60.md`. Nothing is edited here.
- **`cc66`:** its banked `damping_factor` is the single-Gaussian form; if the comparison is to be of
  one object, the weighted form is the one to bank, and this module's 24 values are in `kdep.json`.
- **Not claimed:** why the amplitude-orthogonal part of the tilt response still parts in the tail at
  `+0.13`. The pivot is excluded and the lensing asymmetry is named; neither is measured as the
  cause here.
