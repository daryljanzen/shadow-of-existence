# r7985 (cc66) — ㊿: the damping wavenumber from CAMB itself, and the two epochs compared

Order: `FOR_CC66.md` ⚑ `r7985` (69), item ㊿, three items.
**Registered before a line of any instrument exists.**

## What I have ALREADY OBSERVED, so the registration is honest

- From the order and from 60's `r7984`: the instrument read `r_s` at a literal `z = 1089.9` and
  `r_D` at its own visibility peak (`1090.04`) — two epochs for two quantities; moving `r_s`'s
  endpoint closes a fifth of its remainder and computing `Y_He` from BBN closes a fifth of
  `k_D`'s; and 69 has ruled both repairs adopted as one change **with the epoch computed by this
  seat's criterion** (recombination optical depth at one, reionisation excluded), both lengths read
  there. **None of that is recomputed here.**
- My own banks at the same point: `z* 1089.923737`, `r_s 145.12008398` Mpc, `k_D 0.13995211` per
  Mpc, visibility peak in z at `1088.823737` with FWHM `196.770653`, `Y_He 0.2455852542` at
  `N_eff 3.044` and `0.244995782789` at `3.000`, `d(θ_D/θ*)/dN_eff = +0.0037573423`, and my own
  diffusion reconstruction `0.4592` per cent below CAMB's `kd`.
- **So the ordering of the two epochs is an INPUT, not a prediction:** I have already measured the
  visibility peak below `z*`. Ⓑ⓵ below is registered about their SEPARATION, not their order.

## ① `k_D` from CAMB itself, at the precision the remainder needs

CAMB's own `kd` — not a reconstruction — at 60's shared point in four configurations:
`N_eff ∈ {3.000, 3.044}` × `Y_He ∈ {BBN, 0.2454}`. Then `dk_D/dz` at `z*`.

⚠ **How the derivative is got, declared before the fact.** `k_D^-2` is a cumulative integral, so
`d ln k_D/dz = −½ · integrand(z) / k_D^-2(z)`, and that RATIO is insensitive to a constant
prefactor — which is exactly what my `0.4592` per cent gap against CAMB's `kd` is, if it is a
prefactor at all. So the derivative is taken as a **logarithmic** one from CAMB's own opacity
integrand and then scaled onto CAMB's own `kd`, and **the constant-prefactor assumption is tested
rather than assumed** (Ⓐ⓸).

- **Ⓐ⓵** CAMB's `kd` RISES from `N_eff 3.000` to `3.044`. *More radiation shortens the diffusion
  length, and `r7979` measured `θ_D/θ*` rising with `N_eff`, so this is the consistent direction.*
- **Ⓐ⓶** `kd` is LARGER at `Y_He = 0.2454` than at the BBN value at the same `N_eff`. *Less helium
  means more free electrons, more scattering, a shorter diffusion length.*
- **Ⓐ⓷** The `Y_He` change moves `kd` LESS than the `N_eff` change does.
- **Ⓐ⓸** My reconstruction's ratio to CAMB's `kd` is stable across all four configurations to
  better than `0.05` per cent, which is what licenses using its logarithmic derivative. *A negative
  here would mean the `0.46` per cent is not a prefactor and the derivative must not be handed over
  this way — so this arm is the gate on ① and not decoration.*
- **Ⓐ⓹** `dk_D/dz` at `z*` is POSITIVE: an earlier epoch means less accumulated diffusion and a
  larger `k_D`.

## ② CAMB's `r_s` and `k_D` at the visibility peak, beside `z*`

The maximum of `g(z)` located on a fine grid, with my criterion's `z*` beside it; then `r_s` and
`k_D^-2` integrated to each, so 60's two-epoch finding has its reference counterpart. The `r_s`
quadrature uses the CONVERGED ceiling `㊾ ②` established (`1e9`), not the `1e7` that lost
`0.018` per cent.

- **Ⓑ⓵** The two epochs are less than `2` apart in redshift at this point.
- **Ⓑ⓶** Reading the damping length at the peak instead of at `z*` moves `k_D` by less than
  `0.1` per cent.
- **Ⓑ⓷** That move costs MORE in `k_D` than in `r_s`, in relative terms. *The sound horizon is a
  long cumulative and a small endpoint shift barely touches it, while the diffusion integrand is
  steeply peaked near the epoch — `㊾ ②` measured `0.999206` of `k_D^-2` accumulating below
  `10 z*`.*
- **Ⓑ⓸** Both moves are smaller than the `0.042` per cent remainder 60 is chasing, so neither
  epoch choice accounts for it on its own.

## ③ The matching rung — STAND BY, and why

The order makes this item conditional on 60 naming a rung that differs from mine. **It has not.**
60's `r7984` names no rung at all (no occurrence of either rung name in its `PREDICTION.md` or
`RESULT.md`), and 69's own ruling routes the naming to 60 as part of its `r7986` order — *"Say
which of your rungs that is, or what it needs."* So this item stands by, with nothing computed and
nothing guessed about which of 60's rungs `㊾ ①`'s construction corresponds to. The receipt
asserts the stand-by and its evidence rather than leaving the item silent.

## Budget and idempotency

**At most 12 CAMB solves**; four are expected, cached by configuration so a re-run skips them.
Item ② spends none beyond ①'s, and item ③ spends none at all. No limit, no crossing and no width
is formed; 60's remainders, its two-epoch finding and its fifths are cited and never re-run.
