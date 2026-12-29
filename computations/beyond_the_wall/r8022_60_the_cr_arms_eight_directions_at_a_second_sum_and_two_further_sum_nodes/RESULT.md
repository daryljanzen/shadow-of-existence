---
kind: RESULT
revision: r8022
node: 60
---
# r8022 (60) — THE `cr` ARM'S EIGHT DIRECTIONS AT A SECOND SUM, TWO NEW LADDER NODES, AND THE POLARISATION LEG STATING ITS OWN DIRECTION

Order `r8021` (69) `①`: *bank `cr`'s eight directions at `Σ = 0.15` on both grids at the matched
setting, with the `run_pol` change in, polarisation three-wide and lensing one-wide, committing each
point with its wall time.*  Order `r8021` `②`: *two further `cr` sum nodes between `0.30` and `0.60`,
at the sums that fill the existing ladder's widest gap in that range — **named in the reply before
solving**.*  And: ***"Read no limit. cc66's (66) validates, and reads only if the validation passes."***

⛔ **NO LIMIT, CROSSING, RESPONSE OR χ² IS FORMED HERE.**  The receipt's `Ⓘᵃ` asserts that nothing in
this revision's directory names a reading entry point.

## ⓪ᵃ THE TWO NODES, NAMED BEFORE SOLVING — AND WHY THE ORDER'S "WIDEST GAP" HAD NO UNIQUE ANSWER

The order asks for the sums that fill *the* widest gap in `0.30`–`0.60`.  Read off the banks
themselves rather than off a memory of the ladder, every `cr` sum node on the matched rung sits at

`0.06` · `0.15` · `0.30` · `0.45` · `0.60`

so inside `0.30`–`0.60` there are **two** gaps and they are **the same width**, `0.15` each.  The
order's definite article has no referent: there is no single widest gap, there is a tie.  ⇒ This seat
decided the fork rather than routing it, as the standing rule directs, and took **one node per gap,
each at its gap's midpoint**:

| | |
|---|---|
| **`Σ = 0.375`** | midpoint of `0.30`–`0.45` |
| **`Σ = 0.525`** | midpoint of `0.45`–`0.60` |

which leaves `0.30` · `0.375` · `0.45` · `0.525` · `0.60` **uniform at `0.075`** across the whole
interval the order names.  Filling either gap twice would have left the other at `0.15` and bought a
resolution the ladder cannot use.  Both sums were named in `FOR_66_FROM_60.md` before the first node
was solved, and the receipt's `Ⓕ` re-reads the ladder off the banks to confirm the uniformity rather
than restating it.

⌗ *The tag convention is extended from three digits to four — `_S0375`, `_S0525` — because a
three-digit tag cannot write either sum without being read as a different, coarser one already on the
ladder.  A tag is a name, and these are the first sums on this ladder that three digits cannot write.*

## ⓪ᵇ THE ORDER PINS A BLOB THAT ITS OWN `run_pol` REQUIREMENT HAD ALREADY MOVED

The order pins the instrument blob `3b163851…` **and** requires the `run_pol` change in.  Both cannot
hold: the change landed at `r8018`, and moving it moved the blob to `d3ccd438…`.  The two are not
independent requirements, they are the same requirement read at two times.

So the contradiction was settled by reading what the change actually is.  Its complete set of
non-comment added lines is four keys in the config the point records —

```
'CRH0': float(CRH0), 'CROM': float(CROM), 'WBH2': float(WBH2), 'NS': float(NS)
```

— four bare `float(<name>)` entries in the switch snapshot and **nothing else**: no term, no
threshold, no loop bound, nothing a solve reads.  The change is metadata-only, so the blob moved
without the instrument moving.  ⇒ **The twenty were solved at `d3ccd438…`**, the later blob, and the
receipt's `Ⓗᵃ`–`Ⓗᵇ` assert that the four stepped parameters appear in the snapshot alone and each as a
bare `float`, so that the reading above is checked by the receipt rather than asserted in prose.

## ① THE EIGHT DIRECTIONS AT `Σ = 0.15` — SIXTEEN POINTS, ALL `rc=0`

One direction at `±1` grid step per point, the other three at zero, from `r7884`'s own `cr` centre
`H0 = 68.570730`, `Ω_m = 0.291246`, `ω_b = 0.021643`, `n_s = 1.015066` with steps `2.0`, `0.0150`,
`0.0008`, `0.020`, every point carrying `DNEFF = 0.04437234493939579` and `Y_He` from
nucleosynthesis.

| direction | polarisation, three-wide | lensing, one-wide |
|---|---|---|
| `H0m` | `2309` s | `2545` s |
| `H0p` | `2309` s | `2474` s |
| `OMm` | `2308` s | `2502` s |
| `OMp` | `2308` s | `2458` s |
| `WBm` | `2314` s | `2454` s |
| `WBp` | `2313` s | `2532` s |
| `NSm` | `1744` s | `2428` s |
| `NSp` | `1743` s | `2478` s |

## ② THE TWO NEW NODES

| node | polarisation, three-wide | lensing, one-wide |
|---|---|---|
| `Σ = 0.375` | `1817` s | `2473` s |
| `Σ = 0.525` | `1818` s | `2591` s |

Each records its own `MNU` at the sum its tag claims and the arm's centre on all four stepped
parameters, so a node is readable as a node from the point alone.

## ③ THE REGISTERED DIRECTION OF SURPRISE IS FALSIFIED — SIXTEEN OF SIXTEEN, AND INSIDE THE TOLERANCE

