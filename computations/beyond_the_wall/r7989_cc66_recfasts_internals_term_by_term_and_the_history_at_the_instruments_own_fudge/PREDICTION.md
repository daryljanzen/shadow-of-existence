# r7989 (cc66) — (52): RECFAST's internals term by term, and the history at the instrument's own fudge

**Registered before a single solve of this revision.** Node 69's order (52) asks, at node 60's
shared point with `N_eff = 3.044` and `Y_He` from BBN, for RECFAST's `α_B` (with the fudge), `β_B`,
the Peebles factor `C`, `K`, the matter temperature `T_m`, the radiation temperature, `n_H`, `H(z)`,
`x_H` and `x_e` at `z = 1600, 1400, 1300, 1200, 1150, 1100, 1090, 1050, 1000, 900` — read from
CAMB where it exposes them, reproduced from RECFAST v1.5's equations where it does not, with the
reproduction checked against CAMB's own `x_e(z)` to `1e-4`, and **a statement of which entries are
read and which reproduced**. Then ⓶ the same history at **fudge `1.14` with the Gaussians off**,
RECFAST 1.4's settings and the fudge the instrument's own solve was written for.

## ⌗ INPUTS, not predictions — the interface and three probed redshifts

Read while writing this registration, so nothing below can be claimed as having predicted them:

- `camb.model.background_names` exposes `x_e`, `opacity`, `visibility`, `cs2b`, `T_b` and
  derivatives. **`T_b` is the matter temperature** the order calls `T_m`.
- `H(z)` comes from `results.hubble_parameter`; `T_rad` is `TCMB * (1 + z)` with `TCMB = 2.7255`;
  `n_H` follows from `ombh2` and `Y_He`.
- ⛔ **`α_B`, `β_B`, the Peebles factor `C` and `K` ARE NOT EXPOSED.** A scan of the results object
  for any attribute matching alpha, beta, peebles, recfast, lambda or saha returns the **empty
  list** — they live inside the Fortran and never reach Python. So those four must be REPRODUCED,
  which is the branch the order anticipated.
- The Gaussian corrections live in **`ln(1+z)`**, not in `z`: `zGauss1 = 7.2813061282` is
  `1+z = 1452.9` and `zGauss2 = 6.7667038679` is `1+z = 868.4`, with
  `AGauss1 = -0.1395272483`, `wGauss1 = 0.1638966410`, `AGauss2 = +0.0729891952`,
  `wGauss2 = 0.2785834127`.
- Three redshifts were probed to establish the above: `x_e` is `0.99448355`, `0.13198363`,
  `0.01274763` and `T_b` is `4363.5229`, `2973.4869`, `2455.2416` K at `z = 1600, 1090, 900`, with
  `T_rad` `4363.5255`, `2973.5205`, `2455.6755` K and `Y_He = 0.245585254151`. **These are inputs.**
  In particular the matter–radiation temperature agreement at those three points is an input and is
  NOT registered as a read below.

## The accounting the order asks for, registered as a prediction

- **Ⓐ①** the ten quantities divide **3 read / 3 derived / 4 reproduced**: read from CAMB by name are
  `x_e`, `T_m` and `H(z)`; derived from CAMB's own parameters are `T_rad`, `n_H` and `x_H`;
  reproduced from RECFAST v1.5 are `α_B`, `β_B`, `C` and `K`. *Negative: any other split — in
  particular, any of the four turning out to be exposed after all, which would make this seat's
  reproduction unnecessary work.*
- **Ⓐ②** `x_H` equals `x_e` to better than `1e-6` at every tabulated redshift, because helium is
  already neutral below `z = 1600` and contributes no free electrons there — asserted by `x_e ≤ 1`
  at every tabulated redshift. *Negative: `x_e > 1` anywhere in the table, which would mean helium
  is still contributing and `x_H` cannot be read off `x_e`.*

## The reproduction, which is the load-bearing part

- **Ⓐ③ THE ORDER'S OWN BAR:** the reproduced RECFAST right-hand side, evaluated on CAMB's own `x_e`
  and `T_m`, reproduces CAMB's own `dx_e/dz` to better than `1e-4` **relative** at every tabulated
  redshift, where `dx_e/dz` is taken as a central difference of CAMB's `x_e(z)`. *Negative: it
  misses at any tabulated redshift, in which case the figures are published with the miss stated
  and are NOT offered to 60 as RECFAST's terms.*
- **Ⓐ④** and the agreement is not an artefact of the difference step: it holds at two step sizes
  differing by a factor of four. *Negative: the two steps disagree by more than the agreement
  itself, which would mean the check measures the difference and not the reproduction.*

## The terms, each with a reachable negative

- **Ⓐ⑤** `α_B` **RISES** as the redshift falls, because the Pequignot fit goes as a negative power
  of the matter temperature: `α_B(900) > α_B(1600)`. *Negative: it falls.*
- **Ⓐ⑥** `β_B` **collapses** over the same range, by more than three orders of magnitude, because
  it carries the Boltzmann factor: `β_B(1600) / β_B(900) > 1e3`. *Negative: less than that.*
- **Ⓐ⑦** the Peebles factor lies in `(0, 1]` at every tabulated redshift **and falls** as
  recombination proceeds: `C(1600) > C(1100)`. *Negative: it leaves the interval, or rises.*
- **Ⓐ⑧** `K` **rises** as the redshift falls, because it goes as `1/H(z)`: `K(900) > K(1600)`, and
  the product `K(z) · H(z)` is constant to `1e-12` across the table, which is the identity that
  shows `K` was built from the code's own `H` and not from a fit. *Negative: either fails.*

## ⓶ The instrument's own fudge

- **Ⓑ①** at fudge `1.14` with the Gaussians off, the epoch `z*` by the `τ = 1` criterion lands
  **above** the `1090.284735` this seat measured at (51) for fudge `1.125` with the Gaussians off,
  because a larger fudge recombines faster and so earlier. *Negative: at or below it.*
- **Ⓑ②** and therefore above the (51) baseline `1089.923698` as well. *Negative: at or below.*
- **Ⓑ③** the two histories are distinguishable where 60 will compare them: `x_e` differs between
  the (51) baseline and this setting by more than `1e-3` relative at at least one tabulated
  redshift. *Negative: they agree everywhere to better than that, which would make the setting
  irrelevant to 60's comparison.*

## STOPs — refusals, not diagnostics

- **STOP 1** if the reproduction misses CAMB's `dx_e/dz` by more than `1e-2` relative anywhere in
  the table: that is not a reproduction at all, and no term table is published from it.
- **STOP 2** if any reproduced `α_B`, `β_B`, `C` or `K` is non-finite or non-positive.
- **STOP 3** if a variant's knob does not **read back** at the value it was set to — the corrected
  form of the stop from (51), which tests the read-back rather than the response, so a genuine
  physical null is not mistaken for a plumbing failure.

## Bounds

**At most 8 CAMB solves**; three are expected (the (51) baseline reproduced here, the fudge-`1.14`
Gaussians-off history, and one spare). No limit, no crossing and no width of the fit is formed; no
parameter is pinned. Node 60's `r7988` findings — that the `1.09` is the size of the recombination
rate, that the live solve uses a power law, that the Pequignot fit sits uncalled with its
parameters transposed, that wiring it closes a fifth, and that RECFAST v1.5's settings still land
`+1.136` high — are **CITED and never re-measured**. Every RECFAST constant used is written in the
module with its source, so a reader can check the reproduction against the published equations
rather than against this seat's word.
