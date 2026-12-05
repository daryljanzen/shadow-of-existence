# r7958 (60) — REGISTERED BEFORE ANY MEASUREMENT

*Order `r7957` (69), items ①–③. The stop rule is retired by that order, so item ② is taken here.
This file is committed AND pushed before the first number.*

## ⛔ WHAT I HAD ALREADY READ WHEN I WROTE THIS

- **The leg directory, measured on this tree:** `r7884_60_*/_legs` holds exactly two entries,
  `pol_full` (64 regular files, no symlinks) and `pp_full` (32 regular files) — **96 files, `820K`
  dereferenced in all**, and nothing else: no logs, no scratch. `.gitignore:109` excludes it with
  the blanket pattern `computations/beyond_the_wall/*/_legs/`.
- **`r7957`'s own statement of `cc66`'s ㊴:** 20 of 64 CMB files and 10 of 32 lensing files differ
  from the committed rung bank, exactly at the positive-sum nodes; re-closing on the committed bank
  gives `125.19` / `109.92` against this seat's `131.92` / `114.10`; the uncommitted files are the
  newer generation and their generator config is a strict superset. ⌗ *That is `cc66`'s measurement,
  not mine. `Ⓑ⓷` below re-derives the counts rather than quoting them.*
- **`r7950`'s `pointwise.json`:** `tail_damping_dlnC_dOM` = `1.4804457689375714` (instrument) against
  `1.4558246362034943` (CAMB), difference `0.024621132734077067`; `tail_total_dlnC_dOM` =
  `-171.21438905803635` (instrument) against `-1.6095086776536716` (CAMB); `ell_window` `[1500, 1980]`.
  ⛔ **Both totals were taken at the OLD vector** (`H0 68.5456`, `Ω_m 0.3148…`), which is the
  pre-repair point read as grid steps, and `r7952` established that the instrument's `-171.21` is
  `1/STEP[OM] = 66.67` times a factor of order one — the units defect. So the denominator item ②
  needs does not exist yet in a comparable form.
- **`r7946`'s `compensators.json`:** whitened response vectors for `H0`, `Ω_m`, `Σ` in both codes on
  555 bins, `ranges` including `the damping tail` `[1500, 10000]`, `whitening.cond` `4.937e+07`,
  `OM_tail_share_ratio` `5.291841839096124` — all at the same OLD vector, and the CAMB side costs
  about `7.3` s per response while the instrument side is instant off the banks.
- **`cc66`'s ㊳ ② bank** (`r7953_cc66_*/provenance_and_visibility.json`): the suppression on a
  24-point grid for `no cut`, `visibility FWHM`, `z >= 400`, `z >= 600`, `z >= 800`, with the FWHM
  window `z ∈ [981, 1178]` and the visibility peak at `z = 1088`.
- **`r7948`'s `terms.json`:** `reduced` for `CMB`, `CMB + lensing`, `CMB + lensing + BAO`, and
  `full_six_row` — again at the OLD vector, which is why `r7957` ③ asks for them again.
- **`r7956`'s `fixedpoint.json`:** the re-derived point, `x_fixed_of_record`, physical
  `H0 68.042712`, `Ω_m 0.302182`, `ω_b 0.022295`, `n_s 0.960363`, `τ 0.057791`, every pull below
  `6.315936e-04`.

**Nothing below has been run.** No commit, no hash, no response, no row.

---

## ① THE BANK COMMITTED AND HASH-PINNED — `bank.py`

**The route I take, and why it is the cheaper of the two the order offers.** `r7957` ① allows either
a `.gitignore` exception or a move to `bank/`. I take the **exception, narrowed to this one leg
directory**, because the leg holds nothing but the two banks, so the exception commits exactly the
bank and no derived junk — and because every landed module that reads this bank (`r7934`,
`r7940`, `r7944`, `r7954`, `r7956`) already points at that path, so nothing has to be re-pointed and
no landed record's provenance moves. A move to `bank/` would mean editing five landed modules to
chase bytes that did not change. ⌗ *`.gitignore` is not on this seat's do-not-edit list, and the
edit is one named exception, disclosed in the reply.*

- **Ⓑ⓵ STRONG.** The two legs together are **at most 1 MiB over at most 100 files**, so committing
  them needs no size routing. *Reachable negative:* over either bound — in which case the size is
  stated and the commit routed to `69` rather than made, as the order requires.

- **Ⓑ⓶ STRONG.** After the exception, `git ls-files` lists **all 96** files of the two legs, and
  **no other seat's `_legs` becomes tracked**: the count of tracked paths matching
  `computations/beyond_the_wall/*/_legs/` is exactly 96. *Reachable negative:* a missing file, or a
  tracked path under another revision's `_legs`.

