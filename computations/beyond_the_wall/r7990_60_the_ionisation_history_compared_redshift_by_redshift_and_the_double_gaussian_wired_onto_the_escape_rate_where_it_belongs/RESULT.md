# r7990 — the x_e(z) comparison, the term that parts, and the double Gaussian's place

`r7989` (69) item ①, registered alone at `9c2d505be` before anything was measured.
**28 arms, 0 failed, 4 refuted, 0 CAMB solves, 6.5 s.**  ⛔ **`S2` and `S4` both fired.**

## the one-sentence answer

The first departure above `0.1 %` is at **`z = 2732.41`** and it is **helium**, not a term of the
hydrogen equation; the epoch's carriers are two **hydrogen** terms — the **level pair** and the
**double Gaussian**, which belongs on `K` and which `r7988` had on `α_B` — and with every named term
at the reference's value the gap closes **94.42 %** to **`+0.0611377`**, which is **outside `0.05`**,
so **no epoch is adopted**.

## ① where the histories part, and why it is not where the epoch comes from

| `z` | live, against CAMB | with every named term at RECFAST's value |
|---|---|---|
| 3000.00 | `-0.054018 %` | `-0.000100 %` |
| **2732.41** | **`-0.100018 %`** | `-0.047582 %` |
| 2135.46 | **`-5.041104 %`** | `-5.041035 %` |
| 1500.00 | `-0.013339 %` | `+0.000156 %` |
| 1300.00 | `+1.072657 %` | `-0.029645 %` |
| 1089.92 | `-0.341091 %` | `-0.138520 %` |
| 1000.00 | `-1.417901 %` | `-0.112532 %` |
| 800.00 | `-3.289612 %` | `-0.034514 %` |
| 200.00 | `-6.611511 %` | `-0.010902 %` |

⛭⛭ **The first crossing of `0.1 %` is at `z = 2732.41`, and it is the HELIUM MODEL.**  This side
solves `He II → He I` by **Saha**; the reference evolves it.  So this side's helium is gone far too
early: `x_HeII` is `0.9721` at `2732` and `2.136e-12` at `1500`, and helium's share of `n_e` falls
below `1e-4` only below `z = 2135.46`.  The departure deepens to `-5.04 %` at `2135` and is back
inside `0.02 %` by `1500` — **a transient in one species, not a drift in the other.**

⛔ **And that departure cannot reach the epoch**, because `τ` from today never integrates above its
own crossing.  Measured rather than argued: the all-terms variant leaves the helium deviation
untouched (`-5.041035 %` against `-5.041104 %`) and still closes `94.42 %` of the epoch gap.

⛔ **`S4` fired and is honoured:** the subtraction is reported on **both** objects.  On hydrogen
alone it "finds" a parting at the top of the window at `-7.57 %`, which is `f_He` and not a history
difference — `x_e` is **two-to-one** on this side (`xe_history` returns hydrogen, `xe_total` adds
helium), and the convention is checked by **computing** `1 + f_He` at the reference's own `Y_He`
against its `x_e(3000)`: `1.0818793` against `1.0813827`, a gap of `+5.0e-04`.  *The small excess is
the reference's remaining `He III` at the top of its own grid.*

## ② the term by substitution — eleven runs, one term at a time

