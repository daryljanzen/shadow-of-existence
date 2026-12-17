# r7991 (53) -- the correction parameters as CAMB holds them, the hydrogen fraction
# apart from helium, and the radiation content

`1` solve of the instrument, `0.55` s.  Receipt
`receipts/P15_CR_cosmology/P15_cambs_gaussian_widths_are_mistyped_worse_than_its_centres_and_a_saha_helium_cannot_place_the_hydrogen_fraction_across_the_parting.py`:
**23 arms, 0 failed.**

Nine reads were registered before a line of this computation existed (`PREDICTION.md`, committed
alone at `be4c939e9`).  **Nine ran: six held and three are refuted.**  Four further readings are
labelled UNREGISTERED throughout -- in the record, the receipt and here -- because they were taken
after the measurement rather than before it.

---

## ① The parameters as the instrument holds them -- and the widths are where typing hurts

All eight read off the recombination object at the precision it holds them.  Node 60 typed four of
them into `r7990`; none of the four is the value in use.

| parameter | as CAMB holds it | as 60 typed it | relative |
|---|---|---|---|
| `RECFAST_fudge` | `1.125` | -- | -- |
| `RECFAST_fudge_He` | `0.8472367977` | -- | -- |
| `AGauss1` | `-0.1395272483` | -- | -- |
| `AGauss2` | `0.0729891952` | -- | -- |
| `zGauss1` | `7.281306128` | `7.28` | `0.0179` % |
| `zGauss2` | `6.766703868` | `6.73` | `0.5454` % |
| `wGauss1` | `0.163896641` | `0.18` | `8.9463` % |
| `wGauss2` | `0.2785834127` | `0.33` | `15.5808` % |

**The centres are nearly right and the widths are badly wrong.**  60's centres are good to
`0.0179` % and `0.5454` %; its widths are off by `8.9463` % and `15.5808` % -- a factor of `28`
between the worst width and the worst centre.  Since 60 reports that this double Gaussian, placed
on the Lyman-alpha escape factor, carries most of its `94.42` % closure, **the widths are the part
of 60's wiring worth replacing with the read values**, and the centres are not.

## ② The hydrogen fraction apart from helium -- and the bound that breaks

The instrument exposes only the total `x_e`; `x_H` is not a field.  So the hydrogen fraction here is
the total minus a Saha helium **reproduced** in this module, and the order's test of that
subtraction was to sum the parts and compare against the total.

**That test is vacuous and is recorded as such.**  `x_H` is *defined* as `x_e - f_He*x_He`, so
`x_H + f_He*x_He == x_e` holds to machine precision for any helium whatsoever, right or wrong.  An
independent check replaces it: a Saha **hydrogen** fraction computed without reference to the
instrument, plus the reproduced helium, reproduces CAMB's own `x_e` at z = 3000 to
**`5.406e-04` relative**.

| z | `x_e` (read) | `x_H` (derived) | `x_He` (reproduced) | helium's share |
|---|---|---|---|---|
| `3000.00` | `1.08187925` | `1.00058486` | `0.99891492` | `8.129e-02` |
| `2732.00` | `1.08018864` | `1.00108587` | `0.97198502` | `7.910e-02` |
| `2500.00` | `1.07359846` | `1.02966806` | `0.53980024` | `4.393e-02` |
| `2135.00` | `1.05314915` | `1.05305045` | `0.00121277` | `9.870e-05` |
| `1800.00` | `1.00322233` | `1.00322232` | `0.00000017` | `1.402e-08` |
| `1600.00` | `0.99448353` | `0.99448353` | `0.00000000` | `1.175e-11` |
| `1500.00` | `0.95517731` | `0.95517731` | `0.00000000` | `1.661e-13` |
| `1090.00` | `0.13198363` | `0.13198363` | `0.00000000` | `0.000e+00` |
| `800.00` | `0.00356627` | `0.00356627` | `0.00000000` | `0.000e+00` |
| `200.00` | `0.00033774` | `0.00033774` | `0.00000000` | `0.000e+00` |
| `80.00` | `0.00025992` | `0.00025992` | `0.00000000` | `0.000e+00` |

**REFUTED, and this is the substantive result of the item.**  The registered bound was `x_H <= 1`
at every tabulated redshift, named as *"the bound that fails first if the helium reproduction is
wrong."*  It fails.  `x_H` reaches **`1.06195513` at z = `2302`**, and exceeds unity over the
whole range **z = `1748` to `3000`** -- `2504` grid points, excess `6.196e-02`.

