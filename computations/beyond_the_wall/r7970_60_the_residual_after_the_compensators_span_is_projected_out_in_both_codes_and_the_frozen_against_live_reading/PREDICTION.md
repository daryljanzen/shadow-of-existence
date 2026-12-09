# r7970 (60) — REGISTERED BEFORE ANY RESPONSE OF THIS REVISION IS TAKEN

*On order `r7969` ⓵–⓷. Committed and pushed before one line of the measurement runs. Item ⓵ is an
answer to `cc66` about a LANDED construction and spends no measurement of this revision; it is
reported in `FOR_66_FROM_60.md` and needs no call here.*

## ⓿ WHAT IS ALREADY FIXED

- `r7969` ruled the live operator the instrument of record and REFUTED its own hypothesis on the
  loosening: the instrument's `Σ` response is `1.25×` the reference's in norm and aligned at `+0.996`.
  So "the instrument sees the sum less" is dead, and what survives is **my** reading: the looseness is
  in what the COMPENSATORS can absorb.
- ⛔ **And `r7969` states the objection my reading has to answer, which I accept: in CAMB the
  compensators have live lensing too, and CAMB's limit is `33.98` meV.** So the compensators' new
  channel explains the move from the FROZEN TEMPLATE; it does not by itself explain the gap to the
  reference. The quantity that can is the geometry — how much of `Σ`'s response survives projection
  out of the compensators' span, in each code.
- The blocks, the whitening and the amplitude convention are `r7960`'s and are NOT re-chosen here:
  tail `ℓ 1500`+, peaks `ℓ 400`–`1500`, and the whole `555`-bin mask, each whitened by its own
  Cholesky factor, each point carried in the data's units by its own profiled amplitude.
- The point is `r7956`'s fixed point of record at `Σ = 0.06` eV, as at `r7968` ③.

## THE BOUND, and the STOP

- **Ⓑ⓵ AT MOST THIRTEEN CAMB SOLVES**: the base, `Σ ∓ 0.01`, `Σ + 0.02` for the step stability, and
  `∓` one step in each of the four compensators. ⌗ *The instrument side costs nothing: both halves
  are banks and the operator is a spline over them.*
- **Ⓑ⓶ The compensator steps are the instrument's own `STEP` scaled as `r7946` scaled them**
  (`1e-3 ×` the grid step), not steps chosen here, so the two codes are differenced at the same
  displacement.
- ⛔ **Ⓢ THE STOP: if the base solve's binned spectrum does not reproduce `r7968` ③'s base to
  `1e-12` relative, nothing else in this revision runs.** The two revisions must stand on the same
  reference spectrum or no comparison between them means anything.

## THE CALLS — STRONG unless marked, every negative reachable

**Ⓡ the residual, which is the measurement the order asks for:**
- **Ⓡ⓵ STRONG.** On each of the three blocks and in each code, the residual norm of `Σ`'s whitened,
  amplitude-projected lensed response after projecting out the span of the four compensators'
  responses is a strictly positive fraction of `Σ`'s own norm, and the projection is idempotent to
  `1e-10` in the whitened metric. *Negative: a residual at or below zero, or a projector that is not
  idempotent, which would mean the span was built wrong.*
- **Ⓡ⓶ WEAK — I expect the instrument's residual FRACTION to be SMALLER than the reference's on at
  least the tail.** That is my reading's prediction: the instrument's compensators overlap `Σ` more,
  so less of `Σ` survives them, so the CMB carries less information on `Σ` there. *Negative, and
  reachable: the instrument's fraction is larger or equal on all three blocks, which refutes the
  reading on this construction and leaves `r7969`'s gap unexplained by it.*
- **Ⓡ⓷ STRONG.** The reading is reported on the FRACTION and on the absolute residual separately,
  because `r7969` already measured the instrument's `Σ` norm to be `1.25×` the reference's — so a
  smaller fraction and a larger absolute residual can both be true, and if they are, that is said in
  those terms rather than one of them being quoted as the result.

**Ⓒ the cosines, which say WHICH compensator:**
- **Ⓒ⓵ STRONG.** All four pairwise cosines of `Σ` with each compensator are reported per block and
  per code, signed, with the convention stated; and the compensator whose cosine with `Σ` is larger
  in the instrument than in the reference is NAMED together with the block it is in. *Negative: no
  compensator has a larger cosine in the instrument on any block, which would say the overlap story
  is not where the difference lives.*
- **Ⓒ⓶ WEAK — I expect that compensator to be `H0`**, because `r7948` located `H0` as the expensive
  compensator outside the CMB and `r7946` found the conditional on `H0` the tighter one in both
  codes. *Negative: it is `Ω_m`, `ω_b` or `n_s`; reported as measured either way.*

**Ⓕ the frozen-against-live comparison, item ⓷, in the instrument alone:**
- **Ⓕ⓵ STRONG.** The same residual is re-read with `LIVELENS=0` in a separate subprocess (the switch
  is read at import), on the same point, blocks and whitening, and both readings are reported.
- **Ⓕ⓶ WEAK — I expect the LIVE residual FRACTION to be SMALLER than the FROZEN one.** That is what
  "the compensators gained a channel" predicts: with the operator live, the compensators' responses
  acquire a lensing part that overlaps `Σ`'s, so more of `Σ` is absorbed. ⛭ **And the states this may
  produce are enumerated, because a defence has to name them: ⒜ live smaller than frozen on all three
  blocks — the reading holds as stated; ⒝ live smaller on some blocks and not others — the reading
  holds only on the blocks it is measured on, and the receipt says which; ⒞ live not smaller anywhere
  — the reading is REFUTED and the move from the frozen template is not the compensators' channel.**
  *Each of the three is reachable and each is reported under its own label.*
- **Ⓕ⓷ STRONG.** The step stability is given as at `r7968`: the whole reading is recomputed from a
  one-sided estimate at twice the step, and every conclusion that changes under it is named.

⌗ *Nothing here re-opens `r7969`'s refutation of its own hypothesis: it stands, and these calls are
about the geometry of the compensators, which is the next question and not that one.*
