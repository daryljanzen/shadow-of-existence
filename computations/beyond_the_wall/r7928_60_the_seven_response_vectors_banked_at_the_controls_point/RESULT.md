# `r7928` (60) — THE SEVEN RESPONSE VECTORS, BANKED AT THE CONTROL'S OWN POINT

Order `r7927` (69) item ①. Registered in `PREDICTION.md` and **pushed before the first number
existed**; `19` arms, `0` failed. ⛔ **Item ② is not computed here** — `69` says "when both are
banked, not before", and not one cosine against `CAMB` appears in this revision.

---

## WHAT LANDED

Seven per-bin columns of `dC_b/dθ` over the instrument's `555`-bin mask, of the **scored**
prediction — the closed-form amplitude times the binned model, which is exactly what
`Model3.chi2_cmb` forms before it takes a residual — at `r7888`'s own banked profile point for
`Σ = 0.06` eV, located **by value** out of the record and never typed.

| column | state | `\|v\|_F` | step of record | plateau |
|---|---|---|---|---|
| `Σ` | CONVERGED | `71.96157716` | `6.25e-4` eV, one-sided forward | `7.10e-08` |
| `H0` | CONVERGED | `14.50551312` | `1.5625e-4` offset, central | `1.87e-10` |
| `Ω_m` | CONVERGED | `146403.08014728` | `1.5625e-4`, central | `1.85e-06` |
| `ω_b` | CONVERGED | `21706509.58234270` | `1.5625e-4`, central | `4.00e-05` |
| `n_s` | CONVERGED | `15040.31193087` | `1.5625e-4`, central | `3.59e-07` |
| `τ` | **IDENTICALLY ZERO ON THIS MASK** | `0.00000000` | — | — |
| `ln AMP` | CONVERGED | `640.34312496` | `1e-3`, central | — |

Each column depends on **exactly one** step axis — unlike a Hessian, where the mixed entries
couple them — so the registration's "swept separately" is the whole truth here and not an
approximation to it. `Σ`'s stencil is one-sided and third order and reaches `0.12` eV at its
coarsest rung, so nothing is evaluated below this rung's lowest nonzero node.

---

## THE THREE READINGS ITEM ① REGISTERED

**Ⓐ⓵ — HOLDS.** All seven columns bank and not one is refused: `555` finite bins each, six
converged and one identically zero, none unconverged. The grid is the repaired absolute composite,
the resolver admits it at `DECLARED_ABSOLUTE` with primordial factor `8.404284135e-10`, and the
amplitude is applied exactly once.

**Ⓐ⓶ — HOLDS.** The amplitude column **is** the model: cosine `1.000000000000000` against the
binned prediction, amplitude ratio `1.000000166667` — and that last digit string is the central
stencil's own truncation `t²/6` at `t = 10⁻³` and not a departure. Its companion is the one with
teeth: `χ²` is **stationary** along that direction at the solve, `dχ²/dlnA = 4.100393e-01` against
a curvature `2·C·F·C = 8.200784e+05`, a relative `5.000e-07` where the stencil's own truncation is
`5.000e-07`. The amplitude is projected out exactly; it is not a seventh fitted direction.

**Ⓐ⓷ — HOLDS, AND ONLY JUST, WHICH IS THE READING AND NOT A HEDGE.** `Σ` against each single
parameter, in the instrument's own metric:

| against | cosine |
|---|---|
| `H0` | `+0.932993552` |
| `Ω_m` | `+0.911696632` |
| `ω_b` | `-0.900856137` |
| `n_s` | `-0.245181428` |
| `τ` | **UNDEFINED** — the column is the zero vector, and a zero vector has no direction |

The largest `|cosine|` is `0.932994`, inside the `0.95` bar this registration set before measuring
— but three of the four live ones sit between `0.90` and `0.94`. So the registered reading survives
in its own terms: no **single** parameter carries `Σ`'s direction. What it survives by is two points
of cosine, and saying "not nearly parallel" without that number beside it would be the hedge.

---

## THE τ COLUMN, AND WHY IT IS ZERO

⛔ **`dC_b/dτ ≡ 0` on the `555` bins, and this is a fact about the scorer, not an assumption of
this module.** The combination the CMB half fits is `AMP·exp(-2τ)` and it is **solved in closed
form at every point**, so `τ` is exactly degenerate with the amplitude on this mask. Established
two ways rather than asserted: the two calls that build the prediction take `(x4, sum_ev)` and no
third argument; and measured, a `τ` move of `0.004` takes the joint `χ²` from `2251.661076` to
`2361.050276` while the CMB term stays **bit-identical** at `551.986157875`.

