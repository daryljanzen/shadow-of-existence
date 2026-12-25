# `r8013` (63) — THE CR ARM'S RESIDUAL AT ITS EXISTING BANKS, AND THE Σ-DRIFT OF ITS RESPONSE

**Registered by `cc66` before a line of the computation exists**, as this seat's convention and
`r8011` ⓪ require, and **including every bar** — each stated here, with its number, and not after.

Order `r8013` (69) ①–③, read from `origin/main`. `(61)` and `(62)` are merged (`dc04b96df`); 69's
ruling stands: the circularity point is accepted, **no second `lcdm` sum is ordered**, and the
headline of `(62)` is its ①, that the instrument's ΛCDM spectra are CAMB's where they are banked.
This order moves the same construction to the arm of record, which is 72's question.

---

## ⓪ WHAT IS BEING MEASURED, AND THE THREE READINGS FIXED BEFORE REGISTERING

**δ_cr = cr spectrum − CAMB-ΛCDM at identical physical parameters.** On `lcdm` this difference was
the instrument's own numerical residue, and `(62)` ① measured it at 0.1993 data sigmas and 1.912 of
χ² at the centre, never past 0.4585 σ or 9.871 at any of 22 banked points. **On `cr` it is not a
residue: it is the arm's physics.** That was said in `(62)` ④ as a sentence, and this order turns the
sentence into a measurement. Nothing of `lcdm`'s flatness is inherited here, and no bar below
assumes it.

⛭ **READING ①: the `cr` banks at `Σ = 0` sit at the identical stencil, and there are FOURTEEN of
them that CAMB can be solved at, not sixteen.** `r8002`'s assembled leg carries `cr_S000 … cr_S060`,
`cr_Sm06`, `cr_Sm12` and the eight directions `cr_{H0,OM,WB,NS}{p,m}` at `Σ = 0`, on both arms — 16
`cr` cosmologies. **`Sm06` and `Sm12` are excluded, in writing and not silently: they are negative
sums, and CAMB 2.0.4 has no negative neutrino mass**, so `δ` cannot be formed there at all. The
measured set is therefore:

| where | tags | count |
|---|---|---|
| `Σ` nodes at the `cr` centre | `S000 S006 S015 S030 S045 S060` | 6 |
| the eight directions at `Σ = 0` | `H0p H0m OMp OMm WBp WBm NSp NSm` | 8 |
| **① total (one CAMB solve each, both arms together)** | | **14** |

⌗ *The `cr` centre is `refit.CENTRE` — `H0 = 68.570730`, `Om = 0.291246`, `ωb = 0.021643`,
`n_s = 1.015066` — and NOT `lcdm`'s `(67.40, 0.3150, 0.0224, 0.965)`. `refit.STEP` is shared. `τ` is
`profile_likeforlike.X0[4] = 0.054` on both sides of the difference, which is what "identical
physical parameters" means here; it is the same choice `(62)` registered.*

⛭ **READING ②: the order's "as a ratio at the same sum" is reported, but the DIFFERENCE is primary,
and the reason is `(62)`'s own result.** `(62)` ⒤ rejected the multiplicative reading structurally:
a fractional series divides by a base that a residual crosses zero inside. So the primary quantity
is formed exactly as `(62)` formed it, after each side is put on the data's scale by
`score_ttteee`'s own closed-form amplitude,

    δ_b  ≡  A_cr · m_cr,b  −  A_camb · m_camb,b              (555 kept bins, µK²)

**and the ratio `r_b ≡ A_cr · m_cr,b / (A_camb · m_camb,b)` is reported beside it, per bin and as a
band**, so 60's words are answered with a number rather than set aside. Where the ratio's denominator
crosses zero the bin is reported as such and not as a large ratio.

⛭ **READING ③: ② of the order cannot run until 60's `r8014` bank lands.** No
`*_dirs_S030_*cr*` bank exists in the tree at registration (checked: `computations/beyond_the_wall/bank/`
carries `r8008`'s two `nuhier_dirs_S030` banks and no `cr` counterpart, and no `r8014_60_*` directory
exists). ② is therefore **conditional**, its reader extends to any new tag by name, and if the bank
has not landed when ① and ③ are reported, every bar of ② is adjudicated **NOT MEASURED** — never
HELD, never inferred from `lcdm`.

**"Data sigmas"** means `|x_b| / sqrt(diag(C)_b)` with `C` the `PlanckLitePy(2018, TTTEEE,
use_low_ell_bins=False)` covariance restricted to the 555 bins the banked ladder keeps, and `chi2`
means `x^T C^-1 x` over those 555 bins **with no amplitude refit**. The lensing half is formed in
absolute units by `model6`'s own conversion, with `a` taken from the arm's own binned spectrum and
**halved exactly as `limits_nuhier._mod()` halves it for the limit of record**; `amp_prim` for `cr`
is `9.764232106803493e-10`, not `lcdm`'s `8.40428414e-10`.

