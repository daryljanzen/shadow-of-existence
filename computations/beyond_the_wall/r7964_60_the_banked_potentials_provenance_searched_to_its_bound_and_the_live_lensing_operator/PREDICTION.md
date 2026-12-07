# r7964 (60) — REGISTERED BEFORE ANY SOLVE

Order `r7963` rules the fork as this seat recommended: **⓶ first, a bounded search over the four
unrecorded switches with a hard stop, then ⓵ if it does not land.**  This file registers the
BOUND, the STOP and the calls before one source solve is spent.

## ⓿ WHAT THE RECORD ALREADY SETTLES, so the search is not over four free switches

Read off the committed files, not assumed.  Each line names where it is read.

1. **The bank's own source is identified by digest, not by name.**
   `r7884_60_*/_legs/pp_full/lcdm_S000.json` is byte-identical to
   `bank/phiphi_grid_eta4000_bvel1_primnorm1/lcdm_S000.json` **and** to
   `bank/phiphi_grid_eta4000_bvel1_primnorm1_nufd_only/lcdm_S000.json`, and to no other committed
   grid.  Those two agree at this tag because `NUFD` is the Fermi-Dirac closure of a MASSIVE
   species and the tag is `MNU = 0.00`, where the species is exactly massless.
2. **So `BVEL` and `PRIMNORM` are not unknown: both are `1`.**  The two grids' own generators,
   `r7860_60_*/gen_phiphi_bvel1_primnorm1.sh:40` and `r7870_60_*/gen_phiphi_nufd_only.sh:50`, pass
   `BVEL=1 PRIMNORM=1` for the `lcdm` arm, and the directory names carry the same declaration.
   ⌗ *This is the declaration `r7926`'s units repair already read, applied to provenance.*
3. **The bank's silence about them is a property of the WRITER, not evidence of a default.**
   `phiphi_point.py`'s `switches` record is `{k: os.environ[k] ... if k in os.environ}` over a
   21-key list, and `BVEL`/`PRIMNORM`/`NUFD` are on a line that commit `feb88bb3d` (r7884) ADDED.
   The bank predates that commit, so the nine keys it holds are exactly the subset of the OLD list
   that the `lcdm` arm sets — which is what it holds, key for key.  ⇒ The absence is explained, and
   it carries no information about the switch's value.
4. **`NKP`, `KMIN`, `KMAX` are the module's own defaults, and the module has not moved.**
   `phiphi.py:49-51` reads `NKP = 220`, `KMIN = 2e-4`, `KMAX = 1.0` from the environment, no
   generator sets any of the three, and `git diff 747755114 HEAD` is EMPTY for both `phiphi.py`
   and `growth_kdep.py`: today's writing modules are byte-identical to the ones that wrote the
   bank.  `phiphi_point.py` differs by the 10 additive lines of read 3 alone.
5. ⇒ **One dimension is left live, and it is the one the order's four commits name: the SOLVER.**
   `ACOUSTIC_two_arm.py` is `+565 / -18` since `75dc06466` (r7860), and the 18 deleted lines are
   not bookkeeping: they are `_rt` (the stack), `Onv`, `sig`, and `Php` — the potential's own
   derivative — on both the full and the handover paths.  `phi_shape` reads `Y[:, 6]`, which is
   that potential.  So the question is whether every change since the bank is inert **at the
   bank's own switches**, where `NUFD`, `NUPERT`, `NUPARTS`, `NUCA`, `NUHIER` and `FOURPI` are all
   unset and only `BVEL` is on.

## THE BOUND, and the STOP

⌗ One source solve is about `450` s and dominates everything else, so the bound is counted in
SOLVES and not in candidates.