| term replaced by RECFAST's form | move in `z` |
|---|---|
| the Pequignot fit at v1.5's fudge **with the double Gaussian on `K`** | **`-0.5593528`** |
| **the hydrogen level pair** (ionisation and Lyman-α as RECFAST's wavenumbers) | **`-0.5027674`** |
| the Pequignot fit at v1.5's fudge alone | `-0.2852764` |
| **the double Gaussian on `K` alone** | **`-0.2726007`** |
| the Pequignot fit at v1.0's fudge | `-0.2047858` |
| the expansion rate, the reference's own | `-0.0118426` |
| the mass per hydrogen atom | `-0.0022923` |
| the helium fraction the reference ran at | `-0.0000415` |
| the electron density in the recombination term | `2.8e-10` |
| the Saha start with helium's electrons | `3.0e-10` |
| `f_He`'s helium-to-hydrogen mass ratio | `0.0` |
| the double Gaussian on `α_B`, as `r7988` had it | **`+0.3025437`** |
| the matter temperature evolved | `+0.0488933` |

⛔ **No substitution moves the PARTING at all** — ten of eleven leave it at `2732.41` — because the
parting is not in a term of the hydrogen equation.  ⇒ *The order asked for the term responsible for
the parting and the term responsible for the epoch as one question.  They are two, and that is this
revision's finding.*

⛭ **A term can be wrong and carry nothing.**  The recombination term is written `α n_H x_H²` where
the reference uses `α n_H x_e x_H`, so it omits helium's electrons — a real defect.  Supplying them
makes the rate `1.0791×` larger at `z = 2732` and changes `x_H` by at most **`2.58e-09`** anywhere,
because wherever helium is ionised hydrogen sits at Saha equilibrium and the rate does not set the
abundance.  **The control is what makes that a measurement.**

## Ⓚ the double Gaussian is on the escape rate

⛔ **The placement flips the sign.**  RECFAST v1.5's double Gaussian multiplies
`K = λ_α³/(8πH)`, the Lyman-α escape, with its argument in `ln(1+z)` — **not** `α_B`, where `r7988`
put it.  On `K` it moves the epoch **`-0.2726007`**; on `α_B`, **`+0.3025437`**.  So `r7988`'s
`+0.0419641` was a measurement of a misplacement, and the registered band — `0.2` to `0.6`
**downward**, read backwards off cc66's own `+0.361` for switching them off — **held**.  The two
amplitudes are read from cc66's record (`-0.1395272483`, `+0.0729891952`); the two centres and two
widths are typed here, and that is disclosed.

## Ⓗ the expansion rate, recovered without a new solve

`dη/dz = -1/H` exactly, and cc66 banked `η`.  **This instrument's `H(z)` is low against the
reference's by `-2.2629e-04` at the crossing**, `-2.8503e-04` at `z = 1500` and `-4.9911e-05` at
`z = 200` — z-dependent, so it is in the **radiation content** and not in `H0`.  The derivative's own
smoothness is checked: a five-point stencil agrees with the two-point one to `6.08e-05`, two orders
below the difference being read.  Its own move on the epoch is `-0.0118426`.

## ⛔ the epoch does NOT land, and the residual is physics

**`1091.0185156` → `1089.9848358`** against the reference's `1089.9236981`: **`+0.0611377` remains**,
`94.42 %` of the original `+1.0948174` closed.  **`S2` fires.  No epoch is adopted**, `r_s` and `r_D`
stay where `r7985`/`r7986` left them, and the residual is reported with its size and its **shape**:

- it is **not** a flat offset.  The largest remaining deviation in `x_e` sits **at the crossing**
  (`0.1385 %`) and falls by orders of magnitude above it (`0.0002 %` at `1500`) and below it
  (`0.0109 %` at `200`).  ⇒ **The next term acts while hydrogen is recombining, not on the tail.**
- the floor below the solve's end is **ruled out**: carrying the history from `z = 80` to `z = 10`
  moves the crossing the **wrong way**, `+0.0030992`.
- and it is **not this machinery's numerics**: refining **both** grids of the optical-depth integral
  by four moves the crossing `0.00306`, and the ODE grid by four moves it `0.0004` — an order and
  more below the `+0.0611` that remains.  *A residual of a few hundredths is a finding only once the
  integral that measures it has converged past it.*
- `r7988`'s `12.9 %` rate reduction, which lands the epoch exactly, appears **nowhere**: every
  substitution carries RECFAST's own value or the reference's own grid.  **`S3` did not fire because
  nothing was offered to it.**

## ⛔ the ionisation module is NOT edited, and the reason is measured

`r7989` ruling 1 says to wire the fit and **not to adopt it as the default until the epoch lands**.
It does not land.  And editing the module has a measured cost: **`r7963+cc66`'s provenance map
asserts that `RD_diffusion_direct.py` has not changed since the banked `C_l^φφ` was written, and
that arm is TRUE.**  Changing its bytes would make a true claim false, for a switch the ruling says
not to adopt yet.  ⇒ **The repair stays in this revision's worker, where it is measured, and the
module's bytes wait for the revision that adopts them.**  Asserted on the bytes rather than
promised: the module on disk is byte-identical to `HEAD`'s.

## Ⓥ ruling 2's line, which landed

One comment block sits at the `93.14` literal, **located by walking contiguous comment lines up from
the `ONU` assignment's own line on the parse tree** — adjacency measured, the lesson `r7988` paid for
one row down — and the expression is unchanged.  It states no number this line has not read from a
named file: the reference's `92.98510750` is cc66's, and `94.064375`, `92.704706` and the
`+0.166578 %` are `r7988`'s own record, checked here against it.

## the four refutations, each restated

- **`Ⓧ①`** — the location held (the parting IS above `1500`); the **mechanism** did not.  Restated by
  `Ⓧ①ᵃ`: the term is real and **inert**, with the control to prove it.
- **`Ⓧ②`** — no substitution moves the parting.  Restated by `Ⓧ②ᵃ`: the parting is the helium
  **model**; what substitution localises is the **epoch**.
- **`Ⓚ②`** — "byte-identical unset" is not the right claim, because there is no switch.  Restated by
  `Ⓚ②ᵃ`: the module is untouched, and why.
- **`Ⓔ①`** — the epoch does not land.  Restated by `Ⓔ①ᵃ`: `S2`, with the residual's size and shape.

## owed, declared

Item ② of the order is **carried and not claimed**: the integrand comparison; the one enumeration
from `r7982` onward with the two standalones; the limit of record on **nuhier** with the Fisher σ per
bank and the `93.14`/`92.985` note; the cr arm's pin re-fit.  ⛔ *Each is read AT an epoch, and the
epoch is not settled.*

And one thing is owed from the reference side: **cc66's record carries the two Gaussian amplitudes
but not the two centres and two widths**, which are typed here.  A request is routed.
