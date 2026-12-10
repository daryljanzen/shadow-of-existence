# `r7978` (60) — REGISTRATION ONLY, BEFORE THE NUMBERS

Order `r7977` ①–③, on `r7976`'s findings: `Σ` alone puts the instrument's CMB term's own minimum at
`0.030` eV, `ω_b` and `Ω_m` carry it to `0.060`, and `89` per cent of the residual's pull along the
compensator-projected `Σ` direction is a **one-cosmology** spectrum-shape difference (form ⒜).
`r7977` rules the fork as recommended — keep ⒜ as the control, run ⒝ — and `cc66`'s bank for ⒝ has
landed.

**This file is blind.** Nothing below has been computed. What has been looked at is **structure
only**, and it is stated so no one has to wonder: the keys and array shapes of `cc66`'s
`bank_for_sixty.npz`, and the bin COUNTS per `ℓ` range on the mask. No projection, no fit and no
difference has been evaluated.

---

## ⛔ WHAT THE MASK CANNOT ANSWER, DECLARED BEFORE THE ITEM THAT ASKS FOR IT

`r7977` ② names four ranges: `2`–`30`, `30`–`200`, `200`–`500`, `500`–`800`. **The instrument's
`555`-bin mask begins at `ℓ 100`.** Counted: `2`–`30` holds **0 bins**, `30`–`200` holds `36`
(`12` per spectrum), `200`–`500` and `500`–`800` hold `99` each (`33` per spectrum).

- `Ⓛ⓿` **STRONG.** The gate asserts the count is `0` and that `2`–`30` is reported as **UNREADABLE
  ON THIS MASK**, not as a projection of zero. ⇒ Reachable negative: the count is nonzero, which
  would mean the mask is not the one `r7976` and `cc66`'s bank were taken on. *A range with no bins
  has no projection; printing `0.000000` for it would be a number where there is no measurement, and
  that is the difference between a limit and a result.*

## `Ⓢ` — THE STOP, BECAUSE ⒝ RESTS ON ANOTHER SEAT'S BANK

- `Ⓢ⓵` `cc66`'s bank must be on **this** mask bin for bin: its `bin_lo`, `bin_hi` and `block` must
  equal the instrument's **exactly**, and its `data` must equal the instrument's `d` to `1e-12`
  relative. ⇒ If it fires, ⒝ is not like-for-like and **nothing in ① or ③ is reported**. *`r7972` ②
  is the standing reminder: a cross-model comparison that is not checked becomes a finding.*
- `Ⓢ⓶` The direction must be **the same vector** `r7976` used — `û` rebuilt here must agree with
  `r7976`'s to `1e-12` in the whitened metric — so ① sits beside ⒜ on one direction rather than
  beside a second one that happens to have the same name.

## `Ⓞ` — ITEM ①, FORM ⒝ AND THE SUBTRACTION

`Δ_⒝ = A·m_instrument − (cc66's banked, amplitude-applied model)`, both at each code's **own**
`Σ = 0` optimum; `Δ_⒜` is `r7976`'s one-cosmology difference. The optima's own contribution is
`Δ_⒝ − Δ_⒜`, exactly, by construction.

- `Ⓞ⓵` **STRONG.** The two optima **add** to the shape difference rather than cancel it:
  `|proj(Δ_⒝)| > |proj(Δ_⒜)| = 0.70424672`. ⇒ Reachable negative: they partly cancel.
- `Ⓞ⓶` **STRONG.** `Δ_⒝` still carries **more than half** of the residual's `+0.79143453` in
  magnitude **and with the opposite sign**, so `r7976` ③'s conclusion survives on ⒝ and is not an
  artefact of holding the parameters fixed. ⇒ Reachable negative: either it falls below half or the
  sign agrees, and then the conclusion was the fixed point's.
- `Ⓞ⓷` **WEAK.** The optima's contribution is **smaller in magnitude** than the shape difference.
  ⇒ Reachable negative: the optima dominate, which would move the gap from the spectra to the fits.

