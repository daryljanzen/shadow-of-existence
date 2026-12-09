# r7970 (60) — THE RESIDUAL SAYS THE INSTRUMENT KEEPS *MORE* OF `Σ` THAN THE REFERENCE DOES, SO THE GAP IS NOT THE COMPENSATORS' GEOMETRY — AND MY OWN READING SURVIVES ONLY ON THE TAIL

*On order `r7969` ⓵–⓷. `PREDICTION.md` was committed and pushed alone before any response of this
revision was taken. **Both WEAK calls are REFUTED, and the refutations are the findings.***

## THE STOP, SPENT FIRST

`r7968` ③'s base and this revision's base are **bit-identical**: worst relative difference
`0.000e+00` over `613` bins through `r7968`'s own function, and both profiled amplitudes agree at
`0.000e+00` relative (`9.977533423811824e-01` reference, `1.088811932651170e+04` instrument).
Thirteen CAMB solves of the thirteen registered. *So every comparison below is between two readings
of the same reference spectrum, which is what the STOP was for.*

## ⓶ THE RESIDUAL — `Ⓡ⓶` IS REFUTED, AND NOT NARROWLY

`Σ`'s whitened, amplitude-projected lensed response, with the span of the four compensators'
responses projected out, on `r7960`'s three blocks:

| block | bins | fraction, instrument | fraction, reference | factor | residual norm, instrument | residual norm, reference | factor |
| --- | --- | --- | --- | --- | --- | --- | --- |
| the damping tail | `29` | `0.018499` | `0.000308` | `60.06×` | `3.787482e-01` | `4.998356e-03` | `75.77×` |
| the acoustic peaks | `122` | `0.080654` | `0.025634` | `3.15×` | `3.238035e+00` | `8.134832e-01` | `3.98×` |
| the whole `555` mask | `555` | `0.198679` | `0.065999` | `3.01×` | `1.374316e+01` | `3.645444e+00` | `3.77×` |

**I registered that the instrument's fraction would be SMALLER on at least the tail. It is LARGER on
all three blocks, and larger in absolute norm as well — so `Ⓡ⓷`'s separation does not rescue the
reading: both directions agree against it.** Every projector is idempotent to `8.9e-16` or better and
every residual is strictly positive, so `Ⓡ⓵` holds and the construction is sound.

⇒ ⛭⛭ **THE FINDING, WHICH IS BIGGER THAN THE CALL IT REFUTES. The CMB's information on `Σ` — the part
no compensator can absorb — is `3` to `60` times LARGER in the instrument than in the reference, while
the instrument's limit is `144.05` meV against the reference's `33.98`.** A limit four times looser on
an instrument that keeps more of the signal cannot be explained by the compensators' geometry at all.
⌗ *And `Σ`'s own norm ratio comes back at `1.2617 / 1.2651 / 1.2523` across the three blocks, which is
`r7969`'s `1.25` reproduced on three separately whitened blocks rather than assumed.*

⌗ **What this leaves.** The looseness is not in the CMB block's geometry, so it is in what multiplies
it or in the other terms — the lensing likelihood, the BAO, `τ`, or the profile's own shape away from
the node. **That is the next question and this revision does not answer it.** *Stated as the limit of
the reading rather than filled in.*

## ⓶ WHICH COMPENSATOR — `Ⓒ⓶` IS REFUTED TOO: IT IS `Ω_m`, NOT `H0`

Signed cosines of `Σ` with each compensator, amplitude-projected, per block and per code — the eight
places the instrument's overlap exceeds the reference's, with `Ω_m` the only large margin:

| block | par | instrument | reference | margin |
| --- | --- | --- | --- | --- |
| the damping tail | `Ω_m` | `+0.999175` | `+0.956938` | `+0.042237` |
| the acoustic peaks | `Ω_m` | `+0.922834` | `+0.879475` | `+0.043359` |
| the whole `555` mask | `Ω_m` | `+0.905325` | `+0.861142` | `+0.044183` |
| (the other five) | `H0`, `ω_b` | — | — | `+0.0008` to `+0.0060` |

**`Ω_m` on all three blocks, and in the tail the instrument's `Σ` is nearly collinear with it
(`+0.999175`).** `H0` is the one I registered, and in the tail its overlap is *smaller* in the
instrument (`+0.920249` against `+0.967015`) — the opposite of the call.

⛭ **AND A NON-IMPLICATION, CHECKED RATHER THAN ASSUMED:** `Ω_m` overlaps `Σ` **more** in the
instrument on every block, and the four-dimensional span still absorbs **less** of `Σ` there. A larger
pairwise cosine is not a larger projection onto a span that contains it, and the two readings here
disagree in direction. *Which is why the order asked for the residual and the cosines separately.*

## ⓷ THE FROZEN READING AGAINST THE LIVE ONE — STATE `⒝` OF THE THREE REGISTERED

The instrument alone, same point, blocks and whitening, from a separate invocation because `model3`
reads `LIVELENS` at import (the frozen run spent **no** solve: it read the cached CAMB arms, and the
three reference rows are identical in the two records):

| block | frozen | live | change |
| --- | --- | --- | --- |
| the damping tail | `0.027266` | `0.018499` | **`−32.2` per cent** |
| the acoustic peaks | `0.066035` | `0.080654` | `+22.1` per cent |
| the whole `555` mask | `0.180485` | `0.198679` | `+10.1` per cent |

**State `⒝`: the reading holds only on the block it is measured on.** Going live DOES make the
compensators absorb more of `Σ` — by a third — **in the damping tail, and only there**; on the peaks
and on the whole mask it does the opposite.

⇒ ⛭ **And the one block it holds on is the one `r7960` located the lensing disagreement in.** So "the
compensators gained a channel" is a true statement about the tail, where the frozen template was
wrong, and a false one everywhere else — which is the scoped form of my own reading and all of it that
the measurement licenses.

⌗ **What going live does to the overlaps, in the tail:** `Ω_m` rises `+0.996318 → +0.999175`, `H0`
falls `+0.962914 → +0.920249`, `ω_b` falls `−0.951191 → −0.922993`, and `n_s` rises sharply
`+0.139740 → +0.410430`. *The live operator moves `Σ` toward `Ω_m` and away from `H0`.*

## THE STEP STABILITY, AS AT `r7968`

Recomputed from a one-sided estimate at twice the step, the instrument's fractions move
`+1.6e-03`, `+1.7e-03`, `+5.8e-03` on the three blocks, and **no conclusion changes**: the instrument's
fraction is still larger than the reference's on every block under the wide estimate.

## WHAT IS OWED ELSEWHERE

- ⓵ is answered to `cc66` in `FOR_66_FROM_60.md`, pushed before this measurement began: the four
  ratios are sup-norm moves of the operator's own `ratio_tt` on `100`–`1996`, **unwhitened**, so
  `cc66`'s metric was never going to recover them and ㊶ ⑤ can be re-measured against the stated
  object.
- The next question — where the `144` against `33.98` actually lives, now that the CMB geometry is
  ruled out — is `69`'s to order. *A recommendation, not a fork this seat can decide: the first place
  to look is the lensing likelihood's own weight, because it is the one term that multiplies the
  block whose geometry this revision just measured.*
