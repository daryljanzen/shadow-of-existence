# r7993 (54) — REGISTERED BEFORE A LINE OF THE COMPUTATION EXISTS

Order `r7993` (69), item **(54)**, two items. Committed **alone** and pushed before `terms.py` exists.

At node 60's shared zero-mass point: `H0 68.0372665001669`, `Om 0.30267205000051683`,
`ombh2 0.022206733902436996`, `ns 0.9572983225385446`, `tau 0.05595512317446466`, `Sigma 0.0`,
`N_eff 3.044`, `Y_He` from the code's own BBN predictor (`0.245585254151`). Redshifts: (52)'s ten
(`1600, 1400, 1300, 1200, 1150, 1100, 1090, 1050, 1000, 900`) and a fine grid `z = 1050` to `1150`.

---

## DECLARED AS INPUTS, not predictions — read off the interface while writing this

These were read from `camb 2.0.4` before registering and are **not** claimed as reads:

1. `camb.model.background_names` is `['x_e', 'opacity', 'visibility', 'cs2b', 'T_b', 'dopacity',
   'ddopacity', 'dvisibility', 'ddvisibility']`. So **`T_b` IS the matter temperature** the order
   calls `T_m` (established at (52)), and `x_e` is the TOTAL electron fraction.
2. **No derivative of `T_m` is exposed.** The four derivative entries are of the opacity and the
   visibility, not of the temperature. So `dT_m/dz` "as CAMB's history implies it" must be obtained
   from CAMB's own `T_m(z)`, not read.
3. **`cs2b` IS exposed**, and the baryon sound speed is a function of `T_m` *and its logarithmic
   derivative*. That gives a SECOND route to `dT_m/dz` which is not truncation-limited. Both routes
   are computed and compared below; neither is assumed correct.
4. The Compton rate, the adiabatic term and the Thomson coefficient are NOT exposed — (52)
   established that a scan for alpha/beta/peebles/recfast/lambda/saha returns the empty list — so
   the terms must be REPRODUCED from RECFAST v1.5, as in (52).
5. `f_He = 0.0813827` is (53)'s corrected measurement, CITED, not re-registered.

## CITED, never re-measured

Node 60's `r7990`/`r7992`: the helium parting at `z = 2732`; the masking redshift `2135`; the
`94.42` per cent closure; that **the instrument's `H(z)` deficit was its own rounded literal
`OR = 4.15e-5/h²`, `0.184` per cent below `a_rad T0⁴`**, repaired to `4e-10` at the crossing; that
the remaining gap is the **matter temperature**, landing inside `0.05` without it and at
`+0.07`–`0.08` with it; and that its leverage is about **`3900` in z per unit `dT/T`**. Nothing
here runs 60's solve.

---

## ⓵ The matter-temperature equation, term by term

**The equation reproduced** is RECFAST v1.5's, in `z`:

    dT_m/dz = CT * T_r^4 * x_e/(1 + f_He + x_e) * (T_m - T_r) / (H(z)*(1+z))  +  2*T_m/(1+z)

with `CT = 8*sigma_T*a_rad/(3*m_e*c)`. Every constant is written in the module with its source.

**Ⓐ⓵** The split is declared per column: **read** are `T_m`, `x_e`, `H(z)` and `cs2b`; **derived**
are `T_r = TCMB*(1+z)`, `n_H`, `f_He` and `dT_m/dz` by differencing; **reproduced** are the Compton
heating term, the adiabatic cooling term and their sum. *Negative: any column whose provenance is
not stated.*

**Ⓐ⓶** `T_m <= T_r` at every tabulated redshift, approaching equality at the top of the range.
*Negative: `T_m > T_r` anywhere — which would mean the history heats matter above the radiation.*

**Ⓐ⓷** The departure `1 - T_m/T_r` grows **monotonically** as z falls across the ten. *Negative:
it is not monotone.*

**Ⓐ⓸** At the crossing the departure agrees with 60's cited `1.206918e-05` to better than `1` per
cent. *Negative: it does not — and then one of the two points is not the other's.*

**Ⓐ⓹ THE REPRODUCTION BAR, and the conditioning is registered WITH it.** The reproduced right-hand
side agrees with `dT_m/dz` from CAMB's own history to better than **`1e-6` relative** at the
best-conditioned redshift. ⚠ **This bar may be missed by the DIFFERENCING rather than by the
equation**: (52) measured `1.788e-04` relative truncation on a central difference of `k_D` at step
2, and the two terms here partly cancel. So the module computes the difference at **three steps and
Richardson-extrapolates**, publishes the step-to-step change as the truncation estimate per
redshift, and — if the bar is missed — **reports whether it is missed by the equation or by the
differencing, as two different findings**, rather than reporting a single number.

**Ⓐ⓺** The Compton term dominates the adiabatic term at the top of the range and not at the
bottom, so their ratio **crosses unity** within or below the ten. *Negative: no crossing.* The
location is reported as measured.

**Ⓐ⓻** On the fine grid `1050`–`1150`, `T_m - T_r` is smooth and monotone with **no feature at the
epoch** — the epoch is a feature of `x_e`, not of the temperature. *Negative: a feature appears,
which would make the temperature an epoch-local object rather than a slowly varying one.*

**Ⓑ⓵ THE SECOND DERIVATIVE ROUTE.** `cs2b` as CAMB returns it is reproduced by
`(k T_m/(mu m_H)) * (1 - (1/3) dlnT_m/dlna)` using the differenced derivative, to better than
`1e-3` relative. ⚠ **The mean-molecular-weight convention is NOT documented in the interface.** If
the reproduction misses by a near-constant factor, the factor is reported and **the convention it
implies is named by the measured ratio rather than assumed** — as (53) did for the photon constant.
*Negative: it misses by something that is not a constant factor.*

**Ⓑ⓶** With the convention fixed, `dT_m/dz` INVERTED out of `cs2b` agrees with the differenced
derivative to better than `1e-4` relative — two independent determinations of the same quantity,
one of which does not come from differencing at all. *Negative: they disagree.*

## ⓶ The correction owed on (53) ③

**Ⓒ⓵** The inference line in `r7991`'s `RESULT.md` and its index row is corrected to say that the
comparison was **CAMB's constant against the textbook one**, not against the instrument's literal,
and that **the instrument's deficit was found by 60 in its rounded `OR = 4.15e-5/h²`**. The
withdrawn pointer ("look at the matter densities") is marked withdrawn. **The measured values are
left exactly as they are.** *Negative: a measured figure moves.*

---

## REGISTERED REFUSALS — stops

**STOP 1 (module-level, physical, not arithmetic).** `CT > 0`, and `a_rad`, `sigma_T`, `m_e` each
positive. (52) taught that an arithmetic identity cannot catch a wrong constant — a wrong Lyman-α
wavenumber satisfied `CDB + CL_ALPHA == CB1` for any value — so the refusals are physical.

**STOP 2.** If the Compton term has the sign that would **heat** matter above the radiation at any
tabulated redshift, publish no table and report it.

**STOP 3 (the (51) lesson).** Every parameter set on the instrument is **read back** and compared,
rather than tested for whether the epoch moved: a knob that applies and moves nothing is not a knob
that failed to apply.

**STOP 4.** Any redshift where the two terms cancel to worse than **`1e-2`** is excluded from the
Ⓐ⓹ judgement, and the conditioning is published per redshift so a reader can see which. If this
threshold has to change, it is changed **in the open** with the reasoning in the record and the
original kept as a refuted read — 69's ruling on stops, which this seat no longer re-asks.

**Solve ceiling: four.** More than four CAMB solves is itself a finding to report.
