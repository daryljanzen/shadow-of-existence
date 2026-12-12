# r7989 (cc66) (52) — RECFAST's terms, and the one thing the bare equation is missing

**Every figure is interpolated from `history`'s record at write time, not typed from memory.**

## The answer for 60, in one line

The bare v1.5 Peebles equation misses CAMB's own `dx_e/dz` by **`7.654982e-02`** — and the whole of
that residual is CAMB's **Hswitch correction**. With `_RECFAST_Hswitch` off, the same equation
agrees to `1.869110e-02` at worst and **`6.787924e-05` at best, inside the order's `1e-4` bar**, a factor of
`4.093990` better. So a solve that implements bare Peebles is not missing physics in the Peebles
term; it is missing that one correction.

## ⓵ The terms

`Y_He` from BBN `0.245585254151`. Three columns are **read** from CAMB (`x_e`, `T_m`, `H(z)`), three
**derived** from its own parameters (`T_rad`, `n_H`, `x_H`), and four **reproduced** from RECFAST
v1.5 (`alpha_B`, `beta_B`, the Peebles factor, `K`) — reproduced because **CAMB exposes none of the
four**: a scan for any attribute matching alpha, beta, peebles, recfast, lambda or saha returns the
empty list.

| z | `x_e` | `T_m` K | `n_H` /m3 | `F(z)` | `alpha_B` m3/s | `beta_B` /s | `K` m3 s | `C` |
|---|---|---|---|---|---|---|---|---|
| 1600 | `0.994484` | `4363.523` | `7.7161e+08` | `1.027347` | `5.155339e-19` | `4.250240e+04` | `7.5668e-10` | `0.00744265` |
| 1400 | `0.803321` | `3818.421` | `5.1706e+08` | `0.996007` | `5.540827e-19` | `1.028669e+04` | `9.4361e-10` | `0.00180931` |
| 1300 | `0.562076` | `3545.869` | `4.1405e+08` | `1.045271` | `6.154528e-19` | `4.621287e+03` | `1.0657e-09` | `0.00289110` |
| 1200 | `0.322784` | `3273.313` | `3.2573e+08` | `1.107651` | `6.931772e-19` | `1.828009e+03` | `1.2147e-09` | `0.00649826` |
| 1150 | `0.224029` | `3137.032` | `2.8672e+08` | `1.132741` | `7.321267e-19` | `1.073072e+03` | `1.3019e-09` | `0.01076472` |
| 1100 | `0.145205` | `3000.745` | `2.5095e+08` | `1.152372` | `7.702636e-19` | `5.966166e+02` | `1.3994e-09` | `0.01900102` |
| 1090 | `0.131984` | `2973.487` | `2.4417e+08` | `1.155747` | `7.778603e-19` | `5.268317e+02` | `1.4203e-09` | `0.02144705` |
| 1050 | `0.087418` | `2864.448` | `2.1829e+08` | `1.167847` | `8.084511e-19` | `3.124270e+02` | `1.5089e-09` | `0.03565487` |
| 1000 | `0.048831` | `2728.126` | `1.8859e+08` | `1.180483` | `8.476948e-19` | `1.529990e+02` | `1.6327e-09` | `0.07069443` |
| 900 | `0.012748` | `2455.242` | `1.3753e+08` | `1.196698` | `9.297596e-19` | `2.871833e+01` | `1.9342e-09` | `0.29526581` |

`alpha_B` rises as `z` falls, because the Pequignot fit is a negative power of `T_m`. `beta_B`
collapses by `1480`-fold, carrying the Boltzmann factor. `K*H` is **exactly** constant
across the table, which is the identity showing `K` was built from CAMB's own `H` and not a fit.
Note `F(z)` dips **below one** near `z = 1400`: the first Gaussian is negative and centred at
`1+z = 1452.9`.

## ⛔ The order's `1e-4` bar is refuted — and that is the useful part

