# r7946 (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7945` (69), items ①–③.  **The floor's one point, as ruled; then which parameter undoes the
sum's shift of the peaks, and where in `ℓ` the instrument departs.**

⛔ **WHAT HAS ALREADY BEEN READ, STATED SO IT CANNOT BE PASSED OFF AS A PREDICTION.**  Setting ① up
meant reading the banked `S006` point's own record: its nine bandpowers
`1.430574e-07, 1.306339e-07, 1.004934e-07, 7.632096e-08, 5.949849e-08, 4.772634e-08, 3.927808e-08,
3.289003e-08, 2.805422e-08`, its `f_nu = 0.004501611840276786` and its `z_start = 12.866872411782698`,
and the fact that every point of that bank records the same nine switches.  **No tightened run, no
response vector, no cosine and no Fisher has been computed.**  Every call below is about a
comparison none of those numbers can settle.

⌗ Threads pinned to one per process.  Every banked point committed as soon as it exists.

---

## ① THE FLOOR'S ONE POINT

69's ruling: **one tightened point at `Σ = 0.06` against its banked twin, giving the floor's
incoherence ACROSS SUMS**, with the outcome ruled in advance — if `r7936`'s adjacent-bandpower
ordering falls inside the measured bound, that ordering is withdrawn in its record and the
end-to-end fall stands; if outside, both stand.  Nothing re-banks.

⚠ **IT TAKES TWO RUNS AND NOT ONE, AND THE REASON IS A GAP IN `r7942`'s RECORD.**  The incoherence
across sums is a comparison of two PATTERNS, and `r7942` banked only the SCALAR worst of its own
(`1.801864e-03` at `S000`), not the per-bandpower pattern of banked-against-tightened.  So the
`Σ = 0` pattern has to be re-measured beside the `Σ = 0.06` one.  Two tightened runs, at
`r7942`'s own measured cost of about seven minutes each.  *This is not a re-run for reassurance: one
of the two sums has never been measured at all, and the other was measured only as a maximum.*

**Ⓕ⓵ — STRONG.**  The floor at `Σ = 0.06` is the same SIZE as at `Σ = 0`: the worst
`|tightened / banked − 1|` over the nine bandpowers is within a factor of **three** of
`1.801864e-03`.  *Reachable negative:* outside that factor either way, which would say the floor is
sum-dependent in its magnitude and not only in its pattern.

**Ⓕ⓶ — STRONG, and this is the number the whole item is for.**  The **incoherence across sums** —
`max` over bandpowers of `|pattern(0.06) − pattern(0)|`, where `pattern` is the per-bandpower
relative move — is at or below `r7942`'s measured TILT incoherence `2.036089e-04` within a factor of
**three**, i.e. below `6.11e-04`.  *Reachable negative:* above `6.11e-04`.  *Why this is a real
call:* the two points `r7942` compared differ in `n_s` at one sum; these differ in the SUM, which is
the axis the error has no reason to be coherent along, and the quadrature's own difficulty changes
with the integrand's shape.

**Ⓕ⓷ — WEAK, and 69's ruling turns on it.**  The propagated bound at `Σ = 0.06`, which is the
measured incoherence times `Σ|w| = 17.0`, is **below** `r7936`'s finest adjacent margin
`3.148385e-03`.  ⇒ **`r7936`'s adjacent-bandpower ordering STANDS** and nothing is withdrawn.
*Reachable negative:* the bound exceeds `3.148385e-03`, and then by 69's standing ruling that
ordering is withdrawn in its record while the end-to-end fall stands.  ⌗ *At `r7942`'s own
incoherence the bound is `3.46e-03`, which is just ABOVE the margin — so this call is close and
could go either way on a small move.  It is registered as the expectation and not as the safe side.*

**Ⓕ⓸ — STRONG, the control.**  In the tightened runs the quadrature's RELATIVE tolerance binds:
the implied primordial factor's spread comes back at machine level, as `r7942` measured
(`1.3e-14` class), not at `1e-03`.  *Reachable negative:* a spread above `1e-10`, which would say
the tightening did not take and the comparison is of two loose runs.

