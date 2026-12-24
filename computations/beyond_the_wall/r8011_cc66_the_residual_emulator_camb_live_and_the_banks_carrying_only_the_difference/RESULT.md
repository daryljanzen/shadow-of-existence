# `r8011` (62) — **THE INSTRUMENT IS CAMB WHERE IT IS BANKED, SO δ IS 59× FLATTER THAN THE SPECTRUM AND STILL WILL NOT EXPAND: ITS OWN RESPONSE DRIFTS 2.58× ITS OWN SIZE IN Σ**

Registered at `PREDICTION.md`, commit `e014f61a0`, pushed before a line of this computation existed,
**with the bar for ② stated in it**. Nine bars: **2 HELD, 3 REFUTED, 4 NOT MEASURED** — the four
because **③ did not run**, which is what ⓪ᵇ's own bar requires of a ② that does not accept.

---

## ① δ AT THE 22 BANKED POINTS — AND THE FIRST RESULT IS THAT **δ IS SMALL**

22 live CAMB solves at the banked cosmologies (44 arm-points; one solve gives TT/TE/EE and φφ).
`δ_b = A_inst·m_inst,b − A_camb·m_camb,b` on the 555 kept bins, each side with `score_ttteee`'s own
closed-form amplitude, so the difference is a **shape** residual in data units and not the two
conventions' overall scale.

| | `max|δ|/σ` | `chi2(δ)` | `max|δ_pp|/σ` |
|---|---|---|---|
| the lcdm centre, `Σ = 0` | `0.1993` | `1.912` | `0.5750` |
| the six `Σ` nodes, worst | `0.2053` | `2.874` | `0.5750` |
| the eight directions at `Σ = 0`, worst | `0.4585` | `9.366` | `1.6517` |
| 60's eight re-solved at `Σ = 0.30`, worst | `0.4520` | `9.871` | `1.3682` |

⛔ **BAR (a) IS REFUTED, AND ITS REFUTATION IS THE HEADLINE.** It said δ would be large at the centre
— `max > 1.0 σ`, `chi2 > 100`. It is `0.1993 σ` and `1.912`. **Where the instrument is banked it
agrees with CAMB to a fifth of a data sigma per bin and under two units of χ²**, so the `25.75` of
CMB-half χ² the gap costs at `Σ = 0.30` is **not** the instrument's physics departing from ΛCDM. It
is the expansion, which is what 69's `r8011` headline said and what this now measures at the points
themselves.

⌗ **AND NONE OF `(59)`'s SOLVES COULD BE REUSED, for a reason worth stating.** `(59)`'s records are
at the **profiler's own optimum at each `Σ`** — `H0 = 68.6678, Ω_m = 0.2984, n_s = 0.9687` at
`Σ = 0` — and the banks sit at the lcdm **centre** and its grid steps. **Zero of the 22 coincide.**
Nor could a coincidence have saved a solve: those records store the *scores*, not the spectra, and δ
needs the spectrum. A solve costs `1.3` s here, against megabytes to bank one.

---

## ① ᵇ THE PREMISE OF THE WHOLE CONSTRUCTION — **BARS (b) AND (c) HOLD, AND BY TWO ORDERS**

| direction | δ moves (σ) | the spectrum moves (σ) | factor |
|---|---|---|---|
| `H0` | `0.1902` | `11.3817` | **`59.9`** |
| `OM` | `0.0941` | `5.2397` | **`55.7`** |
| `WB` | `0.0570` | `3.7178` | **`65.2`** |
| `NS` | `0.0060` | `1.9741` | **`327.7`** |
| `Σ: 0 → 0.30` | `0.0425` | `2.4922` | **`58.7`** |

**(b) HELD** — 4 of 4, not the 3 of 4 the bar asked. **(c) HELD** — `58.7` against a bar of `3`.
*The residual really is flatter than the spectrum by between one and two and a half orders of
magnitude, so the premise of residual emulation is not in doubt.*

---

## ② THE VALIDATION — **AND IT DOES NOT ACCEPT, ON EITHER READING**

The order's words are *"expand δ exactly as 60's emulator expands the full spectrum"*, and that has
**two faithful readings**, both run:

* ⒤ **FRACTIONAL**, which is the literal one: `δ_base(s)·(1 + Σ g^δ_k x_k + ½ h^δ_k x_k²)` with
  `g^δ, h^δ` divided by `δ(S000)`, exactly as `Model3` and `pp_shape` write their series.
* ⒥ **ABSOLUTE**: the same central differences carried as an increment,
  `δ_base(s) + Σ [(δ⁺−δ⁻)/2·x_k + ½(δ⁺−2δ₀+δ⁻)·x_k²]`.

| at `Σ = 0.30` | worst `max|Δδ|/σ` | worst `chi2` | worst bandpower (σ) | vs the full spectrum |
|---|---|---|---|---|
| ⒤ fractional | `17.2773` | `437.258` | `4.8675` | `0.05` and `0.09` — **worse** |
| ⒥ absolute | `0.2722` | `2.260` | `0.1377` | `3.29` and `16.53` |
| the full spectrum's own error | `0.8954` | `37.350` | `0.147` | — |
| **⓪ᵇ's bar** | accept `≤ 0.10`, reject `> 0.30` | accept `≤ 1.0`, reject `> 9.0` | accept `≤ 0.10` | `≥ 5` and `≥ 10` |

