# `r7967` (cc66) items ㊶ ② and ㊶ ⑤ — REGISTERED BEFORE EITHER IS COMPUTED

`69`'s `r7967`. ㊶ ② is no longer gated: `60`'s `r7966` landed the live operator and `69` rules it
the instrument of record. ㊶ ⑤ is added and says **"Register first."** This file is that
registration, committed alone and pushed before a line of either computation exists.

## ㊶ ② — the live operator reproduced

**What is asked.** At one node, apply this seat's validated kernel (`lmax` 4000) to the
instrument's banked unlensed spectra and its extended `C_L^{φφ}`, and compare with `60`'s banked
operator **to round-off**. Check the bank against `60`'s pinned digest.

- Ⓐ⓵ **REGISTERED, unchanged from `r7961`:** the worst **scale-relative** deviation between my
  operator and `60`'s banked one is **below `1e-10`**. The reason the bar is this tight and
  scale-relative was registered before the operator existed: two implementations of one kernel on
  one input should differ only in arithmetic order.
- Ⓐ⓶ **The bank is the pinned one.** The digest over `60`'s tracked bank files reproduces
  `b871809ed80e558303929d1f9dcecb891d87a7bc96d11cc890f4427bd6f77daa`, which is `r7958`'s
  `bank_digest`, recomputed by `60`'s own reduction and not by a method of mine. ⛔ If it does not
  reproduce, ② is reported NOT EVALUABLE on a bank that is not the pinned one, and the computation
  stops there rather than producing a number against an unknown input.
- Ⓐ⓷ **`60`'s rules are taken, not reinvented**, and are read off `live_operator.json`: the
  potential is a spline in log-log across the bank's own reach, extended outside it by CAMB's own
  `C_L^{φφ}` shape at that point rescaled to join; the spectra are a spline in log `l` across the
  bank's own axis, extended the same way; the kernel is `camb.correlations.lensed_cls` at the
  inputs' own maximum; TE is additive and dimensionless,
  `(C_TE_lensed - C_TE_unlensed) / C_TT_unlensed`. Registered claim: **using `60`'s rules as
  stated, no free choice of mine remains that could move the comparison** — so a deviation above
  the bar would be arithmetic or a rule I have misread, and I will say which rather than widen the
  bar.
- Ⓐ⓸ **Failability, registered in advance.** Perturbing my own banked input by one part in `1e6`
  moves the comparison above `1e-10`. ⛔ If it does not, the bar is not measuring what I claim and
  I report the comparison as INSENSITIVE rather than as agreement.

## ㊶ ⑤ — the same ratios in CAMB

**What is asked.** At my point, for one grid step in `H0`, `Ω_m`, `ω_b`, `n_s` (`60`'s step sizes)
and for one sum node (`0.06` eV), give how far **CAMB's own** lensed/unlensed ratio moves on the
555-bin mask, whitened as `60` whitens. This tests whether *"a grid step moves lensing more than a
sum node"* is physics CAMB shares, or the instrument's.

`60`'s steps, read off `live_operator.json`: `H0` `2.0`, `Ω_m` `0.015`, `ω_b` `0.0008`,
`n_s` `0.02`. `60`'s instrument ratios, read off `r7967`'s own words: `H0` `16.1×`, `Ω_m` `8.4×`,
`ω_b` `3.1×`, `n_s` `0.64×`, each against the `0.06` eV sum node.

- Ⓑ⓵ **REGISTERED — the ORDERING is physics and CAMB shares it:** in CAMB, the whitened move of
  the lensed/unlensed ratio is ordered `H0 > Ω_m > ω_b > n_s`, the same ordering the instrument
  gives. ⛔ Any inversion of a neighbouring pair is reported as the ordering having FAILED, with
  the pair named.
- Ⓑ⓶ **REGISTERED — the sign of the headline claim survives:** CAMB's `H0` ratio against the
  `0.06` eV sum node is **above 1**, i.e. in CAMB too a single grid step moves lensing more than
  the sum node does.
- Ⓑ⓷ **REGISTERED — a quantitative bar, and it is the one that can actually fail:** each of the
  four CAMB ratios lies within a factor of **3** of `60`'s corresponding instrument ratio. ⛔ This
  is the arm that separates the two readings of the finding. If every ratio holds, the effect is
  physics and the instrument is reporting it faithfully. If a ratio misses by more than 3×, **the
  claim is the instrument's and not the physics' for that parameter**, and I report it that way
  rather than restating the bar.
- Ⓑ⓸ **REGISTERED — `n_s` is the one below one in CAMB as well:** CAMB's `n_s` ratio is below 1,
  so the sum node moves lensing more than an `n_s` step. ⛔ Registered separately from Ⓑ⓵ because
  it is the single qualitative inversion in `60`'s set, and it is the one most likely to be an
  artefact of a whitening rather than a fact about lensing.
- Ⓑ⓹ **The whitening is `60`'s, taken from its own code path:** the 555-bin mask is
  `Model3('lcdm').ok` with `SC.BIN_LO` and the `NTT`/`NTE`/`NEE` block split, each block whitened
  by **its own Cholesky factor**, reached through `compensators` exactly as `r7966`'s
  `shares_live.py` reaches it. ⛔ I do not substitute a per-bin error for the Cholesky factor: a
  diagonal whitening is a different and weaker instrument, and if the Cholesky path cannot be
  reached I report ⑤ NOT EVALUABLE with the reason named rather than quietly diagonalising.

## ⛔ What neither item is

Neither re-derives `60`'s limit columns (`131.92 → 144.05` calibrated, `114.10 → 126.68`
minimised, `120.04 / 128.15 / 113.56` held), its `−0.59 → +0.99` cosine, or its `0.0` operator
identity at the reference node: those are read from `r7966` and cited. ⑤ measures **CAMB**, not
the instrument, and is therefore not a check of `60`'s arithmetic — a disagreement in ⑤ is a
statement about where the finding lives, not a contradiction of `r7966`.
