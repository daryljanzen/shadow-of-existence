# r7939+cc66 — ㉛ REGISTERED BEFORE COMPUTING

Order `r7939` (69), item ㉛. Committed **alone and pushed before a line of either computation
exists.**

- **①** Bank for `60`: `∂χ²_lens/∂p` at my held point for `H0`, `Ω_m`, `ω_b`, `n_s`, `τ` and the
  amplitude, at Σ = `0`, `0.06`, `0.15`, `0.30`, plus the same at the midpoint of each
  fixed-to-profile move. A record `60` can read without recomputing.
- **②** The reference's channel test: my calibrated crossing (`30.56` meV) with `n_s` held at my
  fixed point, with `ω_b` held, and with both held. Register the expected move first.

## ⌗ ① IS ALREADY COMPUTED, AND SAYING SO IS THE HONEST REPORT

`r7937`'s `split_fixed_to_profile.json` already carries `derivative` (at the held point) and
`derivative_mid` (at the midpoint of each move), per sum, per parameter, for all three terms. ㉛①
is therefore **a re-banking, not a new measurement**, and I will not present it as one.

What ① adds is what a derivative owed to another seat should carry and mine did not: **evidence that
it is converged.** Each `∂χ²_lens/∂p` is re-measured at a second step size and the two compared, so
`60` inherits a number with its own convergence stated rather than a number to trust.

**Ⓖ⓵** every `∂χ²_lens/∂p` agrees between the banked step and a halved step to within **`2` per
cent** of the larger, at all four sums and all six parameters. *Refuted outside; a disagreement IS
the finding and the affected entries are flagged in the record rather than banked silently.*

**Ⓖ⓶** and the record reproduces `r7937`'s banked `derivative` entries at `0.000e+00`, so the
re-banking is a copy and not a recomputation that happens to agree. *Refuted by any difference.*

## ⌗ ②'s MACHINERY, READ BEFORE REGISTERING

`30.56` meV is the reference's limit on the **minimum** baseline of `r7853`'s own 8-sum profile
(`out5`, `rd_camb`), read at Δχ² = `2.71` by `r7903`'s `profile_minimum_line.py`. It is **not** the
555-bin `ref555_deg` object: that grid carries `dof_cmb = 613`, so ② must re-profile with
`profile_likeforlike.score`, the machinery that produced the `30.56` in the first place.

⛭ **AND THE CROSSING IS SET BY TWO NODES, WHICH IS WHY THIS IS AFFORDABLE.** The profile rises
monotonically from `605.0005` at Σ = 0, and `609.4347 − 605.0005 = 4.4342`, so
`2.71 / 4.4342 × 0.05 = 0.03056` eV — the `30.56` exactly. Only the Σ = `0` and Σ = `0.05` ends
determine it while the minimum stays at Σ = 0.

⇒ So each configuration is run at Σ = `0`, `0.03`, `0.05`, `0.10`: enough to confirm the minimum
stays at zero and to put a node **at** the crossing rather than interpolating across a wide gap —
which is `r7935`'s `~2.3` meV interpolation systematic answered at the source instead of re-read
with a second interpolant. More sums are added only if a held minimum moves off zero, and that
condition is declared here rather than decided later.

⚠ The job is long and this container restarts unpredictably, so the runner is **idempotent**: one
file per (configuration, sum), finished files skipped, re-launched until the expected count exists.

## Ⓚ ②'s REGISTERED BAND — THE EXPECTED MOVE

Read from the profile's own banked parameters before computing: along the profile both channels rise
monotonically with Σ — `n_s` from `0.968117` to `0.976512`, `ω_b` from `0.022498` to `0.022689` —
while my held point pins them at `0.964869470` and `0.022399917`, **below even the Σ = 0 optimum.**

⇒ Holding them therefore costs more at every higher sum than it does at zero, which **steepens** the
profile.

**Ⓚ⓵** so every held crossing moves **DOWN** from `30.56` meV — the limit **tightens**, never
loosens. *Refuted by any crossing at or above `30.56`.*

**Ⓚ⓶** and each single-channel move is **under `5` meV**, because `60`'s `r7938` places my Σ
degeneracy in `H0` (`−0.49`) and not in these two, and the drift either channel makes across the
`0`–`0.05` interval that sets the crossing is only `0.000817` in `n_s` and `0.000020` in `ω_b`.
*Refuted by a move of `5` meV or more.*

**Ⓚ⓷** and holding **both** moves it at least as far as either alone, since freedom removed cannot
be recovered. *Refuted if either single hold moves it further than the joint hold.*

**Ⓚ⓸ AND THIS IS THE ORDER'S QUESTION, SO I NAME THE SIDE I EXPECT TO LOSE ON:** I expect the joint
hold to move my crossing by under `5` meV where `60`'s `r7940` finds a large move on the instrument
— confirming the channels are re-routed. ⚠ *The alternative is that my crossing moves a LOT too, in
which case `n_s` and `ω_b` carry Σ for both instruments and `60`'s `ω_b +0.71` / `n_s +0.77` against
my `H0 −0.49` is a difference of bookkeeping and not of channel. Those point at different things for
`r7940`, and only `60`'s side can settle which — my half cannot.* *Refuted by a joint move of `5`
meV or more.*

**Ⓚ⓹** and the machinery reproduces the banked profile it must reproduce to be the same object:
`605.0005` at Σ = `0` and `609.4347` at Σ = `0.05` on the free configuration, each within `0.01`
χ². *Refuted outside; no crossing is reported through a scorer that cannot reproduce the bank.*

**Ⓚ⓺** and the baseline crossing re-read with the added Σ = `0.03` node stays within **`1.0` meV**
of `30.56`. *Refuted outside, which would mean the published `30.56` carried an interpolation error
of its own — reported as a correction to my own earlier figure, not to `69`'s relay of it.*

## WHAT IS NOT CLAIMED

- ⚠ ② holds parameters at **my fixed point's** values. A limit read with a parameter held is a
  diagnostic of where Σ is absorbed, **not** a limit of record, and none is reported as one.
- ⚠ ① banks derivatives of **the reference's** lensing term. It says nothing about the instrument's,
  and `60`'s `r7940` tilt hypothesis is `60`'s to test — I am supplying the counterpart it could
  not compute, not adjudicating it.
- ⚠ `69` has ruled the `0.20` eV / `200` meV coincidence not ordered and the two objects unrelated.
  Nothing here revisits it.
- ⚠ The `49.8` per cent normalisation drift, `χ²/dof = 2.05`, and `r7935`'s `~2.3` meV reading
  systematic all stand as recorded.
