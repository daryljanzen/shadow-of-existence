# r7952 (60) — REGISTERED BEFORE ANY MEASUREMENT

Order `r7951` ① asks whether the tilt's anti-correlation above `ell = 400` is a convention; ② asks
for one tail bin's `d ln C/dOmega_m` from a fresh step in each code; ③ asks whether `kD2inv_of` is
`k`-dependent at fixed cosmology, with the instrument's factor on `cc66`'s banked grid.

## WHAT I HAVE ALREADY READ, SO NO CALL BELOW IS SECRETLY INFORMED

These are code reads and banked records, disclosed by line number so that the calls can be judged
against what was in hand when they were written.

- `computations/beyond_the_wall/ACOUSTIC_two_arm.py:1979`, `:2611`, `:2954` — the primordial weight
  is `P = k**(NS - 1) / k * dk` at all three sites, with `k` in `Mpc^-1`. **There is no pivot
  literal and no amplitude literal in it.**
- The same file's `:2004`, `:2649`, `:2665`, `:2667`, `:2695`, `:2698`, `:2699`, `:2711`, `:2964` —
  every load of `P` that is not its own definition or an output record is a linear coefficient
  inside a `np.sum(P * ...)` or a `P[None, :] * ...`.
- `r7923_cc66_.../ref555_deg.py:65` — `p.InitPower.set_params(As=2.1e-9, ns=ns)`. **The pivot is
  whatever CAMB's default is; I have NOT read its value and will read it from the live object.**
- `r7842_60_.../score_ttteee.py:121-122` — `A = (m F d)/(m F m)` is fitted in CLOSED FORM at every
  point and `r = d - A * m`. So the amplitude is marginalised in the score the cosines sit on, and
  `m` is the direction it absorbs.
- `ACOUSTIC_two_arm.py:1277-1278` — `kD2inv_of = CubicSpline(_egrid, _kD2inv)`. **Its one argument
  is conformal time.** The suppression that reads it is `:1986`,
  `Dmp = exp(-dampx * k**2 * kD2inv_of(ee))`, where the `k` dependence is the explicit `k**2`.
- `r7950`'s `others.json` — the raw `n_s` cosines on the 555 shared bins: `+0.914700` below 400,
  `-0.726772` on the peaks, `-0.982208` in the tail.
- `r7949_cc66_.../damping_and_responses.json` — `k_grid`, 24 points log-spaced `0.02-0.40 Mpc^-1`;
  `damping_factor`; `d_damping_dOm`; `d_damping_dwb`; `cos_tau_amplitude = 0.9999970626`. Its point
  is `H0 = 68.398612`, `Om = 0.301317`, `omega_b = 0.022527`, `n_s = 0.968718`, `tau = 0.058108` —
  **not** this line's calibrated node.
- `r7950`'s `RESULT.md:49-51` — the two readings item ② must adjudicate between: `-171.2144`
  against `-1.6095` (`106.38` apart, no zero crossing in either model), and `r7946`'s own tail
  share ratio `5.291842`.

## Ⓟ — THE PIVOT, AND WHAT THE AMPLITUDE DIRECTION IS

- **Ⓟ⓵ STRONG.** The instrument's implicit pivot is `k_p = 1 Mpc^-1` exactly, because `k**(NS-1)`
  is written in `Mpc^-1` with no rescaling: at `k = 1` the weight is `1` for every `n_s`.
  *Reachable negative:* a pivot or amplitude factor somewhere in the weight or applied to `Cl`.
- **Ⓟ⓶ WEAK.** CAMB's pivot, read from the live object, is **not** `1 Mpc^-1`, so the two codes'
  raw `n_s` responses differ by a NONZERO multiple of the spectrum itself,
  `ln(k_p'/k_p) * dC/dlnA`. *Reachable negative:* `pivot_scalar == 1.0`.
- **Ⓟ⓷ STRONG.** `Cl` is exactly linear in the primordial amplitude in the instrument: every load
  of `P` is a linear coefficient in a `k`-sum and nothing upstream of the ODE solve reads it, so
  `dC/dlnA = C` identically. *Reachable negative:* a load of `P` inside `evolve`, or any load where
  `P` appears at a power other than one.

## Ⓐ — THE PROJECTION, AND WHETHER THE ANTI-CORRELATION SURVIVES IT

