# r7942 (60) — the tilt response settled at `PRIMNORM = 0`, and the degeneracy split by term

Order `r7941` (69), items ①, ② and ③. Registered in `PREDICTION.md` and **pushed before the first
number** (`197dadde9`); the modules followed before they had run.

`tilt_factor.py`: **18 gates, 0 failed**. `degeneracy_by_term.py`: **17 gates, 0 failed**.
`tilt_crossing.py`: the counterfactual the order asked for.

---

## ① THE TILT-RESPONSE QUESTION IS SETTLED, AND READING ⓵ STANDS

Two points were run at `PRIMNORM = 0` at the banked offsets' own switch set — `S000` at
`n_s = 0.965`, `NSp` at `0.985` — and the implied factor read as `banked_absolute / fresh_relative`
per bandpower.

| | implied factor | predicted `(4/9) A_s k_p^(1 - n_s)` | worst departure |
|---|---|---|---|
| `S000`, `n_s = 0.965` | `8.395534e-10 … 8.407203e-10` | `8.404284135219e-10` | `1.041e-03` |
| `NSp`, `n_s = 0.985` | `8.914676e-10 … 8.926630e-10` | `8.923214373062e-10` | `9.569e-04` |

**The discriminator:** the ratio of the two implied factors is `k_p^(0.965 - 0.985)` to `2.036e-04`
per bandpower. So the factor **carries each file's own tilt** and is not one constant.

**⇒ The banked tilt direction carries the primordial-amplitude response**: the numerator's two
files sit at factors `k_p^(∓0.02)` either side of the denominator's, which is a `±6.175` per cent
amplitude tilt per step that a shape-only direction would not have.

**⇒ And reading ⓵ stands.** `amp_cmb` is a closed-form solve against the CMB bandpowers; read off
its parse tree it names `F, binned, cmb, d, den, float, m, nan, np, self, sum_ev, x4` — **no pivot,
no `A_s`, no `n_s` power** — and `pp_model` divides by the base's own factor exactly once. There is
no second copy, so the direction is legitimate as banked. *`69`'s working reading was the right
one.*

### ⛔ ALL THREE REGISTERED BARS WERE REFUTED, AND THE REASON IS NOT THE CLAIM

Ⓕ⓵ asked for flatness to `1e-12`; it is `1.4e-03`. Ⓕ⓶ and Ⓕ⓷ asked for `1e-10`; they give
`1.0e-03` and `2.0e-04`. **The cause was measured, not asserted.** The factor enters at
`phiphi.py:107`, before a `CubicSpline` of `log D2ref` and before a `scipy.quad` whose **default
`epsabs = 1.49e-8`** is then asked of an integral of order `1e-07` to `1e-08`. Remove that
absolute tolerance from both runs and the implied factor is

| | spread across the nine | departure from the prediction |
|---|---|---|
| `S000` | `9.992e-15` | `9.437e-15` |
| `NSp` | `1.288e-14` | `7.772e-15` |

— **machine precision.** So the bars were right about the mathematics and wrong about the path, and
the structure they were testing is exact.

### ⛔ AND A FINDING THAT IS NOT ABOUT THIS QUESTION AT ALL

**The banked absolute bandpowers THEMSELVES move by `1.845e-03` and `1.802e-03` when that tolerance
is tightened.** The lensing bank the limit reads is integrated with an absolute tolerance comparable
to the integral it is bounding, so its per-bandpower accuracy is set by `epsabs` and not by
`epsrel`. *That is a floor on every lensing bandpower in the corpus, and nothing has been measured
against it before.* It is routed, not repaired here: the order did not ask for it and a re-bank is
not this revision's to take.

### what reading ⓶ would have moved: `-0.017767` meV

Reported with no call attached, because the order asked for it and `PREDICTION.md` registered
**NONE** on its size. `tilt_crossing.py`, **5 gates, 0 failed**, re-reads the free calibrated
crossing with the direction corrected to shape-only — each file divided by its own measured factor,
exact to `9.4e-15`.

**The two directions are not slightly different, they are drastically different:**

| bandpower | as banked | shape only | ratio |
|---|---|---|---|
| 0 | `-3.461607e-02` | `-9.467095e-02` | `2.73` |
| 4 | `-5.869760e-03` | `-6.583510e-02` | `11.22` |
| 6 | `+7.038411e-04` | `-5.924833e-02` | `-84.18` |
| 8 | `+5.310590e-03` | `-5.463406e-02` | `-10.29` |

The banked direction changes sign inside the band; the shape-only one does not, and is roughly flat
at `-0.055` to `-0.095`. The worst ratio is `85.18`.

**And the crossing moves by `-0.017767` meV: `200.035378` to `200.017611`, the minimum staying at
`0.100` eV.** The as-banked run reproduces the landed crossing to `1e-9`, so the move is the
correction and not the wiring.

**⇒ So the question was worth settling for its own sake and could not have changed the limit
either way.** `69` wrote that *"a double-counted tilt would make the tilt channel too cheap, which
is exactly what ② shows the instrument has"* — it would not: the whole counterfactual is `0.018`
meV against a channel that `r7940` measured at `55.104` meV. The tilt channel's cheapness is not
this.

## ② THE TERM IS THE **CMB** TERM — AND `r7924`'s DEGENERACY ROW IS PRE-REPAIR

