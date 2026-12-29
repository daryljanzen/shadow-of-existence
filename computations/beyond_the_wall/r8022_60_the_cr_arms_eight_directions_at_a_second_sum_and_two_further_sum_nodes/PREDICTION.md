# `r8022` — the registration, written with the first polarisation batch already in flight

⚠ **When this file was written, three polarisation points were already solving.** That is stated
first because a registration written after the run has started is worth less than one written
before it, and saying so is the only thing that keeps it worth anything. The three in flight are
`H0p_S015`, `H0m_S015` and `OMp_S015`; the remaining **seventeen** of the twenty were not started.
*What follows is therefore a registration over seventeen points and a statement of expectation over
three, and the receipt reports the first batch's wall times beside the rest rather than folding them
in.*

## ⓪ What is being banked, and what is NOT being read

Order `r8021` (69): `①` the `cr` arm's eight directions at `Σ = 0.15`, polarisation and lensing, at
the matched setting; `②` two further `cr` sum nodes between `0.30` and `0.60`, polarisation and
lensing at each. **Twenty solves. `"Read no limit. cc66's (66) validates, and reads only if the
validation passes."`** So no response, no crossing, no χ², no limit is formed in this revision, and
the receipt asserts that nothing in this directory forms one.

## ① The cost band, registered

From `r8014`'s measured walls on the same eight directions at `Σ = 0.30`, same switches, same
machine class:

| leg | `r8014` at `Σ = 0.30` | registered here for `Σ = 0.15` |
|---|---|---|
| polarisation, three-wide | `1619`–`2234` s per point | **within a factor of `1.5` of that band** |
| lensing, one-wide | `2233`–`2462` s per point | **within a factor of `1.5` of that band** |

⛭ **The direction of a surprise is named in advance.** A LOWER sum means a smaller `y(1)` and a
lighter hierarchy, so if anything the solve should be no slower than at `0.30`. ⇒ **A wall
materially ABOVE the band would be the surprise**, and would mean the sum is not the only thing that
changed. A wall below it is expected and is not evidence of anything.

For `②`'s four points the band is the same two rows, because a centre point is a direction point
with no step.

## ② The silent-failure modes, named before they can be explained away

⒜ **The three switches the `lcdm` arm does not carry.** `LEAFGEOM=1 LEAFSCALES=1 ZSTART=3e7`. Drop
any one and the twenty are a different instrument's points, and the bank is quietly wrong rather
than visibly missing. *`r8014`'s `PREDICTION.md` named this and it is named again, because the
generator is a copy of that one and a copy is exactly where a dropped switch hides.*

⒝ **The knob that was never typed.** `r8018`'s `⓪` found no generator in the corpus ever passed
`DNEFF` on an `ARM=cr` line: every `cr` point sat at the default of its day. This generator TYPES
it. ⇒ **Each of the twenty must record `DNEFF = 0.04437234493939579` as its own value**, and on the
lensing side that is only possible because this revision adds the key to the recorder. A lensing
point that records no `DNEFF` is a failure of this item, not a quirk of the recorder.

⒞ **The direction carried by a file name.** With the `run_pol` change in, each polarisation
direction point must state its own `CRH0/CROM/WBH2/NS` at exactly `±1` grid step in exactly ONE
coordinate with the other three at the centre. *Until `r8018` this was checkable only by inference
from the recorded background. If the four do not appear, the change did not reach this grid.*

⒟ **The node that is not where it says.** `0.375` and `0.525` must appear as the points' own `MNU`,
and must bisect the two gaps the ladder actually has — read off the banks at receipt time, not off
this file.

## ③ What would make this item fail rather than merely surprise

* any of the twenty missing, or `rc != 0`;
* any point whose own record contradicts the matched setting;
* a polarisation direction point that does not state its own direction;
* a lensing point with no `DNEFF` key;
* anything in this directory that reads a limit, a crossing or a response.
