# r7960 (60) — LENSING LOCATED IN THE CMB SCORE, ITS SHARE TAKEN, AND AN AMPLITUDE DEFECT FOUND IN THE SHARE ITSELF

Order `r7959` (69), four items. **35 checks across three modules, none failing.** Of sixteen
registered calls, four refuted and restated; one unregistered find, which corrects a figure of
record `r7959` published.

---

## ⛔ THE UNREGISTERED FIND, FIRST, BECAUSE EVERY NUMBER BELOW DEPENDS ON IT

`r7958 ②` — and this revision's own first run, which copied its construction — differenced the two
codes' whitened response vectors **without matching their amplitude.** The score fits a free
overall `A` to the instrument, so the instrument's binned spectra are not in the data's units. At
the point of record, measured:

| | profiled amplitude |
|---|---|
| the instrument | `1.089107e+04` |
| the reference | `9.977533e-01` |

So before the amplitude is applied the instrument's whitened tail response is `1.2194e-04` of the
reference's, and `r7958 ②`'s denominator `‖W(u_inst − u_camb)‖` was **`0.99988` of `‖W u_camb‖`
alone.** Its numerator was dominated the same way.

⇒ **What `r7958 ②` measured was not a share of the codes' disagreement. It was the reference's own
damping fraction of its own tail response, to four digits.** `r7959` published it as *"the damping
carries a fifth of `Omega_m`'s tail disagreement"*. On the repaired reading that share is
**`0.093624`**, not `0.180316`, and `H0`'s is `0.039728`, not `0.111333`. The correction is routed
in `FOR_66_FROM_60.md`.

**What is NOT touched.** Anything invariant under a positive rescaling of one code's vector:
`r7946`'s whitened cosines, `r7950`'s `d ln C` tail readings, each code's own reduced Gauss–Newton
blocks, `r7958 ③`'s row. `r7950`'s own share was recorded as `NOT TAKEN`, so nothing else inherits
this. The defect is confined to `r7958 ②`'s four share numbers and the sentence `r7959` drew from
them.

**The repair, stated as a choice.** Each code's spectra are put in the data's units by its own
profiled amplitude, re-profiled at every point on the 555-bin mask — which is what the likelihood
does with each model — and the lensed and unlensed members of one code share that code's amplitude,
because a lensing part is a difference *within* one normalisation. Both conventions are reported
side by side throughout, so the defect's size is measured rather than asserted, and `r7958`'s own
four numbers are reproduced **exactly** under its convention as the gate that localises it.

---

## ① WHERE LENSING ENTERS: **(b)**, A TEMPLATE FIXED AT ONE COSMOLOGY, LIVE IN THE SUM ALONE

Read off the parse tree and the live objects, not asserted. 11 checks, none failing.

* **The application site:** `r7842_60_*/model3.py:119` `_bin_through`, which takes the operators as
  an argument — TT and EE multiplicative, TE additive as a ratio to TT so the free amplitude
  cancels.
* **The operator:** `model3.py:104` `operators_at(sum_ev)`. One argument. Its body reads nothing
  but module-scope splines; **no parameter of the four reaches it**, and both call sites in the
  instrument (lines 144 and 158) pass a sum.
* **The one cosmology:** `r7842_60_*/lensing_operator3.py:41` and `:44` —
  `H0 67.40`, `omega_b h^2 0.02237`, `Omega_m 0.3150`, `tau 0.054`, `A_s 2.1e-09`, `n_s 0.965`.
  `spectra_at(sum_ev)` at `:51` varies the sum alone.
* **Not (a):** at `Sum = 0` the TT operator already departs from the identity by `7.3472e-02` at its
  largest, EE by `2.1084e-01`. **Not (c):** nothing but the sum reaches it. It *is* a real function
  of the sum — the TT ratio moves `1.2470e-02` between `Sum = 0` and `Sum = 0.30`.
* **The two sides are different objects:** the reference asks CAMB for `lensed_scalar`
  (`ref555_deg.py:91`, and for `unlensed_scalar` nowhere) and the data are the binned likelihood's
  own lensed sky (`score_ttteee.py:51`).
* **The bank is unlensed, taken as an absence over every NAME token:** of the generator's `722`
  distinct identifiers, **none** contains `lens`. That is stronger than a `grep`, which cannot tell
  a comment from a name — and the generator's one occurrence of the word *is* a comment.

