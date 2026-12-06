# r7961+cc66 — ㊶ REGISTRATION: THE LENSING KERNEL, VALIDATED AGAINST CAMB's OWN LENSED SPECTRA

Order `r7961` (69) item ㊶. **Written and committed ALONE, pushed before a line of the
computation exists.** Record will be `kernel_validation.json`.

① is computable now. ② is GATED on `60`'s `r7962` ① and, if that has not landed when this
row is computed, is reported NOT EVALUABLE with the reason named — never by substituting some
other operator for the one the order names.

## WHAT THE ORDER ASKS, AND WHY THE TOLERANCE IS MINE TO SET BEFORE MEASURING

`60`'s `r7962` will build a live lensing operator through `camb.correlations.lensed_cls` as a pure
kernel. ⇒ *A gate on that operator means nothing unless the kernel itself is known to be the
operator CAMB applies.* So ① applies the kernel to CAMB's OWN `unlensed_scalar` and lensing
potential at my point and asks whether it reproduces CAMB's OWN `lensed_scalar` on the `555`-bin
mask. Registering the tolerance first is what stops the answer being read off the measurement.

## ⛔ THE METRIC IS SCALE-RELATIVE FROM THE START, BECAUSE ㊵ TAUGHT ME THAT

In ㊵ I registered a per-bin threshold "under `2` per cent of ITS OWN VALUE" on a response
vector, and it was refuted as stated — not by the vectors but by my metric: `dC` changed sign
inside the band, so a fraction of a bin's own value is unbounded near a zero crossing. **The same
trap is worse here**: `TE` changes sign repeatedly across the mask and `EE` falls by orders of
magnitude across it. ⇒ *So every tolerance below is registered against the BLOCK's own scale —
the RMS of CAMB's lensed spectrum over that block's bins — and never against a single bin's own
value.* I am stating the reason in advance so the choice cannot look like it was made to fit.

## ① THE KERNEL VALIDATION

**Ⓐ⓵ REGISTERED, THE PRIMARY TOLERANCE: `1` PER CENT OF EACH BLOCK's RMS.** With adequate
`lmax` headroom and lensing accuracy, the kernel applied to CAMB's own unlensed and potential
spectra reproduces CAMB's own `lensed_scalar` on the `555`-bin mask to a worst deviation below
`1` per cent of that block's RMS, in each of `TT`, `TE` and `EE` separately. ⛔ **If this fails,
the kernel is NOT the operator CAMB applies, and `60`'s `r7962` gate cannot mean what it is meant
to mean** — that is the result, and I report it rather than loosening the bound.

**Ⓐ⓶ REGISTERED, THE STRONGER CLAIM I EXPECT TO HOLD: `0.1` PER CENT.** The Python kernel and
CAMB's internal lensing implement the same correlation-function method, so agreement should be far
better than the bar that makes the kernel usable. ⚠ *If `Ⓐ⓵` holds and `Ⓐ⓶` does not,
the kernel is the right operator applied with different settings, and I report which setting the
residual tracks rather than calling `Ⓐ⓵` a success and stopping.*

**Ⓐ⓷ REGISTERED: THE `φφ` CONVENTION IS STATED *AND SHOWN TO MATTER*.** The kernel takes the
potential power spectrum as `[L(L+1)]² C_L^{φφ} / 2π`, while my banked column is the RAW
`C_L^{φφ}` (`r7945`'s `pieces` reads `get_lens_potential_cls(..., raw_cl=True)`), so the factor
`[L(L+1)]²/2π` must be applied. ⇒ *I register that feeding the raw column instead breaks the
reproduction by orders of magnitude* — demonstrated, not asserted, so the factor is established by
arithmetic rather than by my reading of a docstring. ⛔ If the raw column happens to reproduce
CAMB too, then I have not identified the convention at all and the statement is withdrawn.

**Ⓐ⓸ REGISTERED: THE `lmax` AND ACCURACY REQUIREMENT IS MEASURED AS A LADDER, NOT ASSERTED.**
The order asks what settings this needs. I do not guess: I report the worst scale-relative
deviation as a function of `lmax` headroom above the mask's own `1996` and of
`lens_potential_accuracy`, and I register the DIRECTION — the deviation falls as headroom and
accuracy rise, and the setting the residual tracks is named from the ladder. ⚠ *If the deviation
does NOT fall monotonically with headroom, the residual is not a truncation effect and I say so
instead of naming a setting.*

**Ⓐ⓹ REGISTERED: THE COMPARISON IS SHOWN TO BE FAILABLE.** A reproduction check that cannot
fail certifies nothing. So I perturb the potential input by a small multiplicative factor and show
the same comparison goes red, and I report the perturbation the check can just detect. ⛭ *This is
the ㊵ `Ⓐ⓸` discipline carried forward: the pin is shown to reject rather than asserted to.*

## ② THE INSTRUMENT's OWN SPECTRA, GATED

**Ⓑ⓵ REGISTERED, pending `60`'s `r7962` ①**: at one node, my validated kernel applied to the
instrument's banked unlensed spectra and banked `C_L^{φφ}` reproduces `60`'s banked operator to
round-off — which I take as a worst scale-relative deviation below `1e-10`, since two
implementations of one kernel on one input should differ only in arithmetic order. ⛔ **If
`r7962` ① has not landed, this is reported NOT EVALUABLE with the reason named**, and I do not
substitute CAMB's own lensed spectra for `60`'s operator to produce a number.

---

## WHAT THIS DOES NOT COMPUTE

- **No claim about `60`'s shares.** `r7961` re-ruled the damping's share of the `Ω_m` tail
  disagreement to `0.094` amplitude-matched, against the `0.180` of `r7958` that my ㊵
  `Ⓒ⓷` read against. ⇒ *That re-ruling STRENGTHENS my ㊵ conclusion rather than weakening
  it* — the damping's part of the `-0.343243` gap becomes smaller, so my lensed-to-unlensed move
  of `-0.160091` is further past it — but the merged receipt reads `r7958`'s record as it stood and
  I do not retro-edit a landed row. Any restatement is `69`'s ruling, not mine.
- **No lensing share of my own**, no re-derivation of `0.681` or `0.714`, and no claim about the
  anti-alignment `cos -0.590`, which are `60`'s measurements.
- **No live operator of my own**: building it is `60`'s `r7962`; this row validates the KERNEL and
  then checks `60`'s operator against it.
- **No crossing, no limit, no envelope closure, and no Fisher.**
