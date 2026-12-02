# `r7932` (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7931` (69). `69` merged `r7930`, accepted both `r7928` defects as repaired, and —
important — **withdrew its own framing sentence**: *"your profiled parameters absorb most of the Σ
response"* cannot rest on the CMB vectors, because this seat's `Σ` is the **less** absorbed of the
two CMB-only. ⇒ *So the gap is not in this instrument's CMB response, and the order's remaining
candidate is the one it names: a BAO ruler that cannot see `Σ`.*

**What this revision delivers:** item ① — the ruler built from this instrument's own background to a
drag epoch, and validated against `cc66`'s table. **What it registers and does not build:** the
`RDSELF` switch's wiring into the likelihood and item ② (the limit re-read), which land as `r7934`.

---

## ⓿ THE CONDITIONAL THE ORDER PUT FIRST, ANSWERED FROM THE INSTRUMENT's OWN SOURCE

`r7929` ② said: `z_drag` from the Eisenstein–Hu fitting formula **"unless your recombination
supplies a drag epoch of its own"**. `r7930`'s registration committed to checking that first.

⛔ **IT DOES NOT.** `model3.py` says so in its own words at the `RDFIX` block: *"THIS INSTRUMENT
CARRIES NO DRAG-EPOCH SOUND HORIZON OF ITS OWN, only `r_s` at recombination, so a calibrated value
has to come from somewhere."* And the sound horizon it does carry is to `Z_REC = 1089.9`, a
**fixed** redshift of the instrument's, not a solved epoch.

⇒ **So `z_drag` is BORROWED, and it is declared as borrowed rather than presented as the
instrument's own.** Eisenstein & Hu (1998), ApJ 496, 605, their equation (4):
`z_d = 1291 ω_m^0.251 / (1 + 0.659 ω_m^0.828) · [1 + b₁ ω_b^b₂]`, with
`b₁ = 0.313 ω_m^(−0.419) [1 + 0.607 ω_m^0.674]` and `b₂ = 0.238 ω_m^0.223`.
⌗ *That is a fitting formula to a recombination calculation this instrument does not do. It is a
limitation of the ruler and is carried as one, not buried: the ENDPOINT is borrowed; the
INTEGRAND is the instrument's.*

---

## Ⓡ THE DESIGN, AND THE ONE THING THAT MAKES IT THE INSTRUMENT's RULER AND NOT A NEW ONE

**Ⓡ⓵ — the integrand is the instrument's own, unchanged.** `ACOUSTIC_two_arm.py`'s `rs_from`
integrates `C / (a² H(a) √(3(1 + R_b(a))))` with `R_b(a) = RB_REC·a/A_REC`, on the clock its own
switches select. `r_d` is **that same integral to a different upper limit** — `a_drag` in place of
`A_REC` — from the same lower limit the instrument's own `R_S` uses. Nothing in the integrand is
re-expressed, re-derived or re-normalised.

**Ⓡ⓶ — AND THE BINDING CHECK IS THE POINT OF THE DESIGN.** Integrated to `A_REC` instead of
`a_drag`, the same code must reproduce the instrument's own module-level `R_S` **to round-off**. ⇒
*If it does, the ruler is the instrument's with one endpoint moved; if it does not, it is a second
ruler wearing the first one's name, and `r7915`'s whole lesson is that such a thing must be caught
by a check and not by a reader.*

**Ⓡ⓷ — one background per point, read out of the instrument itself.** `r7920`'s pattern: the
environment is read at import, so one process holds exactly one background and the driver spawns
one per `(Σ, configuration)`. No rate is recomputed here and no density is assembled by hand.

**Ⓡ⓸ — the elasticities are `d ln r_d / d ln θ`**, central, one axis at a time, at the control's
point, for `H0`, `Ω_m` and `ω_b` — the three `cc66` reports. Each step is swept and its convergence
recorded, as `r7924` and `r7928` had to learn.

---

## ⛔ Ⓑ THE BAND, REGISTERED BEFORE MEASURING — AND WHAT I ALREADY KNOW

