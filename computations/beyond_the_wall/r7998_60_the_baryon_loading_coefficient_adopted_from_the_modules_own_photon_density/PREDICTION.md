# r7998 (60) — REGISTRATION ONLY

**Ruling 1 of `r7997`: `R`'s coefficient repaired from the module's own photon density, as `ORPHYS`
was.** Written and pushed ALONE, before any number of this revision is taken.

Order `r7998` (69), on the merge of `r7996`:
- ① ruling 1 — `R`'s coefficient — **with its reds enumerated by REACHABILITY, not by name**;
- ② ruling 2 (helium and He III) once `cc66`'s (56) ① lands;
- ③ ruling 4 (the literal epoch retired);
- ④ ruling 5 (the limit of record again, and what pulls `Σ_min` to `0.150`);
- carried: the fit-derived rows of the enumeration, re-derived on the instrument after ① to ③.

**This revision is ① alone.** ② is blocked on a bank that is not here. ③ moves the history solve
seven hundred lines, and `r7993`'s ruling — one change to a shared instrument at a time — is the
same clause that keeps it out of this one. ④ reads the instrument ① to ③ produce, so it cannot be
read before them. Each later item gets its own revision and its own registration.

Every call is declared STRONG (a reachable negative that would refute it) or WEAK. Refuted calls go
through the record's own `r(name, held, restated_by, got)` and print `[REFUTED]`; none is dropped.

---

## ⓪ WHAT IS ALREADY MEASURED, AND WHAT IS THEREFORE NOT A PREDICTION HERE

`r7996` ③ measured this defect and took the counterfactual in a `finally` without repairing
anything. Those numbers are **data this revision inherits, not calls it is making**:

- the module forms `R` with `31500/(T/2.7)^4 = 30337.57513792605`;
- `3/(4 ω_γ) = 30327.839906569996` at the module's own `ω_γ = 2.4729753332598068e-05`;
- so `R` is high by `+3.209976e-04` relative and `c_s` low by `6.125754e-05` at the epoch;
- `rs_from(1e9)` with the coefficient formed from the module's own photon density is
  `145.12216372521738` against the reference's converged `145.12008981415832`.

⇒ **The call this revision makes about those four is only that the ADOPTED switch reproduces them**
— that the thing landed is the thing measured, and not a second construction that happens to point
the same way. That is Ⓐ③, and it is the one call whose failure would mean the repair is not the
repair that was ruled on.

---

## Ⓐ THE REPAIR AND ITS OFF END

- **Ⓐ① STRONG.** The new switch's OFF end is the landed instrument **byte for byte** on the stated
  row set, as `ORPHYS=0` and `YHE=0` are. Refuted by any differing byte on any row.
- **Ⓐ② STRONG.** With the switch ON, `RB_REC` falls by `3.20895e-04` relative to the landed value
  (the reciprocal of the registered excess, `1 - 1/(1+3.209976e-04)`), to within `2e-08`. Refuted by
  a relative change outside that window — which would mean the coefficient I formed is not
  `3/(4 ω_γ)` on the module's own `ω_γ`.
- **Ⓐ③ STRONG.** `rs_from(1e9)` with the switch ON reproduces `r7996` ③'s counterfactual,
  `145.12216372521738`, to `≤ 1e-12` relative. ⇒ `+1.4291e-05` against the reference, from
  `-1.6487e-05`. **This is the call that identifies the landed repair with the measured one.**
- **Ⓐ④ STRONG.** `c_s` at the epoch RISES by `6.125754e-05` relative, to within `1e-08` — the
  partner of Ⓐ②, and roughly half of it, because `c_s = 1/sqrt(3(1+R))` and `R/(1+R) ≈ 0.38` at the
  epoch, so the registered `6.13e-05` is already `0.5 · 3.21e-04 · R/(1+R)` and the arithmetic has
  to close. Refuted by a rise outside the window, or by a FALL.
