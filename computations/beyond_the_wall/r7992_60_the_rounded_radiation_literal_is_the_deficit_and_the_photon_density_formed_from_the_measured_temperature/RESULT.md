---
kind: RESULT
revision: r7992
node: 60
order: r7991 ① and ②
---

# r7992 — THE DEFICIT IS ONE ROUNDED LITERAL, AND IT WAS CARRYING BOTH REMAINING RULERS

**32 arm-checks, 0 failed, 3 refuted, 0 reference solves.** `PREDICTION.md` was committed and
pushed **alone** at `da1af5c1c` before any measurement was taken.

---

## ① THE RADIATION DEFICIT

### Which component is short, and why

**One literal.** The instrument forms its radiation density as `OR = 4.15e-5 / (H0/100)**2` on
**both** arms — the inherited datum, rounded — and splits it with `FNU = 0.4052`. That rounded
total codes a photon density

| quantity | the instrument | formed from `T_CMB = 2.7255 K` | short by |
|---|---|---|---|
| `omega_gamma` | `2.4684200000e-05` | `2.4729753333e-05` | **`-0.18420456` per cent** |
| `omega_nu` | `1.7064549700e-05` | `1.7096041387e-05` | **`-0.18420456` per cent** |
| `omega_r` | `4.1748749700e-05` | `4.1825794720e-05` | **`-0.18420456` per cent** |

The three fractional shortfalls are **the same number**: the photon share and the neutrino share
differ by `1.050e-12` relative, the total and the photon share by `4.293e-13`. That is not a
coincidence and it is why the deficit has **one** cause and not two: `DNEFF` scales the **neutrino**
share off the same rounded total while **holding** the photon share, and `FNU * OR` is identically
`N0 * 0.22710731766 * (1 - FNU) * OR`, so carrying `N0` to `3.044` leaves the fraction untouched.

**69's other two candidates are ruled out by measurement, not by assumption.** `N_eff` at the
default is `3.044` to `0.000e+00`. The massless-neutrino constant the file codes,
`0.22710731766`, is `(7/8)(4/11)^(4/3)` to `-1.052e-12` relative. And the construction this
revision compares against is not a remembered coefficient: `omega_gamma` is built from
`a_rad T0^4 / c^2` over `3 H_100^2 / (8 pi G)` using the ionisation module's own `T0`, `k_B`,
`hbar` and `Mpc_m`, and it lands `0.006282` per cent from the standard `2.47282e-5`.

### The deficit IS the `H(z)` gap, and the identity is checked rather than asserted

`r7138`'s guard asks whether the difference between "a density deficit" and "an `H(z)` deficit"
survives a change of clock. It does not — `dH/H` at fixed `z` is `½ f_r(z) · d rho_r / rho_r` with
`f_r` the radiation share of this instrument's **own** total — so the identity is measured:

| `z` | measured `dH/H` | `f_r` | `½ f_r · (-0.0018420)` | the prediction misses by |
|---|---|---|---|---|
| `200` | `-4.991134758e-05` | `0.056508` | `-5.204534e-05` | `4.2756` per cent of the measurement |
| `1090` | `-2.262977043e-04` | `0.245334` | `-2.259579e-04` | `0.1502` per cent |
| `1500` | `-2.850297128e-04` | `0.309038` | `-2.846312e-04` | `0.1398` per cent |

The reference's `H(z)` is a **derivative** of cc66's banked conformal time (`d eta / dz = -1/H`
exactly), and the derivative's own smoothness is checked on every fifth node: `6.078963e-05` over
`200 <= z <= 1500`. The `z = 200` row misses by more than the other two because the signal there
is `5e-05` and the stencil's own error is a larger share of it.

### The repair, and what it moves

**`ORPHYS=1`** multiplies `OR` by the ratio of the physical photon density to the one the literal
codes, holding `FNU`: `1.001845444964717`. It is a **ratio and not an absolute re-forming**,
because setting `OR` absolutely would silently discard whatever `ORFAC` had been asked to scan.
`N_eff` does not move; the repaired `omega_r` sits `-4.301e-13` relative from the target.

**Byte-identical off, and provably so.** The only module-level name the block binds outside its own
guarded body is `ORPHYS` itself; the other eight bindings sit inside the body. Measured as well as
argued: against this tree's pre-repair blob in a detached worktree, the full-precision background —
`H0`, `OM`, `OL`, `OR`, `FNU`, `N_EFF`, `R_S`, `L_A`, `D_M`, the four `eta` figures, `RB_REC`,
`ONU`, `Y_P`, `n_H0`, and sum-of-squares over the `a` grid, the `eta` grid, the ionisation history
and the diffusion integral — is **identical on BOTH arms**.

**What it moves.**

| reading | off | on | move |
|---|---|---|---|
| `H(z)` against the reference at `z = 1090` | `-2.262977043e-04` | `3.532527604e-10` | closes **six orders** |
| `H(z)` at `z = 1500` | `-2.850297128e-04` | `4.872931614e-09` | closes **five orders** |
| `H(z)` at `z = 200` | `-4.991134758e-05` | `2.226080994e-06` | closes **22-fold** |
| `r_s` | `145.1834344` Mpc | `145.1152886` Mpc | `-0.0469378` per cent |
| `r_s` gap against the reference | `+0.0436538` per cent | `-0.0033044` per cent | closes **`13.2`-fold** |
| `k_D` at the reference's own epoch | `0.1399284484` | `0.1399519415` | `+0.0167894` per cent |
| `k_D` gap at that epoch | `-0.0169063` per cent | `-0.0001198` per cent | closes **`141.1`-fold** |
| `l_A` | `301.9851694` | `302.1243734` | `+0.0460904` per cent |
| `z_eq` | `3355.0047` | `3348.8228` | `-0.1842` per cent |
| the epoch (`tau = 1`) | `1091.0187433` | `1091.0248979` | `+0.0061545` in `z` |

