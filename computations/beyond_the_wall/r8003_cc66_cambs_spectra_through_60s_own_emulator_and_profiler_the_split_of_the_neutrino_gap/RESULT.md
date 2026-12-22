# r8003 (cc66) — (59) ① AND ③: THE GAP IS SPLIT, AND THE LENSING HALF IS WHERE THE SPECTRA CANNOT REACH

**Order `r8003` (69), item (59).** ① CAMB at 60's own sixteen lcdm points, through 60's own emulator
and profiler; ③ the CR arm's departures against CAMB 2.0.4. ② is conditional on ① and did not
trigger — see the last section. `(55)` ② stays stood by.

## ⓪ THE ORDER'S PRECONDITION: NOTHING WAS MISSING

Every point, switch, ladder and binning is findable from the files' own records. The sixteen points'
cosmologies come from each point's own `switches` and `config`, not from a directory name; the CMB
ladder is the npz's `ls` (100 to 1996, stride 8, 238 multipoles); the 185×3 binning is
`score_ttteee.chi2_of` and the nine lensing windows are `lensing_like.bandpowers_from`, both
imported and called. **Nothing had to be reconstructed and nothing is owed on that count.**

## ① THE READ, ON THE LEG 60's OWN MODULES SEE

`POL_DIR` and the φφ directory point at a CAMB leg in the same two schemas; `Model6`, `Model3`,
`envelope_closed` and the `Half` wrapper are imported, not retyped. **Nothing in 60's modules is
edited.** The leg regenerates in 0.3 min from `_camb_leg.py` (16 CAMB solves, 1.0–1.9 s each).

| read | the instrument (`r8002`) | **the CAMB leg** | the reference |
|---|---|---|---|
| calibrated crossing | 202.047 meV | **132.784 meV** | 33.98 |
| calibrated Σ_min | 0.100 eV | **0.060 eV** | — |
| minimised crossing | 185.401 meV | **115.952 meV** | — |
| minimised Σ_min | 0.100 eV | **0.030 eV** | — |
| CMB half, crossing | 258.303 meV | **248.197 meV** | 41.439 |
| CMB half, Σ_min | 0.150 eV | **0.100 eV** | 0 |
| lensing half, Δχ² over 0→0.600 eV | 0.5618 | **0.4542** | 9.406 |
| lensing half, crossing | — | **never reached**, minimum at 0.400 eV | — |

**⇒ THE ANSWER TO THE FORK AS 69 PUT IT. ① did NOT land near 33.98, so by 69's own reading the
method is the gap — but it is not the whole of it.** Swapping the spectra moves the calibrated
crossing from `202.047` to `132.784` meV, which is `1.52` of the `5.95` the gap spans: **about a
quarter of it in log, and three quarters left in the method.** That is the registered claim — the
gap is SPLIT and neither (A) nor (B)+(C) is the whole of it — and it stands.

### ⚠ TWO REGISTERED BARS REFUTED, STATED AS REFUTATIONS

* **(a) "below 120 meV" is REFUTED on the calibrated read.** It lands at `132.784`. It HOLDS on the
  minimised read, `115.952`, and the two columns are the same leg read with and without the
  instrument's own drag-epoch ruler. *The bar was set on one number and the pass answers two; both
  are printed above rather than the one that happens to fit.*
* **(c) "the lensing half's Δχ² exceeds 2.0" is REFUTED, and in the OPPOSITE DIRECTION.** It is
  `0.4542` against the instrument's `0.5618` — the term got **less** informative, not more, while
  the reference's is `9.406`. ⇒ **This is the pass's largest finding and it is not the one it
  predicted.** The factor of `21` between the emulator's lensing term and the reference's survives
  the spectra being replaced entirely, so it is **not in the spectra**: it is in how the emulator
  forms the lensing prediction — the separable response (derivatives taken at Σ = 0 and carried
  sum-independently), the amplitude tied to the CMB fit, and the φφ interpolation across eight sum
  nodes. *My own reasoning for (c) said the flattening is a property of the emulator rather than of
  the spectra; that part was right, and the conclusion I drew from it — that swapping the spectra
  would therefore recover the range — was the wrong way round.*

### THE BARS THAT HELD

* **(b) ① stays above 60 meV** — `132.784`, and `115.952` on the minimised read.
* **(d) Σ_min at 0.06 eV or below** — `0.060` calibrated, `0.030` minimised, against `0.150`.
* **(e) the CMB half moves proportionally less than the lensing half** — the CMB half's crossing
  moves `3.9` per cent of itself (`258.303 → 248.197`); the lensing half's range moves `19.2` per
  cent of itself (`0.5618 → 0.4542`). ⌗ *It holds, and it is worth less than it looks: both moves
  are small, and what the pair actually says is that NEITHER half's own likelihood is where the
  factor of six lives, while the JOINT limit moves by a third. The halves double-count `tau` and
  BAO and do not add, so the joint's move is in the six-parameter profile and not in either term.*

