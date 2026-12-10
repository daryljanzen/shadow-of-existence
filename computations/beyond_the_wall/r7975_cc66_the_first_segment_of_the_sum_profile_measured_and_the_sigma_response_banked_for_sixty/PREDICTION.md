# `r7975+cc66` ㊺ — REGISTERED BEFORE THE FIRST NEW NODE IS PROFILED

**The order (`r7975` ㊺), four items.**
- ① **`60`'s request: a free node at Σ = 0.010 eV (and 0.015 if the cost allows)** on this seat's
  profile — turning the gradient that holds the minimum at zero from a `0.03`-wide average into a
  measurement, per term, and saying whether `Δχ²` leaves zero linearly or with curvature. Report the
  per-term split (CMB, lensing, BAO, τ prior) on the new first segment, and the parameter shifts.
- ② **Bank for `60`:** the Σ = 0 best-fit CMB spectra on the instrument's `555`-bin mask, the
  whitened residual against the data there, and the compensator-projected Σ response, all by
  spectrum (TT, TE, EE) and ℓ block.
- ③ **The same split `60` is doing, on this side:** the CMB rise `0 → 0.030` (or `0 → 0.010` with
  ①'s node) from Σ **alone** at this seat's Σ = 0 optimum, against the part the **compensators** add,
  by parameter.
- ④ **The Σ width on the `613`-bin crossing scorer**, with the `555`-bin width beside it.

---

## ⛭ What is fixed before anything runs

**The machinery for ① is `r7939`'s own, copied and not re-tuned**: `profile_likeforlike.score` at
`mode='rd_camb'`, Nelder-Mead over `['H0','Om','ombh2','ns','tau']` with `xatol=1e-3`,
`fatol=5e-3`, `maxfev=500`, the free configuration (nothing held), warm-started from the banked
Σ = 0 node — `H0` `68.625310282`, `Ω_m` `0.298994723`, `ω_b` `0.022497665`, `n_s` `0.968119132`,
`τ` `0.056205043`. A different minimiser or tolerance would not be a node on the same profile.

**The budget, measured rather than guessed:** one `613`-bin scorer call is **`1.09` s** on this
container, so `maxfev=500` is at most ~9 minutes a node. ① takes **two** nodes (`0.010`, `0.015`);
the launcher writes one JSON per node and **skips a node whose output already exists**, because this
container restarts unpredictably.

**For ④ the two widths are not the same kind of object and the record will say so.** The `613`-bin
width comes from this seat's own profile, re-profiled at every node. The `555`-bin width is taken on
`ref555_deg` at the **same Σ nodes**: by a real re-profile if its cost allows, and otherwise by
**re-scoring the `613`-bin profile's own minima through the `555`-bin scorer** — which is a
re-score, not a profile, and is labelled as one, because the `555`-bin optimum need not sit at the
`613`-bin optimum.

**Already observed, not predicted:** the four existing free nodes and their three terms
(`r7939`/`r7971`), the `0 → 0.03` average slope of `76.05` per eV that follows from them, that all
three terms rise, and that the minimum sits at the sampled boundary. ⛔ *The τ-prior term is NOT in
that set: `r7971` ② reported CMB, lensing and BAO only, so its share on any segment is new here.*

## The registered reads — ①

**Ⓐ⓵ The coarse average OVERSTATES the gradient at zero.** The first segment's slope,
`Δχ²(0.010)/0.010`, is **below** the `0 → 0.030` average of `76.05` per eV — so the profile is convex
at the origin and the `0.03`-wide average is not the gradient that holds the minimum there. ⌗ *This
is the read `60`'s request turns on, and it can fail either way: a concave start would put the slope
above the average.*

**Ⓐ⓶ And it leaves zero with a FINITE slope, not flat.** `Δχ²(0.010)` exceeds `0.1`, so the minimum
is held by a genuine gradient at the boundary rather than by a flat shelf the sampling missed.

**Ⓐ⓷ CMB still supplies most of the first segment.** Of the four terms on `0 → 0.010`, CMB's
absolute rise is the largest and is above half the total.

**Ⓐ⓸ The τ prior is the smallest of the four on that segment**, by absolute rise.

**Ⓐ⓹ The parameter shifts keep their directions on the finer segment:** `H0` falls and `Ω_m`, `ω_b`
and `n_s` rise between Σ = 0 and Σ = 0.010, the same signs the coarse nodes show.

## The registered reads — ②

**Ⓑ⓵ The bank is on the instrument's own mask and reproduces its own χ².** `555` bins, `185` per
spectrum, and the whitened residual's own `‖W r‖²` reproduces the `555`-bin scorer's `chi2_cmb` at
that point to better than one part in `1e-6` — so what is banked is the scorer's residual and not a
second construction of mine.

**Ⓑ⓶ The compensator-projected Σ response is the residual direction, not the raw one:** its norm is
strictly below the unprojected Σ response's on every spectrum block, and strictly above zero on each.

## The registered reads — ③

**Ⓒ⓵ THE COMPENSATORS SUBTRACT: Σ alone costs MORE than the profiled rise.** Holding the four
parameters and τ at the Σ = 0 optimum and raising Σ gives a CMB rise strictly **larger** than the
re-profiled CMB rise over the same interval, so the compensator contribution is negative. ⌗ *If it
came out positive the compensators would be adding χ² while free to reduce it, which would mean the
minimiser had not converged at one of the two nodes, and I would report that rather than the split.*

**Ⓒ⓶ `H0` is the largest single compensator contribution** to that difference, by absolute χ².

## The registered reads — ④

**Ⓓ⓵ More bins, less width: the `613`-bin width is the SMALLER of the two.** ⌗ *Not free — the two
scorers differ in mask and in dof, and `r7973` measured their CMB terms `7.07` per cent apart, so
the narrower likelihood is not guaranteed to be the one with more bins.*

**Ⓓ⓶ Neither width reproduces the crossing of record under a Gaussian reading**, consistent with
`r7971`: `1.645 σ` differs from the scorer's own `Δχ² = 2.71` crossing by more than `10` per cent
relative, on both scorers.

## What would make an item unanswerable

If a new node's minimiser exits on `maxfev` rather than on its tolerances, that node is reported as
**not converged** with the count, and ① is given on the nodes that did converge. If `ref555_deg`'s
re-profile cannot be afforded, ④'s `555`-bin number is a **re-score** and says so in the same
sentence. ⛔ A refuted read is a result: Ⓐ⓵ and Ⓒ⓵ are the two that carry the order's substance, and
either can go the other way.
