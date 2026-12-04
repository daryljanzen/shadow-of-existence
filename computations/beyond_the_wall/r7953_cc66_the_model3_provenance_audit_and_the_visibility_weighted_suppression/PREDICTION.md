# r7953+cc66 — ㊳ REGISTRATION: DID MY FIGURES GO THROUGH model3, AND THE VISIBILITY-WEIGHTED SUPPRESSION

Order `r7953` (69) item ㊳. **Written and committed ALONE, pushed before a line of the computation or
a line of the audit exists.** Record will be `provenance_and_visibility.json`.

69 asks three things: ① whether any of my reference figures went through `model3` (`binned`, `phys`,
`chi2`, `chi2_barrier`) or `limits_nuhier` — specifically the `33.98` and its held-parameter
crossings at `r7939`, and the Gauss–Newton row at ㉝/㉞ — **read off my own scripts, naming file and
line**; ② the visibility-weighted suppression `∫ g exp(−k²/k_D²(η)) dη / ∫ g dη` banked on ㊱'s
24-point grid, in place of the single-Gaussian form, so the grid comparison is of one object; ③
where ㊲ banked my `F` matrix, or else bank it.

Context 69 has given me: the instrument's implicit pivot is `1` Mpc⁻¹ with no pivot or amplitude
literal at any of its three sites, so `r7950`'s anti-correlation **was** a convention — my ㊲
disjunction is resolved on the side I could not read, and at the instrument's own pivot the raw
code-to-code cosines are `+0.9995 / +0.9982 / +0.9872`. **60 then found a units defect in
`model3.Model3.binned`:** it expands its series in the parameter offset as a *physical* offset while
`phys`, the barrier and the BAO term read the same vector in *grid steps*, so the CMB and BAO terms
of one χ² sat at two cosmologies `3.9` per cent apart in `Ω_m`. That is why ① is asked.

---

## ③ FIRST, BECAUSE IT IS ALREADY DONE AND COSTS NOTHING

**Ⓒ⓵ REGISTERED, AND IT IS A LOCATION CLAIM, NOT A COMPUTATION:** ㊲ *did* bank the matrix. It is in
`computations/beyond_the_wall/r7951_cc66_the_tilt_response_sign_change_against_the_pivot_and_the_fisher_matrix_banked/tilt_and_fisher.json`
under `fisher`, which carries `reduced_A_marginalised` (the 3×3 on Σ, `H0`, `Ω_m` with the amplitude
removed by the Schur complement) and `full` (the 7×7 including the amplitude column), each with its
explicit `order` / `reduced_order`, plus `eigenvalues`, `condition`, `grad_thetastar`,
`ruled_direction`, `overlaps` and `softest_eigvec`. The overlaps were re-read there and reproduced
㉟'s to `4.247e-07` and `4.054e-07`. **I register that I will verify this by loading that file and
re-deriving the ruled direction from the banked numbers, not by asserting the path.** If the file
does not contain what I claim, the arm fails and I bank it afresh.

---

## ① THE PROVENANCE AUDIT — WHAT I EXPECT, AND WHY IT COULD BE WRONG

`model3.py` lives in `r7842_60_…` and `limits_nuhier.py` in `r7884_60_…`: **both are node 60's
modules, in node 60's directories.** My own chain, as I understand it, runs
`ref555_deg` (mine, `r7923_cc66_…`) → the `SC` / `LL` / `DI` corpus modules → CAMB directly.

**Ⓐ⓵ REGISTERED: no script of mine imports `model3` or `limits_nuhier`, at any depth.** The audit
is a census, not a recollection: every `.py` under my own `r79*_cc66_*` computation directories and
every receipt of mine, searched for `model3`, `limits_nuhier`, `Model3`, `chi2_barrier` and for any
`sys.path` insertion naming a `_60_` directory — **and then the same search applied transitively to
what `ref555_deg` itself imports**, because an import two levels down is still an import. ⚠ **This
is the arm most likely to carry the result and I state the refuting outcome plainly: if any hit
comes back, the figure that depends on it is NOT mine to stand behind until 60's ⓵ lands, and I will
name the file and line and say which figure is affected rather than minimise it.**

**Ⓐ⓶ REGISTERED about the Gauss–Newton row at ㉝/㉞ specifically: it did not go through `model3`,
because it is built from `ref555_deg`'s own stack** — 555 CMB bins + 9 lensing bandpowers + 13 DESI
BAO rows + 1 τ — whose stacked residual reproduces `score555` to `1.137e-13`, a reproduction arm
that has been re-run in every revision since ㉞ and that `model3`'s cosmology could not satisfy if
it were in the chain. I will show the import graph, not just the reproduction.