### The order's parenthesis names two objects, and they are not equal

> "the instrument's lensing part is whatever ① finds (zero under (a) or (b))"

Under (b) that label is two-valued, and the guard says check that before identifying them:

* the **POTENTIAL** reading — the part of `dC/dtheta` carried by the lensing potential's own
  response to `theta`. The template cannot see `theta`, so this is **identically zero**, and for
  this object the parenthesis holds exactly.
* the **TEMPLATE** reading — the lensing term as the code writes it. The operators multiply, so the
  lensing part of the model is `(R − 1) C_unlensed` and its derivative is
  `(R − 1) dC_unlensed/dtheta`: **not zero.** Measured, its whitened tail vector is `0.092581` of
  the denominator.

Both are measured, by building the same `Model3` twice — once with `operators_at`, once with the
identity operator — which is exact, because the operator is applied per multipole before binning
and does not depend on the parameters.

---

## ② LENSING'S SHARE OF THE TAIL DISAGREEMENT, BESIDE THE DAMPING'S

Same 29 TT bins (`ell 1504` to `1980`), same whitening, same steps (`Omega_m 0.005`, `H0 0.5`) as
`r7958 ②`, which this revision reproduces exactly under `r7958`'s convention before adding anything.
One CAMB solve per point returns both spectra; lensing is `2.706` per cent of the reference's own
spectrum in the tail.

**The reading of record (amplitude matched):**

| range | par | damping | lensing (potential) | lensing (template) | both (potential) |
|---|---|---|---|---|---|
| the damping tail | `Omega_m` | `0.093624` | `0.680868` | `0.739277` | `0.714139` |
| the damping tail | `H0` | `0.039728` | `1.001255` | `1.068482` | `0.995502` |
| the acoustic peaks | `Omega_m` | `0.127426` | `0.664182` | `0.663200` | `0.668898` |
| the acoustic peaks | `H0` | `0.091734` | `0.817783` | `0.814863` | `0.823103` |

**Under `r7958`'s raw convention, for the record:** tail `Omega_m` damping `0.180316`, lensing
`0.268928`, both `0.363874`; tail `H0` damping `0.111333`, lensing `0.275018`, both `0.324909`.

* **Lensing is the larger of the two located contributions by a factor of `7.3`** on the tail, and
  it is far above the `0.30` registered.
* **The combined `Omega_m` tail share is `0.714139`:** most of what `r7959` called the unaccounted
  four fifths *is* lensing. The order's standing rule picked the right candidate.
* The two combined numbers are different objects and are reported apart: the norm of the summed
  difference is the share (`0.714139`); the sum of the norms (`0.774492`) is not.
* `H0`'s lensing share alone is `1.001255` — **above one, which is possible only because the
  contributions partly cancel.** A share above `1` here is a statement about cancellation, not an
  error, and the combined share for `H0` is `0.995502`.

### ⛔ Ⓝ⓸ REFUTED, and the reason is measured: the frozen template is worse than none

I registered the TEMPLATE reading as the *smaller*, on the ground that a frozen template already
carries part of the smoothing. It is the **larger** — `0.739277` against `0.680868` — because on
the tail the response the template does carry is **anti-aligned** with the reference's lensing
response, `cos = −0.589962`.

⇒ **Freezing the lensing template is worse than carrying no lensing at all in the tail:** the part
the instrument does carry moves the disagreement up rather than down. On the peaks the same two
vectors are nearly orthogonal (`cos = +0.072127`) and the two readings agree to `0.0010`.

### ⛔ Ⓝ⓷'s fate is a fact about the amplitude, not about lensing

The clause "above `0.30`" HOLDS on the reading of record (`0.680868`) and would have been REFUTED
under `r7958`'s raw convention (`0.268928`). Said rather than quietly scored.

---

## ③ THE SAME CONSTRUCTION ON THE ACOUSTIC PEAKS