### THE GATES, ALL FOUR GREEN BEFORE ANY LIMIT WAS READ

| gate | result |
|---|---|
| Ⓖ① the φφ leg resolves RELATIVE from its own file | `DECLARED_RELATIVE`, `amp_prim` exactly `1.0`, state from the file |
| Ⓖ①ᵇ no row minted in `PHIPHI_UNITS.tsv` | 13 adjudicated banks, none of them this leg |
| Ⓖ② reionisation off, times `exp(−2τ)`, is CAMB at `τ = 0.054` | worst `|ratio − 1| = 1.2726e-03` over `100 ≤ ℓ ≤ 1996` |
| Ⓖ④ the leg carries no factor two | binned TT / CAMB's own lensed TT = `1.000091`, range `0.996599`–`1.003610` |

**Ⓖ④ is worth more than a gate.** It says two things at once: the bank's factor `0.504672`
(`r7855+cc66`) is absent from a CAMB leg, so `limits_nuhier._mod()`'s halving must not be applied to
it — and, read the other way, **the instrument's own live lensing operator reproduces CAMB's lensing
to `0.4` per cent** when applied to CAMB's unlensed spectra. *That is an independent confirmation of
`r7966`'s operator, obtained as a side effect of building the leg.*

### THE TWO CONTROLS, RUN BECAUSE ONE COLUMN IS NOT A MEASUREMENT

**⛭⛭ THE HALVING CONTROL LOCALISES THE DAMAGE EXACTLY, AND IT IS THE AMPLITUDE TIE.** `_mod()`'s
factor two applied to the CAMB leg anyway, read in all four places:

| read | unhalved | **halved** |
|---|---|---|
| minimised crossing | 115.952 meV | **8.507 meV**, minimum pinned at Σ = 0 |
| calibrated crossing | 132.784 meV | **7.432 meV**, minimum pinned at Σ = 0 |
| CMB half, crossing | 248.197 meV | **248.197 meV** |
| CMB half, `chi2_cmb` range | 13.5012 | **13.5012** |
| lensing half, `chi2_lens` range | 0.4542 | **86.8227** |
| lensing half, crossing | never reached | **21.570 meV** |

**The CMB half is INVARIANT under the halving — bit for bit, to every digit printed — and the
lensing half's range moves by a factor of `191`.** ⇒ *`score_ttteee.chi2_of` fits ONE closed-form
amplitude, which absorbs the factor exactly; the only channel by which the bank's normalisation
reaches the lensing prediction is the amplitude `a` that the CMB half fits and `pp_model` then
consumes.* That is Ⓖ④'s conclusion **measured instead of argued** — the unhalved column is the one of
record — and it is more besides:

**⇒ IT NARROWS (c). The lensing term's flatness is NOT a floor in the bandpower likelihood.** The
same nine windows and the same covariance deliver `86.8227` of range when the amplitude is wrong by
a factor two, against `9.406` for the reference and `0.4542` here. So the term is not *incapable* of
range: at the correct normalisation it is the **Σ-dependence of `pp_model`** that is flat, and the
cause of (c) sits in the φφ shape interpolation and the separable response rather than in
`lensing_like`. *This is half of the next item, arrived at as a by-product of a control, and it is
reported as such rather than as the measurement that item asks for.*

**THE NEGATIVE-SUM NODES CANNOT DECIDE ANYTHING.** Sm06 and Sm12 are formed by the instrument's own
continuation through zero, not by CAMB, so their reach is bounded rather than assumed — both models
were rebuilt on a leg with them CUT and the whole read taken again:

| read | full leg | **cut leg** | move |
|---|---|---|---|
| minimised crossing | 115.952 meV | 119.681 meV | +3.73 meV (+3.2 %) |
| calibrated crossing | 132.784 meV | 133.387 meV | +0.60 meV (+0.45 %) |
| calibrated Σ_min | 0.060 eV | 0.060 eV | — |
| CMB half, crossing | 248.197 meV | 243.068 meV | −5.13 meV (−2.1 %) |
| lensing half, range | 0.4542 | **0.4542** | **none to four decimals** |

and node by node the worst |Δχ²| is `5.770e-01` on the CMB half and `8.610e-03` on the lensing half,
**exactly zero at all five sums the bank has a point at**, because the spline passes through its own
data there. ⇒ **(f) is settled: the extrapolated nodes carry no conclusion of this pass, and the
lensing finding is untouched by them to four decimal places.**

