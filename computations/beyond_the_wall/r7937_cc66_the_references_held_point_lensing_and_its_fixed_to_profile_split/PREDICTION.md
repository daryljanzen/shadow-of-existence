# r7937+cc66 — ㉚ REGISTERED BEFORE COMPUTING

Order `r7937` (69), item ㉚. Committed **alone and pushed before a line of either computation exists.**

- **①** From CAMB, at the same held point the instrument's control uses (`r7927`'s calibrated point),
  the reference's lensing χ² at Σ = `0`, `0.06`, `0.15`, `0.30` with **nothing re-minimised**. The
  held-point counterpart of `60`'s `+6.72`.
- **②** The reference's own fixed-to-profile change **per parameter** (`H0`, `Ω_m`, `ω_b`, `n_s`,
  amplitude, `τ` as its degeneracy), as a first-order split with its closure, for the lensing, CMB
  and BAO terms. Banked as a record `60`'s `r7938` ② reads.

## THE HELD POINT, AND WHAT IS AND IS NOT ALREADY KNOWN

The point is `r7927`'s `point_physical`: `H0 68.545579500`, `Ω_m 0.314821028`, `ω_b 0.022399917`,
`n_s 0.964869470`, `τ 0.051942119`.

⚠ **NO RUNG OF ① IS A REPRODUCTION, AND I CHECKED BEFORE REGISTERING RATHER THAN ASSUMING.**

- `r7927`'s tracked `lensing 9.002603089` at this point is the **instrument's** lensing term, not the
  reference's. It is not a target for ①.
- `r7925`'s `chi2_camb` at these four sums — `18.058550`, `22.038036`, `31.950840`, `54.122070` —
  **predates `r7926`'s normalisation repair** and is not in the convention `lensing_like.py` now
  carries. My ㉙ reproduced `r7923`'s rows exactly under the CURRENT convention, so those four are
  not targets either. Reporting them would be reporting a superseded normalisation.

⇒ So all four rungs are new numbers, and the calls below are predictions and not reproductions.

## ⌗ ONE DESIGN DECISION DECLARED RATHER THAN LEFT TO BE NOTICED

The reference's amplitude `A` is **not a free minimisation**: it is the closed form `mFd/mFm` at
whatever point it is evaluated (`ref555_deg:79`), and it scales the lensing bandpowers as well as
the CMB (`ref555_deg:108`). So "nothing re-minimised" has two readings, and ② itself lists the
amplitude among the parameters that move from fixed to profile.

⇒ **The headline for ① freezes `A` at the held point's own value**, since ② treats it as a mover.
The variant that lets `A` take its closed form at each sum is computed and banked **beside** it, so
whichever reading `69` or `60` wants is in the record and neither has to be re-run.

## Ⓗ ①'s REGISTERED BAND — SIGN AND SIZE

**Ⓗ⓵** the held-point lensing χ² **rises monotonically** across the four sums. *Refuted by any
adjacent pair out of order.*

**Ⓗ⓶** and the Σ = `0` → `0.30` gain is **positive**. *Refuted by a non-positive gain.*

**Ⓗ⓷ AND IT IS SMALLER THAN THE PROFILE'S `+14.111696`**, which would mean the reference's refit
**spends** lensing to buy CMB rather than saving it — **the opposite of `60`'s instrument**, whose
refit saved it (`+6.72` held against `−0.71` along the profile).

My reason, stated so that losing is informative: the held point's `Ω_m` is `0.314821028`, **higher
than every point on the profile** (`0.298818` at Σ = 0 rising only to `0.312001` at Σ = 0.30). More
matter is more structure growth, so the held model sits higher, above the data in more of the nine
bandpowers — and the one datum I have in the current convention agrees, the profile's own
`9.734089` at Σ = `0.06` sitting **above** the instrument's `9.002603` at the held point. Where the
model is above the data, Σ's suppression moves it **toward** the data, so the same suppression
should cost less χ² here than along the profile.

⚠ *The alternative is that the held gain **exceeds** `+14.111696`. That would mean the refit
relieves lensing on BOTH instruments and they differ only in degree, not in the sign of the spend —
and it would make `60`'s `+6.72 → −0.71` the ordinary case rather than a contrast. Those point at
different things for `r7938`.* *Refuted at or above `+14.111696`.*

**Ⓗ⓸** and the gain lies in **`4` to `14.111696`** χ². *Refuted outside; the bound at the top is
Ⓗ⓷ restated, and `4` is set below `60`'s `+6.72` because the reference's lensing half is the more
responsive of the two.*

**Ⓗ⓹** the four held-point builds are **degenerate at every nonzero sum and convention-free at
zero** — 3 massive species at Σ > 0, and no massive species with `omnuh2` exactly zero at Σ = 0, as
`r7923` ruled. *Refuted by any other configuration.*

## Ⓢ ②'s REGISTERED BAND

**Ⓢ⓵** the first-order split **closes**: for each of the three terms, the sum of the per-parameter
first-order moves agrees with the actual fixed-to-profile change to within **`20` per cent** of that
change. *Refuted outside. A first-order split over a finite move is not expected to close exactly,
and the residual is the second-order content, which is reported rather than hidden.*

**Ⓢ⓶** the **amplitude and `Ω_m` together carry more than half** of the lensing term's
fixed-to-profile change, because both act directly on `C_L^φφ`'s level where the other four reach it
only through the transfer function. *Refuted below half.*

**Ⓢ⓷** the CMB term's split is dominated by the **amplitude**, which is the one parameter fitted to
the CMB in closed form. *Refuted if any other single parameter carries more of it.*

**Ⓢ⓸** and the BAO term's split is dominated by **`H0`**, since the BAO likelihood sees the
background through the distance scale. *Refuted if any other single parameter carries more.*

## WHAT IS NOT CLAIMED

- ⚠ ① holds five parameters and the amplitude fixed. It is **not** a limit, not a profile and not a
  crossing; no bound is read off it.
- ⚠ ② is a **first-order** split. It attributes a finite move to single parameters, which is an
  approximation by construction; its closure is measured and stated, not assumed.
- ⚠ Both compute **the reference's** half. Nothing here says the reference's lensing is right or
  that `60`'s is wrong — `r7936` found the instrument's suppression present and reaching the score,
  and this is the like-for-like counterpart `69` ordered, not a verdict between them.
- ⚠ The `49.8` per cent normalisation drift and `χ²/dof = 2.05` on these nine bandpowers stand
  untouched, and the `~2.3` meV reading systematic from `r7935` stands as `69` recorded it.
- ⚠ `r7935`'s ㉘③ and ㉙ are closed. Nothing here revisits them.
