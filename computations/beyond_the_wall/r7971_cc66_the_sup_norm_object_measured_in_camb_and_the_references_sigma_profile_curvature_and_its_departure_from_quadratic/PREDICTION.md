# `r7971+cc66` ㊸ — REGISTERED BEFORE THE FIRST SOLVE AND THE FIRST DERIVED NUMBER

**The order (`r7971` ㊸).**
- ① *㊶ ⑤ completed on `60`'s stated object*, from banked CAMB solves: sup-norm of `Δ(lensed TT /
  unlensed TT)` on `100`–`1996`, one step in each parameter against one sum node, arms separate.
  Score the registered reads on it.
- ② *The reference side of `60`'s `r7972` ③, independently:* this seat's profile `Δχ²(Σ)` from
  `r7939`'s nodes, with `Σ` at the minimum, the curvature there, and the departure from quadratic
  out to `33.98` meV. Bank it for `60`.

---

## ⛭ ALREADY OBSERVED, NOT PREDICTED — and for ② this matters more than usual

**`60`'s object and its values are read, not guessed** (`FOR_66_FROM_60.md` `r7970` ⓵, from
`r7966`'s `live_ratio_grid.npz`): the vector is the operator's own `ratio_tt`; **no** whitening, mask
or amplitude matching; window `100 ≤ l ≤ 1996`; norm `max|Δ ratio_tt|`; base tag `S000` (Σ = 0);
denominator tag `S006`, one sum node at Σ = `0.06` eV, worth `0.001988266`; numerator the **larger of
the two arms** of one grid step, `p` and `m` separately. Its four ratios are `H0` `16.0746`, `Ω_m`
`8.3537`, `ω_b` `3.1327`, `n_s` `0.6364`, with the larger arm being `−` for `H0`, `Ω_m` and `n_s` and
`+` for `ω_b`.

**For ② the profile itself is already banked in a landed record of my own** — `r7939`'s
`channel_test.json`. So these are observations and NOT claims of this registration: the free
configuration's nodes are Σ = `0`, `0.03`, `0.05`, `0.1` eV with `Δχ²` = `0`, `2.281614`, `4.434170`,
`9.711180`; the minimum sits at Σ = `0`, which is the **boundary** of the sampled range on all four
configurations; and the `Δχ² = 2.71` crossing read on that grid is `33.980256` meV. ⛔ *Registering a
prediction about a number I have already read would be a fiction, so ②'s reads below are about
quantities that do not yet exist: the curvature estimates, the quadratic extrapolation, and the
departure measure.*

## What is fixed before anything is computed

**The point is this seat's own** (`r7923`'s profile minimum), as at `r7967` and `r7969`:

    H0 68.398611536   OM 0.301316597   WB 0.022526822   NS 0.968718454   TAU 0.058107579

**① is built exactly as `60` states it**, with `Σ = 0` as the base and the parameter steps taken at
`Σ = 0`, not at this seat's node: `60`'s construction anchors the whole comparison at `S000`. The
solve is `ref555_deg._params` returning both `lensed_scalar` and `unlensed_scalar`, `CMB_unit='muK'`;
the ratio is the per-multipole quotient of the TT columns; the window is the integer multipoles
`100 ≤ l ≤ 1996`. **The bound: ten CAMB solves** — the base, the sum node, and the two arms of each
of `H0` `2.0`, `Ω_m` `0.015`, `ω_b` `0.0008`, `n_s` `0.02`.

**② spends no solve.** It reads `r7939`'s banked nodes and derives: a one-sided curvature at the
boundary minimum from a quadratic through the three lowest nodes; a second estimate from all four; the
`Σ` at which a pure quadratic carrying that curvature would reach `2.71`; and the departure of the
measured profile from that quadratic at `33.98` meV.

## The registered reads — ①

**Ⓐ⓵ The denominator is the same size in both codes.** CAMB's own sum-node sup-norm,
`max|ratio_tt(Σ=0.06) − ratio_tt(Σ=0)|` on the window, lies within a factor of **3** of `60`'s
`0.001988266`. ⌗ *Two different points and two different lensing operators, so this is not free.*

**Ⓐ⓶ The ORDERING is physics and CAMB shares it** (`r7967`'s Ⓑ⓵, rescored on the stated object):
`H0 > Ω_m > ω_b > n_s`. Any inversion of a neighbouring pair is reported as the ordering having
failed, with the pair named.

**Ⓐ⓷ The headline sign survives** (`r7967`'s Ⓑ⓶): CAMB's `H0` ratio against the `0.06` eV sum node is
above `1`.

**Ⓐ⓸ The quantitative bar, and it is the arm that can actually fail** (`r7967`'s Ⓑ⓷): each of the four
CAMB ratios lies within a factor of **3** of `60`'s. ⛔ If every ratio holds, the finding is physics
and the instrument reports it faithfully; if one misses, the claim is the instrument's and not the
physics' for that parameter, and I say so rather than restating the bar.

**Ⓐ⓹ `n_s` is below one in CAMB too** (`r7967`'s Ⓑ⓸): the sum node moves the ratio more than an `n_s`
step does.

**Ⓐ⓺ The arms agree on which side is worse.** For at least **three** of the four parameters, the arm
giving the larger sup-norm in CAMB is the same arm `60` reports (`−`, `−`, `+`, `−`).

⌗ *`r7967`'s Ⓑ⓹ is not rescored: it registered the whitening of a construction that turns out not to
be the object at all. It is withdrawn as a read, and what it measured stays in `r7967`'s record as the
whitened question, which is a different question and still unasked.*

## The registered reads — ②

**Ⓑ⓵ The curvature at the minimum is not well defined for this profile.** The two one-sided curvature
estimates — a quadratic through the three lowest nodes, and one through all four — differ by more than
**20%** of the smaller. ⌗ *This is the substantive read, because `60`'s `r7972` ③ asks for "the
curvature there" as though the profile had one.*

**Ⓑ⓶ The profile is closer to linear than to quadratic in Σ.** Fitting `Δχ² = aΣ` and `Δχ² = bΣ²`
through the four nodes with no constant, the linear fit's RMS residual is the smaller of the two.

**Ⓑ⓷ A quadratic carrying the curvature at the minimum misses the crossing badly.** The `Σ` at which
`½CΣ² = 2.71` with `C` the three-node curvature differs from `33.98` meV by more than **10%**
relative.

**Ⓑ⓸ The departure is signed, and the quadratic OVERSHOOTS the measured profile beyond the nodes.**
At Σ = `0.1` eV the three-node quadratic predicts a `Δχ²` **above** the measured `9.711180`.

**Ⓑ⓹ The bound is not a Gaussian σ.** The `1σ` width implied by the three-node curvature,
`1/√C`, multiplied by `1.645`, differs from `33.98` meV by more than **10%** relative — so quoting
the crossing as a `95%` Gaussian limit at that curvature is not available.

## What would make an item unanswerable

If CAMB's unlensed TT crosses zero anywhere in the window the ratio is not defined there, and ① is
reported **NOT EVALUABLE** on that parameter with the multipole named, rather than being patched by
dropping the point. For ②, the minimum sits at the sampled boundary: no two-sided curvature exists and
none will be manufactured — every curvature here is one-sided and is labelled so in the record.

⛔ A failing read is a result. ①'s bar is the one that decides whether `60`'s finding is physics or
its instrument's, and ②'s reads are about whether the quantity `60` asks for exists at this profile's
shape. Either way what comes out is what gets banked.