`400 <= ell < 1500` (`r7946/compensators.py:65`'s own range), `122` TT bins, `ell 406` to `1495`,
whitened by **that block's** own Cholesky factor — not the tail's, because a whitening belongs to
its block. Both factors reproduce a vector's `chi^2` to `2.2e-16`.

* **⛔ Ⓟ⓶ REFUTED, and nearly a tie.** Lensing's `Omega_m` share on the peaks is `0.664182` against
  `0.680868` on the tail — `2.5` per cent *lower* where I registered it higher. What holds is the
  stronger statement: **lensing dominates the codes' disagreement about equally in both ranges**,
  so it is not a tail effect that the peaks happen to share.
* **⛔ Ⓟ⓷ was written against a number in the other convention, so it is two-valued.** The damping's
  `Omega_m` peak share is `0.127426`: below `r7958`'s published tail `0.180316` (HELD as
  registered), above the repaired tail `0.093624` (REFUTED like for like). Like for like the
  damping's share is *larger* on the peaks, and the reason is the **denominator** — the codes
  disagree far more in the tail, where lensing dominates, so the same suppression is a smaller
  fraction of a bigger gap.
* On the peaks too the combined share stays below `1`: `0.668898`.

---

## ④ WHAT A LIVE LENSING WOULD TAKE, AND WHAT IT WOULD COST — SCOPED, NOT BUILT

The order's condition is met — (b) and `0.714139` — so the item is taken.

### ⛔ One premise of the order needs correcting first

*"the lensing potential is already computed per cosmology for the lensing half"* reads as though a
live lensing could call a per-point solve that already exists. It cannot: **this instrument solves
nothing per point.** The CMB term is a `CubicSpline` over banked rows — `32` `lcdm_*.npz` rows at
`8` sum nodes plus the four `±1`-step directions — and the lensing half's own spectra are banked in
the same leg. A likelihood evaluation interpolates; it never integrates. Measured here: one
evaluation is `6.779e-05` s and one CAMB solve returning both spectra is `3.434` s, a factor of
`5.07e+04`. That factor *is* why the instrument banks.

### So the repair is the construction the instrument already uses

| piece | status | where |
|---|---|---|
| the unlensed spectra, per parameter direction | EXISTS | the committed bank, `32` rows |
| a lensed/unlensed ratio per cosmology | EXISTS, at ONE cosmology | `lensing_operator3.py`, `21` sum nodes |
| **the parameter dependence of that ratio** | **MISSING — this is the whole of the repair** | nowhere |
| a per-point lensing convolution | NOT NEEDED, and not present | nowhere (`72` modules probed) |

The operator, today a function of the sum alone, becomes a function of the sum **and** the four
parameters, banked on the `±1`-step directions that are already the instrument's basis.

### The price: a count times a measured unit, and nothing per evaluation

* **`8` CAMB solves** (four parameters, two signs) at the zero node, as the four directions
  themselves are banked: **`27.5` s**, once, at build time.
* **`168` solves** if the cross dependence with the sum is carried at every operator-grid node:
  **`577.0` s**, once.
* **Added cost per likelihood evaluation: zero.** The operator stays a spline lookup in exactly the
  shape it has now.

**⛔ Ⓒ⓶ refuted as framed, by the same correction.** I registered "one `C_L^phiphi` evaluation under
a quarter of one spectrum solve", which presumes both are per-point calls. Neither is. The
registered ratio has no referent in this instrument, and what holds in its place is measured and
stronger: zero per evaluation, `27.5` s or `577.0` s once.

**Nothing in the instrument is touched.** All four probed instrument files are byte-identical to
their `HEAD` blobs, and the unlensed twin is a process-local monkeypatch that `share.py` restores.

---

## WHAT IS OWED NEXT, AND WHAT IS NOT CLOSED

1. **The correction to `r7958 ②` is routed, not applied to the published prose by this seat** — the
   sentence is `r7959`'s and the figures of record are 69's to re-rule.
2. **Lensing is located but not closed.** `0.714139` of the `Omega_m` tail disagreement and
   `0.668898` of the peaks' is damping and lensing together; the remaining quarter to a third is
   neither, and nothing here names it.
3. **The anti-alignment is the sharper finding and it is one point's.** That freezing the template
   is worse than omitting it is measured at the re-derived point on 29 bins; whether the sign of
   that alignment holds across the sum range is not measured.
4. **Both halves are banks**, which is the fact that sets the shape of any repair on this
   instrument and is worth carrying forward past this revision.