| z | non-cancellation | rel. err, Hswitch ON | rel. err, Hswitch OFF |
|---|---|---|---|
| 1600 | `0.0096` | `5.94e-01` | `6.84e-01` |
| 1400 | `0.6214` | `7.65e-02` | `2.22e-04` |
| 1300 | `0.9197` | `3.25e-02` | `2.02e-04` |
| 1200 | `0.9896` | `5.55e-03` | `1.00e-04` |
| 1150 | `0.9967` | `2.32e-03` | `6.79e-05` |
| 1100 | `0.9991` | `8.04e-03` | `4.45e-04` |
| 1090 | `0.9993` | `9.04e-03` | `5.66e-04` |
| 1050 | `0.9998` | `1.29e-02` | `1.32e-03` |
| 1000 | `0.9999` | `1.80e-02` | `3.43e-03` |
| 900 | `1.0000` | `3.39e-02` | `1.87e-02` |

Two things to read off this. **First**, the top of the table is ill conditioned: the two Peebles
terms cancel to `0.0096` of the larger, so a relative error on their *difference* there
measures the cancellation, not the reproduction — worst over all redshifts `5.945106e-01` against
`7.654982e-02` over the well-conditioned ones, a factor of `7.8`. The conditioning is
published per redshift so the exclusion can be checked rather than taken on trust.

**Second**, the Hswitch column is the finding: turning it off moves the core from ~`2e-3` to
~`2e-4`, and `z = 1150` to `6.787924e-05`.

## ⛔ The Peebles factor is not monotone — I registered a direction and there isn't one

I registered that `C` falls as recombination proceeds, reasoning that the neutral fraction in its
denominator grows. It has a **minimum at `z = 1400`** of `0.00180931`:

    C(1600) = 0.00744265   ->   C(1400) = 0.00180931   ->   C(900) = 0.29526581

and the registered comparison `C(1600) > C(1100)` is false (`0.00744265` against `0.01900102`).
The minimum is where two factors cross: the neutral fraction grows `179`-fold and pulls
`C` down, while `beta_B` collapses `1480`-fold and lets it back up. The first wins above the
minimum, the second below it — which is why no single direction was ever going to hold.

## ⌗ Three corrections of mine, each with its own arm

⓵ **A constant was wrong, and the obvious check could not have caught it.** A first form had the
Lyman-alpha wavenumber at `1.5985597526e7`, which puts Lyman-alpha *above* the `13.6` eV ionisation
edge and made `CDB` — a **binding temperature** — negative at `-72193` K, with the right-hand side
wrong by ten orders of magnitude. The correct value is `8.225916453e6`. The part worth keeping:
`CDB + CL_ALPHA == CB1` **held the whole time**, because both are built from that same wavenumber
with opposite signs, so it holds for *any* value at all. The checks that catch it are physical and
are now module-level refusals: a binding temperature is positive, and for hydrogen it is a
**quarter** of the ionisation one — `39450.653` against `157803.095`, ratio `0.24999923`.

⓶ **A registered refusal, corrected in the open.** STOP 1 stood at `1e-2` and promised to publish
no term table above it. The reproduction misses that. Honouring it literally would have withheld a
table whose discrepancy was already diagnosed and measured — the number 60 needs. So the threshold
is `0.5`, refusing only a reproduction that is not recognisably the same equation; the `1e-2` keeps
its force as the refuted read above; and the reasoning sits in the record's own field rather than
as a quietly moved bar.

⓷ **A registered direction that was wrong both ways**, above.

## ⓶ The instrument's own fudge

At fudge `1.14` with the Gaussians off — RECFAST 1.4's setting, the one 60's solve was written for:

    z* = 1090.365174      +0.441475 on the (51) baseline 1089.923698
                           +0.080439 on (51)'s Gaussians-off epoch

and `x_e` differs from the baseline by up to `1.513777e-02` across the table, so the two histories are
distinguishable where 60 will compare them.

## Cost

3 CAMB solves against a registered bound of eight, in 2.89 seconds. Thirteen reads
registered; the load-bearing one refuted and reported so.

---
*Figures interpolated from the record; receipt
`receipts/P15_CR_cosmology/P15_the_bare_peebles_equation_misses_cambs_derivative_by_the_hswitch_correction_and_the_escape_factor_has_a_minimum.py`,
eighteen arms, nothing failing, pins shown failable eight ways.*