- **Ⓑ The bound: at most FOUR solves**, in this order, stopping at the first that lands:
  ⒜ today's tree at the bank's own declared environment (`BVEL=1 PRIMNORM=1 NOPROJ=1 NK=4
     ETAREF=4000` plus the nine recorded switches, `NKP` default);
  ⒝ today's tree at ⒜ but with `NUFD=1` as well, which read ⓿.1 says must be inert here — so this
     solve is a CONTROL on read ⓿.1 and not a new candidate;
  ⒞ the solver at `75dc06466` (r7860, the bank's own commit) in a detached worktree, same
     environment as ⒜;
  ⒟ the solver at `027f02460` (r7854, where `BVEL` landed), same environment as ⒜.
- **Ⓢ The stop: when the fourth solve is read, or at 45 minutes of solve time, whichever comes
  first, ⓶ is declared FAILED and ⓵ begins.**  No fifth solve, no widening to `NKP`, and no search
  over `PRIM_AS`/`PRIM_KPIVOT` — a constant cannot repair a tilt, which `r7962`'s `Ⓞ⓼` measured.
- **Round-off is `max |live/banked − 1| < 1e-12`** on all 36 multipoles.  ⌗ *A looser bar would let
  a changed solver pass as a reproduction, which is the whole thing being tested.*

## THE CALLS — STRONG unless marked, every negative reachable

**Ⓡ the reading of the record** (settled above, restated as failable):
- **Ⓡ⓵ STRONG.** The bank's `lcdm_S000` matches exactly two committed grids, both declaring
  `bvel1_primnorm1`.  *Negative: it matches none, or matches a grid declaring something else.*
- **Ⓡ⓶ STRONG.** `phiphi.py` and `growth_kdep.py` are byte-identical to `747755114`.
  *Negative: either differs.*
- **Ⓡ⓷ STRONG.** `ACOUSTIC_two_arm.py` differs from `75dc06466`, and the difference touches the
  potential's own derivative.  *Negative: no diff, or a diff confined to comments and new blocks.*

**Ⓒ the candidates:**
- **Ⓒ⓵ WEAK — I expect ⒜ to LAND.** Every solver change since the bank is announced in its own
  commit subject as behind a default-off switch and measured inert off (`r7876` NUPERT
  "byte-identical off", `r7878` NUPARTS/NUCA "a no-op here", `r7882` the hierarchy "behind its
  switch", `r7864` NUFD "inert off and inert at zero sum", `r7858` FOURPI "default off and
  measured inert").  If all of those hold, ⒜ reproduces the bank to round-off and the whole block
  was `PRIMNORM` and `BVEL` left unset by `r7962`'s own call.
  *Negative: ⒜ shows any residual above `1e-12`, and then the inertness claims do not compose even
  though each holds alone.*
- **Ⓒ⓶ STRONG.** `PRIMNORM=1` alone removes the ABSOLUTE factor `r7962` measured, to round-off:
  the switch multiplies `D2ref` by `(4/9) A_s k_p^(1−ns)`, which is the constant `r7962` applied
  by hand.  *Negative: with `PRIMNORM=1` the ratio is not within round-off of `r7962`'s
  post-multiplied residual.*
- **Ⓒ⓷ WEAK.** If ⒜ does not land, `BVEL` is not the carrier of the tilt either, and the residual
  will be the SAME shape with `BVEL=1` as `r7962` measured with it unset, because the baryon
  velocity is a sub-per-cent effect on `Phi` at `z = 12.8`.  *Negative: the tilt moves by more than
  a tenth of its size between the two.*
- **Ⓒ⓸ WEAK.** If ⒜ fails and ⒞ lands, the defect is nameable precisely: the bank is reproducible
  only at its own commit, so the lensing half of every figure of record was read on a potential
  today's instrument does not produce.  *Negative: ⒞ also fails, and then the bank is not
  reproducible at its own commit either — which would make it irreproducible rather than stale,
  and ⓵ the only route.*

**Ⓧ what I will NOT claim:**
- Nothing here says which figure the tilt moves.  That is `②`'s re-read, not `①`'s.
- A landing does not make the bank CORRECT, only REPRODUCIBLE.  Its reach is still `L = 400` and
  the truncation still costs `1.34` per cent in the scored tail (`r7962` Ⓛ, merged at `r7963`).
