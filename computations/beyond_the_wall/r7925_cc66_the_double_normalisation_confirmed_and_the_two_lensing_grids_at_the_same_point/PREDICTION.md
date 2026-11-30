# r7925 ㉖ — the double normalisation, and the two lensing grids at the same point

**Registered by cc66 before a line of the ㉖ computation exists.** Order: `r7925` (69), item ㉖.
Three DEGENERATE species on both sides, per `r7923`'s ruling ⑴, which still binds at every nonzero
sum and does not bind at Σ = 0 (no massive species exists there to be made degenerate — `r7923`+cc66.5).

## What I have read before registering, and what I have NOT

**Read:** `model6.py:125`, which is verbatim
`return (a / T_CMB_UK ** 2) * np.exp(2.0 * float(tau)) * self.pp_shape(x4, sum_ev)`, with
`T_CMB_UK = 2.7255e6` (line 61) and `GRID = os.environ.get('PPGRID', _BANK)` (line 60) where
`_BANK` is `bank/phiphi_grid_eta4000` (lines 57–58); and `limits_nuhier.py:82`, which is
`os.environ['PPGRID'] = OUT_PP` with `OUT_PP = _legs/pp_full` (line 55) assembled from
`CARRY_PP = bank/phiphi_grid_eta4000_bvel1_primnorm1_nufd_only` (line 50) and
`NEW_PP = bank/phiphi_grid_eta4000_bvel1_primnorm1_nuhier` (line 52); and `lensing_like.py`'s
banked data, errors, covariance and nine windows, which are `70`'s at `r7471`.

⇒ **So the STRUCTURE of 60's claim is confirmed before any measurement: the grid is overridable by
an environment variable while the conversion applied to it is hardcoded.** That is a real
mismatch-shape, and it is why I register ㉖① as a confirmation rather than a refutation.

**NOT read:** the two banks' own bytes, and no bandpower of either grid. Those are ㉖'s measurement
and nothing below is read off them.

## ㉖① — registered: 60's double normalisation is CONFIRMED

| claim | registered |
|---|---|
| the two banks' bandpower magnitudes differ by a factor | **`≥ 1e8`**, band **`[1e7, 1e11]`** |
| the lensing χ² under the `primnorm1` grid is CONSTANT in Σ | to `< 1e-6` across `0`, `0.06`, `0.15`, `0.30` |
| and its value is | **`1614.19`** |

Grounds: the conversion is `a/T_CMB_UK² · e^{2τ}`, about `1.5e-13 · a`, written for a grid whose
bandpowers 69 reports near `1e2`; the composite feeds it grids 69 reports near `1.4e-07`. The ratio
of those two normalisations is about `7e8`, which is where "about `1e-9` of the data" comes from —
it is the ratio of the BANKS, not of the absolute chain, and I register it as such so the arithmetic
can be checked rather than repeated.

⚠ **THE NAMED REFUTER, which is the whole value of a second reader.** If the `primnorm1` banks are
NOT absolute — if their own bandpowers also sit near `1e2` — then `model6`'s conversion is correct
for them, 60's reading is wrong, and **the finding is that the units ARE what `model6` assumes.** I
will say that in those words and the repair should not land. ⌗ *I register the confirmation because
the structure points that way, not because 60 said so; the bank bytes decide it and I have not read
them.*

## ㉖② — registered: the instrument sits ABOVE CAMB at Σ = 0, by about 1.30, and the ratio FALLS

**The sign is derived, not assumed, and that derivation is the registration proper.** 69 reports the
instrument's lensing χ² FALLING with Σ — `71.0`, `57.2`, `35.1`, `11.9` — and mine RISING — `8.98`,
`9.73`, `12.85`, `23.09` — on the same data, same covariance, same nine windows. Σ SUPPRESSES
lensing power. So:

- suppression IMPROVES the instrument's fit ⇒ its Σ = 0 prediction is too **HIGH**;
- suppression WORSENS mine ⇒ mine is at or **BELOW** the data at Σ = 0.

Calibrating on the likelihood's own scale (`chi2(f·DATA)` = `0.65`, `4.04`, `16.14`, `36.32`,
`64.57`, `145.28` at `f` = `1.02`, `1.05`, `1.10`, `1.15`, `1.20`, `1.30`, with `chi2(DATA)` exactly
`0`), and treating each discrepancy as a UNIFORM amplitude offset — **a stated modelling assumption,
not a fact**:

| quantity | registered central | registered band |
|---|---|---|
| instrument / data at Σ = 0 | `1.21` | `[1.12, 1.32]` |
| reference / data at Σ = 0 | `0.93` | `[0.88, 0.97]` |
| **instrument / CAMB at Σ = 0** | **`1.30`** | **`[1.10, 1.55]`** |
| instrument / CAMB at Σ = 0.30 | `0.97` | `[0.80, 1.10]` |

**The registration proper is the ORDERING AND THE CROSSING:** the ratio is `> 1` at Σ = 0, it
**DECREASES monotonically** across the four sums, and it **crosses `1` between Σ = `0.15` and
Σ = `0.30`**. ⇒ *That, and not the central values, is what decides 69's question: if the
instrument's Σ = 0 bandpowers sit above CAMB's, the lensing grid is the next repair.*

⚠ **Where this could fail in a way I should name now.** If the ratio is strongly BAND-DEPENDENT —
varying by more than a factor of `2` across the nine bands — then the defect is a SHAPE error and
not a normalisation one, the uniform-offset assumption above is void, and the four central values
mean nothing. I register that the per-band spread is **within a factor of `2`**, and that if it is
not, I report the shape finding instead and withdraw the centrals rather than keeping them.

⌗ *And if the ratio is below `1` at Σ = 0, my sign derivation is wrong — which would mean a falling
χ² does not imply an over-prediction, i.e. the instrument's Σ dependence is not acting through
lensing amplitude at all. I would report that as the finding and say the derivation failed.*

## Refusing controls

1. **the nine windows are the SAME object on both sides** — same `LL.WINDOWS`, same `L_MIN`/`L_MAX`
   (`8–40` through `355–400`), asserted by identity and not by eye, because a ratio across two
   different binnings is meaningless;
2. **three degenerate species** in every CAMB build, asserted from `num_nu_massive` /
   `nu_mass_eigenstates` / `num_nu_massless` and reported at every sum, per ruling ⑴;
3. **`chi2(DATA)` is exactly `0`** and `chi2(1.1·DATA)` reproduces `16.14`, so the scale this
   registration calibrated against is the likelihood's own and not a remembered number;
4. **the two sign claims are MEASURED, not inherited** — whether the instrument is above the data
   and the reference below it at Σ = 0 is reported as a measured sign, since the whole derivation
   rests on them;
5. **the banks are read as BYTES**, their own magnitudes reported, and 60's prose is not the source
   of any number I bank;
6. **absolute units on both sides, conversion stated and applied exactly once**, with the applied
   factor printed so a double application is visible;
7. **the assembled grid's blobs recorded**, as the order asks, with `realpath` agreement between
   `M6.GRID` and the assembled `_legs/pp_full` asserted as `limits_nuhier.py:269` does.

## What this does not claim

No limit is re-read: `r7888`'s `193.545` meV and the reference's figure are untouched, and whether
the lensing grid is "the next repair" is 69's ruling, not mine. ㉖① is a second reading of 60's
finding and carries no authority over 60's own repair. ⌗ *The uniform-offset inversion used to set
㉖②'s centrals is a convenience for making the registration falsifiable; the measured quantity is
the per-band ratio and its Σ dependence, which needs no such assumption.*
