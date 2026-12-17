# r7993 (54) -- RECFAST's matter-temperature equation term by term, and the sound speed
# as a second derivative

`1` solve of the instrument, `0.04` s.  Receipt
`receipts/P15_CR_cosmology/P15_the_matter_temperature_equation_is_limited_by_the_cancellation_in_its_own_temperature_difference_and_the_compton_ratio_has_a_ceiling_at_one_half.py`:
**25 arms, 0 failed.**

Ten reads were registered before a line of this computation existed (`PREDICTION.md`, committed
alone at `0b34e159b`).  **Ten ran: four held and six are refuted.**  Seven further readings are
labelled UNREGISTERED throughout.  One of the six refutations was **wrong physics** of this seat's
and says so; two were **bars this seat set too tight** for the quantity they tested; one registered
**conditioning measure was the wrong measure** and is corrected in the open with the original kept
as refuted.

---

## ① The equation, term by term

Reproduced from RECFAST v1.5, in `z`:

    dT_m/dz = CT * T_r^4 * x_e/(1 + f_He + x_e) * (T_m - T_r)/(H(z)*(1+z))  +  2*T_m/(1+z)

with `CT = 8 sigma_T a_rad/(3 m_e c) = 4.914642e-22` s^-1 K^-4.  **`4` read / `3` derived / `3`
reproduced**: read are `T_m`, `x_e`, `H(z)`, `cs2b`; derived are `T_r`, `f_He` and the derivative;
reproduced are the two terms and their sum.  The terms had to be reproduced because **the code
exposes no derivative of `T_m`** -- its four derivative entries belong to the opacity and the
visibility -- and exposes none of the rate terms.

| z | `T_m` (K) | `T_r` (K) | `1 - T_m/T_r` | `x_e` | Compton | adiabatic | `dT_m/dz` | miss |
|---|---|---|---|---|---|---|---|---|
| `1600` | `4363.52` | `4363.53` | `6.0357e-07` | `0.994484` | `-1.486345e+00` | `5.450997e+00` | `2.725504e+00` | `4.546e-01` |
| `1400` | `3818.42` | `3818.43` | `1.1262e-06` | `0.803321` | `-1.804408e+00` | `5.450994e+00` | `2.725516e+00` | `3.379e-01` |
| `1300` | `3545.87` | `3545.88` | `1.9054e-06` | `0.562076` | `-2.057367e+00` | `5.450990e+00` | `2.725536e+00` | `2.451e-01` |
| `1200` | `3273.31` | `3273.33` | `3.8678e-06` | `0.322784` | `-2.323371e+00` | `5.450979e+00` | `2.725593e+00` | `1.475e-01` |
| `1150` | `3137.03` | `3137.05` | `6.0245e-06` | `0.224029` | `-2.442693e+00` | `5.450967e+00` | `2.725664e+00` | `1.037e-01` |
| `1100` | `3000.75` | `3000.78` | `1.0101e-05` | `0.145205` | `-2.542472e+00` | `5.450945e+00` | `2.725810e+00` | `6.701e-02` |
| `1090` | `2973.49` | `2973.52` | `1.1310e-05` | `0.131984` | `-2.559557e+00` | `5.450938e+00` | `2.725855e+00` | `6.072e-02` |
| `1050` | `2864.45` | `2864.50` | `1.8385e-05` | `0.0874184` | `-2.617630e+00` | `5.450900e+00` | `2.726126e+00` | `3.930e-02` |
| `1000` | `2728.13` | `2728.23` | `3.6433e-05` | `0.0488306` | `-2.667922e+00` | `5.450801e+00` | `2.726843e+00` | `2.055e-02` |
| `900` | `2455.24` | `2455.68` | `1.7668e-04` | `0.0127476` | `-2.713213e+00` | `5.450037e+00` | `2.732199e+00` | `1.693e-03` |

**What held.**  `T_m` never exceeds `T_r`, and the departure grows monotonically from `6.036e-07`
at z = 1600 to `1.767e-04` at z = 900.

### REFUTED: the `1e-6` bar -- and the registration owed an answer to *which* missed

The reproduction reaches **`1.693e-03`** at best and `4.546e-01` at worst.  The registration
committed this seat to saying whether that was the equation or the differencing, so:

- **It is not the differencing.**  The five-step ladder converges to **`3.370e-11`**
  step-to-step -- four orders *inside* the bar.  CAMB's own derivative is not what is missing.
- **It is a radiation-temperature calibration, and mostly one number.**  The Compton term is
  proportional to `T_m - T_r`, and at z = 1600 that difference is a cancellation of **six
  significant digits**.  A *single* constant relative offset of **`5.384044e-07`** in `T_r` collapses
  the worst miss from `4.546e-01` to **`3.183e-02`** -- a factor of **`14.3`**.
- **And what is not known is said.**  The residual after that offset is `3.183e-02` and is not
  random, so the reproduction is **incomplete beyond it** and this seat does not claim to know the
  remainder.  The fitted offset is **`0.4950`** of the one (53)'s photon constant would imply,
  so **that mechanism is not confirmed by it**.

### CORRECTED IN THE OPEN: the registered conditioning measure was the wrong measure

STOP 4 excluded redshifts by the cancellation **between the two terms**.  That cancellation is
never severe here, so the stop excluded nothing and protected nothing.  The cancellation that
matters is **inside `T_m - T_r`**, so the departure is the measure and the best-conditioned
redshift is **z = `900`**.  The registered measure is kept as a refuted read.

### REFUTED, and this one was wrong physics rather than a wrong measurement

