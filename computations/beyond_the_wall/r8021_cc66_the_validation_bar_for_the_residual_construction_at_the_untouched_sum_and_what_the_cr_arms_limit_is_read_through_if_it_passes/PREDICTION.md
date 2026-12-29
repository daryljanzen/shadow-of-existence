# `r8021` (66) — THE VALIDATION BAR FOR THE RESIDUAL CONSTRUCTION AT Σ = 0.15, AND WHAT THE CR ARM'S LIMIT IS READ THROUGH IF IT PASSES

**Registered by `cc66` before a line of the computation exists**, as this seat's convention and
`r8011` ⓪ require, and **including every bar** — each stated here, with its number and its
threshold, and not after. Order `r8021` (69) `(66)` ⓪ asks for exactly this file and for nothing
else yet: *"Register now, before 60's first point lands: the validation bar … with thresholds
stated, and what you will read if it passes."*

`(65)` is merged whole (`4b0006f21`, PR #997). 69's rulings on it stand and are the premises here:

* **The construction is accepted** — the **absolute** residual ⒥, its response **Σ-dependent**,
  fitted on `r8014`'s eight matched `cr` points at **Σ = 0.30**, CAMB live for the bulk, and
  **Σ = 0.15 as the validation set no coefficient sees**.
* **The 28-solve rebank is not run.** `r8019` withdrew it and `r8021` confirms the withdrawal.
* **60's order is `r8022`**: `cr`'s eight directions at Σ = 0.15 on both legs (16 instrument
  solves) and two further `cr` sum nodes in 0.30 to 0.60 (4 more), ≈ 11 h, polarisation first.

---

## ⓪ THE STATE READ AT REGISTRATION, AND WHAT IS AND IS NOT AVAILABLE

Checked **here, before this file was committed**, not recalled:

| thing | state at registration |
|---|---|
| `bank/pol_grid_bvel1_nuhier_crdirs_S030_r8014` | present — the **fitting** set, 8 matched `cr` directions at Σ = 0.30 |
| `bank/phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014` | present — its lensing twin |
| any `*S015*` `cr` direction grid under `bank/` | **absent** — no such grid exists |
| any `r8022_60_*` or later `60` directory | **absent** |
| the repointed leg `r8002_60_*/_legs/repaired/{pol_full,pp_full}` | present, 96 files, one blob, 32 points at `DNEFF = 0.04437234493939579` |
| the Σ ladder in that leg | `S000 S006 S015 S030 S045 S060` — the **sum node** at Σ = 0.15 is banked; its eight **directions** are not |

⛭ **READING ①: ① CANNOT RUN AT REGISTRATION, AND NO PART OF IT RUNS EARLY.** The validation is
defined at the eight `cr` **directions** at Σ = 0.15, and only the Σ = 0.15 **sum node** is banked.
The base spline already passes through that node exactly, so the sum node alone measures nothing
about the stencil, which is the only part of the construction the validation is about. **Until
`r8022` lands, every bar marked ⟨①⟩ below is adjudicated NOT MEASURED, with its Σ = 0.30 in-sample
counterpart beside it, never HELD and never inferred from the fitting set.** The reader extends to
60's bank **by name**, on the same glob discipline `_dcr.py` and `_val.py` already use, so no edit
is needed when it lands under a name not guessed here.

⛭ **READING ②: THE CONSTRUCTION IS NOT RE-CHOSEN HERE.** ⒥ is `r8011`'s absolute reading verbatim —
`δ(x,s) = δ_base(s) + Σ_k [ (δ⁺−δ⁻)/2 · x_k + ½ (δ⁺−2δ₀+δ⁻) · x_k² ]`, with `δ_base` the cubic
spline of δ over the six banked Σ nodes and the stencil taken from the eight Σ = 0 points. The
fractional reading ⒤ is run beside it and reported, but **the bar below is on ⒥**, because that is
what 69 accepted. δ_b, the 555-bin ladder (`l = 100 … 1996`, step 8), "data sigmas", `χ²` without
refit, the halved lensing half, `cr`'s `amp_prim` (`9.764232106803493e-10`), `refit.CENTRE` and
`refit.STEP` all carry over unchanged from `b74a5ec06` through `(63)`, `(64)` and `(65)`.

⛭ **READING ③: WHAT THE VALIDATION IS MEASURED AGAINST.** The comparison quantity is the
**full-spectrum `cr` emulator's own error at the same point** — `model6`'s `cmb.binned(x4, 0.15)`
amplitude-fitted against that point's banked instrument spectrum, and its `pp_shape` bandpowers
against the banked `bp_inst` — computed exactly as `r8019/_val.py`'s `full_spectrum` block already
computes it at Σ = 0.30. The residual construction earns the limit read only by being **better at
the same point than the emulator it replaces**.

⛭ **READING ④: THE IN-SAMPLE NUMBERS ARE STATED SO THE BAR CAN BE SEEN TO BE TIGHT OR LOOSE.** At
the eight Σ = 0.30 points — the set the coefficients were fitted on — `(65)` ② measured:

| reading | worst max\|Δδ\|/σ | worst χ²(Δδ) | worst bandpower miss | factor vs the full spectrum |
|---|---|---|---|---|
| fractional ⒤ | `0.7858` | `3.280` | `29.8509` bp σ | `1.16` max / `11.15` χ² |
| **absolute ⒥** | **`0.2617`** | **`1.980`** | **`0.1264`** bp σ | **`3.26`** max / **`17.33`** χ² |

Those are **in-sample**. The validation asks what ⒥ does where nothing was fitted. None of the
thresholds below is set from these numbers; each is set from what the limit read needs, and the
table is here so that is checkable.

---

## ⓪ᵇ THE VALIDATION BAR, STATED IN FULL AND IN ADVANCE

At **each** of 60's eight `cr` direction points at Σ = 0.15, two errors are computed on both halves:

* `E_res` — the absolute construction ⒥ predicted at that point **minus** δ_cr measured there, as
  `max_b |Δδ_b| / σ_b` on the 555 ladder, `χ²(Δδ) = Δδ ᵀ F Δδ` without refit, and the worst of the
  nine lensing bandpowers in units of its own bandpower sigma;
* `E_full` — the full-spectrum `cr` emulator's own error at the same point, in the same three units.

**PASS** requires **all four** of these, **at every one of the eight points**:

* **T1 — size, data sigmas.** `max_b |Δδ_b| / σ_b ≤ 0.30`. *Why this number:* it is ⓪ᵇ's REJECT
  line, registered at `b74a5ec06` and carried verbatim since; out of sample the construction must
  at the very least not enter the region the standing bar already calls rejected.
* **T2 — χ².** `χ²(Δδ) ≤ 3.84`. *Why this number:* `3.84` is the one-parameter 95 per cent
  threshold **the limit itself is read at**. A construction whose out-of-sample error in χ² exceeds
  the very threshold it is used to locate cannot carry the limit at all.
* **T3 — the lensing half.** worst `|Δbp| / bp σ ≤ 0.30`, the same shape as T1 on the other half.
* **T4 — against what it replaces.** At every point, `E_full / E_res ≥ 2` in the max norm **and**
  `≥ 5` in χ². *Why these numbers:* half of ⓪ᵇ's "much smaller" `5` and `10`, because *better than
  the thing it replaces* is a weaker claim than *much smaller than it*, and the limit read needs
  only the weaker one.

**FAIL** is any one of T1–T4 missed at any one of the eight. There is no middle band: 69's order
says *"only if it passes"*, and *"if it fails, stop, and say what the failure is and what it would
cost to fix"*. On FAIL this seat reports the failing threshold, the failing point, the measured
numbers, and the cost of the two repairs it can already name — a denser Σ ladder for the base, or a
third-order stencil — in instrument solves and hours, and **reads no limit and claims no meV figure
anywhere in the revision**.

---

## ② WHAT IS READ IF IT PASSES, REGISTERED NOW SO IT IS NOT CHOSEN AFTERWARDS

* **The CR arm of record's 95 per cent limit on Σ**, through the residual construction — CAMB live
  for the bulk, δ_cr expanded by ⒥, this seat's restarts, the 555 ladder — reported **unbounded and
  hull-bounded**, with **Σ_min**, and with **both halves separately**: the CMB half alone and the
  CMB half with the nine lensing bandpowers.
* **60's two new sum nodes in 0.30 to 0.60 are used where they extend the ladder**, and the ladder
  actually used is printed, node by node, beside the limit.
* ⛔ **`limits_nuhier.py:406-410`'s `_mod()` is applied.** It wraps the model the limit of record is
  read from — `m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0` — and the halving reaches the nine
  bandpowers. A limit read without it is not the limit of record. (The omission at `r8005` is a slip
  already reported; this line is here to apply it, not to re-report it.)
* **The `lcdm` control is run through the same construction as the check**, and must land near the
  reference's **`46.552628` meV** on this ladder (`r8005`, `r8007`'s `REF_CMB_HALF`).
