# r7981 (cc66) — ㊽: the sound-horizon integrand, the amplitude-projected shares, and the N_eff repair sized on the spectrum

Order: `FOR_CC66.md` ⚑ `r7981` (69), item ㊽, three items and two questions.
**Registered before a line of any instrument exists.**

## What I have ALREADY OBSERVED, so the registration is honest

- From the order: 60's `r7980` finds the **sound horizon** is the one thermodynamic quantity that
  differs at the shared point — the instrument's is `0.196` per cent longer than mine — that `θ*`
  inherits it exactly while `z*`, `r_D`, `θ_D` and the projection agree to `0.003` per cent, and
  that 69's own `r_s` sketch puts `N_eff` alone at `+0.151` of that `+0.196`. **None of that is
  recomputed here**; item ① is CAMB's integrand so 60 can do its own remainder test.
- From the order: the instrument codes `N_eff = 3.000` where this seat uses `3.044`.
- My own `r7977` table, which item ② re-reads: `N_eff 0.401254`, `H0 0.356156`, `Ω_m 0.333152`,
  `Y_He 0.298091`, `AGauss1 0.292546`, `θ*  0.269564`, `A_L 0.109230`, `τ 0.000656`, the plain
  fudge `0.000638`, with the six parameters jointly `0.631956` and all fourteen `0.950685`.
- My own `r7979` bank at the same point: `z* 1089.923737`, `r_s 145.120084` Mpc,
  `100 θ* 1.03985911`, `d(θ_D/θ*)/dN_eff = +0.0037573423`.

## The two questions, answered first because neither needs a prediction

**60's projection question.** My `θ*` is `r_s(z*)` over the **comoving radial distance to `z*`** —
the `D_M`-like one — and that is **measured, not asserted**: CAMB's own `thetastar` equals
`rstar/DAstar` to machine precision, and `DAstar` equals `comoving_radial_distance(z*)`. Item ①
asserts both identities on this revision's own solve.

**60's ㊻ question.** **No — ㊻'s shares were read WITHOUT the amplitude direction removed.** Each
was a one-template least squares of Δ on that template alone, in the whitened metric, with nothing
projected out. Item ② re-reads all fourteen with it removed and gives **both columns**.

## ① The integrand, at 60's shared point

CAMB's `c_s(z)` (from `R = 3ρ_b/4ρ_γ`, with the two densities taken from CAMB's own background
rather than from a formula of mine), `H(z)`, and the cumulative `r_s(z)` from `z*` upward, on 30
log-spaced points from `z*` to `1e6`. The same at `N_eff = 3.000`, everything else held.

- **Ⓐ⓵** My cumulative integral from `z*` to `1e6` reproduces CAMB's own `rstar` to better than
  `1` per cent. *A trapezoid on 30 log-spaced points against the code's own integrator: the bar is
  loose on purpose, and the measured gap is what 60 needs to know before using the grid.*
- **Ⓐ⓶** `c_s²` at `z*` lands between `0.15` and `0.25`.
- **Ⓐ⓷** At `N_eff = 3.000` the sound horizon is **LONGER** than at `3.044`, which is the direction
  69's sketch implies for an instrument that codes `3.000` and gets a longer `r_s`.
- **Ⓐ⓸** The `N_eff`-alone share that CAMB's own integrator gives agrees with 69's `+0.151` per
  cent sketch to within `20` per cent relative. *This is the item's point: whether the sketch holds
  on the real integrand.*

## ② The ㊻ shares with the amplitude removed

Same fourteen members, same Δ, same metric, **zero new solves** — `r7977`'s cached spectra are
reused. The amplitude direction is removed from Δ **and** from every template before each
one-template fit, because projecting only the templates would leave the part of Δ the amplitude
explains in the target.

⚠ The amplitude direction is taken as **the model vector itself**, since that is what profiling the
amplitude actually removes, and `r7979` measured the `A_s` template's cosine with it at `+0.99947`
— close but not identical, so the `A_s`-template reading is given **beside** it rather than instead.

- **Ⓑ⓵** The ranking's **top member changes** once the amplitude is removed.
- **Ⓑ⓶** Every member's share **falls or stays equal**; none rises. *A projection removes a
  direction from the target too, so a share that rose would be arithmetic to re-check.*
- **Ⓑ⓷** `A_s`'s own share falls below `0.05`, from `0.724998` — the direction being nearly the
  model, almost nothing of it survives.
- **Ⓑ⓸** The six-parameter joint share falls below the `0.631956` of record.

## ③ The N_eff repair, carried to the spectrum

At 60's shared point: CAMB's spectra at `N_eff = 3.000` minus at `3.044`, whitened on the `555`
mask, and the fraction of 60's Δ that this one difference takes — **below ℓ 800 and over the whole
mask**, both.

- **Ⓒ⓵** The fraction is **larger below ℓ 800** than over the whole mask.
- **Ⓒ⓶** It is **below `0.5`** on both: one knob cannot account for most of Δ.
- **Ⓒ⓷** It is **above `0.02`** on at least one of the two, so the repair is worth 60 making.
- **Ⓒ⓸** The difference vector's whitened cosine with 60's Δ is **negative** — the instrument's
  `3.000` being what makes its spectrum differ from mine in the direction Δ points.

## Budget and idempotency

**At most 15 CAMB solves**, one closed run, cached by key so a re-run skips what is done. Item ②
spends **none**. No limit, no crossing and no width is formed; 60's `0.196`, its `0.151` and its
`r7980` conclusions are cited and never re-run, and Δ is read from the record `r7977` built.
