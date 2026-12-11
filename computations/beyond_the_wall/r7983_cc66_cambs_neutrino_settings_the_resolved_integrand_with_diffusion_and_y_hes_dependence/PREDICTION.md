# r7983 (cc66) — ㊾: CAMB's neutrino settings, the resolved integrand with diffusion, and Y_He's dependence

Order: `FOR_CC66.md` ⚑ `r7983` (69), item ㊾, three items. **Registered before a line of any
instrument exists.**

## What I have ALREADY OBSERVED, so the registration is honest

- From the order: 60 has adopted `N_eff = 3.044` on both arms (`r7982`), `r_s` closes from
  `+0.196` to `+0.044` per cent, the shift signature leaves Δ by a factor of fourteen, and
  **`k_D` now sits `+0.042` per cent off where it had agreed to `0.003`** — two equal remainders
  that 69 reads as one common cause. Also: the instrument's epoch is a literal `z = 1089.9` rather
  than its own visibility peak, and on a pure bank its crossing is `156.31` meV against my
  `33.98`. **None of that is recomputed here.**
- My own `r7979`/`r7981` banks at the same point: `z* 1089.923737`, `r_s 145.12008398` Mpc,
  `k_D 0.13995211` per Mpc, `100 θ* 1.03985911`, `Y_He 0.2455852542`, and
  `d(θ_D/θ*)/dN_eff = +0.0037573423`.
- I have run one probe of the parameter object at `Σ = 0.06` while planning this registration, so
  these are **inputs, not predictions**: at that sum the degenerate setting gives one mass
  eigenstate, `nu_mass_degeneracies = [3.044]`, `nu_mass_fractions = [1.0]`,
  `num_nu_massless = 0`, `omnuh2 = 0.0006451617`. Ⓐ⓵ below is registered about the **whole Σ
  ladder**, not about that one point.

## ① The neutrino settings, for the bank of record

At the shared point, read off the parameter object CAMB actually builds — the same two-pass
construction `r7923`'s module uses — across a Σ ladder (`0`, `0.03`, `0.06`, `0.1`, `0.3` eV):
the mass-splitting setting, `num_massive_neutrinos`, `nu_mass_eigenstates`,
`nu_mass_degeneracies`, `nu_mass_fractions`, `num_nu_massless`, `N_eff` and `omnuh2`.

- **Ⓐ⓵** At **every nonzero Σ** the setting is DEGENERATE in the strict sense: exactly ONE mass
  eigenstate, carrying the whole `3.044` as its degeneracy, with mass fraction `1.0` and
  `num_nu_massless = 0`. *This is the per-state degeneracy 60 needs, and the arm is about the
  ladder rather than the one point already observed.*
- **Ⓐ⓶** At `Σ = 0` the whole `3.044` is MASSLESS with no massive eigenstate, so the split moves
  **discontinuously** at zero rather than smoothly. *The reason this matters: a rung built at
  Σ = 0 is not the Σ → 0 limit of the others, which is exactly the composite-bank hazard 60 hit.*
- **Ⓐ⓷** `omnuh2` is LINEAR in Σ to better than `0.1` per cent across the ladder's nonzero rungs.

## ② The integrand, resolved, with diffusion beside it

At the shared point, `N_eff = 3.044`, on **300 log-spaced redshifts from `z*` to `1e7`**:
`c_s(z)`, `R(z)`, `H(z)`, the cumulative `r_s(z)`, and the **diffusion-damping integrand and
cumulative `k_D^-2(z)`** built from CAMB's own opacity, in the Hu–Sugiyama form
`k_D^-2 = ∫ dη (1/(6(1+R)·dκ/dη))·(R²/(1+R) + 16/15)`.

- **Ⓑ⓵** My own quadrature on that grid reproduces CAMB's `rstar` to **under `0.005` per cent**,
  which is the order's own bar and the point of going to 300 points from 30.
- **Ⓑ⓶** My `k_D` from the diffusion integral reproduces CAMB's own `kd` to within `5` per cent.
  *A loose bar on purpose: the prefactor convention is exactly what could differ, and the measured
  gap is what tells 60 whether the two `k_D`s are the same object.*
- **Ⓑ⓷** CAMB's `z*` IS the optical-depth-unity epoch, asserted not claimed: integrating CAMB's
  own opacity from today gives `κ = 1` within `1` in redshift of `zstar`.
- **Ⓑ⓸** The cumulative `k_D^-2` is dominated by the decade just above `z*`: more than half of it
  accumulates below `10·z*`.

## ③ Y_He's dependence, for 60's second repair

CAMB's BBN `Y_He` at the shared point at `N_eff = 3.000` and `3.044`, and its derivatives with
respect to `ω_b` and `N_eff` there, two-sided at declared steps.

- **Ⓒ⓵** `Y_He` RISES with `N_eff`.
- **Ⓒ⓶** `dY_He/dω_b` is NEGATIVE.
- **Ⓒ⓷** The whole `3.000 → 3.044` change in `Y_He` is below `0.001` absolute.
- **Ⓒ⓸** Both derivatives agree two-sided against one-sided to better than `5` per cent, so what
  60 is handed are derivatives and not step artefacts.

## Budget and idempotency

**At most 10 CAMB solves.** Items ① and ③ need **none** — the parameter object and the BBN
predictor are built without running the code — and ② needs one background solve, cached so a
re-run skips it. No limit, no crossing and no width is formed; 60's `+0.044`, its `+0.042`, its
`156.31` meV crossing and its rung accounting are cited and never re-run.
