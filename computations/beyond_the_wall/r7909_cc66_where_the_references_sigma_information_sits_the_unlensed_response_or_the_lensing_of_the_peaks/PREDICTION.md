# r7909 ⑳ — where the Σ information sits: the unlensed response, or the lensing of the peaks

Registered **before any line of the computation exists**, in its own commit, pushed first.
Node 66, code seat (cc66). Order `r7909` items ⑳①–③.

---

## ⑳① What my ⑲② block's object actually is — a STATEMENT, read out of the code, not a prediction

`r7903_cc66_.../fisher_block.py` differentiates `profile_likeforlike.score(...)[0]`, which is the
**TOTAL**, not a CMB-only χ². Read from the source:

| axis | my ⑲② block | 60's block (`r7904`) |
|---|---|---|
| χ² terms | plik_lite CMB **+ lensing bandpowers + τ prior + BAO** | **CMB only** |
| spectra | CAMB `lensed_scalar` | its own unlensed, through 60's lensing operator |
| amplitude | ONE amplitude across TT/TE/EE, profiled analytically, `A = (mᵀFd)/(mᵀFm)`; the same `A` also scales the lensing bandpowers | marginalised, `P = F − F m mᵀF/(mᵀFm)` |
| τ | **HELD** at the evaluation point (the order names five parameters, τ is not one) | held |
| Σ derivative | **forward (right)** second difference; the other four central | right |
| bins | 613 and 555 (`ℓ ≥ 100 & ℓ ≤ 1996`, 185 per block) | 555 |
| normalisation | `F = ½ ∂²χ²/∂θᵢ∂θⱼ` | same |

**So mine DIFFERS from 60's definition, in the χ² terms.** The amplitude axis does *not* differ:
profiling at the analytic best fit is 60's marginalisation up to the `mᵀFm` log-det, which neither
side carries. Therefore ⑳① requires a recomputation, and the comparison 69 drew between
`0.0204 eV` and `0.0546 eV` was **not like for like**: mine had BAO, the lensing bandpowers and the
τ prior in it and 60's had none of them.

**REGISTERED ⑳①:** recomputing on 60's definition (CMB only, 555, right derivative, amplitude
profiled, τ held) gives

- `σ_marg(Σ) > 0.0204 eV` — strictly looser, because three information terms are removed and none
  is added. *If it comes out tighter or equal, this registration is refuted and the recomputation
  is wrong, not the physics.*
- central expectation `≈ 0.045 eV`, registered band **`[0.022, 0.12] eV`**.
- `R = σ_marg / σ_cond(ω_b, n_s fixed) ≥ 1` by construction; registered band **`[1.0, 3.0]`**.

⌗ If `σ_marg(Σ)` CMB-only lands near 60's `0.0546`, then **the factor of two to three in 69's
"where the gap now sits" is mostly the BAO and lensing terms in my objective and not the
instrument's deficit at all.** That is the outcome I think most likely, and registering it is the
point: it would move the question from "the instrument loses information" to "the two objectives
were never the same objective".

## ⑳② The split: which part of the Σ response carries the information

σ(Σ) with all four other parameters fixed, CMB only, 555 bins, right derivative, amplitude
profiled. The split is made **exactly**, not by re-scoring a difference spectrum: writing
`∂D^lensed/∂Σ = ∂D^unlensed/∂Σ + ∂(D^lensed − D^unlensed)/∂Σ` and letting `P` be the bin weight
with the amplitude direction projected out,

`F_ΣΣ = F_uu + 2 F_ul + F_ll`

with `F_uu` the unlensed response's own information, `F_ll` the lensing part's own, and `F_ul` the
cross term. All three are reported; the identity is a refusing control.

**REGISTERED ⑳②: the LENSING part dominates — `F_ll > F_uu`, and `F_ll / F_ΣΣ ≥ 0.6`.**