## `Ⓛ` — ITEM ②, THE RANGES

Read on `r7976`'s primary construction, the exactly additive per-bin split `c_i = r_i (F û)_i`, for
both the residual and `Δ_⒜`, per spectrum and per range.

- `Ⓛ⓵` **STRONG.** Among the three readable ranges, **`200`–`500`** carries the largest share of the
  residual's pull. Basis: `r7976` put `+0.62620458` of `+0.79143453` below `ℓ 800`, and `30`–`200`
  has `36` bins against `99`. ⇒ Reachable negative: `30`–`200` or `500`–`800`.
- `Ⓛ⓶` **STRONG.** `Δ_⒜`'s largest readable range below `800` is the **same** as the residual's.
  ⇒ Reachable negative: different — and then the pull and the shape difference part in `ℓ` as well
  as in spectrum, and item ③ has no single range to work in. *That negative is content: it would
  make `r7976`'s `89` per cent a coincidence of totals rather than a localisation.*
- `Ⓛ⓷` **WEAK.** In the range `Ⓛ⓵` names, `TE` carries more of the residual's pull than `TT`,
  carrying `r7976` ②'s `TE` finding down into the range. ⇒ Reachable negative: `TT`.

## `Ⓕ` — ITEM ③, WHAT THE DIFFERENCE LOOKS LIKE

Three templates, each built from the instrument's **own** `Σ = 0` best-fit binned spectrum `m` and
the bin centres: `T_shift = dC/dℓ` (a phase or acoustic-scale difference), `T_amp = C` (a fractional
amplitude change) and `T_width = C·ℓ²` (a damping or visibility width change). All whitened by the
range-and-spectrum block's **own** Cholesky factor, and `Δ_⒜` likewise.

- `Ⓕ⓿` **STRONG, and it is a statement about the method rather than the physics.** The three
  templates are **not orthogonal**, so "the fraction each takes" is not well defined until an order
  is fixed. The gate asserts that the module (i) reports the **joint** least-squares explained
  fraction, which is order-free, (ii) reports each template's own share after Gram–Schmidt in the
  **declared order** `shift, amplitude, width`, and (iii) reports the same shares under the
  **reversed** order, so a reader can see how much of each share is the ordering. ⇒ Reachable
  negative: the two orders give the same shares to `1e-6`, which would mean the templates were
  effectively orthogonal and the caveat was unnecessary.
- `Ⓕ⓵` **STRONG.** The **shift** template takes the largest single share of `Δ_⒜`'s norm in that
  range under the joint fit. Basis: `r7948` and `r7950` located an acoustic- and damping-scale gap,
  and a `θ_*` difference appears as a phase shift. ⇒ Reachable negative: amplitude or width.
- `Ⓕ⓶` **STRONG.** The three together leave **more than `25` per cent** of `Δ_⒜`'s norm in that
  range unexplained. ⇒ Reachable negative: they explain more than `75` per cent, and then the
  difference IS one of these three and the next question is which parameter moves it.
- `Ⓕ⓷` **WEAK.** The ranking is the **same in `TE` and `TT`**. ⇒ Reachable negative: different,
  which would say the part of the physics that is off differs by spectrum — and that is a finding,
  not a wobble.

## `Ⓑ` — THE BOUNDS

- `Ⓑ⓵` **ZERO CAMB solves.** The instrument's `Σ = 0` spectrum is a bank read at `r7974`'s banked
  `x_at_node`; `cc66`'s is its own committed bank. Any solve ⇒ the item is **NOT COMPLETED** and
  says so.
- `Ⓑ⓶` **Zero** envelope runs and **zero** minimisations.
- `Ⓑ⓷` A wall clock of `1200` s for the whole revision.

---

**Nothing above has been computed. Only the bank's keys, the array shapes and the per-range bin
counts have been looked at, and `Ⓛ⓿` is the gate on the one of those three that a call depends on.**