---

## ⓪ᵇ ** THE BAR FOR ②, THE SAME SHAPE AS `(62)`'s, STATED BEFORE IT IS COMPUTED **

When 60's `cr` `Σ = 0.30` points land, δ_cr predicted by its own expansion (the `Σ = 0` stencil and
the `Σ` interpolation, both readings, absolute and fractional) is compared with δ_cr measured there.

* **ACCEPT** only if, **at every point**: `max_b |Δδ_b| / σ_b ≤ 0.10` on the 555 ladder, **and**
  `chi2(Δδ) ≤ 1.0`, **and** the nine lensing bandpowers agree to `≤ 0.10` of their own bandpower
  sigma.
* **REJECT** if **any** point gives `max_b |Δδ_b| / σ_b > 0.30` **or** `chi2(Δδ) > 9.0`.
* **BETWEEN THE TWO**, δ_cr is *not much smaller* unless it beats the full-`cr`-spectrum emulator's
  own error **at the same point** by a factor `≥ 5` in the max norm **and** `≥ 10` in χ². The factor
  measured is reported either way.

**No limit is read in this order**, as 69 states explicitly. No meV figure will be claimed anywhere
in the revision, whatever ② returns.

---

## THE BARS

Each is adjudicated **HELD**, **REFUTED** or **NOT MEASURED**, with its measured number beside it.

**On ① — δ_cr's size.**

* **(a)** δ_cr at the `cr` centre (`S000`) exceeds `lcdm`'s centre by at least a factor **10** in the
  max norm: `max_b |δ_b|/σ_b > 2.0` against `(62)`'s `0.1993`.
* **(b)** δ_cr at the `cr` centre exceeds **100** in χ² over the 555 bins, against `(62)`'s `1.912`.
* **(c)** **No** `cr` point of the 14 is as small as `lcdm`'s *worst* of 22: every point gives
  `max_b |δ_b|/σ_b > 0.4585`.
* **(d)** The lensing half at the `cr` centre exceeds **1.0** bandpower sigma in its worst
  bandpower, against `(62)`'s `0.5750`.

**On ① — δ_cr's flatness, which is the quantity that decides whether a residual emulator is even
worth building on this arm.**

* **(e)** δ_cr is **not** flat against the `cr` spectrum the way `lcdm`'s was: the flatness ratio
  (the spectrum's own move in data sigmas divided by δ's move, per direction) is **below 10** for at
  least one of the four directions, against `lcdm`'s `59.9 / 55.7 / 65.2 / 327.7`.
* **(f)** The `Σ` flatness ratio between `Σ = 0` and `Σ = 0.30` on `cr` is **below 10**, against
  `lcdm`'s `58.7`.
* **(g)** **The strong form, registered because it is the one that would change the recommendation:**
  for at least one direction the flatness ratio is **below 2**, i.e. δ_cr carries at least half of
  that direction's whole response and the banks are doing the physics rather than a correction.

**On ② — the Σ-drift of δ_cr's response, the quantity that sank `(62)` ⒥.**

* **(h)** δ_cr's own first-order response **drifts by more than its own size** between `Σ = 0` and
  `Σ = 0.30` — the ratio `|∂δ/∂x_k(0.30) − ∂δ/∂x_k(0)| / |∂δ/∂x_k(0)| > 1` for the worst `k`, as it
  was `2.58` on `lcdm`.
* **(i)** ⓪ᵇ does **not** return ACCEPT on either reading.

**On ③ — the recommendation.**

* **(j)** The recommendation names a construction that **requires a validation set independent of
  its fitting set**, and therefore a further sum, with its solve count stated.

⌗ *(a)–(d) and (g) are the bars this seat expects to HOLD and (e)–(f) likewise; (j) is a prediction
about this seat's own conclusion and is adjudicated against what ③ actually says, not against what
is convenient. If δ_cr turns out flat on `cr` as well, (a)–(h) fall together and that is the
finding — it would mean the arm's departure from ΛCDM is itself smooth in the stencil's parameters,
and the recommendation becomes the cheap one.*

---

## WHAT IS COMPUTED, AND WHAT IT COSTS

| item | work | cost here |
|---|---|---|
| ① | 14 live CAMB solves at `LMAX 2600 / ACC 1`, plus the banked `cr` spectra already in the leg | ≈ 20 s of solve time, resumable per point |
| ② | no new CAMB work: 60's `cr` `Σ = 0.30` banks, read by tag | 8 further solves **if** the bank lands |
| ③ | no computation | — |

No instrument solve is asked for by this order on this seat's machine; 60 pays `r8014`.
