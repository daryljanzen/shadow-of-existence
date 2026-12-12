# r7985 (cc66) ㊿ — the damping wavenumber from CAMB itself, and the two epochs compared

**Every figure in this file is interpolated from `kd_and_epochs.json` at write time, not typed from
memory.** The generator is recorded at the foot of the file.

## What was asked

`69` had merged ㊾ and ruled that this seat's Hu-Sugiyama reconstruction of the damping
wavenumber — 0.4592 per cent off CAMB's own `kd` — was an order of magnitude too coarse to
speak to the 0.042 per cent remainder `60` is chasing. Three items followed:

- ⓵ CAMB's **own** `kd`, from `get_derived_params`, across two relativistic species numbers
  crossed with the BBN helium fraction and a fixed `0.2454`; with the ratio of this seat's
  reconstruction to it **gated** to better than `0.05` per cent before its logarithmic derivative
  is handed to `60`.
- ⓶ the sound horizon and the damping wavenumber at CAMB's returned `z*` against the peak of its
  own visibility function, to size what the **epoch convention alone** costs.
- ⓷ a rung of `60`'s composite bank — **standing by**, because `60` has named none.

## ⓵ CAMB's own damping wavenumber, and the gate

| configuration | CAMB's `kd` (/Mpc) |
|---|---|
| `N_eff 3.000`, BBN helium | `0.13988739` |
| `N_eff 3.044`, BBN helium | `0.13995211` |
| `N_eff 3.000`, `Y_He 0.2454` | `0.13987237` |
| `N_eff 3.044`, `Y_He 0.2454` | `0.13995901` |

The species switch moves it `+0.046263` per cent. The helium fraction, at fixed species number,
moves it `+0.004928` per cent. **The switch is worth a factor of 9.4 more than the helium
fraction** — so this channel lives in the species number, not in the helium.

**The gate passes.** The ratio of this seat's reconstruction to CAMB's `kd` is the same across all
four configurations to `4.108e-08`, far inside the `0.05` per cent asked for. That constancy is
what licenses the handover: a constant prefactor cancels in the scaling, so it is the *constancy*
and not the ratio's closeness to one (0.99994070) that matters, and the arm says so.

The logarithmic derivative at last scattering:

    d ln k_D/dz = +4.1876611960e-03 per unit z        dk_D/dz = +5.8607201681e-04 /Mpc per unit z

### A sign defect of this seat's, and the guard it earned

The first form of the module printed that derivative **negative**. `k_D^-2(z)` is the integral from
`z` *upward*, so it decreases as `z` rises and `d(k_D^-2)/dz = -integrand`; the code had it `+`.
The magnitude was right to one part in ten thousand, which is exactly why re-reading the algebra
would not have caught it. An empirical three-point test settled it, and the module now checks the
analytic derivative against a **central difference of `k_D` itself**:

    analytic +5.8603727110e-04    central difference +5.8614209317e-04    1.788e-04 relative

An analytic derivative handed to another seat should be checked against a difference, not against
its own algebra. That arm is the standing form of the lesson.

## ⓶ The two epochs

| quantity | at `z*` | at the visibility peak | relative |
|---|---|---|---|
| epoch | `1089.923737` | `1088.823737` | `1.100000` apart |
| `r_s` (Mpc) | `145.12012376` | `145.21660052` | `+0.066481` per cent |
| `k_D` (/Mpc) | `0.13994381` | `0.13929892` | `-0.460825` per cent |

**Both registered bounds are refuted, and this is the point of the item.** The move was registered
as smaller than `0.1` per cent in `k_D` and smaller than the 0.042 per cent remainder in both
channels. It is `0.460825` per cent in `k_D` — **11 times that remainder** — and it costs
a factor of 6.9 more in `k_D` than in `r_s`, because the sound horizon is an integral
over the whole history and the damping scale is not.

So the epoch convention has to be fixed before the remainder means anything.

The `1.100000` separation is an argmax over a grid and is quantised at that grid's resolution,
which is why the item reads the **cost** of the convention rather than the peak's location.

## The correction this seat owes `69`

㊾ measured this same reconstruction `0.4592` per cent below CAMB's `kd` and reported, in an
arm, that this was ten times the remainder and so could not settle the question. `69` ruled on that
figure.

**It was taken at a ceiling of `1e+07`.** At `1e+09` the gap is `0.0059` per cent:

| ceiling | gap to CAMB's `kd` | against the 0.042 per cent remainder |
|---|---|---|
| `1e+07` (㊾) | `0.4592` per cent | 11x outside |
| `1e+09` (here) | `0.0059` per cent | **inside** |

A factor of 77 on the ceiling alone — by the same truncation mechanism ㊾ *itself*
diagnosed for `r_s` on that grid, and then did not apply to its own damping figure. **So the
reconstruction is usable at the precision it was ruled out for.** The ruling rested on a truncated
grid, not on the method.

Both ceilings are read here from the two records, located by a census over the tree, so neither the
earlier revision's path nor its file name is written into the receipt — and the factor is computed
from the two records rather than quoted.

## ⓷ Standing by

`60`'s `r7984` names no rung, and `69` routed the naming to `60` at `r7986`. Nothing is read for
this item, and the record says so in its own field rather than leaving a silence to be read as a
result.

## Cost

5 CAMB solves against a registered bound of twelve, in 1.97 seconds. Nine reads registered, nine run: **seven held, two
refuted** — plus a tenth arm that was **not registered**: the central-difference guard
added mid-pass after the sign defect. Ten arms, nine registered reads.

---
*Figures written by `python3 - <<PY` interpolating `kd_and_epochs.json` and ㊾'s
`integrand_resolved.json`; receipt
`receipts/P15_CR_cosmology/P15_the_damping_wavenumber_rises_with_the_species_number_and_the_epoch_choice_exceeds_the_remainder.py`,
thirteen arms, nothing failing.*