The `6 × 6` block `F = ½ ∂²χ²/∂θ∂θ` over `(Σ, H0, Ω_m, ω_b, n_s, τ)` at `r7888`'s calibrated
`Σ = 0.06` node, on `r7924`'s own step of record, built five times. `r7924`'s `hessian`, `_inv` and
`widths` are **executed from its own source** — digests `9c38671e30b2f89d`, `61b2c6ecda58d8ba`,
`57caf591797d69c4` — so the blocks cannot differ by a second implementation.

**Σ's correlation, each term on its own non-degenerate subspace:**

| term | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` |
|---|---|---|---|---|---|
| CMB alone | `+0.048924` | `-0.590284` | `+0.711127` | `+0.769480` | *blind* |
| lensing alone | — | — | — | — | — |
| BAO alone | *blind* | no `Σ` row | *blind* | *blind* | *blind* |
| `τ` prior alone | *blind* | *blind* | *blind* | *blind* | no `Σ` row |
| **combined** | `+0.178465` | `-0.339698` | `+0.321749` | `+0.460132` | `+0.133070` |

**⇒ The term that puts `Σ` along `ω_b` and the tilt is the CMB term, and the lensing half is what
BREAKS that degeneracy rather than what makes it.** It adds `Σ` curvature — diagonal `+4411`
against the CMB's `+5215` — that is aligned with neither, and every one of the four correlations
falls in magnitude when it is included.

The four term blocks **sum to the combined one to `2.346e-14`** of its largest entry; **nothing was
refused anywhere**; and the one-sided `Σ` row moves by `1.8e-09` (CMB), `4.7e-08` (lensing) and
`2.5e-09` (combined) when `dΣ` is halved.

### ⛔⛔ THE ERRATUM: `r7924`'s BANKED ROW IS THE CMB TERM ALONE

Ⓢ⓵ registered that the **combined** block would reproduce `r7924`'s banked
`marginal_correlation_with_sigma`. It does not — it is out by `3.894e-01`. **The CMB term ALONE
reproduces it, to `6.320e-06`.** And that is not a coincidence:

> `r7924`'s whole block IS this module's **CMB + BAO + prior**, with the lensing half **absent**,
> entry for entry, to `9.795e-12`. With the lensing block included the gap is `1.224e-02`.

The reason is in `r7924`'s own record. At that revision the lensing term was the **data-only
constant `1614.187115`** — which `r7924` itself discovered and states in those words — and a
constant has **zero Hessian**. `r7926` repaired the normalisation afterwards and **nothing has
re-read the block since**.

**⇒ So `r7924`'s degeneracy row, which `r7938` quoted and which `r7941` reads as the re-routing, is
PRE-REPAIR.** Post-repair the ordering is `n_s` `>` `Ω_m` `>` `ω_b` `>` `H0` `>` `τ`:

- the tilt is still the largest and `H0` still the smallest of the four, so **the direction of the
  re-routing survives**;
- but `ω_b` falls from `+0.711` to `+0.322` and is now **third, below `Ω_m`** — so `69`'s "the
  excess is largest in `ω_b`" does **not** survive;
- `H0` rises from `+0.049` to `+0.178`, so `ω_b` is `1.8` times `H0` and no longer `14.5` times it;
- and `τ` moves from `-7.8e-10` to `+0.133`, because the lensing half is what gives `τ` any
  curvature at all.

*The same reading at `r7934`'s calibrated node — a genuinely different point, `3.444e-02` away —
gives `H0 +0.192801`, `Ω_m -0.346123`, `ω_b +0.329861`, `n_s +0.463125`, `τ +0.122082`: the
correlations move by at most `0.014337`, so none of this turns on which record's node is used.*

### ⛔ TWO MORE REGISTERED CALLS REFUTED

**The registered blind list was wrong about the BAO term.** `PREDICTION.md` had it carrying
`(H0, Ω_m, ω_b, Σ)`. It carries **`Ω_m` alone** at this point and step: `model3` passes the sum and
`ω_b` to `chi2_bao` always and *"ignored unless RDSELF is set"*, which it is not here, and the `H0`
curvature of the banked spline is below the gate's own floor over a step of `1.6e-04` of a `STEP`
unit. **The consequence is stronger than the registration was: the BAO term has no `Σ` row at all,
so it contributes nothing to `Σ`'s degeneracy.**

**And Ⓢ⓷ cannot be read at all.** It registered the lensing term as the one putting `Σ` along `ω_b`
and the tilt. The lensing term's own block is **indefinite** — eigenvalues
`-5.78e+12`, `-9.353e+07`, `-2.356`, `+1865`, `+3085`, `+3.098e+08`, with negative diagonals in
`Ω_m` and `ω_b` — so it has no covariance and no correlation. *A single term of a joint score need
not sit at a minimum of its own.* It is indefinite at **both** loci, so that is a property of the
term and not of the point. The readable answer is the one above, and it is the opposite of what was
registered.

*A gate that would have compared the lensing reading across the two loci was guarded on a reading
that does not exist and so would simply not have fired. It now takes the control on the combined
reading and asserts the indefiniteness separately — the class of silence `r7940` was written
against, caught here in this seat's own gate.*

## ③ THE MACHINE

Threads pinned to one per process throughout, at `r7941` ③.

## ⚠ DISCLOSURE — WHAT THESE MODULES READ

`degeneracy_by_term.py` and `tilt_crossing.py` read the composite `pol_full` and `pp_full` under
`r7884/_legs`, which `.gitignore` excludes: that directory is DERIVED and `r7916` established its
files are byte-identical to tracked bank files. The wiring is `r7924`'s and `r7934`'s, unchanged.
**The receipt reads these modules' RECORDS and the tracked banks, never the farm.**
