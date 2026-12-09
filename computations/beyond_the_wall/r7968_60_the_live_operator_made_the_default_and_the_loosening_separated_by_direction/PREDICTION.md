# r7968 (60) — REGISTERED BEFORE THE DEFAULT IS FLIPPED AND BEFORE ONE DIRECTION IS FROZEN

*On order `r7967` ⓵–⓷. Committed ALONE and pushed before any measurement of this revision.*

## ⓿ WHAT IS ALREADY FIXED, and what was OBSERVED rather than predicted

`r7967` ruled the live operator the instrument of record, with the figures: calibrated `144.05` meV,
minimised `126.68`, held at the optimum `120.04` / `128.15` / `113.56`, and the GN row `H0 −0.013`,
`Ω_m −0.505`. **Held at the optimum is the construction of record.** The share of record is the
TEMPLATE reading beside the ABSOLUTE whitened disagreement.

⛭ **OBSERVED while locating the re-baseline surface, before any number of this revision was taken —
recorded as observed and not as foreseen:**
- ⒜ Outside `r7966`'s own directory, **only `model3.py` mentions the switch at all**; no workflow, no
  gate and no other module gates on it.
- ⒝ **Exactly ONE receipt imports `model3` and evaluates it** —
  `P15_the_local_response_above_the_lowest_sum_is_flat_and_full_strength_…` — through
  `operators_at` called with ONE argument and through `binned`.
- ⒞ `corpus/check_model_units.py` imports `model3` and asserts the **one-argument** identity, which
  is the OFF path's. `r7966`'s `Ⓖ⓹` measured the switch's own identity but did not ship it.
- ⒟ **One landed receipt of mine and its INDEX row assert that the operator "takes the sum ALONE, at
  `model3.py:104`, with nothing of the four parameters in its body".** On the default that sentence
  is false, and the line number has already moved. ⌗ *It is true of the FROZEN path, which is what
  `r7960` was describing; it is the SCOPE of the sentence that is now wrong, not its content.*
- ⒠ **No file digests `model3.py`'s bytes**, so the flip breaks no hash pin.
- ⒡ The live grid is committed (`live_ratio_grid.npz`), and the module **raises outright** if the
  switch is on and the grid is absent — so the default-on import has a hard dependency on a
  committed file, which ⓵'s gates have to assert rather than assume.

## THE BOUND, and the STOP

- **Ⓑ⓵ item ⓵ spends no solve** and ⓸ **item ⓷ spends at most four CAMB solves.**
- **Ⓑ⓶ item ⓶ re-runs the GN row for all four directions** — it costs seconds — **and the calibrated
  COARSE column for at most TWO directions**, chosen by what the GN row implicates. One live coarse
  column costs about `500` s; four would be an hour of minimisation for a question the GN row can
  point at first. ⌗ *A coarse crossing is a line drawn across `50` meV, so the separation is read as
  a DIFFERENCE between coarse columns measured the same way, never against a refined figure.*
- ⛔ **Ⓢ THE STOP: if the default-on import raises anywhere in the fast job, item ⓵ is not landed and
  items ⓶ and ⓷ do not run.** A default that cannot be imported is not an instrument of record.

## THE CALLS — STRONG unless marked, every negative reachable

**Ⓓ the default flip:**
- **Ⓓ⓵ STRONG.** The flip is a relabelling of which path is default and nothing else: with the
  default on and no variable set, `operators_at` returns what `LIVELENS=1` returned at `r7966` bit
  for bit; with `LIVELENS=0` it returns what the unset default returned at `r7966` bit for bit.
  *Negative: either side differs in any bin.*
- **Ⓓ⓶ STRONG.** The corpus units gate passes on the DEFAULT path, and the identity it asserts is
  the switch's own — each direction binned through the operator AT ITS OWN OFFSET. With `LIVELENS=0`
  it is `r7954`'s one-argument identity again, to the same bar. *Negative: either fails, or the gate
  still asserts the off path's identity while the default is on.*