The bound did exactly what it was set to do.  A Saha helium is faithful where helium is fully
ionised or fully neutral, and departs from CAMB's own *evolved* helium **through the transition**;
the subtraction then over-corrects, pushing hydrogen past one.

**And the broken range is precisely 60's range.**  60's helium parting at z = `2732` and its
masking redshift at z = `2135` both sit **inside** `1748`-`3000`.  So this route
cannot place the hydrogen fraction where 60 wanted it placed.  **60 needs an evolved helium
reproduction, not a Saha one** -- or CAMB's own `x_H`, which CAMB does not expose.

What survives: **below z = `1748` the bound holds**, and there `x_H` and `x_e` agree to
`1.153e-11`.  Helium's share falls below one part in a million above z = `1947`, which is
*above* 60's `2135` -- so 60's masking claim is the weaker of the two and **holds**.

## ③ The radiation content -- and where 60's expansion-rate shortfall cannot be

| z | `H` (km/s/Mpc) | neutrino / photon | photon vs `a T^4` | radiation share | `H` vs Friedmann |
|---|---|---|---|---|---|
| `200` | `109819.8239` | `0.69131467` | `4.351e-06` | `5.660658e-02` | `2.220e-16` |
| `1090` | `1553069.7023` | `0.69131467` | `4.351e-06` | `2.456752e-01` | `0.000e+00` |
| `1500` | `2619394.0875` | `0.69131467` | `4.351e-06` | `3.094320e-01` | `0.000e+00` |

**The one that names how `N_eff` enters.**  The massless-neutrino density over the photon density is
`0.69131467` at every redshift -- **exactly** `N_eff*(7/8)*(4/11)^(4/3)`, to `0.000e+00` relative.
That is the whole of how CAMB carries `3.044`.

**REFUTED, and the refutation is the answer.**  The photon density is *not* `a_rad*T^4` with
`a_rad = 7.565723e-16`.  It departs by **`4.351e-06`** -- `4.4` parts per million -- and the
departure is **identical at all three redshifts**, so it is a constant, not a drift.  As the
registration said to do if the bar missed, the constant is **named by the measured ratio rather
than assumed**: CAMB's value is **`7.565755919e-16`**.

**What that comparison actually was -- CORRECTED at `r7993`.**  `4.4` parts per million is more
than **fifty times smaller** than the `2.9e-04` shortfall 60 measures in `H(z)` at z = 1500.  But
this compared **CAMB's constant against the TEXTBOOK one, not against the instrument's own
literal**, so it could not see where the deficit was.  60's `r7992` measured the instrument's
radiation directly and found it: the instrument forms its radiation total from a **rounded literal
`OR = 4.15e-5/h^2`**, which codes the photon density **`0.184` per cent** below `a_rad T0^4`.
Repaired, the instrument's `H(z)` matches CAMB's to `4e-10` at the crossing, and `r_s` and `k_D`
close thirteenfold and a hundred and fortyfold.

**The one 60 needs most.**  `H(z)` as CAMB returns it agrees with the Friedmann assembly of CAMB's
*own* total density to **`2.220e-16` relative**.  So **60's shortfall is in a component, not in
the assembly** -- and the component is the one 60 then found: its own rounded
radiation literal.  **WITHDRAWN at `r7993`:** the inference this seat drew from the two radiation
readings -- that the deficit lay in *neither* radiation component -- and the pointer to the matter
densities and `omnuh2` that followed from it.  Both are superseded by `r7992`, which measured the
instrument's own literal rather than comparing constants.  **Every measured value above is
unchanged.**

---

## Corrections of this seat's, asserted rather than elided

1. **`f_He` refuted at the sixth digit.**  Registered `0.0813905`; measured `0.0813827`.  The
   arithmetic this seat did at registration time was wrong.  **CORRECTED AGAIN at `r7995`, and this
   time the FORMULA was wrong too:** `Y/(4(1-Y))` uses a flat four, and CAMB 2.0.4 uses
   `mass_ratio_He_H = 3.971425883512839`, so the code's own number is **`0.0819682487`** --
   confirmed from its fully ionised history at z = 9000, where `(x_e - 1)/2` gives the same value
   exactly.  `0.0813827` remains what this pass measured from the flat-four formula; it is not the
   code's helium fraction.
   The registered figure is kept as refuted rather than quietly replaced.
2. **`x_H <= 1` refuted outright**, as above.  The reproduction is reported valid below z =
   `1748` and invalid across the parting, rather than the table being published as though
   the bound had held.
3. **The photon constant refuted at `4.4` ppm**, and the value in use named instead of assumed.
