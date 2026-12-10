# r7974 (60) — REGISTERED BEFORE ANY FIGURE OF THIS REVISION IS TAKEN

*On order `r7973` ⓵–⓷. Committed and pushed ALONE before one line of the measurement runs.*

## ⓿ WHAT IS ALREADY FIXED, AND WHAT I MAY NOT ASSUME

- `r7973` merged `r7972` and took its four refutations, the tail withdrawal and the FOURPI matching.
  **The question is now one question: two fits of the same data put `Σ`'s minimum `105.218638` meV
  apart** — the instrument's at `+0.060` eV, the reference's unconstrained vertex at `-0.045219`.
- ⛔ **And the order names the weakness in my own number: `0.060` is EXACTLY A NODE**, so the
  instrument's minimum is known only to the node spacing — `0.03` below it and `0.04` above it.
  *Every figure of `r7972` ⓷ that rests on `0.060` rests on that spacing.*
- Already of record and READ, not re-solved: the instrument's profile on `15` nodes with the live
  operator (`r7966`'s refined `calibrated` column, minimum at `0.06`, crossing `144.05273268` meV);
  its halved-model Fisher width `0.05133056` and three-point curvature `815.4885` per eV²; the
  reference's `free` profile at `0 / 0.03 / 0.05 / 0.1` eV with all four terms at every node and its
  re-minimised parameters there (`cc66`'s `r7939`), crossing `33.98025606` meV.
- ⛭ `cc66`'s `㊸ ②` warns the reference profile has no usable two-sided curvature at its boundary
  minimum. **That is consistent with `r7972`'s `BOUNDARY` term and I do not treat it as a correction.**
- The amplitude-convention question I routed is now `cc66`'s `㊹ ①` and is NOT mine to answer here.

## THE BOUND, and the STOP

- **Ⓑ⓵ ZERO CAMB SOLVES.** The enriched profile is bank interpolation in `Σ` plus the closed
  envelope's own minimisation, which is what `r7966` spent on its four extra nodes. ⌗ *If any part of
  this revision turns out to need a solve, it is declared as an amendment and not absorbed.*
- **Ⓑ⓶ ONE enriched run of the calibrated column, and ONE only.** If it exceeds `3000` s it is
  reported as NOT COMPLETED rather than re-run; a long job is never re-run for reassurance.
- **Ⓑ⓷ The reference side is READ** from `cc66`'s banked `r7939` nodes throughout. I re-solve nothing
  of another seat's code, and the FOURPI halving is not applied to it.
- ⛔ **Ⓢ THE STOP: the enriched profile must reproduce the four landed nodes it shares with the record
  (`0`, `0.03`, `0.06`, `0.1`) to `1e-6` relative in `Δχ²`.** If it does not, the enrichment changed
  the instrument rather than the mesh, and **nothing else in this revision runs.**

## THE CALLS — STRONG unless marked, every negative reachable

**Ⓜ item ⓵, locating the minimum:**
- **Ⓜ⓵ STRONG.** The calibrated column is re-read with nodes added at `0.015 / 0.03 / 0.045 / 0.075 /
  0.09` eV, with the live operator and the FOURPI halving as the crossing is read, and `Σ_min` and the
  TWO-SIDED curvature at it are taken from the enriched set with the new spacing stated.
- **Ⓜ⓶ WEAK — I expect the minimum to move DOWN but to stay inside `[0.030, 0.075]`**, because the
  coarse profile's neighbours are asymmetric in that direction (`0.3144` at `0.03` against `0.7224`
  at `0.1`) and its own local parabola already puts the vertex at `+0.057853`. *Negatives, reachable
  and enumerated: ⒜ it lands above `0.075`; ⒝ it lands below `0.030`, which would put the instrument's
  minimum within a node of the reference's boundary and would shrink the whole `LOCATION` term; ⒞ the
  enriched profile DIPS — more than one local minimum — which is reported as a dip and as NO single
  minimum, and then `Σ_min` is not a number this revision may quote.*
- **Ⓜ⓷ STRONG.** The curvature at the located minimum is reported beside BOTH existing estimates —
  the coarse three-point `815.4885` per eV² (`σ 0.04952290`) and the halved Fisher's `0.05133056` —
  and the comparison is stated as agreement or disagreement, not averaged.
- **Ⓜ⓸ STRONG.** If `Σ_min` moves at all, **every figure of `r7972` ⓷ that rests on `0.060` is
  restated on the new value in the same push** — the `LOCATION` term, the `105.218638` meV separation
  and the four shares — and the old ones are marked as superseded rather than left standing.

**Ⓤ item ⓶, the pull term by term, both codes:**
- **Ⓤ⓵ STRONG.** Between `Σ = 0` and each code's OWN minimum, along each code's own profile, the
  change in `χ²` split into CMB, lensing, BAO and the `τ` prior. The instrument's split is taken at
  the banked minimiser with `L7864.attach` applied exactly as the calibrated column applies it, which
  is `r7972` ⓸'s own control; the reference's is read from `r7939`'s `free` points.
- **Ⓤ⓶ WEAK — I expect BAO to be the term that carries the instrument's minimum above zero** (it is
  in CREDIT at the crossing, `-0.954608` of the `2.71`) **and the CMB to be the term that pins the
  reference's at the boundary** (it leads there at `57.511161` per cent). *Negative, reachable: either
  is carried by a different term, reported as measured.*
- **Ⓤ⓷ STRONG.** One sign convention, stated before any number: a term PULLS the minimum up if its
  own `χ²` FALLS between `Σ = 0` and the minimum, and the four terms are required to sum to the
  profile's own `Δχ²` at that point.

**Ⓦ item ⓷, the parameter that carries it:**
- **Ⓦ⓵ STRONG.** The re-minimised parameter shifts at the instrument's located minimum against
  `Σ = 0` on its own profile — `H0`, `Ω_m`, `ω_b`, `n_s` and `τ` — and the same five from the
  reference's own profile, in each code's own units with the conversion stated.
- **Ⓦ⓶ WEAK — I expect `Ω_m` to be the parameter the BAO term moves, and to move in OPPOSITE
  directions in the two codes.** *Negative, reachable: the two move the same way, or another
  parameter carries the BAO change.*
- **Ⓦ⓷ STRONG.** Whichever parameter it is, the finding is checked against `r7972`'s own record that
  the instrument's `Σ`–`Ω_m` correlation has the opposite sign to the reference's, and either
  confirms that record or restates it as superseded.

**Ⓥ the verdict:**
- **Ⓥ⓵ STRONG.** One sentence naming what puts `Σ` above zero in the instrument and what holds it
  below zero in the reference, with the figure that decides it, and naming what is left unexplained.

⌗ *Nothing here re-opens the tail withdrawal, the FOURPI matching or `r7972`'s decomposition except
through `Ⓜ⓸`, which restates them on a better-located minimum if the minimum moves.*