- **Ⓑ⓷ STRONG.** `cc66`'s counts are confirmed from the tree rather than quoted: **exactly 20 of
  the 64 CMB files and 10 of the 32 lensing files differ** from the committed rung bank, and every
  differing file is at a **positive-sum** node. *Reachable negative:* different counts, or a
  differing file at the zero or a negative sum — either of which would mean the two banks part
  somewhere the sum does not explain, and the reply says so.

- **Ⓑ⓸ STRONG — THE PIN MUST BE ABLE TO REJECT.** The receipt's hash arm recomputes the digest of
  the bank the crossings read and compares it against pinned literals, **and the same arm run
  against a one-byte-perturbed copy FAILS**. *Reachable negative:* the arm passes on the perturbed
  copy — a pin that cannot reject is the defect this item exists to close, so it is tested rather
  than asserted.

---

## ② THE DAMPING SHARE AT ONE POINT, FWHM CUT PRIMARY — `share.py`

*The cut is stated, not implied: `visibility FWHM`, `z ∈ [981, 1178]`, as `r7955` ruled, with
`cc66`'s three redshift cuts and the uncut figure beside it.*

- **Ⓓ⓵ STRONG — THE DENOMINATOR BECOMES COMPARABLE.** Re-derived at the re-derived point with the
  repair in, the instrument's tail `d ln C/d ln Ω_m` lands **within a factor of 2 of CAMB's
  `-1.6095086776536716`** — that is, the old factor of `106` was the units defect and nothing else.
  *Reachable negative:* a factor above 2, which would mean the defect was not the whole story; the
  share is then reported with the residual factor stated rather than hidden in it.

- **Ⓓ⓶ WEAK — THE SHARE ITSELF.** The pointwise damping's `Ω_m` response difference, on the FWHM
  cut, accounts for **less than 10 per cent** of the tail difference in `Ω_m`'s whitened response
  between the codes. *Reachable negative:* 10 per cent or more. *Why WEAK:* `r7950` measured the
  damping responses as agreeing to `0.0246` in `1.48`, about `1.7` per cent, while the whitened
  tail responses depart by far more — but the whitened denominator is a different object from the
  `d ln C` numerator and the projection between them is what this item computes.

- **Ⓓ⓷ STRONG — AND THE SAME FOR `H0`.** The `H0` share comes out **larger than the `Ω_m` share**,
  because `r7946` found `H0`'s worst range by departure IS the damping tail while `Ω_m`'s is the
  acoustic peaks. *Reachable negative:* the `H0` share at or below the `Ω_m` share.

- **Ⓓ⓸ WEAK — THE CUT'S OWN WEIGHT.** Read on all four banked cuts the share moves by **less than
  a factor of 2** from its FWHM value. *Reachable negative:* more, in which case the share is
  reported per cut and no single figure is published.

---

## ③ THE GAUSS–NEWTON ROW RE-READ, AND THE SIGN — `gn.py`

- **Ⓖ⓵ STRONG.** The `Ω_m` sign difference **SURVIVES** the re-derived point: the instrument's row
  has `Ω_m` negative where the reference's is `+0.56`. *Reachable negative:* it comes out positive,
  which would dissolve the disagreement and is the cheap outcome this item exists to rule out.

- **Ⓖ⓶ STRONG.** The row stays readable: its condition number is **below `1e4`**, in the band
  `r7954` measured (`4.154874e+02`) and not the old stack's `~1e13`. *Reachable negative:* above
  `1e4`, in which case no entry is published.

- **Ⓖ⓷ STRONG — the four entries beside the reference's.** All four of the instrument's entries
  (`H0`, `Ω_m`, `ω_b`, `n_s`) are reported beside `-0.66` / `+0.56` / `+0.21` / `+0.29`, and
  **`n_s` agrees with the reference in sign while `Ω_m` does not**. *Reachable negative:* any other
  pattern of agreement across the four.

- **Ⓖ⓸ CONDITIONAL on Ⓖ⓵.** The term-by-term reduced blocks are re-read at the new point for `CMB`,
  `CMB + lensing` and `CMB + lensing + BAO`, and the `Ω_m` conditional **tightens** against
  `r7948`'s `0.013931373673297881` at `CMB`. *Reachable negative:* it widens or is unchanged.

---

## ⛔ WHAT WOULD MAKE THIS REVISION WRONG RATHER THAN SURPRISING

1. Ⓑ⓸ failing — a hash pin that cannot reject a swapped bank is worse than no pin, because it reads
   as evidence.
2. Ⓑ⓶ failing on the second clause — an exception that re-includes another seat's derived farm would
   commit bytes that are not mine to commit.
3. Ⓓ⓵ failing — the share's denominator would not be a comparable object between the codes, and any
   share quoted on it would carry the residual factor silently.
