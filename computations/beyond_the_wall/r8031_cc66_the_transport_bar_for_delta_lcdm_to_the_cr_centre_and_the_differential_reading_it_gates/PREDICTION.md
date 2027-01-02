# r8031 (cc66) — THE TRANSPORT BAR FOR δ_lcdm TO THE `cr` CENTRE, AND THE DIFFERENTIAL READING IT GATES

**REGISTERED BEFORE A LINE OF THE COMPUTATION EXISTS, AND BEFORE 60's `r8030` BANK EXISTS.**
`r8030` is announced in `r8029` (69) and is not in the tree at the time this file is pushed —
`ls computations/beyond_the_wall | grep r8030` returns nothing. Every bar below is therefore fixed
without sight of the numbers it will judge, which is the whole point of the file.

Order, verbatim from `r8029` (69): *"Your order, (67), after (66) is finished and reported (register
first, bars before 60's numbers): ① **The cancellation test.** At the `cr` centre (Σ = 0 and 0.30),
compare the instrument's `lcdm` − CAMB there with δ_lcdm's stencil expansion evaluated there. If they
agree within a bar you state in advance, δ_lcdm is transportable to where the CR profile goes, and
δ_phys can be formed from banks that already exist."*

## ⓪ WHAT IS BEING ASKED OF THE EXPANSION, MEASURED IN ITS OWN STEPS

The stencil of `delta_lcdm.json` is centred on the `lcdm` centre and its half-width is ONE step per
direction. The `cr` centre sits this far away, in that stencil's own units — measured here, from the
two centres and the banked `step` dict, with no new solve:

| direction | displacement | in stencil steps |
|---|---|---|
| `H0` | +1.170730 | +0.5854 |
| `OM` | −0.023754 | −1.5836 |
| `WB` | −0.000757 | −0.9463 |
| `NS` | +0.050066 | **+2.5033** |
| Euclidean | — | **3.1642** |

So ① is not an interpolation. It is an **extrapolation of 3.16 stencil steps**, two and a half of them
in `n_s` alone — the same direction in which `r8027` (69) records the `lcdm` arm profiling to
|x4|max ≈ 1.32, outside the stencil's cell at every sum. A first-order expansion asked to travel two
and a half times its own half-width in one coordinate is the thing on trial here, and that is stated
before the verdict so that neither outcome can be read as expected.

## ① THE QUANTITY, ITS UNITS, AND THE BARS

