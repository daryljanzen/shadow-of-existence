# r7954 (60) — REGISTERED BEFORE ANY MEASUREMENT

Order `r7953` rules the `r7952` fork ⓵ and orders ① the repair plus a bank-reproduction gate in the
FAST tier, ② every receipt and record that pins `model3`'s bytes or outputs re-baselined in the same
revision, ③ the crossings and the Gauss–Newton row re-read, ④ then the damping's share. With a stop
rule: **if any crossing moves by more than `20` meV, stop after ③ and report.**

## WHAT I HAVE ALREADY READ, SO NO CALL BELOW IS SECRETLY INFORMED

- `model3.py:163-164` — `g[k] = (mp - mm)/(2 * R.STEP[k])`, `h[k] = (mp - 2*b + mm)/R.STEP[k]**2`.
  The repair replaces the divisors with `2.0` and `1`.
- `model3.py:370-374` (`phys`), `:382` and `:406` (`chi2` and `chi2_barrier` feeding the BAO term),
  and `chi2_barrier`'s `|x4| <= 6` — the three readers that already take `x4` in steps.
- `r7952`'s `units.json` — `binned` reproduces the banked `NSp` to `2.220e-16` as a physical offset
  and misses it by `635.6105` at `v = 1`; the two candidate points are `3.8778` per cent apart in
  `Omega_m`; `sd(x4[OM]) = 0.006577`.
- **Six receipts call `Model3` live** and so can move: the sum-information one, the
  local-degeneracy one, the correlations one, the `FOURPI` spread one, the unlensed-flatness one,
  and the local-response one. **Ten more name `model3` only in prose or read records.** No receipt
  pins `model3.py` by a blob hash — the one line that mentions its bytes says they are KEPT, which
  is a statement about `r7860`'s repair and not a pin.
- **The fast tier's gate list is a hand-written `for g in ...` loop in `.github/workflows/gates.yml`**,
  which this seat may not edit, and `scripts/run_fast_job.sh` parses that same loop. `sweep_gates.sh`
  runs every `corpus/check_*.py` and nothing else.
- The figures to beat, from the order: calibrated `200.04`, minimised `200.82`, held `144.93` /
  `163.77` / `127.68`, against the reference's `33.98` / `31.26` / `31.87` / `30.19`.

## Ⓡ — THE REPAIR AND ITS GATE

- **Ⓡ⓵ STRONG.** With the two divisors removed, `binned` at `v = ±1` reproduces EVERY banked
  direction's spectrum to round-off — all four of `H0`, `OM`, `WB`, `NS`, both signs, at the
  operator grid's zero sum. *Reachable negative:* any direction missing by more than `1e-12`
  relative.
- **Ⓡ⓶ STRONG.** And the gate is FAILABLE, shown by running it against the pre-repair
  coefficients: it goes red there and green after. *Reachable negative:* it passes on both.
- **Ⓡ⓷ NO CALL, A BLOCK I CANNOT CLEAR.** The order says the gate must sit in the FAST tier. The
  fast tier's list is in `gates.yml`, which is outside this seat's scope, so the gate is written as
  `corpus/check_*.py` — which `sweep_gates.sh` picks up at once — and the one-token addition to the
  fast list is routed to `69` with its patch. I will not edit that file.

## Ⓑ — WHAT MOVES, AND WHAT DOES NOT

- **Ⓑ⓵ STRONG.** The CMB term as a function of PHYSICAL `Omega_m` is the SAME function before and
  after: at the same physical point the binned spectrum agrees to round-off. *Reachable negative:*
  it does not, which would mean the repair changes the model and not only its labelling.
- **Ⓑ⓶ STRONG.** So what moves is where things are evaluated: at the old stored `x4` the two terms
  were `3.8778` per cent apart in `Omega_m` and after the repair they are at one point, exactly
  `phys`'s. *Reachable negative:* a residual separation above round-off.

## Ⓒ — THE CROSSINGS, AND THE STOP RULE

- **Ⓒ⓵ WEAK.** At least one crossing moves by more than `5` meV, because the BAO term — a function
  of `Omega_m` alone once `r_d` is minimised — was being read `3.88` per cent away from where the
  CMB term sat, which is many times its own width. *Reachable negative:* every crossing moves by
  less than that.
- **Ⓒ⓶ WEAK, AND IT IS THE ONE THAT DECIDES WHETHER I STOP.** NO crossing moves by more than `20`
  meV, because Ⓑ⓵ says the CMB term's constraint on physical `Omega_m` is untouched and only the
  BAO co-location and the barrier change. *Reachable negative:* one moves by more, in which case I
  stop after ③ and report rather than taking ④.
- **Ⓒ⓷ WEAK.** The direction is a WEAKENING of at least the calibrated crossing — it moves UP, not
  down — because a BAO term pulled to the wrong `Omega_m` was adding curvature the fit did not
  earn. *Reachable negative:* it moves down, or does not move.
- **Ⓒ⓸ NO CALL.** The Gauss–Newton row's `H0` and `Omega_m` entries. Reported, not called: `r7944`'s
  `-0.066` was read on the same mislabelled vector and I will not guess which way it lands.

## Ⓓ — THE RE-BASELINE

- **Ⓓ⓵ STRONG.** Exactly the six live callers can move and the ten record-readers cannot, so a
  re-run of all sixteen before any edit and again after locates every moved figure. *Reachable
  negative:* a receipt outside the six moves, which would mean a record I classified as read-only
  is recomputing.
- **Ⓓ⓶ NO CALL.** How many figures move, and in which of the six.

## THE GUARDS THIS REVISION IS MOST LIKELY TO TRIP

- *A gate must assert the clause its argument reasons FROM.* Ⓡ⓶ is the failability of the new gate
  shown rather than asserted — the thing `r7952` could not have caught because no cosine moves.
- *A defence against a paper state changing has to ENUMERATE the states it may produce.* Ⓒ⓶ and Ⓒ⓷
  are stated as a disjunction with the stop rule's own threshold, not as a single pin.
- *Before two stretches are identified by a label, check how many-to-one the label is.* Ⓓ⓵ is that
  check done on "a receipt that names `model3`": sixteen name it, six call it.