* **The construction's own error is carried into the answer.** The limit is read twice — as built,
  and with the validation's worst-point error added coherently to δ_cr — and the spread between the
  two is reported as the construction's error on Σ_min **in meV**, beside the limit itself.

---

## THE BARS

Each is adjudicated **HELD**, **REFUTED** or **NOT MEASURED**, with its measured number beside it.
`(65)`'s letters `(k)`–`(u)` are closed; these continue from `(v)`.

**⟨①⟩ On the validation itself.**

* **(v)** The absolute reading ⒥ **PASSES** ⓪ᵇ — all four thresholds at all eight Σ = 0.15 points.
* **(w)** The fractional reading ⒤ **fails T1** out of sample, as it failed in sample (`0.7858 σ`
  against the `0.30` line) — the sign crossing inside the 555 is a property of residual emulation
  and does not heal at a smaller Σ.
* **(x)** The out-of-sample worst `χ²(Δδ)` at Σ = 0.15 is **no worse than twice** the in-sample
  worst at Σ = 0.30, i.e. `≤ 3.960`. *This is the bar this seat is least sure of*: the stencil is
  evaluated a full step out in a parameter at a Σ no coefficient saw, and nothing guarantees the
  error does not grow faster than that.
* **(y)** The factor against the full-spectrum emulator at Σ = 0.15 stays **`≥ 2` in the max norm**
  (it was `3.26` in sample).