### TWO CORRECTIONS TO THIS PASS'S OWN REGISTRATION

1. **The leg is UNLENSED, not lensed as `PREDICTION.md` declares.** `model3._bin_through` multiplies
   every banked spectrum by `operators_at(sum)`, and with `LIVELENS=1` those are a lensed/unlensed
   ratio. A lensed leg would be lensed twice. Found by reading `model3`, before any number.
2. **The φφ leg is raw `C_L^φφ` declared RELATIVE, and the CMB leg carries no `2π`.** `pp_model` is
   `(a / T_CMB_UK²)·exp(2τ)/amp_prim · pp_shape` with `a` the amplitude the CMB half fits, so the
   CMB leg's scale and `amp_prim` are ONE choice. `k = 1` with `amp_prim = 1` is the pair that
   reproduces `r7853`'s own CAMB pairing, and `a / T_CMB_UK² = 0.897` on the leg confirms it.

## ③ THE CR ARM AGAINST CAMB 2.0.4 — A READ, NO COMPUTATION

Derived from `ACOUSTIC_two_arm.py`'s own parse tree and the two arms' banked `config` records, each
row marked against the **installed** camb 2.0.4 by introspection. The banked records differ in
exactly four keys — `ARM`, `LEAFGEOM`, `LEAFSCALES`, `YHE` — and the file's own branch adds the rest.

| departure | CAMB 2.0.4 | verdict |
|---|---|---|
| background parameters: H0 73.00, Ω_m 0.3066 (control 67.40, 0.3150) | `set_cosmology` | **carried** |
| Y_He 0.24533712 (control 0.24566997) | `set_cosmology(YHe=…)` | **carried** |
| `RAD_IN_RATE = False` — radiation is content, not a source | no setting; the Friedmann sum is compiled in | **not carried** |
| two clocks: `LEAFGEOM`/`LEAFSCALES`/`LEAFREC` all on the leaf rate | CAMB carries ONE rate | **not carried** |
| the handover: `Θ̂` flat in `k`, common phase, zero velocities, at the onset | `scalar_initial_condition` spans adiabatic + four isocurvature modes (+ `initial_vector`, their linear combinations) at CAMB's own early start | **not carried** |
| the discrete ladder `k_L = √(L(L+2))·2.750 / r_0` to `KMAXL = KFAC·LMAXL` | discrete `k` only for a closed universe, tied to the curvature scale; neither the stretch nor the truncation is settable | **not carried** |
| `FNU = 0.4052`, the handover's radiation fraction, setting `z_eq` | the photon/neutrino split follows `T_CMB` and `nnu` | **not carried** |
| `Z_REC = 1089.9`, a calibrated stand-in (69's ruling 2 at `r7987`) | `z_*` comes out of the recombination solve | **not carried** |

**⇒ Y17, plainly: the arm of record CANNOT be run on CAMB 2.0.4 with the sum free.** Two of its
eight departures are settings; six have no setting and no documented hook. The three that block it
outright are the rate without radiation, the two-clock split and the handover initial data — each
is a change to what CAMB solves, not to what it is told. ⌗ *The discrete ladder's only analogue,
closed geometry, reaches the same KIND of object and not the same freedom, so it is marked not
carried and the difference is stated rather than the name being accepted.* ⌗ *`Z_REC` is a
departure of the INSTRUMENT from CAMB on both arms and not of one arm from the other; it is listed
because it blocks the same run.*

## ② — NOT RUN, AND WHY, AS REGISTERED

② was registered as conditional on ① landing near the reference. It landed at `132.784` meV against
`33.98`, and the lensing half — the term the two hybrids were meant to split (B) from (C) on — came
back **less** informative than the instrument's, not more. ⇒ *Two hybrids built from a zero-mass
spectrum and a response would now be splitting a term that carries `0.45` of Δχ² across the whole
range, against the reference's `9.406`. The question the hybrids answer has moved, so I am saying so
rather than reporting a measurement of it.* **What I think the next item should be, for 69 to rule
on:** localise the lensing term inside the emulator — `pp_model` at the profile's own `x4` against
CAMB re-solved at the same PHYSICAL parameters, node by node. That separates the separable-response
approximation from the amplitude tie, and it is the measurement (B)-against-(C) was reaching for.

⌗ *The halving control above already settles half of that item without being asked to: the
amplitude tie is the WHOLE of the normalisation channel — the CMB half is invariant under a factor
two, bit for bit, and the lensing half's range moves by `191` — and the bandpower likelihood is NOT
the floor, since those same nine windows deliver `86.8227` of range when the amplitude is wrong.
What is left for the item is the Σ-dependence of `pp_model` itself: the φφ shape interpolation
across the eight sum nodes, and the separable response.*