⇒ **The one rounded literal was carrying BOTH remaining thermodynamic gaps.** `r7982` left `r_s`
at `+0.0437` per cent and `r7984` left `k_D` short; read at the reference's own `z_star` — the
only form `r7986` ② allows, because the diffusion length is a cumulative reading at a point and not
a ruler at a surface — the repair closes `r_s` to `-0.0033` per cent and `k_D` to `-0.00012` per
cent. **This was not among the registered calls.**

### The epoch moves the WRONG way, and the reason is a clock

`Ⓓ⑤` is **REFUTED**: the magnitude holds at `0.0061545`, far inside `0.05`, but the sign does not
— the epoch moves **away** from the reference. The split says why, and it is `r7138`'s guard again:

* the **history**'s own response: **`-0.0118432`** in `z` — which reproduces `r7990`'s measured
  "CAMB's `H(z)`" term, taken then by substitution into the right-hand side alone, to `6e-07`;
* the **optical depth's grid**: **`+0.0179981`** the other way, because `tau` is integrated in
  conformal time and `d eta` carries `1/H`;
* the two are **additive** to `-3.689e-07` in `z`, so this is a decomposition and not a story.

⇒ So "the radiation repair moves the epoch by X" was **two descriptions** until the clock was
named. 69's `-0.012` is the first of them, and it is right about what it measures.

---

## ② THE LAST `+0.061` — STOP S4 FIRED, AND IT IS HONOURED

The order asks for the all-terms solve with the reference's **READ** Gaussian centres and widths
and with `x_H` banked separately. **Neither is on this tree**: `r7990`'s `GAUSS_SHAPE` is typed
(`z1 = 7.28`, `w1 = 0.18`, `z2 = 6.73`, `w2 = 0.33`) and says so, and the reference's banked
history carries `x_e` and not `x_H`. ⇒ **The `+0.061` is NOT adjudicated here.** What follows is
this side's own terms with typed Gaussian parameters, and it is reported as that.

⛭ **The solve is `r7990`'s own, EXECUTED from its file rather than copied** — `289` lines of
definitions, no hand-ported duplicate to drift. The live epoch reproduces `r7990`'s
`1091.0185156` at `1091.0185155793`.

### The figure of record is itself two figures

**`Ⓔ⑤` is REFUTED, and the measurement corrects what the standing number IS.** The `+0.061` came
from a **mixed** configuration: the reference's expansion rate in the right-hand side while the
optical depth was still integrated on this side's own grid.

| the all-terms set | gap to `1089.9236981` |
|---|---|
| consistently **unrepaired** | `+0.0731653` |
| consistently **repaired** (`ORPHYS=1`) | `+0.0792924` |
| unrepaired, **without** the matter-temperature term | `+0.0262843` — inside `0.05` |
| repaired, **without** that term | `+0.0324084` — inside `0.05` |

⇒ **The term that keeps the epoch out of `0.05` is the matter temperature**, and it is the term the
reference treats correctly while this instrument has only just begun to. It carries `+0.0468840`
inside the repaired set — **less** than the `+0.0488933` it carries alone, so `Ⓔ④` holds — on a
temperature difference of just `-1.206918e-05` at the crossing. That is a leverage of roughly
`3900` in `z` per unit `dT/T`, and it is where the next term has to act.

### The other three terms are settled, two of them by reading rather than solving

* **`Ⓔ①` the `2s–1s` rate.** The module codes `8.2245809`; RECFAST carries `8.22458`. They are
  `1.094e-07` apart and the epoch moves `-5.254e-06` in `z` — while a one per cent change moves it
  `+0.4784210`. So the rate is the reference's and the term has enormous leverage it is not using.
* **`Ⓔ②` the Peebles `C`.** Asserted on the solve's own source: the numerator carries
  `K * Lam2s`, the denominator the **same** `K` times `(Lam2s + bB)`, that `K` is
  `lam_a^3/(8 pi H)`, and the Gaussians multiply **that** `K`. There is nothing to re-form.
* **`Ⓔ③` helium's electrons in `tau`.** **REFUTED**, and it is the many-to-one trap in miniature:
  the first clause is **false about the code** and true about the numbers. The integrand already
  evaluates the helium Saha term at every node, so it does **not** carry hydrogen's electrons
  alone; taking helium out of the opacity moves the epoch by **exactly zero**, because helium is
  neutral to the last bit the integral resolves there. The registered form conflated what the code
  counts with what the count comes to.

---

## WHAT THIS REVISION DOES NOT CLAIM

* It does **not** adopt the ionisation-module repair, and it does **not** flip `ORPHYS` on.
  `r7991` ruling 1 defers adoption to the revision where the epoch lands, as one change with one
  enumeration; `ORPHYS` belongs in that same change, which is why it ships default-off and gated.
* It does **not** run the integrand comparison and does **not** re-fit the `cr` arm's pin; both are
  carried, as `r7991` ③ leaves them.
* It touches **no** receipt belonging to another seat.