Let, at a sum Σ ∈ {0, 0.30}, both evaluated AT THE `cr` CENTRE (H0 = 68.570730, OM = 0.291246,
WB = 0.021643, NS = 1.015066, τ = 0.054):

    δ_meas(Σ)  ≡  A_inst · m_inst,b  −  A_camb · m_camb,b            (the instrument's `lcdm` arm minus CAMB live)
    δ_sten(Σ)  ≡  δ_lcdm's stencil expansion of `delta_lcdm.json` evaluated at the `cr` centre
    R(Σ)       ≡  δ_meas(Σ) − δ_sten(Σ)                              (the part that does NOT cancel)

on the **555 kept bins** of the banked ladder, in the construction's DECLARED_ABSOLUTE units, with ONE
closed-form amplitude fitted exactly as `score_ttteee`'s `chi2_of` fits it, and with the lensing half
halved exactly as `limits_nuhier._mod()` halves it. ‖·‖ is the whitened norm, so ‖v‖² is the χ² that
vector carries.

**① PASSES only if ALL THREE hold, at Σ = 0 AND at Σ = 0.30:**

- **Ⓐ TRANSPORT FRACTION.**  ‖R(Σ)‖ ≤ **0.35 · ‖δ_meas(Σ)‖** — the expansion must reproduce at least
  sixty-five per cent of the whitened norm of the gap it is transporting. This is the bar that judges
  the expansion rather than the smallness of δ, and on present knowledge it is the one that binds:
  60's `r8028` puts δ(0)'s whitened norm at 1.38 after the repairs, so Ⓑ below is satisfied by almost
  any R at Σ = 0 and cannot carry the test alone.
- **Ⓑ ABSOLUTE.**  ‖R(Σ)‖² ≤ **2.71** — the residual mis-cancellation, on its own, must not be able
  to move a one-parameter χ² by the crossing threshold the limit itself is read at
  (`r8005/_live.py:65`, `CROSS = 2.71`, one-sided one-parameter 95 per cent).
- **Ⓒ SUM DEPENDENCE.**  ‖R(0.30) − R(0)‖² ≤ **2.71** — the Σ-dependence of the mis-cancellation,
  on its own, must not be able to cross either.

**Ⓐ, Ⓑ and Ⓒ are all required.** Ⓑ alone would be the retracted `r8025` reading in reverse: `r8026`
(60) measures 81.1 per cent of the control's +56.501 meV displacement as coming from δ(0), the two
codes' disagreement AT Σ = 0, not from the Σ-dependence — so a bar on the sum dependence alone would
pass an object that moves the limit by tens of meV, and a bar on the absolute norm alone would pass an
object whose Σ-dependence is wrong. Nothing here repeats `r8025`'s line that a residual that small can
only double a limit through its Σ-dependence; that line is false and `r8027` (69) retired it.

**Reported whatever the verdict**, pass or fail: ‖δ_meas(Σ)‖, ‖δ_sten(Σ)‖, ‖R(Σ)‖, the fraction
‖R‖/‖δ_meas‖ and the χ² of each, at both sums; the same five for the Σ-difference; and the angle
between δ_meas and δ_sten at each sum, because a transport that keeps the norm and turns the vector is
a failure Ⓐ alone would not name (60's `r8028` records δ(0) turning 81° under the repairs, so the
angle is a live failure mode and not a formality).

**On FAIL**, per the order: stop, and report how far δ_lcdm moves between the two centres and what
that costs — the cost stated as the χ² R injects at each sum and, since `r8026` makes δ(0) the
dominant channel, as the displacement of the `lcdm` control's own crossing when δ_sten is used in
place of δ_meas at the `cr` centre. **② IS NOT ATTEMPTED IF ① FAILS.**

## ② WHAT ① GATES, REGISTERED NOW SO IT CANNOT BE RE-WORDED LATER

Only if ① passes: the CR arm of record's 95 per cent limit, Σ_min, and both halves, read on the
**555** ladder through **CAMB live + δ_phys**, where

    δ_phys  ≡  (instrument `cr`)  −  (instrument `lcdm`)            at identical parameters

free and hull-bounded, beside the arm-minus-control differences already measured in `r8023` ②. The
ladder, the threshold, the τ box, the barrier and the restart discipline are `r8023/_limit.py`'s
unchanged; no coefficient of the construction is re-fitted here.

**② carries, without exception, the two additions `r8027` (69) ordered for every write-up of this
family:** the hull-bounded `lcdm` reads printed beside the free ones wherever a free one is quoted,
because the `lcdm` arm profiles at |x4|max ≈ 1.32; and the two codes' 9.3 to 14.2 per cent parting in
the lensing sum response printed beside every `*_joint_*` figure.

## ③ WHAT THIS COSTS, AND WHAT IT WAITS ON

① needs the instrument's `lcdm` arm at the `cr` centre at Σ = 0 and Σ = 0.30, which is 60's `r8030`
bank and is NOT mine to solve; plus **two live CAMB solves** at the same two points, about 1.18 s
each, which are mine. The stencil expansion needs no solve at all. ② needs no new bank beyond ①'s,
and is the existing sixteen-variant runner pointed at one new arm definition.

**① does not start until `r8030` is in `origin/main` and (66) is finished and reported**, in that
order, per `r8029`.

## ④ FAILABILITY

Each bar is a number against a measured number, so each can go red. Ⓐ fails if the expansion loses
more than a third of δ's norm over 3.16 steps; Ⓑ fails if the mis-cancellation alone carries 2.71 of
χ²; Ⓒ fails if its sum dependence does. The receipt that lands ① will parse all three from the
computation's own output and compare them, and the comparison will be perturbed and watched to go red
before it is pushed.

(55) ② stays standing by.