⛔ **⒤ IS A REJECT BY A FACTOR OF FIFTY-SEVEN, AND THE REASON IS STRUCTURAL.** A fractional response
divides by the base. `C` is positive on every bin, so `g_k = (C⁺−C⁻)/2C₀` is well posed. **δ is a
difference and crosses zero inside the 555**, so `g^δ` is unbounded wherever `δ₀ → 0`. *The
multiplicative writing of 60's series is not transferable to a residual at all* — that is a
property of residual emulation, recorded rather than regularised away.

⛔ **⒥ IS "NEITHER", AND THAT IS STILL NOT AN ACCEPT.** It misses all three accept clauses
(`0.2722 > 0.10`, `2.260 > 1.0`, `0.1377 > 0.10`) and clears neither reject clause, and of the two
"much smaller" clauses it passes one — `16.53` in χ², against a bar of `10` — and fails the other,
`3.29` in the max norm against a bar of `5`. **③ is conditional on an ACCEPT, so ③ did not run.**

⌗ *It is worth saying plainly that ⒥ is a large improvement: `2.260` of χ² against the full
spectrum's `37.350` at the same point is a factor of `16.5`, and against the gap's own `25.75` at
that sum it is a factor of `11`. It is not nothing. It is not an accept either, and the bar was
written down before the number existed precisely so that this sentence could not be the verdict.*

---

## ②ᵇ **WHY IT MISSES — AND IT IS THE SAME DISEASE, ON A QUANTITY 59× SMALLER**

Neither reading can give δ's parameter response any `Σ`-dependence of its own: 60's `g_k(s)` varies
with `Σ` because the direction spectra are re-binned through `operators_at(s)`, and δ is already
binned, so nothing plays that part. The sixteen `Σ = 0.30` points measure exactly that:

| direction | δ's first-order response at `Σ = 0` | how far it MOVES by `Σ = 0.30` |
|---|---|---|
| `H0` | `0.0951 σ` | **`0.2453 σ`** |
| `OM` | `0.0471 σ` | `0.1241 σ` |
| `WB` | `0.0285 σ` | `0.0517 σ` |
| `NS` | `0.0030 σ` | `0.0068 σ` |

⇒ ** δ's RESPONSE DRIFTS BY 2.58 TIMES ITS OWN SIZE OVER THE SAME INTERVAL. ** The worst drift,
`0.2453 σ`, accounts for all but `0.027` of ⒥'s worst miss of `0.2722 σ`. **The residual emulator
fails for precisely the reason the full-spectrum emulator does — a `Σ = 0` stencil cannot carry a
response that changes with `Σ` — and δ does not escape it; δ is *worse* placed, because its response
is almost entirely drift.** The second-order term drifts far less (`H0`: `0.0671` on `0.3976`), so
the quadratic is not what is failing.

⛔ **AND THE OBVIOUS REPAIR IS CIRCULAR.** 60's ② remedy — the stencil re-solved at `Σ = 0.30` and
the correction linear in `Σ` — applied to δ would be **exact at the sixteen by construction**, and
the sixteen are the only measurement of the drift that exists. *A remedy fitted on its own
validation set cannot be validated.* Breaking that needs a second nonzero sum: the eight directions
at `Σ = 0.15` or `Σ = 0.45` on both arms, which is sixteen bank solves on 60's machine and no new
CAMB work here, since δ's CAMB side is already built at every point this revision touched.

---

## ④ THE CR ARM, ONE SENTENCE AND NO COMPUTATION

The same construction on the arm of record needs `cr`'s banks at the identical stencil — the Σ nodes
and the eight directions, which `pol_grid_bvel1_nufd_only_r8002` and its `phiphi` counterpart
already carry for `cr`, plus the eight re-solved at `Σ = 0.30` which **do not exist on that arm** —
and it needs `δ = cr − CAMB-ΛCDM` to be small enough to expand, which is exactly what cannot be
assumed there: on `lcdm` δ is small because the control was *built* to be ΛCDM, whereas on `cr` the
departure from ΛCDM is the physics the paper is about, so δ carries the whole signal rather than a
residual and `(b)`'s two orders of magnitude of flatness are the first thing that would have to be
re-measured rather than inherited.

---

## THE NINE BARS AS REGISTERED

| bar | verdict | the number |
|---|---|---|
| **(a)** δ is not small at the centre | **REFUTED** | `0.1993 σ`, `chi2 = 1.912` |
| **(b)** δ flatter in the parameters, `≥ 3` on `≥ 3` keys | **HELD** | 4 of 4: `59.9, 55.7, 65.2, 327.7` |
| **(c)** and flatter in `Σ`, `≥ 3` | **HELD** | `58.7` |
| **(d)** ② passes the accept bar | **REFUTED** | ⒤ reject, ⒥ neither |
| **(e)** and beats the full spectrum `≥ 5` and `≥ 10` | **REFUTED** | `3.29` and `16.53` — one clause of two |
| **(f)** ③ within `5` meV of `46.55` | **NOT MEASURED** | ③ did not run |
| **(g)** the hull bound becomes inert | **NOT MEASURED** | ③ did not run |
| **(h)** the profile travels less | **NOT MEASURED** | ③ did not run |
| **(i)** the lensing half comes right | **NOT MEASURED** | ③ did not run |

⌗ *Not one bar was re-worded, softened or withdrawn. `(a)`'s refutation is the revision's own
headline and `(e)` is refuted on a conjunction it passes half of, both of which are recorded as they
were registered.*
