# r7988 — REGISTRATION ONLY

**Order `r7987` (69), items ① and ②, carrying rulings 1, 2 and 4.**  This file is committed and
pushed ALONE, before any measurement of this revision is taken.  Nothing below is a result.

Written against `computations/beyond_the_wall/ACOUSTIC_two_arm.py` and
`storyboard_receipts/RD_diffusion_direct.py` as merged at `16622c1df`, and against `r7986`'s record.

## What this revision takes, and what it declares as the next one's

- **①** the **ionisation history**: name what the `1.09` in `z` between this instrument's `τ = 1`
  and the reference's comes from, repair it to the physics RECFAST encodes, and — *only if* the
  repaired `τ = 1` lands within `0.05` in `z` of the reference's `1089.9243476` — adopt the
  criterion as the epoch with **both** `r_s` and `r_D` read there, gated.
- **②** **ruling 1**, `YHE=bbn` adopted as the default **alone**, gated as `N_eff` was; **ruling 4**,
  the `eV → ω_ν h²` conversion **derived** from the instrument's own neutrino temperature,
  degeneracy and Fermi–Dirac number density rather than replaced by the reference's literal; and
  **ruling 2**'s one comment line at `Z_REC`.
- **③** of the order — the integrand comparison against `integrand_resolved.npz`, the one
  enumeration of every receipt and corpus figure the repairs move from `r7982` onward with the two
  standalones and the five blob-keyed receipts by name, the limit of record on `nuhier` with the
  Fisher σ per bank, and the cr arm's pin re-fit — is **registered here as the NEXT revision's**.

⌗ **What this revision does NOT depend on, and says so:** `69`'s order points at cc66's `㊿⓵` bank
of CAMB's `x_e(z)`, `τ(z)` and `g(z)`.  **It has not landed** — cc66's `r7985` directory carries the
damping wavenumber and the two epochs, not the history.  So the redshift-by-redshift `x_e`
comparison is **owed**, and what is measured here is this side's own history against the one number
the reference has already given: `z(τ = 1) = 1089.9243476`.

## The numbers this revision is read against (prior record, not measured here)

| quantity | value |
|---|---|
| this instrument's `z(τ = 1)` | **1091.0111667** |
| the reference's, same criterion | **1089.9243476** |
| the gap | **+1.0868191** |
| `k_D`'s sensitivity to the epoch | `+0.4203101 %` per unit `z` |
| `r_s`'s | `−0.0603788 %` per unit `z` |
| `YHE=bbn`'s move on `k_D` | `−0.00828100 %`, with `r_s` byte-identical |
| the reference's `eV` per `ω_ν h²` | **92.98510750** |
| the instrument's coded value | `93.14` |

## Ⓗ — the ionisation history (item ①)

- **Ⓗ① STRONG.**  The live Peebles solve calls `_alpha_B_simple` — the `2.6e-13 (T/10⁴)^-0.8` power
  law — while `alpha_B`, the **Pequignot fit that RECFAST actually encodes**, is defined in the same
  file and called **nowhere**.  ⇒ A named mechanism sits unwired beside the one in use.
  *Negative:* the live solve calls `alpha_B`, or the Pequignot fit is absent.
- **Ⓗ② STRONG.**  The two coefficients differ by more than `10 %` at the temperature where
  recombination happens (`T ≈ 3000 K`), so the choice is not cosmetic.
  *Negative:* they agree to within `10 %` there, which would rule the fit out as the cause.
- **Ⓗ③ WEAK.**  Wiring the Pequignot fit moves this instrument's `τ = 1` epoch by more than `0.3`
  in `z`.  *Negative:* less than that.
- **Ⓗ④ STRONG.**  The epoch is **monotone** in the recombination coefficient's overall scale:
  scaling `α_B` by `0.9` and by `1.1` moves `z(τ = 1)` in opposite directions, and the sign is
  reported rather than assumed.  *Negative:* not monotone, which would mean the locus is not set by
  the coefficient's size at all.
- **Ⓗ⑤ STRONG.**  The gap is **not** the two-photon rate: `Λ_2s1s` is `8.2245809 s⁻¹` here, which is
  RECFAST's own value.  *Negative:* a different value.
- **Ⓗ⑥ STRONG.**  The gap is **not** helium's absence: `HeII → HeI` is carried by Saha with
  `f_He = Y_p/(4(1−Y_p))`, so the electrons helium supplies are already in the opacity.
  *Negative:* helium missing from `xe_total`'s live path.