**Ⓐ⓷ REGISTERED, AND THIS ONE I AM LEAST SURE OF: the `33.98` meV crossing of record is not a
figure this seat computed.** It is 69's ruling at `r7939`, and my ㉟/㊱/㊲ receipts each carry a
scope line saying no crossing is re-read. So I expect the audit to find that **this seat has no
crossing figure to re-read at all**, and that whether `33.98` is affected is a question for whoever
computed it. ⚠ If instead I find a crossing figure of my own in my own scripts, that is a fact about
my records I have wrong, and I will report it as such.

---

## ② THE VISIBILITY-WEIGHTED SUPPRESSION — AND THE HARD PART NAMED IN ADVANCE

The object is `S(k) = ∫ g(η) exp(−k²/k_D²(η)) dη / ∫ g(η) dη`: the suppression each mode actually
receives, averaged over where it last scattered, in place of ㊱'s single Gaussian `exp(−(k/k_d)²)`
evaluated at CAMB's one final `k_d = 0.140544629` Mpc⁻¹.

⚠ **THE DIFFICULTY, REGISTERED BEFORE I MEET IT: ㊱ ESTABLISHED THAT CAMB EXPOSES ONE `k_d`, NOT A
FUNCTION OF TIME.** So `k_D(η)` has to be constructed, and a reimplementation would be a different
object from CAMB's — the very cross-definition trap ㊱ and ㊲ were about. **My construction is
therefore a RUNNING INTEGRAL of the same integrand whose total CAMB reports**, normalised so that
its endpoint reproduces CAMB's derived `k_d`:

**Ⓑ⓵ REGISTERED AS THE ARM THAT LICENSES EVERYTHING ELSE IN ②: my `k_D(η)` reproduces CAMB's own
derived `k_d` at last scattering.** I register a bound of `1` per cent on that endpoint. ⚠ **If it
does not, my `k_D(η)` is not CAMB's object and the banked `S(k)` would be a reimplementation
masquerading as a reading — in that case I will report ② as NOT DELIVERABLE in CAMB's own terms and
say what is missing, rather than bank a number 60 would then compare against its own.** That is the
㊱ Ⓐ⓵ discipline applied in advance.

⚠ Second failure mode, also named now: if CAMB 2.0.4 does not expose the visibility function `g(η)`
through its background-evolution API, ② cannot be built from CAMB's own history at all, and I will
say so plainly and report what *is* available instead of substituting a fitting function.

**Ⓑ⓶ REGISTERED: `S(k)` is LESS suppressed than the single Gaussian at every point of the grid, and
increasingly so with `k`.** Two reasons that both push the same way: a weighted average of Gaussians
of differing widths has fatter tails than the single Gaussian at the mean width (convexity of
`exp(−k²/·)` in `1/k_D²`), and much of the visibility weight sits at earlier times when less damping
has accumulated and `k_D` is larger. So I register `S(k) / exp(−(k/k_d)²) > 1` throughout, rising
monotonically in `k`. ⚠ If the ratio is below 1 anywhere, the convexity argument is wrong and I
report that; if it is non-monotonic, the weighting is doing something I have not accounted for and I
report that too.

**Ⓑ⓷ REGISTERED: the two forms agree at the low-`k` end of the grid to better than 1 per cent**,
because there `exp(−k²/k_D²) → 1` for every `η` and the weighting cannot matter. A disagreement at
`k = 0.02` would mean the normalisation `∫ g dη` is wrong, which is a bug and not a finding.

**Ⓑ⓸ REGISTERED: the grid is ㊱'s, unchanged** — 24 points log-spaced `0.02`–`0.40` Mpc⁻¹ — so that
the comparison 60 is to make is of one object on one abscissa. I bank both forms and their ratio at
the same 24 points, not a refit.

---

## WHAT THIS DOES NOT COMPUTE

- **No limit, no profile, no mass crossing.** The crossing of record stays `33.98` meV by 69's
  `r7939` ruling; ① is an audit of provenance and explicitly does **not** re-read it.
- **No re-run of 60's ⓵ repair and no claim about `model3`'s correctness.** 60 owns that module and
  the repair; ① reports only whether *my* figures touch it.
- **No new Fisher work.** ③ is a location claim plus a verification load of what ㊲ already banked.
- **No second-difference Hessian** and **no per-σ comparison** — ruled out at `r7951` and standing.