- **Ⓐ⑤ STRONG, and it is a structural call, not a numerical one.** The two switches are
  **independent**: `ω_γ` is a property of the measured temperature and does not depend on how the
  radiation total was formed. So with the new switch ON, `RB_REC` takes the SAME value whether
  `ORPHYS` is `1` or `0`, while `OR` differs between those two runs. Refuted if `RB_REC` moves with
  `ORPHYS` — which would mean I had reached the photon density through the repaired total instead of
  forming it, and the repair would then carry `ORPHYS`'s own correction a second time.
  ⌗ *This is the one place the implementation can go wrong quietly: `OG_H2_PHYS` is currently formed
    INSIDE the `ORPHYS` branch, so at `ORPHYS=0` the name does not exist. The repair must form it
    where both switches can reach it, and Ⓐ⑤ is what proves it did.*
- **Ⓐ⑥ STRONG.** `RBFAC` still composes: with the new switch ON and `RBFAC=2`, `RB_REC` is exactly
  twice its `RBFAC=1` value. Refuted by any other ratio — the failure `ORPHYS` was built to avoid,
  an absolute re-forming that discards the scan knob.

---

## Ⓑ THE REDS, ENUMERATED BY REACHABILITY

The thirteenth red of `r7996` was found by name and the name was the wrong instrument. So the
enumeration here is **by execution**: the candidate set is every receipt and record that the flipped
default can reach, and membership is decided by RUNNING it on both ends of the switch and comparing,
not by whether its source contains the string `RB_REC`.

- **Ⓑ① STRONG.** The reachable set is **not** the name set: at least one receipt changes under the
  flipped default without mentioning `RB_REC`, `31500` or `RBFAC` anywhere in its source. Refuted if
  the two sets coincide — in which case the grep would have been sufficient and I should say so.
- **Ⓑ② WEAK.** The reachable set has fewer than twelve members. Registered as a bound because I do
  not know the number and will not pretend the measurement is a prediction.
- **Ⓑ③ STRONG.** Every member is repaired by RE-BASELINING against the repaired instrument, and
  none by loosening a tolerance. Refuted by any tolerance widened in this revision.

---

## Ⓒ WHAT IT MOVES, AND WHAT IT DOES NOT

- **Ⓒ① STRONG.** The repair does **not** close the damping scale's `-0.157` per cent. `r7996` ③
  attributed `100.28` per cent of that remainder to the opacity — helium above the epoch — and a
  coefficient in `R` is a different quantity. After the repair `k_D`'s disagreement stays within
  `0.01` (in those per-cent units) of `-0.157`. Refuted by a move larger than that, which would mean
  ③'s attribution double-counted.
  ⌗ *`R` DOES enter the diffusion integrand, through its `R^2/(1+R)` term, so the prediction is that
    the move is small and not that it is zero. A measured zero would also be a surprise worth
    saying.*
- **Ⓒ② STRONG.** `H(z)` does not move at all: `R` is not in the expansion rate. The `9.825e-10`
  agreement of `r7996` Ⓘ② is reproduced unchanged, bit for bit. Refuted by any change.
- **Ⓒ③ WEAK.** `l_A` moves by about `-1.4e-05` relative — `r_s` shrinks and `l_A = π D_M/r_s`
  grows, so the sign is opposite to `r_s`'s and the magnitude is `r_s`'s, because `D_M` does not
  move. Weak because `r_s` here is the ruler's own `rs_from` at the epoch, not the `1e9` convergence
  limit Ⓐ③ reads, and the two need not agree to the last digit.
- **Ⓒ④ STRONG.** The overshoot does not reverse under the convergence limit: `+1.4291e-05` at
  `1e9` is an overshoot of the reference and stays positive at `1e8` as well. Refuted by a sign
  change between the two limits, which would make `r7996` ③'s "slightly overshoots" an artefact of
  where the integral was stopped rather than a statement about the coefficient.

---

## Ⓓ THE ONE-STATE RULE

The printed figures and quote pins that read `r_s`, `l_A` or the comb are the order's **carried**
item, not this one. This revision states which of them the repair moves and leaves them for the
re-derivation after ③, because re-deriving them twice — once now and once after the epoch is retired
— would spend the turn on numbers the next revision replaces.

- **Ⓓ① STRONG.** No ledger row, figure pin or quote pin whose value this repair moves is left
  asserting the pre-repair value: each is either re-baselined here or named in the RESULT as carried
  with its measured move. Refuted by a green that passes because nothing looked.