- **Ⓐ⓵ STRONG.** The score's closed-form amplitude already makes the fitted residual `F`-orthogonal
  to `m`: `m F r = 0` to machine precision, measured on the live score, so the `m` direction is
  absorbed before any correlation is formed rather than by a choice made here. *Reachable
  negative:* a `m F r` that is not at the rounding level of `m F d`.
- **Ⓐ⓶ WEAK — THE CALL THAT MATTERS.** Projecting the amplitude direction out of both codes'
  whitened `n_s` responses REMOVES the anti-correlation: the projected cosine is positive in all
  three ranges. *Reachable negative:* a projected cosine still below zero on the peaks or in the
  tail. If the negative lands, the difference is a shape difference and I must say which transfer
  the tilt multiplies, at which `k`, and how `k` maps to `ell` for it.
- **Ⓐ⓷ WEAK.** And the projection is pivot-invariant, shown by MOVING the pivot rather than by
  algebra: rebuilding CAMB's `n_s` response at `pivot_scalar = 1 Mpc^-1` moves at least one RAW
  range cosine by more than `0.1`, and moves every PROJECTED range cosine by less than `1e-6`.
  *Reachable negative:* the raw cosines do not move, or a projected one does.
- **Ⓐ⓸ NO CALL.** Whether the surviving projected tail cosine is above `0.9`. Reported, not called.

## Ⓜ — THE OMEGA_M TAIL SHARE FROM A FRESH STEP

- **Ⓜ⓵ WEAK.** A fresh-step `d ln C/dOmega_m` in one tail bin, taken in each code at the same
  `Omega_m` and the same bin, reproduces `r7946`'s tail share ratio `5.291842` to within a factor
  of `2` and does **not** reproduce the `-171.2144 / -1.6095` pair, whose factor `106.38` came from
  vectors banked for cosines where the normalisation cancels. *Reachable negative:* it reproduces
  the `106.38` reading, or neither, or lands between them.
- **Ⓜ⓶ NO CALL.** Whether the damping's share of the tail difference can be defended once the
  fresh step is in hand. I will take it only if the fresh step and the banked record agree on which
  object is being divided; otherwise I will say what is missing.

## Ⓚ — THE POINTWISE DAMPING'S k-DEPENDENCE

- **Ⓚ⓵ STRONG, AND IT CORRECTS THE ORDER'S PREMISE IN ONE DIRECTION.** `kD2inv_of` is **not**
  `k`-dependent: it is a function of conformal time alone, so the answer to `cc66`'s question as
  asked is NO for the integral and YES for the factor the integral builds — the `k` dependence is
  the explicit `k**2` in the exponent, and the varying log-derivative `r7950` ① measured is a fact
  about the factor and not about `kD2inv_of`. *Reachable negative:* `kD2inv_of` takes `k`, or any
  `k` enters `_int` or `_kD2inv`.
- **Ⓚ⓶ WEAK.** The instrument's damping factor on `cc66`'s 24-point grid falls monotonically in `k`
  and spans more than three orders of magnitude between `0.02` and `0.40 Mpc^-1`. *Reachable
  negative:* a non-monotone factor, or a span under `1e3`.
- **Ⓚ⓷ WEAK.** Evaluated at `cc66`'s own point rather than this line's calibrated node, the factor
  moves by less than `25` per cent at every one of the 24 points, so the grid comparison is not
  dominated by the difference in cosmology. *Reachable negative:* any point moving more than that.

## THE GUARDS THIS REVISION IS MOST LIKELY TO TRIP

- *When two descriptions differ, first ask whether the difference survives a change of clock.* The
  pivot IS the clock here, and Ⓐ⓷ is that test done as a measurement rather than asserted.
- *A sentence located in the paper is a fact about the object the paper is talking about, and which
  object that is has to be established first.* Ⓚ⓵ is exactly this: the order's "it is k-dependent"
  names `kD2inv_of`, and the evidence is about the suppression.
- *An identification has to be checked on the loci the object itself distinguishes.* Ⓚ⓷ checks the
  grid comparison at both cosmologies rather than one.
- The instrument's bytes stay unchanged, as ruled at `r7949`. Nothing below edits
  `ACOUSTIC_two_arm.py`.