The two terms' ratio was registered as **crossing unity**.  It cannot.  In tight coupling `T_m`
tracks `T_r`, so `dT_m/dz` approaches `T_CMB` while the adiabatic term approaches `2 T_CMB` --
which pins the Compton term at `-T_CMB` and **the ratio at a ceiling of one half**.

The clean form: the ratio the history itself implies sits at that ceiling to **`1.097e-06`** where
coupling is tightest and departs monotonically to `1.318e-03` as it loosens.  **The deviation from
one half *is* the decoupling.**

### The fine grid, 1050 to 1150

The registered smallness bar is refuted -- the second difference is `6.197e-02` of the first, not
`1e-2` -- because the departure is a rising power law whose curvature is *physical*; a smallness
test cannot see smoothness.  The test that can: over all `101` points the departure is **monotone
with sign-definite curvature**, the third difference only `8.168e-02` of the second.  **No feature at
the epoch -- the epoch is a feature of `x_e`, not of the temperature.**

### REFUTED against 60 -- and priced at 60's own leverage

The departure at the crossing is `1.130960e-05` against 60's cited `1.206918e-05`, **`6.29` per
cent apart**.  60's comes from its own solve, which carries its radiation repair; this one is read
off CAMB.  **What the refutation is worth:** priced at 60's own leverage of `3900` in z per unit
`dT/T`, the whole `7.596e-07` discrepancy moves the epoch by **`2.962e-03` in z** -- about
`3.9` per cent of the `+0.075` still to find.  **So the departure disagreement does not
account for 60's remaining gap.**

## ② The sound speed as a second determination -- REFUTED, with one end named

`cs2b` was to be reproduced by `(k T_m/(mu m_H)) * (1 - (1/3) dlnT_m/dlna)` with the undocumented
weight named by the measured ratio.  **The miss is not a constant factor** -- the implied weight
spreads `6.697e-01` across the ten -- which is the registered negative, so the read is refuted.

But the structure is identified: **the implied weight tracks the ionisation.**  With
`mu = (1 + 4 f_He)/(1 + f_He + x_e)` (**the flat four is corrected at `r7995` to CAMB's
`mass_ratio_He_H = 3.971425883512839`; see the block at the end, which measures that the
correction cannot close the ionised end**):

| z | `x_e` | `mu` implied | relative miss |
|---|---|---|---|
| `1600` | `0.994484` | `0.638543` | `1.026e-01` |
| `1400` | `0.803321` | `0.703310` | `7.846e-02` |
| `1300` | `0.562076` | `0.806549` | `5.830e-02` |
| `1200` | `0.322784` | `0.943998` | `3.612e-02` |
| `1150` | `0.224029` | `1.015412` | `2.583e-02` |
| `1100` | `0.145205` | `1.080665` | `1.704e-02` |
| `1090` | `0.131984` | `1.092441` | `1.552e-02` |
| `1050` | `0.0874184` | `1.134094` | `1.030e-02` |
| `1000` | `0.0488306` | `1.172815` | `5.680e-03` |
| `900` | `0.0127476` | `1.211493` | `9.921e-04` |

It closes to **`9.921e-04` in the neutral limit** and stays **`1.026e-01` off in the ionised one**,
so the ionisation dependence is established at one end of the range and **not** at the other.  The
rest is not claimed.  The inversion read fails for that reason and not a second one.

## ③ The correction owed on (53) item three

Landed in both `r7991`'s result and its index row: the comparison there was **CAMB's constant
against the textbook one**, not against the instrument's own literal, so it could not see the
deficit -- which 60's `r7992` found in the instrument's **rounded `OR = 4.15e-5/h^2`**, `0.184` per
cent low.  The superseded inference (that the deficit lay in *neither* radiation component) and the
pointer to the matter densities are marked **WITHDRAWN**, not deleted.  **Every measured value of
`r7991` is unchanged**, and the receipt asserts that.

---

## CORRECTED AT `r7995` -- the helium ratio, and which of the three places it reaches

69 measured that this seat's `f_He = 0.0813827` came from `Y/(4(1 - Y))` with a flat four, while
CAMB 2.0.4 carries `mass_ratio_He_H = 3.971425883512839`, giving **`f_He = 0.0819682487`** --
confirmed here from the code's own fully ionised history at z = 9000, where `(x_e - 1)/2` returns
that value exactly.  `f_He` enters this pass in three places and the correction reaches only one,
for a reason worth stating:

**The invariance.** `f_He` is *defined* as `Y/(r(1 - Y))`, so **`r * f_He = Y/(1 - Y)` whatever `r`
is**.  The helium *mass* term in `mu`'s numerator therefore does not move under this correction at
all; only the particle count in the denominator shifts, by the change in `f_He` alone.

- **The heat capacity CLOSES.**  `(1 + f_He + x_e)` moves `5.352e-04` relative where helium is
  neutral -- `1.12` times the `4.786e-04` difference 60 measured against this reproduction.
  **That difference was this seat's flat four.**
- **The sound speed does NOT close, and that was 69's expectation.**  The order says the ratio
  enters "exactly there".  It does not: `mu` moves by at most `5.349e-04` and the ionised end stays
  **`1.024e-01`** off -- short by a factor of `191`.  The neutral end was already closed and
  stays closed.
- **The `T_r` offset stands where it was measured.**  Re-fitted on the corrected ratio it is
  `5.388976e-07` against `5.384044e-07`, `9.161e-04` relative, so **`5.384044e-07` is unchanged**.
  69 said to treat it as open rather than explained; this measures only that the **ratio** is not
  its cause, and what it is remains open.

**No measured value above is moved by any of this.**  What is corrected is a reproduction.
