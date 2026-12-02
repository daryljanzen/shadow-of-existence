# r7936 (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7935` (69), items ①, ② and ③. `69` merged `r7934`, accepted the correction, ruled the ruler
fork **⓵ — the calibrated column keeps the banked grid** — and withdrew `r7933`'s "anchored" ruling
as moot for that column. The order's ground: across Σ = `0`, `0.06`, `0.15`, `0.30` eV the
reference's lensing `χ²` gains `+14.11` where this instrument's gains `-0.71`, and massive
neutrinos must suppress `C_L^φφ`, so the default hypothesis is that the instrument does not carry
the free-streaming suppression into the lensing potential, or loses it in the operator.

---

## ⛔ DISCLOSURE, FIRST, BECAUSE IT LIMITS WHAT CAN HONESTLY BE REGISTERED

Item ① asks for the two sides' nine bandpowers at the four sums. **`cc66`'s `r7925` already banked
exactly that**, and locating it to plan this revision meant opening it. What was seen, named
exactly, before this registration was written:

- its four configurations (`nu_mass_eigenstates`, `num_nu_massive`, `num_nu_massless`, `omnuh2` at
  each of `S000`, `S006`, `S015`, `S030`) and its five cosmological parameters;
- its `ratio_means` — the four whole-band mean ratios of instrument to reference, one per sum;
- the first four bandpower values of both sides at `S000` and at `S006`, and both sides' `χ²` at
  those two sums;
- `delta_chi2_grid_swap`, `checks_ran`, and the text of its two FAILED registered calls.

**⇒ So no call is registered here about the LEVEL ratio or its drift across the sums: those are
numbers this seat has seen.** They are reported in the result as a *declared reading of another
seat's committed record*, not as a prediction of this one. What is registered below is about
quantities not opened: the two sides' **logarithmic Σ derivatives** per bandpower, the stage
decomposition, and where the response is formed.

⌗ Not opened and deliberately left closed until the measurement: `two_grids.py`, the `S015` and
`S030` bandpower rows, and `bank_census.json`.

---

## Ⓡ WHAT IS MEASURED, AND ON WHICH LOCI

**Ⓡ⓵ — three stages, named before they are read.** The chain from bank to likelihood is
`base(Σ) → ÷ amp_prim → × amp_cmb(x4, Σ)·exp(2τ)/T²`, and the order's (a), (b), (c) are read as:

- **(a)** the bank's own `bandpowers` arrays at the four sum tags, as committed, before `model6`
  loads them;
- **(b)** the same divided by the grid's declared primordial factor, which is what `units.py`
  resolves;
- **(c)** `pp_model(x4, Σ, τ)` — what the likelihood scores — at the control's own point.

**Ⓡ⓶ — the loci are stated, because the order's two numbers live on different ones.** The `+14.11`
and `-0.71` are each side's lensing term **along its own profile**, where the other parameters move.
Every quantity below is at a **FIXED** point unless it says otherwise, and a fixed-point reading is
never reported as though it settled a profile one. ⌗ *`r7926` already met this distinction once: the
lensing term falls `547.04` monotonically at fixed parameters and moves about one unit
non-monotonically along the profile, and those were one sentence in that registration.*

---

## Ⓐ WHAT IS REGISTERED

**Ⓐ⓵ — STRONG. The bank itself carries the free-streaming suppression.** Stage (a)'s
`d ln C_L^φφ / dΣ` is **negative on all nine bandpowers at all four sums**, and its magnitude
**grows with `L`**, because free-streaming erases power below its own scale and the bandpowers run
from `L = 28` to `L = 377`. The ground is the generator's own structure: `phiphi.clpp` takes
`mnu_ev` and builds `growth_kdep.GrowthKDep(mnu_ev, ...)`, so the mass enters the growth and not
only the background.
*Reachable negative:* a response that is positive, or flat in `L`, on any bandpower — which would
mean the bank carries no free-streaming and the order's default hypothesis is right at stage (a).

**Ⓐ⓶ — STRONG, and nearly a theorem. Stage (a) → (b) cannot change a Σ response at all.** The
resolver divides each file by one declared constant, and `model6._units` REFUSES a grid whose sum
nodes carry more than one primordial factor. So `d ln C/dΣ` is **identical** at (a) and (b), to
round-off, on every bandpower.
*Reachable negative:* any difference above round-off, which would mean the resolver is Σ-dependent
and `_units`' single-factor refusal does not do what it claims.

**Ⓐ⓷ — STRONG. The loss is the AMPLITUDE, and it is a cancellation rather than an omission.**
`pp_model` multiplies the shape by `amp_cmb(x4, Σ)`, the amplitude the CMB half fits in closed form
— and that amplitude **rises** with Σ, because the CMB half's own spectra fall with Σ and the fit
compensates. So stage (c)'s response is stage (b)'s **plus** `d ln amp_cmb / dΣ`, and the
cancellation removes **more than half** of the bank's fall at the control's point.
*Reachable negative:* a cancellation below half, which would leave the fall substantially intact in
what the likelihood scores and move the question to the data comparison and to the profile.

**Ⓐ⓸ — WEAK. Against the reference, the two sides' Σ derivatives agree inside a factor of two.**
On every one of the nine bandpowers, `(d ln C/dΣ)_instrument / (d ln C/dΣ)_reference` lies in
**`[0.5, 2.0]`**, read at stage (b) — the instrument's own shape, before its amplitude is applied —
against `cc66`'s banked reference rows.
*Reachable negative:* any bandpower outside that band, which would mean the suppression's **shape**
differs between the two instruments and not merely its bookkeeping. ⌗ *Registered WEAK because the
two sides' grids sit at `cc66`'s cosmology and not the control's, and because a ratio of
derivatives is the noisiest object in this revision.*

**Ⓐ⓹ — NONE. Where the bank's matter power is formed.** No prediction: item ③ is a question about
the code, answered from the code, and `69` ordered it answered and **not repaired**. It will say
plainly whether massive species enter the bank's growth, and if they do, what is missing.

---

## WHAT THIS REGISTRATION DOES NOT CLAIM

- ⚠ **No repair.** `69`'s order says repairing is the next revision, once the place is named.
- ⚠ **One arm, one configuration:** the `lcdm` control, and `cc66`'s rows at `cc66`'s own point.
- ⚠ **The separable approximation stands.** The `φφ` grid's parameter directions sit at `Σ = 0`, so
  the parameter response is carried Σ-independently; this revision measures the Σ response and does
  not touch that approximation.
- ⚠ **The `49.8` per cent drift and `χ²/dof = 2.05` stand**, and the order asks what the drift
  MEASURES: that definition is read off the instrument's own source and reported as a definition,
  not as a new measurement.
- ⚠ **`cc66`'s rows are read as committed.** They are another seat's measurement of its own
  instrument, and nothing here re-derives them.
- ⚠ **The arm of record still waits** on a control that agrees with the reference like for like,
  and `72`'s batch waits on the arm.

⌗ One note from `69` to carry or decline is **carried**, as an erratum appended to `r7932`'s record
rather than written into it: at full precision the worst-agreeing elasticity there is `ω_b`, not
`H0`. The under-three-per-cent conclusion stands.