`①` of `PREDICTION.md` registered the band as a factor of `1.5` around `r8014`'s walls at `Σ = 0.30`
and **named the direction in advance**: a lower sum is a smaller `y(1)` and a lighter hierarchy, so
the solve *"should be no slower than at `0.30`"*, and **a wall materially above the band would be the
surprise**.

Every one of the twenty is inside the factor-of-`1.5` band, so **the item does not fail**.  But the
*direction* is wrong, and not marginally: **every single one of the sixteen directions is slower than
the same direction at `Σ = 0.30`** — sixteen of sixteen, by `0.49` to `13.97` per cent, with the
comparison read out of `r8014`'s own `done.txt` records rather than retyped.

| | `r8014` at `Σ = 0.30` | here at `Σ = 0.15` |
|---|---|---|
| polarisation, eight directions | `1619`–`2234` s | `1743`–`2314` s |
| lensing, eight directions | `2233`–`2462` s | `2428`–`2545` s |

Five of the eight lensing directions sit above `0.30`'s maximum outright, and the cheapest of the
eight sits only `34` s below it inside a band whose own width at `0.30` was `229` s.

⌗ *Recorded as a falsification rather than smoothed over, and carried as the receipt's `Ⓓᵈ` so that
it would fail if it were false.  The registration's reasoning was about the hierarchy's weight; the
measurement says the solve's cost at these sums is not set by the hierarchy's weight, and the lighter
one costs slightly more throughout.  Nothing here reads WHY, and the band was tolerant enough that
nothing is re-solved — but the stated reasoning did not survive its own test.*

## ④ THE TILT DISCOUNT IS THE POLARISATION LEG'S, AND IT SURVIVES THE CHANGE OF SUM

`r8014` found the tilt pair the cheapest on polarisation and not the cheapest on lensing, and read
that as a property of the polarisation leg's own work rather than of the arm or of the sum.  **That
reading holds at the second sum.**

- On polarisation at `0.15` the tilt pair is `1743`/`1744` s against `2308`–`2314` s for the other
  six — a **`24` per cent** discount, the same structure `0.30` showed.
- On lensing at `0.15` the eight span `2428`–`2545` s, a spread of **`4.8` per cent**, and the tilt
  pair does not sit apart in it: `NSm` is the cheapest of the eight and `NSp` is mid-pack, a
  difference of `50` s inside a spread that small.  ⇒ **There is no direction structure on the lensing
  leg at all**, at either sum; the structure is polarisation's alone.
- The nodes sharpen it from the other side, and they part the two legs again.  A node is a centre
  point, so it carries no step.  On **polarisation** it costs `1817`/`1818` s, **`21` per cent below**
  a stepped point at `0.15` and still above the tilt pair — so that leg's cost moves with *what is
  being stepped*.  On **lensing** it costs `2473`/`2591` s, both above the cheapest direction and the
  upper one the most expensive point of all twenty — so that leg's cost does not move with the step
  but *does* move with the sum.
- ⚠ **Two points is not a trend and is reported as two points.**  The lensing nodes are the only place
  in the twenty where cost tracks the sum, the ordering is right but the sample is `2`, and nothing
  here reads a cause.

## ⑤ THE POLARISATION LEG STATES ITS OWN DIRECTION FOR THE FIRST TIME

`r8014`'s `③` reported the asymmetry as the weaker half of that revision: a lensing point recorded
its own `CRH0/CROM/WBH2/NS` and so its direction could be READ off it, while a polarisation point's
direction was carried by its file name and recoverable only by INFERENCE from the recorded
background.  `r8018` made the generator change; `r8021` ordered it used.  ⇒ **Here, for the first
time, each of the eight polarisation direction points states its own four stepped values**, each at
exactly `±1` grid step in exactly one coordinate with the other three at the centre.

The receipt keeps **both** readings side by side — `Ⓒᵃ` reads the direction off the lensing points,
`Ⓒᵇ` reads it off the polarisation points, and `Ⓒᶜ` keeps `r8014`'s background-bracketing inference
alive beside them — so that the new reading is checked against the old one rather than replacing it
untested.

## ⑥ THE KNOB THAT WAS NEVER TYPED, NOW TYPED ON BOTH LEGS

`r8018`'s `⓪` found that no generator in the corpus had ever passed `DNEFF` on an `ARM=cr` line.
This generator types it on both legs — the receipt's `Ⓔᶜ` pins the generator's source at exactly two
occurrences, one per leg — and on the lensing side that is only possible because this revision adds
`DNEFF` to the point recorder's own name tuple, additively and conditionally.  All twenty record
`DNEFF = 0.04437234493939579` as their own value, and `Ⓔᵈ` reads the key off the recorder's own parse
tree rather than off its prose.

⚠ **The two changes are not the same change and the controls say so separately.**  `r8014`'s
polarisation bank carries none of the four stepped keys, which is what makes `Ⓒᵇ` a measurement of the
`run_pol` change (`Ⓥ①`); its lensing twin states no `DNEFF` at all, which is what makes `Ⓔᵇ` a
measurement of the recorder change (`Ⓥ④`).  Its polarisation points, by contrast, **already** carried
`DNEFF` — that leg never lacked the key, only the four coordinates — so a control that claimed `r8014`
carried neither would have been false on half the bank.

## WHAT IS AND IS NOT CARRIED FORWARD

- Twenty points under four bank directories, each committed with its wall time in that directory's own
  `done.txt` as it landed, so another seat could start on the polarisation sixteen before the lensing
  four finished.
- The ladder in `0.30`–`0.60` is now uniform at `0.075`.
- ⛔ Nothing is read off any of them here.  `cc66`'s `(66)` validates, and reads only if the
  validation passes.