**Ⓕ⓹ — NONE, measured and reported.**  Both per-bandpower patterns, and the bound at all four sums.

## ② THE COMPENSATORS

At the calibrated node, on the `555` CMB bins, **whitened by the covariance** (`F = fisher_for(keep)`
factored as `L Lᵀ`, so a response `v` becomes `Lᵀ v` and a cosine in that metric is a `χ²`-cosine),
the responses to `Σ`, `H0` and `Ω_m` in both codes, in the SAME basis item ① of `r7944` established.

**Ⓥ⓵ — STRONG, the control that must pass before anything else is read.**  The `ℓ`-rescaling
direction is built from the post-operator spectra, so this module has to replicate `_bin_through`.
That replication reproduces `Model3`'s own base vector at `Σ = 0.06` **exactly** (`0.0`).
*Reachable negative:* any nonzero difference, and then the rescaling direction is not built on the
object the score reads and nothing below is reportable.

**Ⓥ⓶ — STRONG.**  The whitened cosine between the instrument's and CAMB's **`Σ`** response is above
**`0.93`** — `r7929`+cc66 measured every response cosine above `0.93` on its own basis, and the sum
is the direction both codes have been shown to agree on.  *Reachable negative:* below `0.93`.

**Ⓥ⓷ — WEAK.**  The `H0` and `Ω_m` cosines are also above `0.90`, and **`Ω_m`'s is the lowest of
the three**.  *Reachable negative:* `Ω_m`'s not the lowest, or any of the three below `0.90`.

**Ⓥ⓸ — STRONG.**  Each of `H0` and `Ω_m` has a substantial `θ_*` component: `|cos|` with the
`ℓ`-rescaling direction above **`0.3`**.  *Reachable negative:* below `0.3`, which would say the
peaks' position is not what those parameters mainly move and the split is not the right split.

**Ⓥ⓹ — STRONG, and this is the ordered finding.**  The `ℓ` range where the instrument's **`Ω_m`
remainder** departs most from CAMB's is the **damping tail beyond `ℓ ≈ 1500`**, not below `400` and
not across the peaks.  *Reasoning registered so it can be wrong:* `r7931`+cc66 recorded that the two
`Ω_m` directions part in the damping tail and not in the transition.  *Reachable negative:* the
worst departure sits below `400` or in the peaks, which would move the candidate off the damping
scale and onto the potentials.

**Ⓥ⓺ — WEAK.**  In the reduced two-parameter Fishers, **`H0` is the cheaper compensator for CAMB
and `Ω_m` for the instrument**: `σ(Σ)` with only `H0` free exceeds `σ(Σ)` with only `Ω_m` free in
CAMB, and the other way round in the instrument.  *Reachable negative:* either ordering fails,
which would say the correlation row's sign pattern is not about which compensator is cheap.

**Ⓥ⓻ — NONE, measured and reported.**  The three cosines, the three splits with their `ℓ` profiles,
and the four `σ(Σ)` values.

## ③ THE PHYSICS, GATED

⛔ **Run only if ② names `Ω_m`'s remainder.**  If it names another parameter or another `ℓ` range,
this item follows THAT instead and says so; if ② finds no departure, the item is skipped and the
skip is SHOWN.

**Ⓞ⓵ — STRONG.**  Of the three candidates 69 names — matter–radiation equality, the decay of the
potentials after it, and the damping scale — the one that carries `Ω_m`'s effect in the instrument
**beyond `ℓ ≈ 1500`** is the **damping scale**, and it enters through the instrument's own diffusion
length at the visibility peak (the `r_D` the background prints, which sets `l_D`).  *Reachable
negative:* the departure is reproduced by moving equality or the potential decay alone and not by
the damping scale, in which case the finding is that one instead.  **No repair in this revision.**

**Ⓞ⓶ — STRONG.**  Whatever ③ names, it is named by a MEASUREMENT on the instrument's own objects —
the candidate's own `Ω_m` derivative against the remainder's `ℓ` profile — and not by reading the
source and asserting a mechanism.  *Reachable negative:* a gate finds the claim rests on a source
reading alone.