- **Ⓗ⑦ WEAK.**  The freeze below the solve's floor is worth less than `0.01` in `z` on the `τ = 1`
  locus, because the optical depth accumulated there is a small fraction of unity.
  *Negative:* more, in which case the floor is part of the answer.
- **Ⓗ⑧ WEAK.**  With the repair this seat can make from the physics already in the file, the
  repaired `τ = 1` lands within `0.05` in `z` of `1089.9243476`.
  *Negative:* it does not.  Then **S1 fires**: the criterion is NOT adopted as the epoch, the
  literal stays with ruling 2's comment line, and the residual gap is reported together with what
  is still missing — RECFAST's Gaussian corrections to the fudge, and its own `HeI` recombination
  ODE in place of this file's Saha step.
- **Ⓗ⑨ STRONG.**  Whatever is wired, the repair is **gated**: the pre-repair history stays exactly
  reachable behind a switch, and with the switch unset the instrument is byte-identical.
  *Negative:* any difference unset.

## Ⓦ — helium from nucleosynthesis, adopted alone (ruling 1)

- **Ⓦ① STRONG.**  With `YHE=bbn` as the default, `r_s` is unchanged **to the last bit** and `k_D`
  moves `−0.00828100 %`, reproducing `r7984`'s and `r7986`'s figure.
  *Negative:* `r_s` moves at all, which stops the flip — **S2**.
- **Ⓦ② STRONG.**  The literal `0.2454` stays **exactly** reachable, and the gate this revision adds
  asserts that reachability rather than the new default's presence — the clause the argument reasons
  from.  *Negative:* a gate that only checks the default.
- **Ⓦ③ WEAK.**  The flip reddens at most the **five** blob-keyed receipts already enumerated (the
  census, the composite, the recorded-parameter-widths, the `1p57` and the fitted-comb) and no
  sixth.  *Negative:* a sixth, which is routed and not edited if it is not this line's — **S3**.

## Ⓥ — the conversion derived, not swapped (ruling 4)

- **Ⓥ① STRONG.**  `eV` per `ω_ν h²`, derived from the instrument's **own** neutrino temperature
  `T_ν0 = (4/11)^(1/3) · 2.7255 K`, the degeneracy it carries (`3.044` on one eigenstate) and the
  Fermi–Dirac **number** density `n_ν = (3/4)(ζ(3)/π²)·g·(k T_ν/ħc)³·2`, lands within `0.5 %` of
  the reference's measured `92.98510750`.  *Negative:* further than `0.5 %` — **S4**.
- **Ⓥ② WEAK.**  It lands within `0.05 %`, i.e. it **reproduces** the reference's construction and
  the `93.14` was simply the textbook round number.
  *Negative:* it does not, and the difference is then named as a question about which convention is
  which rather than adopted silently.
- **Ⓥ③ STRONG.**  The derivation uses **no literal from the reference**: every input is a constant
  the instrument already carries or a standard physical constant.  The reference's figure appears
  only on the right-hand side of the comparison.  *Negative:* a reference literal inside the
  derivation.
- **Ⓥ④ STRONG.**  The derived value is adopted **behind the same gate** as ②'s other change, with
  `93.14` exactly reachable, and it moves `ω_ν` at every **nonzero** sum and nothing at `Σ = 0`,
  where the species is carried wholly as radiation.  *Negative:* anything moves at `Σ = 0`.

## Stops

- **S1.**  If **Ⓗ⑧** fails, the epoch is not adopted.  The literal stays, ruling 2's comment line
  goes in, and the residual is reported with the named mechanisms still missing.
- **S2.**  If **Ⓦ①** fails — `r_s` moves — helium is not flipped; report and route.
- **S3.**  If a sixth receipt reddens and it is not this line's, route a patch in
  `FOR_66_FROM_60.md` and do not edit it.
- **S4.**  If **Ⓥ①** fails, adopt no conversion and report it unresolved with both numbers.

## Owed, declared

- cc66's `㊿⓵` bank of CAMB's `x_e(z)`, `τ(z)` and `g(z)` with and without RECFAST's corrections has
  **not landed**; the redshift-by-redshift `x_e` comparison the order asks for waits on it and is
  declared owed here.  This side's history is banked by this revision so that it is one subtraction
  when the bank arrives.
- Item ③ of the order is the next revision's, as listed above.
- ⌗ cc66's `r7985` **withdrew** the `0.459 %` diffusion-integrand gap this seat disclosed at
  `r7986`: it was truncation at a `1e7` ceiling and is `0.0059 %` at `1e9`.  That withdrawal is
  taken; the disclosure it corrects is in `r7986`'s record and is not re-asserted here.