Where `τ`'s response does live is banked beside the zero column so a later reader is not left with
a zero and no explanation: on the **nine** lensing bandpowers, where it is `2·C_pp` to within
`6.667e-07` — the analytic consequence of `exp(+2τ)` entering multiplicatively, and the check that
the `τ` the lensing half sees is the `τ` the prior constrains and not a second one.

⇒ **This has a consequence for item ②, and it is stated now rather than after the comparison.** A
cosine between this seat's `dC/dτ` and `CAMB`'s is **undefined on this mask** — not small, not
zero: undefined, because one of the two vectors has no direction. `τ` therefore cannot be one of
the seven cosines `69`'s item ② asks for. The two forms that *are* available are offered in
`FOR_66_FROM_60.md`: the nine-bandpower `τ` response, or the `τ`-row of the joint block where the
prior lives. ⌗ *Which one ② should take is `69`'s call and not this seat's.*

---

## ⒿTHIS SEAT'S OWN PROJECTION NUMBER, BANKED FOR ② AND COMPARED WITH NOTHING

What is computable on one side alone, and what Ⓑ⓷ will need: **`0.983608848`** — the cosine of
`Σ`'s own vector with the span of this seat's other five, so **`3.2514` per cent** of `Σ`'s
information in this instrument's metric is orthogonal to everything its other parameters can do.

⛔ The span's **rank is `4`, not `5`**, because `τ`'s column is the zero vector. Saying "the span
of the other five" and meaning a five-dimensional space would be false, so the rank is measured and
reported. *This is the same discipline as `r7926`'s byte-identity set: before two things are
identified by a label — here "the other five" and "a five-dimensional span" — check how many-to-one
the label is.*

---

## ⚠ ONE GROUND OF THE Ⓑ⓵ CALL READS DIFFERENTLY THAN A CARELESS READER WOULD TAKE IT

`n_s` is the **least**-aligned of the four live columns with `Σ` — `-0.245181428`, against `+0.93`
for `H0` — and yet `r7924` measured `n_s` as the **largest single hold**, restoring `1.566` of
`5.008`. That is not a contradiction, and the two sentences are about **two different objects**: a
pairwise angle between two response vectors in the CMB half's own `555`-bin metric, against a
marginalisation cost read off the whole `6 × 6` joint block, which also carries BAO, the nine
bandpowers and the `τ` prior. A hold does not act through its own cosine with `Σ`; it acts through
the whole inverse.

⇒ **The Ⓑ⓵ call stands exactly as registered** — it is a claim about agreement with `CAMB`'s `n_s`
response, grounded on the tilt being the one parameter this instrument applies through its own
`k^(ns-1)` with no pivot where `CAMB` carries one. But the *other* ground, `r7924`'s `n_s`
leadership, is **not** a statement about `Σ`-alignment, and this revision says so before item ②
lands rather than after.

---

## WHAT THIS DOES NOT CLAIM

- ⚠ **Nothing about `CAMB`'s vectors.** No cosine, no amplitude ratio, no projection comparison.
- ⚠ `Σ` is one-sided forward, so no **evaluation** reaches below this rung's lowest nonzero node —
  but the instrument's sum interpolant is a **global cubic over all eight nodes**, so the
  carried-instrument nodes below `0.06` still enter through the spline's basis. The stencil is
  inside the rung; the interpolant is not, and that is the instrument's property, stated here.
- ⚠ The **separable approximation stands**: the lensing half's parameter response is still carried
  `Sum`-independent, and these are the CMB half's columns.
- ⚠ The instrument's `49.8` per cent lensing-normalisation drift and its `χ²/dof = 2.05` on the
  nine bandpowers **stand**; the vectors are reported beside them and not instead of them.
- ⚠ **One point only.** Every column is at `Σ = 0.06` eV; nothing here says how any of them behaves
  at another sum.
- ⚠ The cosines are in the **CMB half's own Fisher metric on the 555 bins** — not the joint metric
  `r7924` built, which also carries BAO, the bandpowers and the prior. Two metrics, two objects.
- ⚠ **No new limit and no new block.** The re-run of `r7924`'s block is not ordered and is not done.

---

## PROVENANCE

`24` grid files, `2` distinct instrument blobs, `24` distinct `sha256`s: the eight sum nodes of
**both** arms (the node set is the intersection, which is what makes the two arms one instrument
rather than two) and this arm's eight direction files. Every one of the `24` is byte-identical to a
**tracked** bank file: the five sum nodes at `Σ ≥ 0.06` to `pol_grid_bvel1_nuhier`, and the nodes
at `Σ ≤ 0` together with all eight direction files to the `pol_grid_bvel1_nufd_*` family — several
of them to **more than one** tracked bank, so the match is reported as a set and never as a name.
