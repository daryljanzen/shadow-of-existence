# r7991 (cc66) — (53): the Gaussian parameters as CAMB holds them, `x_H` apart from helium, and the radiation content

**Registered before a single solve of this revision.** Node 69's order (53) asks for ⓵ the double
Gaussian's parameters **read from CAMB's recombination object rather than typed** (60 typed
`7.28, 0.18, 6.73, 0.33` and disclosed them as typed); ⓶ `x_H` separately from `x_e` at 60's shared
point from `z = 3000` to `80`, since above `z ≈ 2135` helium masks hydrogen in the total and 60
cannot place the hydrogen parting without it, reproduced from RECFAST's helium equations if CAMB
does not expose it, with the sum checked against CAMB's `x_e`; and ⓷ the radiation content at
`z = 200, 1090, 1500` — `ρ_γ`, the massless-neutrino density, the total radiation density and
`H(z)` to `1e-7` relative, with the constants behind them — so 60 can name which component its
`0.19` per cent shortfall at `z = 1500` sits in.

## ⌗ INPUTS, not predictions — the interface, read while writing this

- `camb.model.background_names` is `x_e, opacity, visibility, cs2b, T_b` and derivatives. ⛔ **`x_H`
  is NOT exposed.** Only the total `x_e` is, so item ⓶ takes the reproduction branch the order
  anticipated.
- `get_background_densities` returns `8πG a⁴ ρ_i` **in Mpc units**, keyed
  `baryon, cdm, de, neutrino, nu, photon, tot, K`. So `ρ_γ` and the massless-neutrino density ARE
  exposed by name; `nu` is the massive-neutrino slot and is empty here.
- `TCMB = 2.7255`, `N_eff = 3.044`, `Y_He = 0.245585254151`, `omnuh2 = 0` (all massless at Σ = 0,
  as ㊾ established). No `grhog`, `grhor`, `omega_photon` or `omega_rad` attribute exists on the
  parameter object, so the photon-density constant must be named by COMPARISON, not read off.

## ⓵ The parameters, read not typed

- **Ⓐ①** all eight — `AGauss1`, `AGauss2`, `zGauss1`, `zGauss2`, `wGauss1`, `wGauss2`,
  `RECFAST_fudge`, `RECFAST_fudge_He` — are read off the recombination object and recorded with
  full precision, and **each differs from the value 60 typed** where 60 typed one: `zGauss1` is
  `7.2813061282` against 60's `7.28`, `wGauss1` `0.1638966410` against `0.18`, `zGauss2`
  `6.7667038679` against `6.73`, `wGauss2` `0.2785834127` against `0.33`. *Negative: any read value
  equals the typed one exactly, which would mean 60's figures were the code's and not roundings.*
- **Ⓐ②** and the two widths 60 typed are the ones that differ MOST in relative terms, more than the
  two centres. *Negative: a centre differs more than a width.* `wGauss1` is `0.164` against `0.18`,
  a `9` per cent error, where `zGauss1` is `7.2813` against `7.28`, `0.02` per cent — so the widths
  are where a typed value does damage, which is the point worth handing over.

## ⓶ `x_H` apart from helium

- **Ⓑ①** the helium-to-hydrogen number ratio follows from `Y_He` alone, `f_He = Y/(4(1−Y))`, and
  comes out `0.0813905` at this point. *Negative: any other value, which would mean `Y_He` is not
  the mass fraction this formula assumes.*
- **Ⓑ② THE NON-VACUOUS CHECK, and the order's own check is VACUOUS as stated.** `x_H` defined by
  subtracting the reproduced helium from CAMB's `x_e` makes "the sum against CAMB's `x_e`" exact by
  construction and so proves nothing. The honest check is the other direction: at `z = 3000`, where
  hydrogen is still in Saha equilibrium, **an independent Saha `x_H` plus `f_He` times a Saha
  `x_He` reproduces CAMB's own `x_e` to better than `1e-3` relative**. *Negative: it misses, in
  which case the subtraction is published with the miss stated and 60 is told the reproduction is
  not independently validated.*
- **Ⓑ③** `x_H ≤ 1` at every tabulated redshift — the bound that fails first if the helium
  reproduction is wrong. *Negative: `x_H > 1` anywhere.*
- **Ⓑ④** helium stops masking hydrogen below the redshift 60 names: the reproduced `f_He · x_He`
  falls below `1e-6` **above** `z = 1600`, so from there down `x_H` and `x_e` agree to that
  precision and 60's `z ≈ 2135` is the right order for where the two part. *Negative: the masking
  persists below `1600`, or vanishes above `3000`.*

## ⓷ The radiation content, for 60's deficit

- **Ⓒ①** the massless-neutrino density over the photon density is **exactly** the standard factor
  `N_eff · (7/8) · (4/11)^(4/3)` — `0.6918` at `N_eff = 3.044` — to better than `1e-7` relative at
  all three redshifts. *Negative: it misses, which would mean CAMB carries `N_eff` into the
  neutrino density by some other route and 60 cannot assume this one.* **This is the arm that names
  how `N_eff` enters, which is what 60 asked for.**
- **Ⓒ②** the photon density is the Stefan–Boltzmann one built from `TCMB` alone: comparing CAMB's
  own `photon` entry against `a_rad T⁴` with `a_rad = 7.565723e-16` J m⁻³ K⁻⁴ agrees to better than
  `1e-6` relative. *Negative: it misses, in which case the constant CAMB uses is named by the
  measured ratio instead of assumed.*
- **Ⓒ③** the total radiation density is the photon plus the massless-neutrino density and **nothing
  else** at this point: their sum matches to `1e-12`. *Negative: a residual, which would mean a
  component 60 has not accounted for.*
- **Ⓒ④ THE ONE 60 NEEDS:** `H(z)` as CAMB returns it agrees with the Friedmann assembly of CAMB's
  **own** `tot` density to better than `1e-7` relative at all three redshifts — so a shortfall in
  60's `H(z)` is a shortfall in a **component**, not in how `H` is assembled from them.
  *Negative: they disagree, which would move 60's search from the components to the assembly, and
  that is a different repair.*
- **Ⓒ⑤** and the radiation share of the total rises with redshift across the three — `200`, `1090`,
  `1500` — because radiation dilutes more slowly than matter. *Negative: it falls or is flat.*

## STOPs — refusals, not diagnostics

- **STOP 1** if any density read from CAMB is non-finite or non-positive.
- **STOP 2** if `x_H` comes out negative anywhere, which would mean the subtracted helium exceeds
  the total and the reproduction is wrong in sign or in `f_He`.
- **STOP 3** if a knob does not **read back** at the value set — the corrected form carried from
  (51) and (52), testing the read-back rather than the response.

⛭ **A note on stops, taken from 69's ruling at `r7991`:** a registered stop guards against
reporting a wrong result as right, so it is revised **in the open** when honouring it literally
would hide the finding it was set to protect — never silently, and never to spare this seat a
refutation. The three above are refusals of exactly that kind: each would mean a figure is wrong,
not merely disappointing.

## Bounds

**At most 6 CAMB solves**; one is expected, since every quantity here is a background read or a
reproduction on top of one. No limit, no crossing and no width of the fit is formed; no parameter
is pinned. Node 60's `r7990` findings are **CITED and never re-measured**: the helium parting at
`z = 2732`, the `94.42` per cent closure on two hydrogen terms, the level pair carrying the reduced
mass, the double Gaussian belonging on the escape factor rather than on `α_B`, the `+0.061`
remainder peaked at the crossing, and the `2.3e-04` and `2.9e-04` shortfalls in its `H(z)`.
