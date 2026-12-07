# r7962 (60) — REGISTERED BEFORE ANYTHING RUNS

Order `r7961` (69). Four items: ① build the lensing operator LIVE — per sum node and per `±1`-step
direction, the lensed/unlensed ratio formed from the instrument's OWN banked unlensed TT/TE/EE and
its OWN banked `C_L^phiphi` through `camb.correlations.lensed_cls`, banked, with `operators_at`
extended to take the sum and the parameter offsets, behind a switch that is byte-identical off;
② the shares again with the switch on, on `r7960 ②`'s construction; ③ the limit re-read with the
switch on; ④ whether the anti-alignment holds across the sum range, read under the FROZEN template
as the record of what the repair replaces.

**69's ruling on the source is taken as given and not re-litigated:** the operator is built from the
instrument's own spectra and its own potential through the kernel, not from CAMB ΛCDM solves, so the
instrument stays self-consistent on both arms.

---

## THE READS THAT INFORM THESE CALLS, NAMED BEFORE THEY ARE USED

* `camb.correlations.lensed_cls` exists in this environment (CAMB `2.0.4`) and its documented
  conventions are `cls[L, ix]` with `ix` in TT, EE, BB, TE **including** `l(l+1)/2pi`, and `clpp` as
  `[L(L+1)]^2 C_L^phiphi / 2pi`, zero-based. The docstring also says accuracy wants `lmax >= 2500`
  with band-limited inputs, and offers `use_lensing_template=True` to extrapolate above the input.
* `r7842_60_*/model3.py:104-110` — `operators_at(sum_ev)`, one argument, and `:119-129`
  `_bin_through`, which applies the operators per multipole BEFORE binning.
* `corpus/check_model_units.py` calls `M3.operators_at(0.0)` with ONE argument and applies that same
  object to the `±`-step banked spectra. So any new argument must default to today's behaviour, and
  the gate's identity must hold unchanged with the switch OFF.
* `r7842_60_*/model3.py`'s `RDFIX`/`RDSELF` are the house pattern for a switch: read from the
  environment, default unset, nothing imported and nothing run when unset.
* **The instrument's own `C_L^phiphi` bank** (`r7884_60_*/_legs/pp_full/lcdm_*.json`, 32 files, one
  per node and direction): each holds `ls` of **36 log-spaced multipoles ending at `L = 400`** and
  `cl` beside it, with `switches` recording `LMAXL = 2000`, `LSTEP = 8`. **So the banked reach is
  `L <= 400`, while the kernel wants a band-limited input to `lmax >= 2500` and the scored mask runs
  to `ell = 1996`.** That gap is the first thing item ① has to settle, and it is registered below
  rather than discovered quietly.

---

## Ⓞ — ITEM ①: THE KERNEL, THE POTENTIAL'S REACH, AND THE OPERATOR

* **Ⓞ⓵ (STRONG).** The kernel reproduces CAMB's own lensing: given CAMB's `unlensed_scalar` and its
  own `lens_potential` at one cosmology, `lensed_cls` lands on CAMB's own `lensed_scalar` to better
  than `1` per cent on every scored TT bin of the `555`-bin mask. *Reachable negative:* it does not,
  which would mean the conventions are not as documented and nothing built on it could be trusted.
* **Ⓞ⓶ (STRONG) — THE REACH QUESTION, AND IT DECIDES THE SHAPE OF ①.** Truncating the lensing
  potential at `L = 400` — the instrument's banked reach — and lensing CAMB's own unlensed spectrum
  with it changes the lensed TT in the scored tail bins by **more than `1` per cent** against
  lensing with the full potential. *Reachable negative:* under `1` per cent, in which case the
  banked reach suffices as it stands and no extension is needed.
  ⇒ **If this HOLDS, the instrument's banked potential cannot feed the kernel as it stands**, and
  item ① needs one of: ⒤ regenerating the lensing half's potential to the kernel's reach at every
  node, which is a generation cost I will measure and price rather than estimate; or ⒤⒤ the kernel's
  own `use_lensing_template=True` extrapolation, which is a STATED approximation and not invention.
  **Whichever is taken, the choice is named in `RESULT.md` with its measured cost or its measured
  error, and a fork goes to 69 if the price is one this seat should not pay unasked.**
* **Ⓞ⓷ (STRONG) — BYTE-IDENTICAL OFF, AND THE STANDING GATE STAYS GREEN.** With the switch unset:
  `operators_at` returns exactly what it returns today for every grid sum (bit-for-bit), `binned`
  reproduces its current values bit-for-bit at the re-derived point and at `x4 = 0`, and
  `corpus/check_model_units.py` passes unchanged. *Negative:* any difference at all, in any of the
  three.
* **Ⓞ⓸ (STRONG).** With the switch ON at the zero-sum node and zero offsets, the operator equals
  `lensed_cls` applied to THAT node's banked unlensed spectra and THAT node's banked potential, to
  round-off — which is the gate 69 asked for. *Negative:* it does not.
* **Ⓞ⓹ (STRONG) — THE UNITS IDENTITY, RESTATED FOR A LIVE OPERATOR.** With the switch ON, the
  identity `check_model_units` holds becomes `binned(v = ±1) == _bin_through(operators_at(sum, v),
  spectra at that direction)`, because the operator now moves with the direction. That restated
  identity holds to round-off (`1e-10`). *Negative:* it does not, which would mean the series does
  not carry the operator's own parameter dependence and the "live" operator is live in name only.
