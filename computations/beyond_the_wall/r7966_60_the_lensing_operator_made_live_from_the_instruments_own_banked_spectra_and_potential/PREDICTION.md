# r7966 (60) — REGISTERED BEFORE ANY OPERATOR IS FORMED OR ANY SOLVE IS SPENT

Order `r7965` merged `r7964` and unblocked `r7963`'s ③ and ④. The provenance block is discharged,
the bank reproduces, the reach is extended at one point and the convention is pinned as a number.
This file registers the build and the three readings before a line of the operator exists.

## ⓿ WHAT IS ALREADY FIXED, so this is a build and not a search

Read off the code and the landed records, each with where it is read:

1. **The operator's shape is fixed by `model3.py`.** `operators_at(sum)` returns
   `(RATIO_TT, RATIO_EE, c_TE)` on the `_LS_R` axis; `_bin_through` interpolates each onto the
   spectrum's own axis and applies `tt * RTT`, `te + c_TE * tt`, `ee * REE`. **`c_TE` is additive
   and dimensionless, a ratio to TT**, because TE crosses zero three times inside the reach — so
   the live operator must produce the same three objects in the same convention, not a new one.
2. **`check_model_units` calls `operators_at` with ONE argument** and asserts
   `b + g + h/2 == mp` to `1e-10`. So the extended signature must default to today's behaviour,
   and the switch must leave the one-argument call byte-identical.
3. **The potential's convention is a number, not a caution** (`r7964` Ⓔ⓷/Ⓔ⓸): the banked `cl`
   field is **raw `C_L^φφ`**, `phiphi.py:bin_through` applies `[L(L+1)]²/(2π)` at binning time, and
   the factor between the two fields is `4.094764e+09` at `L = 400` and `6.221965e+12` at
   `L = 2500`. `camb.correlations.lensed_cls` wants the normalised field.
4. **The 16 `lcdm` potential points are the 8 sum nodes and the 8 parameter-offset directions** —
   `S000 S006 S015 S030 S045 S060 Sm06 Sm12` and `H0± OM± NS± WB±` — which is exactly "every sum
   node and every ±1 step direction". `S000` is already extended, so **15 remain**, at `484` s each.
5. **The kernel's own bar is already measured**: `9.969847e-04` of the reference's lensed spectrum
   on the scored TT bins (`r7962`), and cc66's `6.1e-05` of each block's RMS at `lmax 4000`.

## THE BOUND, and what is NOT in this revision

- **Ⓑ the solves: 15 and no more**, one per outstanding `lcdm` point, each committed and its digest
  pinned as it is read. ⛔ *No `cr`-arm extension here: the order prices 15 and the `cr` arm is a
  separate 16. If ② or ③ turns out to need it, that is said and not quietly run.*
- **Ⓢ the stop on the build:** if the reference-node reproduction gate (call Ⓖ⓵ below) does not
  pass, the operator is NOT wired into `model3` and ② and ③ do not run. A live operator that cannot
  reproduce the kernel at the node it is built from is not an operator.
- ⌗ *The `lmax 4000` headroom is cc66's measured ladder, not a guess; the kernel is called at the
  inputs' own maximum and `use_lensing_template` is inert there (cc66 `㊶ ①`), so it is left off and
  that is recorded rather than re-measured.*

## THE CALLS — STRONG unless marked, every negative reachable

**Ⓖ the gates on the build** (these decide whether ② and ③ run at all):
- **Ⓖ⓵ STRONG.** With the switch on at the reference cosmology's node, the operator reproduces
  `lensed_cls` applied to that node's own banked spectra and its own normalised potential to
  round-off — `max |ratio − 1| < 1e-10` on the scored bins. *Negative: it does not, and then the
  wiring is wrong somewhere between the bank, the factor and the binning.*
- **Ⓖ⓶ STRONG.** With the switch OFF the model is **byte-identical** to today's: the binned
  spectra at every sum node compare equal bit for bit. *Negative: any bin differs.*
- **Ⓖ⓷ STRONG.** `operators_at` called with one argument returns exactly what it returns today,
  and `check_model_units` still passes. *Negative: either changes.*
- **Ⓖ⓸ STRONG.** The convention is applied as a number the gate can see: feeding the RAW field
  degrades the reproduction by a factor of order `1e+09`, and the normalised field is the one that
  reproduces. *Negative: both reproduce, which would mean the factor is not where it is thought.*

**Ⓛ the live operator's own shape:**
- **Ⓛ⓵ WEAK — I expect the live TT operator at the zero node to differ from the frozen one by less
  than one per cent on the scored range.** The frozen template is CAMB's ΛCDM ratio at six fixed
  constants; the live one is the instrument's own potential through the same kernel, at the same
  cosmology. They should agree where the instrument's potential agrees with CAMB's.
  *Negative: a difference above one per cent, which would say the instrument's own potential and
  CAMB's disagree at the reference point by more than the operator can absorb — and then the
  operator's input, not its construction, is the finding.*
- **Ⓛ⓶ WEAK.** The live operator's dependence on the four offsets is SMALLER than its dependence on
  the sum, per grid step, on the scored TT range. The sum moves the potential through the growth
  suppression; `H0` and `Ω_m` move it through the geometry and the growth, but one grid step is a
  smaller move than one sum node. *Negative: any of the four moves it more than the sum does.*
- **Ⓛ⓷ STRONG.** The live `c_TE` is finite everywhere on the scored range, including at TE's three
  zero crossings, because it is divided by `C_TT` and not by `C_TE`. *Negative: a non-finite value.*

**Ⓐ the alignment, which is what the repair was aimed at:**
- **Ⓐ⓵ WEAK — I expect the anti-alignment to be REPAIRED: the live operator's lensing response in
  the tail should be POSITIVELY aligned with the reference's**, against the frozen template's
  `cos = −0.589961789`. That is the whole point of making it live: the frozen one is anti-aligned
  because it cannot move with `Ω_m` at all, so its "response" is the residual of a constant.
  *Negative: the cosine stays negative, or lands near zero — which would say the instrument's own
  potential does not carry `Ω_m`'s lensing response either, and the repair is in the wrong place.*
- **Ⓐ⓶ WEAK.** Lensing's share of `Ω_m`'s tail disagreement FALLS from `0.680868245`, because a
  live operator removes part of the disagreement it was previously charged with. *Negative: it does
  not fall, and then the share was not the operator's to carry.*

**Ⓡ the limit, registered before it is re-read:**
- **Ⓡ⓵ WEAK.** The calibrated crossing moves by more than `1` meV from `131.92`, because the
  operator now responds to the parameters the crossing varies. *Negative: it moves less, and the
  operator's parameter dependence is inert where the crossing lives.*
- **Ⓡ⓶ WEAK.** The `Ω_m` sign in the GN row DOES survive, because `r7958` ③ established it as a
  property of the two codes rather than of the point, and a lensing operator is not what sets it.
  *Negative: the sign flips, and then the lensing absence WAS the carrier after all.*
- ⛔ **Ⓡ⓷ I register NO expectation on the direction of the limit's move.** Four previous repairs on
  this instrument moved it away from the reference and one toward it; I have no ground for a call
  and will not manufacture one.

**Ⓧ what I will NOT claim:**
- Nothing here establishes the `cr` arm. Every figure is the `lcdm` arm's unless said otherwise.
- The reach is `L = 2500`, not infinity: the truncation cost at `2500` is `9.774112e-04` in the
  scored tail by `r7962`'s own scan, and that is carried as a known residual, not as zero.
