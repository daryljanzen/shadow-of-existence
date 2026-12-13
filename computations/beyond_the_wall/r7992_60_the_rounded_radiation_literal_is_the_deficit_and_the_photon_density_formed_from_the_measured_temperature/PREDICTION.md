---
kind: PREDICTION
revision: r7992
node: 60
order: r7991 ① and ②
---

# r7992 — PREDICTION, registered alone and before any measurement

**Order `r7991` ① — the radiation deficit.** Against the reference's `ρ_γ`, `ρ_ν` and `H(z)` at
`z = 200`, `1090` and `1500`: name which component is short and why, repair it in the model (the
expansion rate is the instrument's), and report what it moves in `r_s`, `k_D` and the epoch.
69 names three candidates: the photon density constant behind `ω_γ` (`T_CMB` to `ω_γ`), how `FNU`
and the `DNEFF` construction carry `N_eff` into `H(z)`, and the massless-neutrino energy density's
own constant.

**Order `r7991` ② — the last `+0.061`.** With the reference's READ Gaussian parameters and `x_H`
banked separately, re-run the all-terms solve; if it still sits outside `0.05` find the term by the
one-at-a-time method, on what acts while hydrogen is recombining.

⛭ **WHAT IS READ FROM THE SOURCE BEFORE REGISTRATION, AND THEREFORE IS NOT A MEASUREMENT.** The
instrument forms its radiation density as `OR = 4.15e-5 / (H0/100)**2` on **both** arms, splits it
with `FNU = 0.4052`, and `DNEFF` scales the **neutrino share alone** while holding `(1 - FNU) * OR`.
`T_CMB = 2.7255` appears in the file twice — in the `NUFD` block's neutrino temperature and in
`RB_REC` — and in **neither** place is the photon density formed from it. These are facts about
the text, established by reading it; every number below is a measurement and none of them has been
taken.

⛭ **THE CLOCK GUARD, APPLIED BEFORE THE CALLS ARE WRITTEN.** A density deficit and an `H(z)`
deficit are two descriptions, and `r7138`'s guard asks whether the difference between them survives
a change of clock. It does not: `δH/H` at fixed `z` is `½ f_r(z) · δρ_r/ρ_r` with `f_r` the
radiation share *of this instrument's own total*, so the two differ by a known `z`-dependent factor
and not by content. ⇒ So `Ⓒ` is written as an **identity to be checked**, not as a second finding,
and `Ⓑ` carries the size.

⛭ **THE MANY-TO-ONE GUARD.** "The radiation density" names **three** objects here — the photon
density, the massless-neutrino density, and their sum — and the repair's candidates are
distinguished only on the first two. ⇒ So `Ⓑ` measures the photon share and the neutrino share
**separately** before any statement about the total, and `Ⓑ③` is the only call about the sum.

---

## STOPS — declared before anything runs

* **S1.** If `Ⓑ①` fails — the photon density the instrument carries is **not** short against
  `ω_γ(T_CMB = 2.7255 K)` — then **repair nothing**, and report which of 69's three candidates is
  short instead. A repair aimed at a component that is not short is a knob tuned to the answer.
* **S2.** If the repair closes the `H(z)` gap but moves this instrument's `r_s` **away** from the
  reference's by more than `0.05` per cent, **do not adopt it**: report the number and wait for a
  ruling. Closing one fidelity gap by opening a larger one is not a repair.
* **S3.** If the reference's `ρ_γ` and `ρ_ν` are **not banked** on this tree, the comparison
  "against cc66's `ρ_γ`, `ρ_ν`" cannot be made as the order words it. Then state every figure
  against the standard construction from `T_CMB` and `N_eff`, **disclose that the reference's own
  components were not available**, and do not present a standard-physics comparison as a comparison
  against the reference.
* **S4.** If the reference's **read** Gaussian centres and widths and its separately banked `x_H`
  are not on this tree, item ② cannot be run as ordered. Then run the term hunt on this side's own
  terms with the **typed** Gaussian parameters, **disclose them as typed**, and carry the all-terms
  re-run. ⛔ Do not report a verdict on the `+0.061` from typed parameters as if it were the
  ordered measurement.
* **S5.** If the epoch moves **outside** `0.05` under the repair, or moves the wrong way by more
  than it moves the right way, stop and report rather than compose further repairs.

---

## Ⓐ — THE CONSTRUCTION, asserted on the parse tree (STRONG)

* **Ⓐ①** `OR` is formed from the literal `4.15e-5` divided by `(H0/100)**2` on **both** arms, and
  the file contains **no** expression forming a photon density from a temperature. Negative: any
  `T_CMB`-derived photon density anywhere in the background.
* **Ⓐ②** the `DNEFF` block scales the neutrino share by `(N0 + DNEFF)/N0` and rebuilds `OR` as
  `(1 - FNU) * OR + ` that, so the photon density **after** the default repair is exactly
  `0.5948 * 4.15e-5 / (H0/100)**2`. Negative: the photon share moves under `DNEFF`.
* **Ⓐ③** the instrument's `N_eff` at the default is `3.044` to better than `1e-9`, so whatever is
  short, **`N_eff` is not**. Negative: `N_eff` away from `3.044` by more than that.

## Ⓑ — WHICH COMPONENT IS SHORT, AND BY HOW MUCH (STRONG)

* **Ⓑ①** the photon density the instrument carries is **LOW** against `ω_γ(T_CMB = 2.7255 K)` by
  between **`0.15` and `0.21` per cent**. Negative: high, or outside that band — either rules the
  photon constant out as the cause of a `0.19` per cent deficit.
* **Ⓑ②** the neutrino density after the default `DNEFF` is low by the **same fractional amount as
  the photons**, to better than `1e-6` relative, because `FNU * OR` is identically
  `N0 * 0.22710731766 * (1 - FNU) * OR` and `DNEFF` carries `N0` to `3.044` exactly. Negative: the
  two fractional shortfalls differ by more than that — which would mean the neutrino sector carries
  a second, independent defect.
* **Ⓑ③** therefore the **total** radiation density is low by that one fraction, and the deficit has
  **one** cause and not two. Negative: the total's shortfall differs from the photon share's by
  more than `1e-6` relative.
* **Ⓑ④** the massless-neutrino constant `0.22710731766` the file codes is `(7/8) * (4/11)**(4/3)`
  to better than `1e-9` relative, so that constant is **NOT** short. Negative: it differs by more
  — in which case 69's third candidate is live and `Ⓑ②` is wrong about the mechanism.
* **Ⓑ⑤** `ω_γ(T_CMB)` formed from this tree's own physical constants agrees with the standard
  `2.47282e-5` to better than `0.01` per cent, so `Ⓑ①`'s comparison is not a comparison against a
  remembered number. Negative: it does not.

## Ⓒ — THE IDENTITY THAT TIES THE DEFICIT TO `H(z)` (STRONG)

* **Ⓒ①** at `z = 200`, `1090` and `1500`, `½ f_r(z) · δρ_r/ρ_r` reproduces the **measured**
  `δH/H` at that redshift to within `15` per cent of itself, with `f_r` the instrument's own
  radiation share. Negative: it misses at any of the three by more — which would say the `H(z)`
  deficit is not the radiation density's alone.
* **Ⓒ②** the sign is **negative** at all three redshifts, and `|δH/H|` is **larger at `1500` than
  at `200`**, as a radiation-sector deficit must be. Negative: either fails.
* **Ⓒ③** this accounting is **not** a fit: it has no free parameter, and the three residuals are
  reported as they come. (UNREGISTERED — a disclosure, not a call.)

## Ⓓ — THE REPAIR, BEHIND A SWITCH (STRONG unless marked)

* **Ⓓ①** the switch is **byte-identical OFF**: every printed header figure, and `r_s` and `l_A` to
  the last digit the instrument prints, are unchanged against this tree's current default.
  Negative: any printed figure moves.
* **Ⓓ②** ON, the radiation density equals `ω_γ(T_CMB) * (1 + 0.22710731766 * N_eff) / (H0/100)**2`
  to better than `1e-12` relative, and `N_eff` is still `3.044`. Negative: either fails.
* **Ⓓ③** ON, the instrument's `H(z)` closes against the reference's recovered `H(z)` at the
  crossing to better than **`5e-5`** relative, from `2.26e-4` before. Negative: it does not close
  below `5e-5` — which would say a second component is short.
* **Ⓓ④** ON, `r_s` moves **DOWN** (more radiation is a faster early expansion), by between `0.01`
  and `0.10` per cent. Negative: up, or outside that band.
* **Ⓓ⑤** **WEAK.** ON, the epoch moves by less than `0.05` in `z`, and in the direction that
  **reduces** the standing `+0.061`. 69 sizes this term at `-0.012`, so a move that small is
  expected and a larger one would be news either way.
* **Ⓓ⑥** ON, `k_D` moves by less than `0.5` per cent. Negative: more — the damping scale is
  `6.96×` more sensitive to the epoch than `r_s` is, so a large move here would mean the epoch
  moved and `Ⓓ⑤` is wrong.

## Ⓔ — ITEM ②, THE TERM HUNT (STRONG unless marked)

Run **only** on this side's own terms, one at a time, against the reference's `1089.9237`, with the
all-terms set as the baseline. ⛔ S4 governs whether the verdict on the `+0.061` is the ordered one.

* **Ⓔ①** the `2s–1s` two-photon rate's value moves the epoch by **less than `0.02`** in `z` when
  set to the reference's own figure. Negative: more. (`r7988` already found this rate is the
  reference's, so a large move would mean it is not.)
* **Ⓔ②** **WEAK.** the Peebles `C`'s denominator, re-formed so that the escape term and the
  two-photon term carry the same `K`, moves the epoch by less than `0.05`.
* **Ⓔ③** this side's `τ` integrand carries **hydrogen's electrons alone** below `z = 1500`, and
  adding helium's moves the epoch by less than `0.01` in `z`, because helium is `<1e-4` of `n_e`
  there. Negative: either the integrand already carries helium, or the move exceeds `0.01`.
* **Ⓔ④** the matter-temperature term, measured **inside** the all-terms set rather than alone,
  moves the epoch by **less** than the `+0.0489` it moved alone. Negative: it moves by the same or
  more inside the set — which would say the terms do not interact and the `+0.0489` is a standing
  bias.
* **Ⓔ⑤** **WEAK.** with every term of the all-terms set in and the radiation repair on, the epoch
  sits within `0.05` of `1089.9237`.

## Ⓡ — THE REFUTATION LEDGER

* **Ⓡ①** every call above that fails is logged through `r(name, held, restated_by, got)` and prints
  `[REFUTED]`; none is silently dropped or reworded.
* **Ⓡ②** the count of refuted calls is asserted explicitly in the driver, so a refutation that
  goes unlogged is itself a red.

---

⌗ **WHAT THIS REVISION DOES NOT CLAIM.** It does not adopt the ionisation-module repair: `r7991`
ruling 1 defers that to the revision where the epoch lands, as one change with one enumeration.
It does not re-fit the `cr` arm's pin and does not run the integrand comparison; both are carried.
It does not touch any receipt belonging to another seat.