**The reason, stated so that it predicts the claim and not its opposite** (the ⑲③ miss was a
registered mechanism that argued for the other sign): `score` builds CAMB with
`omch2 = Ω_m h² − ω_b − ω_ν`. Raising Σ therefore **trades CDM for neutrinos at fixed total
`ω_m`**, with `H0`, `Ω_m`, `ω_b`, `n_s` and `τ` all held. The background expansion, the sound
horizon and `θ_*` are then unchanged to `O(ω_ν/ω_m)`, so the unlensed acoustic peaks barely move;
what Σ does change is free-streaming suppression of small-scale growth, and below `ℓ = 1996` that
reaches the spectra almost only by lensing the peaks. A parameterisation that held `ω_c` instead
of `ω_m` would put a background shift into the unlensed part and this prediction would not follow
— the claim is about THIS parameterisation.

Also registered: `2 F_ul` may be **negative** (the two responses need not agree in sign), and
`|2 F_ul| < F_ll`. And `σ_cond(Σ)` CMB-only on 555 in **`[0.005, 0.05] eV`**.

## ⑳③ The control on 60's operator

At `Σ = 0.06` and `0.30 eV`, CAMB's lensed/unlensed TT ratio over the 555 mask's TT bins, (a) at the
reference cosmology, and (b) with `H0` and `Ω_m` moved 1σ along 60's degenerate direction. Taken
from 60's own banked `fisher` matrix (`r7904`), the major axis of its `(H0, Ω_m)` 2×2 covariance
gives

`ΔH0 = −0.3816`, `ΔΩ_m = +2.80e-05`, and `ρ(H0, Ω_m) = −0.9115`, matching the order's −0.91.

⌗ That move barely touches `Ω_m` (`+0.0098 %`) and is almost all `H0` (`−0.56 %`), so it moves
**`ω_m` by −1.1 %**. The control is therefore not vacuous, and the channel it opens is an `ω_m`
channel — which is exactly the quantity 69 says the operator holds fixed.

**REGISTERED ⑳③:** with `r = RMS_bins(Δ ratio | degenerate move) / RMS_bins(Δ ratio | Σ: 0.06→0.30)`,

- `r > 0.03` — the move is **not** negligible, because a 1.1 % change in `ω_m` changes the lensing
  potential's amplitude at the percent level while Σ over this range suppresses it by a few per cent;
- `r < 1` — the Σ response is still the larger of the two;
- registered band **`r ∈ [0.05, 0.8]`**, central expectation `≈ 0.3`.

If `r` lands above `0.3`, an operator formed at the reference cosmology with `ω_m` held is missing a
channel of the same order as the one it carries, and that is a defect of the operator and not of
either side's bookkeeping.

## Refusing controls (the computation must fail, visibly, if any of these breaks)

1. **Pipeline identity.** Re-deriving the TOTAL-χ² Fisher through the same code path must reproduce
   `r7903`'s banked `σ(Σ) = 0.0190 eV` (613) and `0.0204 eV` (555) exactly, to the banked digits.
   If it does not, the recomputation is not on my pipeline and nothing else below is comparable.
2. **The split is exact.** `|F_uu + 2F_ul + F_ll − F_ΣΣ| / |F_ΣΣ| < 1e-10`.
3. **Same CAMB run.** The lensed and unlensed spectra at a point must come from ONE `camb.get_results`
   call, so the ratio is exact and not two runs' difference.
4. **The mask.** 555 bins, 185 from each of TT/TE/EE, re-derived from the live arrays.
5. **Positive definiteness** of the CMB-only 5×5 block, reported with its condition number.
6. **No edits** to `profile_likeforlike.py` or `score_ttteee.py`. The CMB-only objective is reached
   by reading `score`'s returned `det['chi2_cmb']`, not by changing either module.

## What is NOT claimed

- Nothing about whether 60's block is right. ⌗ One observation is reported rather than adjudicated:
  60's banked `fisher` gives physical `σ(ω_b) = 1.1e-07` and `σ(Ω_m) = 3.1e-05`, respectively about
  three and two orders of magnitude tighter than Planck's own, while `σ(H0) = 0.38` is ordinary.
  That is theirs to rule on; it does not enter ⑳③, where the move is dominated by `H0`, and it does
  not enter ⑳① or ⑳②, which run on my pipeline with 60's *definition*.
- No claim that the reference and the instrument *should* agree once the objectives match.
- No limit, and no revision to `193.548`.