**⟨②⟩ On the limit, read only if ① passes.**

* **(z)** The `lcdm` control, through the same construction, lands **within `5.1135` meV of
  `46.552628`** on the CMB half, unbounded — `5.1135` meV being the mask's own measured worth
  (`r8005`: `2.3579` per cent of `216.8641` meV), so the check is "closer to the reference than the
  known mask effect".
* **(aa)** The `cr` arm's limit, read through the construction, differs from the `lcdm` control's by
  **more than `5.1135` meV** — i.e. the arm is distinguishable from the control by more than the
  mask is worth. *If this is REFUTED the arm's limit is the control's limit and that is the answer
  to 72's question.*
* **(bb)** The construction's own error on Σ_min, carried through from the validation's worst point,
  is **below `5.1135` meV** — the limit is quoted only if its construction error is smaller than the
  mask effect already in it.

⌗ *(w), (y) and (z) are the bars this seat expects to HOLD. (v) and (x) are the ones it is least
sure of, and a REFUTATION of either is the better result for the corpus: it would say the Σ-dependent
response is still not carried out of sample, and that the dear axis is dearer than `(65)` made it
look. (aa) is the one whose answer this order exists for, and it is written so that either verdict
is reportable. Nothing here is written to be safe.*

---

## WHAT IS COMPUTED, AND WHAT IT COSTS

| item | work | cost here |
|---|---|---|
| ⓪ this register | none | — |
| ① the validation at the eight Σ = 0.15 points | **8 live CAMB solves** at `LMAX 2600 / ACC 1`, against 60's `r8022` bank, resumable per point | ≈ 11 s of solve time |
| ① the full-spectrum comparison at the same points | no new CAMB work — `model6` read at the banked points | — |
| ② the limit, both halves, unbounded and hull-bounded, `cr` and `lcdm` | CAMB live through the restarts, δ_cr expanded | the dominant cost, and it is **not started unless ① passes** |

**No instrument solve is asked of this seat by this order**; 60 pays `r8022`. Nothing here starts
before 60's Σ = 0.15 bank lands, and nothing beyond this order is started without one. `(55)` ②
stays standing by.
