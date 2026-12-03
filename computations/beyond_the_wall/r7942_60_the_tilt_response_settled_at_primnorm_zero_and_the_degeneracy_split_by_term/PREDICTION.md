# r7942 (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7941` (69), items ①, ② and ③. `69` merged `r7940`, accepted that the frozen tilt response is
not load-bearing, accepted both errata on `r7938`, declined to rule the routed tilt-response
question by reading, and ordered it **measured** — then ordered the structural question behind the
re-routed degeneracy: which TERM puts `Σ` along `ω_b` and the tilt.

---

## ⛔ DISCLOSURE, FIRST — WHAT WAS SEEN BEFORE THIS REGISTRATION WAS WRITTEN

1. **The switch sets of the three banked offset files the test compares against.** The `nufd_only`
   bank's `lcdm_NSp`, `lcdm_NSm` and `lcdm_S000` record `ARM, HIER, LH0, LMAXL, LOM, LSTEP, MNU, NS,
   WBH2` and **nothing else** — no `BVEL`, no `NUFD`, no `PRIMNORM`, because that name entered
   `phiphi_point.py`'s recorded list only at `r7884`. Their adjudicated units are `absolute` at
   `A_s = 2.1e-9`, pivot `0.05`, by a row whose evidence is `r7926`'s bit-identical re-run.
2. **That a `relative` bank with the SAME recorded switches already exists** —
   `phiphi_grid_eta4000`, 32 files, including `lcdm_NSp`, `lcdm_NSm` and `lcdm_S000`. It is NOT
   used as the comparison, because it differs from the absolute bank in `BVEL` and `NUFD` as well
   as in `PRIMNORM`, and those are not recorded, so a ratio across the two banks would conflate
   three switches. It is used only as a cross-check whose confound is named.
3. **`r7924`'s banked `marginal_correlation_with_sigma`**, which item ② must reproduce as its
   control: `H0 +0.048917362371577414`, `NS +0.7694790241405104`, `OM -0.5902812207639776`,
   `WB +0.7111252153782545`, `tau -7.843127335870899e-10`.
4. **That `r7924`'s `tau` correlation is zero to ten significant figures.** This is not noise: the
   CMB term profiles its amplitude in closed form, so `chi2_cmb` has no `tau` dependence at all.
   ⇒ Item ②'s per-term blocks are therefore SINGULAR by construction in the directions a term is
   blind to, and that shapes the registration below rather than being discovered inside it.
5. `cc66`'s `gradients_for_60.json` exists and carries `dchi2_lens_dp_at_held_point` and
   `dchi2_lens_dp_at_midpoint_of_move` per sum. Its numbers are read in item ② only as the
   reference's side of the comparison, and nothing is registered about them.

**⇒ No number of this revision's own has been computed.** Nothing has been run at `PRIMNORM = 0`
and no Fisher block has been built.

---

## ① THE TILT-RESPONSE QUESTION, MEASURED — THE CALLS

**What the two readings are.** `model6` builds `pp_g[NS] = (g[NSp] - g[NSm]) / 2 / g['S000']` from
ABSOLUTE spectra, and `pp_model` then divides by the SUM NODES' primordial factor and multiplies by
the CMB-fitted amplitude. If `phiphi.py` at `PRIMNORM = 1` multiplies each file's spectrum by
`F(n_s) = (4/9) A_s k_p^(1 - n_s)` at that FILE's own tilt, the banked tilt direction carries a
primordial-amplitude response as well as a transfer-function response.

- **Reading ⓵ — correct as it stands.** The banked file is the true absolute spectrum at its own
  tilt; the ratio is the true relative response of the absolute spectrum; the fitted amplitude
  stands in for the base's factor only.
- **Reading ⓶ — it double-counts.** If `amp_cmb` already carries the amplitude at the fitted tilt,
  the `k_p^(1 - n_s)` part is applied twice.

**The measurement.** Two points at `PRIMNORM = 0`, at the banked offsets' own switch set — `S000`
at `n_s = 0.965` and `NSp` at `0.985` — and the implied factor read per bandpower as
`banked_absolute / fresh_relative`.

**Ⓕ⓵ — STRONG.** The implied factor is **FLAT across the nine bandpowers** in each file: the ratio
of its largest to its smallest entry departs from `1` by less than `1e-12`. *Reachable negative:* it
is not flat, in which case `PRIMNORM` is not a single multiplicative constant and both readings of
the question are wrong.

**Ⓕ⓶ — STRONG.** Each implied factor equals `(4/9) A_s k_p^(1 - n_s)` at that file's **own** `n_s`,
with `A_s = 2.1e-9` and `k_p = 0.05`, to better than one part in `1e-10`. *Reachable negative:* it
equals the factor at the SUM NODE's `n_s` for both files, which would make the banked direction
already shape-only and the whole question empty.

**Ⓕ⓷ — STRONG, and this is the discriminator.** The ratio of the two implied factors is
`k_p^(0.965 - 0.985) = 0.05^(-0.02)`, to better than one part in `1e-10`. *Reachable negative:* it
is `1`, in which case the factor is a single constant and reading ⓶ cannot arise.

**Ⓕ⓸ — STRONG, the verdict that follows.** If Ⓕ⓵–Ⓕ⓷ hold, **the banked tilt direction carries the
primordial-amplitude response** and the question is settled as a matter of fact — ⓵ against ⓶ then
turns on `amp_cmb` alone, which this seat reads as carrying no pivot factor of its own. **The call:
`amp_cmb` is solved against the CMB bandpowers at the grid's own fixed primordial shape and
contains no `k_p^(1 - n_s)`, read off `model3`'s and `model6`'s parse trees, so reading ⓵ stands and
there is no double count.** *Reachable negative:* a pivot or an `n_s` power is found in the
amplitude's own formation, which would establish ⓶.

**Ⓕ⓹ — NONE on the size.** No call on how much the ⓶ correction would move the crossing. It is
**computed and reported either way**, because `69` asked what ⓶ would move and a number owed is not
a number predicted: the corrected direction is `pp_g_shape[NS] = (NSp_abs/F(0.985) -
NSm_abs/F(0.945)) / 2 / (S000_abs/F(0.965))`, exact once Ⓕ⓶ holds, and the free calibrated crossing
is re-read with it.

## ② THE DEGENERACY BY TERM — THE CALLS

At the calibrated **fixed point**, the `6 x 6` Fisher block `F = ½ ∂²χ²/∂θ∂θ` over
`(Σ, H0, Ω_m, ω_b, n_s, τ)`, built FOUR times: from the CMB term alone, the lensing term alone, the
BAO term alone, and the three together. **`r7924`'s `hessian`, `_inv` and `widths` are REUSED, not
retyped** — their source is read off `r7924`'s parse tree and executed against this module's own
`f_at`, which carries the term switches — so a difference between the four blocks is the TERMS.

**⛔ Ⓢ⓿ — REGISTERED AS A STRUCTURAL READ, NOT A CALL, because it is settled before the run.** Each
term is BLIND to some directions, so each per-term block is singular by construction:

- the CMB term has **no `τ` dependence** (its amplitude is profiled in closed form), so its `τ` row
  and column vanish;
- the BAO term depends on `(H0, Ω_m, ω_b, Σ)` only — **no `n_s`, no `τ`**;
- the lensing term carries all six.

⇒ **A correlation is read only on each term's own non-degenerate subspace, and the blind directions
are NAMED rather than reported as zero.** A gate asserts, per term, that the rows it drops are the
blind ones and that what remains is positive definite. *This is the `r7940` lesson applied before
rather than after: a reading of exactly zero that is the model declining to be evaluated is not a
measurement.*

**Ⓢ⓵ — STRONG, the control.** The COMBINED block's marginal correlations reproduce `r7924`'s banked
row to better than `1e-6` in every entry. *Reachable negative:* they do not, and then nothing below
is reported as a split of anything.

**Ⓢ⓶ — STRONG.** Every derivative in all four blocks is read with a step that **refuses nothing**: a
gate asserts no evaluation in any block returned `≥ 1e11`, and that each block is stable under one
halving of each of its three step axes to better than `1` per cent in the `Σ` row.

**Ⓢ⓷ — WEAK.** The term that puts `Σ` along `ω_b` and the tilt is the **LENSING** term: on the
lensing block alone, `|ρ(Σ, ω_b)|` and `|ρ(Σ, n_s)|` both exceed `|ρ(Σ, H0)|`. *Reason registered:*
`r7938` found the tilt carrying the largest lensing term and `r7940` found holding the tilt or `ω_b`
tightening the crossing by tens of meV, both of which are lensing-half readings. *Reachable
negative:* it is the CMB term, or the BAO term, or no single term — in which case the re-routing is
a property of the combination and not of one dataset, and that is the finding.

**Ⓢ⓸ — NONE.** No call on the BAO term's own correlations, on any sign, or on where the reference's
degeneracy sits by term: `cc66`'s `㉜` is its own measurement and this seat only quotes it.

## ③ THE MACHINE

Threads are pinned to one per process in the generator and in every run of this revision, at
`r7941` ③. *`r7940` measured the cost of not doing so: four processes at `0.92` of a core each and
a batch unfinished in `1h48m`, against `34` minutes for the same four points pinned.*

---

## WHAT IS STILL OWED, STATED AGAIN

The arm of record still waits on a control that agrees with the reference like for like. `cc66`'s
`㉛ ②` has moved the reference's figure of record from `30.56` to `33.98` meV and this revision
quotes the new one; nothing below closes the gap, and nothing below is offered as closing it.