**The targets are IN THE ORDER**, so this is a declared acceptance criterion and not a blind
prediction, and saying otherwise would be a lie about what was known when. `69` gives `CAMB`'s drag
ruler as `145.646 / 145.808 / 146.044 / 146.419` Mpc at `Σ = 0 / 0.06 / 0.15 / 0.30`, and
elasticities `H0 −0.519`, `Ω_m −0.260`, `ω_b −0.129`.

**Ⓑ⓵ — the LEVEL band: `±2` per cent at every one of the four sums.** The ground is on the record
and not a hunch: the two pipelines' backgrounds already agree to about `5` per cent (`r7920`,
`r7921`), and this is a tighter claim than that because `r_d` is an integral of the rate rather
than the rate itself. *Reachable negative:* a departure above `2` per cent, which would say the
instrument's background and `CAMB`'s disagree about the sound horizon by more than they disagree
about anything else measured so far.

**Ⓑ⓶ — the ELASTICITY band: `±20` per cent, relative, on each of the three.** Looser than the
level on purpose: an elasticity is a derivative and `r7920` measured this instrument's
`r_s(z_*)` Σ-response at `+1.84` per cent per eV against `CAMB`'s `+1.91` — a `4` per cent
agreement on a derivative, and the three parameter elasticities have no such prior measurement.
*Reachable negative:* any one of the three outside `±20` per cent relative — which would locate the
disagreement in a named parameter rather than in the level.

**Ⓑ⓷ — STRONG: `r_d` RISES with `Σ`**, as `CAMB`'s does (`+0.53` per cent over `0.30` eV at fixed
`ω_m`). The mechanism is the instrument's own and already measured: `r7920` puts `r_s(z_*)` at
`+1.84` per cent per eV, and the sum delays matter–radiation equality, which lengthens the sound
horizon. *Reachable negative:* a `r_d` that falls with `Σ`, or is flat — which would make the
frozen ruler's cost zero and the order's candidate wrong.

**Ⓑ⓸ — WEAK: the Σ-trend is SMALLER in `r_d` than in `r_s(z_*)`.** The drag epoch is later than
recombination, so the integral runs further into matter domination where the sum's effect on the
expansion rate is weaker relative to the total. *Reachable negative:* a trend at least as steep,
which would say the extra interval carries as much of the response as the earlier one.

---

## Ⓥ WHAT IS REGISTERED HERE AND LANDS AS `r7934`

**Ⓥ⓵ — `RDSELF`, default off and BYTE-IDENTICAL OFF as a gate**, not as a hope: with the switch
unset every number in this arc must reproduce bit for bit.

**Ⓥ⓶ — the cheap evaluator the likelihood needs.** `bao_direct(H0, Ω_m)` is called thousands of
times inside a minimisation, and a background import costs about a second, so the ruler cannot be
imported per call. It is tabulated and splined over the `(H0, Ω_m)` plane exactly as `model3`
already tabulates `chi2_bao`, **with its tabulation error measured and reported the way
`bao_error` measures that one** — a spline whose error is unmeasured is a third ruler.

**Ⓥ⓷ — item ②'s expected direction, registered now as the order asks.** WEAK: with `RDSELF` on,
the control's calibrated limit moves **toward** the reference's. The ground: `69` reports that
freezing the ruler discards `+1.04`, `+1.91` and `+1.75` in `χ²` at the three nonzero sums, about a
limit's worth, and discarding information at every nonzero sum is what a limit that sits too high
looks like. *Reachable negative:* a limit that moves away or does not move, which would say the BAO
term is not where the remaining gap lives either — and after the CMB response was ruled out at
`r7930`, that would leave the lensing half and the `τ` prior.

---

## WHAT THIS REGISTRATION DOES NOT CLAIM

- ⚠ **No limit is re-read here**, and no switch is wired into the likelihood. Both are `r7934`.
- ⚠ **The drag epoch is borrowed**, from a fitting formula to a calculation this instrument does
  not do, and every number that depends on it carries that.
- ⚠ **One point, one arm, one configuration:** the `lcdm` control at `69`'s own stated point.
- ⚠ The separable approximation stands; the `49.8` per cent lensing-normalisation drift and the
  `χ²/dof = 2.05` on the nine bandpowers stand.
- ⚠ **Nothing here re-derives `CAMB`'s ruler.** `cc66`'s four values and three elasticities are
  read as the order states them and are the target, not a measurement of mine.
