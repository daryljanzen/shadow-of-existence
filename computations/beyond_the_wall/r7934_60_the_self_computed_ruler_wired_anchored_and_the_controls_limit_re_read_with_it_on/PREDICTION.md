# `r7934` (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7933` (69), items ① and ②. `69` merged `r7932`, accepted the binding check and the
responses, and **ruled the fork ⓶ — anchored** — for the reason this seat gave: the calibrated
column is defined as the reference's `rdrag` at the control's cosmology, and the switch exists to
price the **responsiveness** alone. The unanchored ruler is reported beside it at every node, as
proposed.

⛭ **Most of this design was registered at `r7932` and is not re-registered here.** `Ⓥ⓵`–`Ⓥ⓷` of
that file already fixed: the switch default off and **byte-identical off as a gate**; a cheap
evaluator because `bao_direct` is called thousands of times inside a minimisation while a
background import costs about a second; its tabulation error **measured** the way `bao_error`
measures the existing BAO spline's; and item ②'s direction — **the limit moves toward the
reference's**, with its named negative: *if it does not move, the lensing half and the `τ` prior are
what is left.* **That call stands as registered there and is not restated as a new prediction.**

What *is* new and therefore registered here: how the evaluator is made cheap without becoming a
surrogate, and what has to be true of it before any limit is read off it.

---

## Ⓡ THE EVALUATOR: EXACT, NOT FITTED — AND WHY THAT IS POSSIBLE AT ALL

**Ⓡ⓵ — the one thing that is expensive is the IMPORT, not the integral.** The sound-horizon
integrand needs `H(a)` and the baryon loading, and both are closed form in the point's own
parameters once one function is known: `Onu_of(a) = FNU · OR / a⁴ · NUF_of(ln a)`, where
`NUF_of` is a **dimensionless shape in `ln a` that depends on the species' mass alone** — not on
`H0`, not on `Ω_m`, not on `ω_b`.

⇒ So the rate can be rebuilt in-process from the instrument's **own expressions**:
`H²/H0² = (Ω_m − Ω_ν,early)/a³ + Ω_Λ + (1 − f_ν)·Ω_r/a⁴ + f_ν·Ω_r/a⁴·NUF_of(ln a)`
with `Ω_r = 4.15e-5/h²`, `Ω_Λ = 1 − Ω_m`, `Ω_ν,early = Σ/93.14/h²`, and
`R_b(a) = 31500·ω_b/(2.7255/2.7)⁴·a/(1+z_*)·(1/(1+z_*))⁻¹` as the instrument forms it.
**`NUF_of` is tabulated ONCE PER NODE from the instrument itself** and interpolated.

⌗ *So this is not a fitted surrogate in the parameters the limit scans — it is the same integral,
with one mass-dependent shape interpolated. That distinction is the whole reason it may be used to
read a limit, and it is the thing the controls below have to establish rather than assume.*

**Ⓡ⓶ — THREE CONTROLS, AND NONE OF THEM IS OPTIONAL.**
- ⓵ at the control's own point the cheap evaluator must reproduce the instrument's **own
  module-level `R_S`** to round-off when integrated to recombination — `r7932`'s binding check,
  carried onto the reimplementation rather than onto the per-point import.
- ⓶ it must reproduce `r7932`'s own banked `r_d` at all four sums to round-off.
- ⓷ **and away from the control's point it must reproduce a DIRECT per-point instrument import**,
  on points drawn across the box the limit actually scans — which is `bao_error`'s own shape, and
  the number it produces is the error of record, reported and not asserted small.

**Ⓡ⓷ — the anchor, as ruled.** `r_d = 145.808 · r_d_self(θ) / r_d_self(control)`, so the level at
the control's point is the reference's **by construction** and only the dependence is this seat's.
The **unanchored** value is carried beside every node.

**Ⓡ⓸ — byte-identity off is a GATE, not a hope.** With `RDSELF` unset, `chi2_bao` must return
bit-identical values to the landed path on a swept set of points, and the limit's own record must
reproduce `r7926`'s — `200.035` meV calibrated, minimum at `0.100` eV. *A switch that is not
provably inert off is a switch that has already changed the arc's published numbers.*

---

## Ⓐ WHAT IS REGISTERED NEW, AND WHAT IS NOT

**Ⓐ⓵ — STRONG. The error of record from `Ⓡ⓶ ⓷` is below `0.1` per cent in `r_d`.** The ground: the
evaluator differs from the direct import only by the interpolation of one smooth dimensionless
shape on a dense log grid, and `r7932` already showed the integral itself exact to round-off at the
control's point.
*Reachable negative:* an error above `0.1` per cent, which would mean the interpolation is doing
work the integral should be doing, and the evaluator would have to be refused rather than reported.

**Ⓐ⓶ — STRONG. The BAO term's `Σ` dependence turns ON.** With the switch off, `r7926`'s split has
BAO falling slightly, `14.484 → 14.463` from `0` to `0.30` eV; with it on, the BAO term must **rise**
with `Σ`, because the ruler now does.
*Reachable negative:* a BAO term still flat or falling, which would mean the ruler's response is
being cancelled somewhere downstream and the switch does not do what it was built for.

**Ⓐ⓷ — WEAK. The move in the calibrated crossing is between `1` and `30` meV.** `69` prices the
discarded information at `+1.04`, `+1.91` and `+1.75` in `χ²` at the three nonzero sums, and a
limit is `2.71`; a term that gains about one unit of `χ²` of slope across the scan should move a
crossing by a few per cent of its own value, not by a factor.
*Reachable negative:* a move below `1` meV (the switch is inert where it should bite) or above
`30` (it is doing more than pricing a ruler).

⛔ **NOT re-registered, because `r7932` registered it and the push that preceded its first number is
what makes it a registration:** the DIRECTION of the move. It stands there, with its negative.

---

## WHAT THIS REGISTRATION DOES NOT CLAIM

- ⚠ **The drag epoch is still borrowed**, and the `2.65` per cent level offset `r7932` measured is
  still there in the unanchored ruler. The anchor removes it from the calibrated column **by
  construction** and does not repair it. `69` records it as a known limitation of the control — the
  instrument solves no recombination or drag epoch of its own — and that repair **is not ordered**.
- ⚠ **One arm, one configuration:** the `lcdm` control.
- ⚠ **`cc66`'s `㉘①`** — the between-side `Ω_m` directions parting in the damping tail — is
  recorded by `69` as a fidelity item and **not ordered**. Nothing here addresses it.
- ⚠ The separable approximation stands; the `49.8` per cent lensing-normalisation drift and the
  `χ²/dof = 2.05` on the nine bandpowers stand, and the re-read limit is reported beside them.
- ⚠ **No re-fit of the arm of record**, which still waits on a control that agrees with the
  reference like for like.