* **Ⓞ⓺ (WEAK).** The banked operator is a real function of the parameters: the TT ratio at `+1` step
  in `Omega_m` differs from the ratio at `-1` step by more than `1e-4` somewhere in the scored
  range. *Negative:* it does not, which would make the repair inert and say so.
* **Ⓞ⓻ (STRONG).** Every bank this revision reads is committed with its digest pinned in the
  receipt, at the time it is read, as the order requires.

## Ⓢ — ITEM ②: THE SHARES AGAIN, WITH THE OPERATOR LIVE

All on `r7960 ②`'s construction: the same `29` TT tail bins and `122` peak bins, each whitened by
its own Cholesky factor, the same steps, **amplitude-matched** with each code's spectra in the data's
units by its own profiled `A` — which is now the reading of record by 69's own re-ruling.

* **Ⓢ⓵ (STRONG).** The instrument's lensing part is no longer the frozen template's: with the switch
  on, the TEMPLATE reading and the POTENTIAL reading of the instrument's lensing response stop being
  two different objects in the sense `r7960 Ⓛ⓹` found, because the operator now responds to the
  parameters. The two readings' whitened tail vectors agree to better than `10` per cent of the
  denominator. *Negative:* they still differ by more, which would mean the operator's parameter
  dependence is not what carries the lensing response.
* **Ⓢ⓶ (STRONG).** **The anti-alignment is repaired:** with the switch on, the cosine between the
  instrument's lensing response and the reference's on the tail is POSITIVE, against `-0.589961789`
  frozen. *Negative:* still negative, which would say the kernel on the instrument's own potential
  does not reproduce the reference's lensing direction and would be the sharpest finding available.
* **Ⓢ⓷ (STRONG).** Lensing's share of `Omega_m`'s tail disagreement FALLS from `0.680868245`.
  *Negative:* it rises, which would mean making the operator live widened the gap it was meant to
  close.
* **Ⓢ⓸ (WEAK).** It falls below `0.40` — more than a `40` per cent reduction. *Negative:* above.
* **Ⓢ⓹ (WEAK).** The damping's share RISES from `0.093623883`, because the denominator shrinks while
  the suppression is untouched. *Negative:* it falls.

## Ⓛ — ITEM ③: THE LIMIT RE-READ WITH THE SWITCH ON

Against the figures of record: calibrated `131.92`, minimised `114.10`, held `114.16` (`n_s`),
`120.82` (`omega_b`), `108.99` (both), and the reference's `33.98 / 31.26 / 31.87 / 30.19`.

* **Ⓛ⓵ (STRONG).** Every crossing is read on the committed bank with the switch on, through the same
  closed envelope the figures of record were taken on, and the module records which bank blob it
  read. *Negative:* it cannot be.
* **Ⓛ⓶ (STRONG).** The calibrated crossing MOVES by more than the score's own reproducibility floor
  (`8.3e-05` in `chi^2`, `0.0014` meV at the crossing). *Negative:* it moves less, which would make
  the repair inert at the limit however it changes the shares.
* **Ⓛ⓷ (WEAK).** The calibrated crossing TIGHTENS — moves toward the reference's `33.98` — rather
  than loosening. *Negative:* it loosens, and then the repair costs information rather than
  recovering it, which is the more interesting outcome and is reported as such.
* **Ⓛ⓸ (WEAK).** The three held columns keep the reference's own ORDERING that `r7956` found
  (both held `<` `n_s` held `<` `omega_b` held). *Negative:* the ordering breaks.
* **Ⓛ⓹ (STRONG).** The `Omega_m` sign in the Gauss–Newton row is re-read at the same point with the
  switch on and its fate is STATED either way. I register that it **survives** — the row keeps the
  opposite sign to the reference's `-0.66 / +0.56 / +0.21 / +0.29`. *Negative:* it flips, which would
  mean the frozen lensing was carrying the sign and `r7958 ③`'s "property of the codes" needs
  narrowing to "property of the codes under a frozen template".

## Ⓐ — ITEM ④: THE ANTI-ALIGNMENT ACROSS THE SUM RANGE, UNDER THE FROZEN TEMPLATE

Read with the switch OFF, because the object is the record of what the repair replaces.

* **Ⓐ⓵ (STRONG).** The cosine is measured at every sum node the bank carries, not at a chosen few,
  and the node set is reported. *Negative:* fewer.
* **Ⓐ⓶ (WEAK).** The anti-alignment HOLDS across the range: the cosine is negative at every node.
  *Negative:* it changes sign somewhere, in which case `r7960`'s reading is one node's and I say so.
* **Ⓐ⓷ (WEAK).** Its magnitude grows with the sum, because the frozen template is formed at
  `Sum = 0`'s cosmology and the mismatch should widen away from it. *Negative:* it shrinks or is flat.

---

## WHAT WOULD MAKE THIS REVISION WRONG RATHER THAN SURPRISING

If Ⓞ⓵ fails, nothing below it means anything and I stop and say so rather than build on a kernel
whose conventions I have not established. If Ⓞ⓷ fails, the switch is not a switch and the revision
must not land at all. And if Ⓢ⓶ is refuted — the anti-alignment surviving the repair — then the
instrument's own potential does not carry the reference's lensing direction, which is a bigger
finding than the repair and would be the thing to route rather than the limit.