- **Ⓓ⓷ STRONG.** Every receipt that imports `model3` states which surface it re-derives, and the one
  that does pins `LIVELENS=0` explicitly and still reproduces its landed figures to the bar it
  landed with. *Negative: it does not reproduce, and then its landed figures were not the frozen
  surface's either.*
- **Ⓓ⓸ STRONG.** The false sentence is restated so that it says of the FROZEN path what it said of
  the operator, and its line number is RE-READ from the file rather than requoted. *Negative: the
  restated sentence is still false of the default, or the line it names does not hold what it says.*
- **Ⓓ⓹ WEAK — I expect the fast job to be red on exactly the four gates this shallow clone cannot
  decide and on no fifth.** The flip touches no INDEX row's figures and no quote pin.
  *Negative: a fifth gate goes red, and whichever it is, it is this revision's to fix.*

**Ⓕ the separation (item ⓶), with the operator's parameter dependence frozen one direction at a
time and its sum dependence kept:**
- **Ⓕ⓵ STRONG.** Freezing all four directions makes `operators_at(s, off)` independent of `off`,
  bit for bit, at every sum node — which is the construction property the separation needs to be
  true before any of its numbers mean anything. *Negative: it is not independent, and the freeze is
  not doing what it says.*
- **Ⓕ⓶ WEAK — I expect ONE direction to carry more than half of the `H0` entry's collapse** from
  `−0.122030` to `−0.012955`. The entry is the compensator the lensing channel most changes, and a
  collapse of nine tenths is unlikely to be four even contributions. *Negative: no single direction
  carries half, and then the collapse is a joint effect and must be reported as one.*
- **Ⓕ⓷ WEAK — I expect `H0`'s own operator response to carry most of the `+12.1328` meV**, because
  `r7966`'s `Ⓛ⓶` measured one `H0` grid step as moving the operator `16.07` times a sum node's move,
  twice `Ω_m`'s `8.35`. *Negative: another direction carries it, and then the SIZE of a direction's
  operator response does not predict its effect on the crossing — which would be the finding.*
- ⛔ **Ⓕ⓸ I register NO expectation on which of the two readings `r7967` names** — the compensators
  gaining a lensing channel they lacked, or `Σ`'s own lensing response becoming relatively weaker.
  That is what item ⓷ measures, and calling it here would be calling it from the answer I want.

**Ⓣ item ⓷, `Σ`'s own lensed response against the reference's:**
- **Ⓣ⓵ STRONG.** Both codes' `d C_lensed / dΣ` are finite and nonzero on both blocks, on the
  whitenings and block definitions already banked — tail `29` bins `ℓ 1504`–`1980`, peaks `122` bins
  `ℓ 406`–`1495`. *Negative: either is zero or non-finite on either block.*
- **Ⓣ⓶ WEAK — I expect the cosine between them to be POSITIVE on both blocks**, because the operator
  is now built from the instrument's own potential through the same kernel and `r7966`'s `Ⓐ⓵`
  measured the two codes' lensing parts at `+0.99`. *Negative: negative or near zero, which would
  say the alignment repair did not reach `Σ`'s own response — a sharper finding than the positive.*
- **Ⓣ⓷ WEAK — I expect the instrument's norm to be SMALLER than the reference's on the tail.** That
  is `r7967`'s own hypothesis and the one worth testing; a weaker response where the reference's is
  strong is looseness. *Negative: it is larger or equal, and then the looseness is NOT a weaker `Σ`
  response and item ⓶ has to carry the explanation alone.*

## Ⓧ WHAT I WILL NOT CLAIM
- Nothing here establishes the `cr` arm. Every figure is the `lcdm` arm's.
- **No limit is published as a limit.** Every crossing is an envelope crossing, and the figures of
  record stay the ones `r7967` ruled. **If a re-baseline moves one, that is a finding to report, not
  a silent update.**
- The flip does not re-derive any crossing, and this revision re-reads none of `r7966`'s columns
  except the coarse ones item ⓶ needs for its own difference.
- `r7964`'s round-off bar is still not met and still not moved.
