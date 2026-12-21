# r8003 (cc66) — CAMB's SPECTRA THROUGH 60's OWN EMULATOR AND PROFILER: WHICH OF THREE PLACES HOLDS THE FACTOR OF SIX

**Order `r8003` (69), item (59).** *① Solve CAMB at exactly the points of 60's two lcdm grids that
`r8002`'s limit reads — every sum node and every direction, the same switches where CAMB has them,
the same 185-bin TT/TE/EE binning and the same lensing bins. Put CAMB's spectra in place of the
instrument's inside 60's own emulator and profiler, unchanged, and read the limit, Σ_min and both
halves. If this lands near 33.98 the method is sound and the gap is in the spectra; if it does not,
the method is the gap and the size of the miss is the finding. ② Two hybrids, only if ① lands near
the reference. ③ A read, no computation: every departure the CR arm of record makes from the ΛCDM
control, and whether CAMB 2.0.4 can carry it.* Item `(55)` ② stays stood by behind this.

**Registered before a line of the computation exists.**

## ⓪ THE ORDER'S OWN PRECONDITION, ANSWERED FIRST: NOTHING IS MISSING

69 asked that I say so in the reply rather than reconstruct anything. **Every point, switch and bin
is findable from the repository, and none of it had to be reconstructed.** The sixteen lcdm points
the limit reads, with the file each lives in:

| node | Σmν (eV) | H0 | Ωm | ω_b | n_s | pol grid | φφ grid |
|---|---|---|---|---|---|---|---|
| `S000` | 0.00 | 67.40 | 0.3150 | 0.0224 | 0.965 | `pol_grid_bvel1_nufd_only_r8002` | `phiphi_…_nufd_only_r8002` |
| `Sm06` | **−0.06** | 67.40 | 0.3150 | 0.0224 | 0.965 | same | same |
| `Sm12` | **−0.12** | 67.40 | 0.3150 | 0.0224 | 0.965 | same | same |
| `S006` | 0.06 | 67.40 | 0.3150 | 0.0224 | 0.965 | `pol_grid_bvel1_nuhier_r8002` | `phiphi_…_nuhier_r8002` |
| `S015` | 0.15 | 67.40 | 0.3150 | 0.0224 | 0.965 | same | same |
| `S030` | 0.30 | 67.40 | 0.3150 | 0.0224 | 0.965 | same | same |
| `S045` | 0.45 | 67.40 | 0.3150 | 0.0224 | 0.965 | same | same |
| `S060` | 0.60 | 67.40 | 0.3150 | 0.0224 | 0.965 | same | same |
| `H0p` / `H0m` | 0.00 | **69.4 / 65.4** | 0.3150 | 0.0224 | 0.965 | `…_nufd_only_r8002` | `…_nufd_only_r8002` |
| `OMp` / `OMm` | 0.00 | 67.40 | **0.330 / 0.300** | 0.0224 | 0.965 | same | same |
| `WBp` / `WBm` | 0.00 | 67.40 | 0.3150 | **0.0232 / 0.0216** | 0.965 | same | same |
| `NSp` / `NSm` | 0.00 | 67.40 | 0.3150 | 0.0224 | **0.985 / 0.945** | same | same |

Read off each point's own `config` / `switches` records, not off a directory name. Common to all
sixteen: `DNEFF = 0.04437234493939579` (N_eff = 3.04437), `Y_He` from the point's own record
(0.245670 at the centre; 0.246007 / 0.245318 at `WBp` / `WBm`, so helium moves with ω_b and is taken
from the file), `BVEL = 1`, `LMAXL = 2000`, `LSTEP = 8`, `NQ = 12`, `QMAXNU = 20`, `LMAXNU = 12`,
and for the five positive-sum nodes `NUHIER = 1` (three masses, normal hierarchy).

**The ladder and the bins are likewise the files' own.** The pol npz carries `ls = 100, 108, …, 1996`
(238 multipoles, stride 8) and `Dl`, `Dl_TE`, `Dl_EE` in the instrument's convention
`D_l = C_l · l(l+1)`. The 185-bin × 3 = 555-bin binning is `score_ttteee.chi2_of`, which interpolates
in ℓ **before** binning and fits ONE closed-form amplitude across the three spectra; the nine lensing
bins are `lensing_like.bandpowers_from`. Both are imported and called, never re-implemented.

## THE CONSTRUCTION — A LEG, NOT A NEW PROFILER

`_leg.py` of `r8002` assembles the grid the limit reads by copying bank files into `_legs/`; the
profiler then reads whatever directory it is pointed at. **So "CAMB's spectra inside 60's own
emulator and profiler, unchanged" is literally a second leg**: the same sixteen file names, the same
two schemas, the same `Model6` / `Model3` / `closed_envelope` call path, with the arrays coming from
CAMB 2.0.4 instead of `ACOUSTIC_two_arm.py`. Nothing in 60's modules is edited; `POL_DIR` and the
φφ directory are pointed at the CAMB leg and the limit is read by the same code that read 202.047.

⛔ **THREE THINGS CANNOT BE CARRIED ACROSS, AND EACH IS DECLARED HERE RATHER THAN IMPROVISED LATER.**

1. **Two nodes have a NEGATIVE sum.** `Sm06 = −0.06 eV` and `Sm12 = −0.12 eV`. CAMB cannot solve a
   negative neutrino mass, and the instrument does not solve them either: `model3`'s own docstring
   says negative sums are **the operator's LINEAR CONTINUATION through zero**. ⇒ The CAMB leg forms
   those two nodes by that same continuation, applied to CAMB's own spectra and anchored on CAMB's
   `S000` and its one-sided slope at zero from `S006`. *This is the instrument's rule carried over,
   not a new one.* **And it is bounded rather than trusted**: the limit is read a second time with
   both negative nodes dropped from the φφ spline and the CMB ladder, and both numbers are reported.
2. **The banked spectra carry no reionisation suppression.** `model6` determines `AMP·exp(−2τ)` from
   the CMB fit and puts `exp(+2τ)` back on the lensing prediction, so τ enters the emulator
   analytically and the grid is τ-free. The CAMB leg is therefore generated with reionisation off,
   and a control measures that the analytic factor is the whole of τ's effect over `100 ≤ ℓ ≤ 1996`.
3. **The lensing normalisation must not go in twice.** `units.resolve` takes `A_s` and the pivot for
   an ABSOLUTE grid from `bank/PHIPHI_UNITS.tsv` and REFUSES an absolute grid with no row there.
   ⇒ The CAMB leg is written as a **RELATIVE** grid — CAMB's raw `C_L^φφ` divided by
   `(4/9)·A_s·k_p^(1−ns)` at each node's own `n_s`, with `A_s = 2.1e-9` and `k_p = 0.05`, the values
   my own reference runs CAMB at and the values the table adjudicates for every bank the limit reads
   — so the resolver's path is `amp_prim = 1.0` and **no new adjudication row is minted.** The two
   routes are algebraically the same number, and that identity is a registered gate below.

**Also declared:** the leg's TT/TE/EE are CAMB's **lensed** scalar spectra and its φφ is
`get_lens_potential_cls(raw_cl=True)[:, 0]` — the same two calls `r7853`'s reference profile makes,
so ① compares against that reference through the same CAMB outputs and not through a second choice.

## INPUTS, by blob, as they stand at registration

| file | blob |
|---|---|
| `r7846_60_*/model6.py` — the emulator | `96033dece` |
| `r7842_60_*/model3.py` — the CMB half | `dc89edcd6` |
| `r7842_60_*/score_ttteee.py` — the 555 bins | `6ba154cc4` |
| `r7846_60_*/lensing_like.py` — the nine bandpowers and `chi2_tau` | `2c272103a` |
| `r7870_60_*/envelope_closed.py` — the profiler of record | `70c387a41` |
| `r7926_60_*/units.py` — the units resolver | `2931f5c78` |
| `r8002_60_*/_leg.py`, `_halves.py` — the assembly and the halves read | `b39382bb8`, `132dd2e54` |
| `r7853_cc66_*/profile_likeforlike.py` — my reference's own CAMB calls | `8561b6141` |

Cited and not re-measured: `r8002`'s calibrated crossing **202.047 meV** with `Σ_min = 0.1`, its CMB
half **258.303 meV** (minimum at 0.150 eV) and its lensing half's Δχ² range **0.5618** over 0–0.600 eV;
the reference's **33.98** and its halves **41.439** and **9.406**. ⌗ *Those last two sit beside a 33.98
that `r8001` records as the reference's CMB half, which reads as two different numbers for one
quantity; I cite both as 69 wrote them and do not reconcile them here.*

## THE REGISTERED READS — bars fixed now, not widened afterwards

**The gates that must pass before any limit is read off this leg. If one fails, the finding is the
failure and no limit is reported from it.**

1. **(G1) The relative/absolute identity.** At `S000`, the bandpowers written relative, re-multiplied
   by `(4/9)·A_s·k_p^(1−ns)`, equal CAMB's raw `C_L^φφ` bandpowers to **better than 1e-13 relative**
   in all nine bins.
2. **(G2) τ is analytic to the bar.** CAMB at the control parameters with reionisation off, times
   `exp(−2·0.054)`, matches CAMB at `τ = 0.054` over `100 ≤ ℓ ≤ 1996` to **better than 0.5 per cent**
   in `D_l^TT` and the residual is a smooth trend and not a feature. *Both the number and the shape
   are reported; a miss larger than the bar is a finding about the emulator's τ, not about my leg.*
3. **(G3) The leg's `S000` reproduces my own reference.** `Model6` on the CAMB leg, evaluated at the
   control point with `x4 = 0`, returns a CMB-half χ² equal to `r7853`'s `score()` at the same five
   parameters to **better than 1e-6 relative** — the same CAMB outputs through two code paths.

**The measurement.**

4. **(a) ① lands below 120 meV** — more than half of the 202 → 34 gap closes when CAMB's spectra are
   put through 60's emulator. *Reasoning, so the prediction is falsifiable and not a hedge: the two
   codes' limits differ by a factor of six while their LENSING halves differ by a factor of 17
   (9.406 against 0.5618), and the emulator's lensing response is explicitly SEPARABLE — its
   parameter derivatives are taken at Σ = 0 and carried sum-independently, which flattens exactly the
   sum response the lensing half lives on. A flattening that severe is a property of the emulator and
   not of the spectra, so swapping the spectra alone should NOT close the gap all the way.*
5. **(b) But it does not land near the reference either: ① stays above 60 meV.** ⇒ Taken with (a),
   the registered claim is that **the gap is SPLIT, and neither 69's (A) nor its (B)+(C) is the whole
   of it.** If ① lands below 60 the method was the whole gap; if above 150 the spectra were. Both are
   reportable outcomes and the number is reported whichever way it falls.
6. **(c) The lensing half recovers most of its range.** The CAMB leg's lensing-half Δχ² over
   0 → 0.600 eV is **greater than 2.0**, against the instrument's 0.5618 — at least a factor 3.5.
7. **(d) Σ_min moves down.** The CAMB leg's profile minimum sits at **0.06 eV or below**, against the
   instrument's 0.150.
8. **(e) The CMB half moves less than the lensing half does, proportionally.** The CMB half's
   crossing moves from 258.303 by a **smaller fraction of itself** than the lensing half's Δχ² range
   moves from 0.5618. *This is what distinguishes "the lensing term is where the emulator loses the
   signal" from "both halves are uniformly off".*
9. **(f) The negative-node rule does not decide the answer.** Dropping `Sm06` and `Sm12` moves the
   crossing by **less than 10 meV**. If it moves it more, the continuation rule is load-bearing and
   the limit is reported with that caveat in the same sentence as the number.

**③, the read.** Every departure the CR arm of record makes from the ΛCDM control is listed from the
instrument's own switch set (the `cr_*` points' `config` and `switches`, against the `lcdm_*` points'),
and each is marked **carried / hooked / not carried** by CAMB 2.0.4 against that version's own API —
a documented setting, a documented hook (a tabulated background, a supplied recombination history,
closed geometry with discrete modes), or nothing. **No departure is marked carried on the strength of
a name:** where CAMB has a setting whose meaning is not the instrument's, it is marked not carried and
the difference is stated. The read ends with a plain answer to 72's Y17 question — whether the arm
itself could be run on CAMB with the sum free — and names which departures block it.

**②** is conditional on (a)+(b) and is not registered here. *If ① lands near the reference it runs as
69 wrote it; if ① lands where (a) and (b) predict, the hybrids no longer split what the order sends
them to split, and I will say so and ask rather than run a measurement whose question has moved.*

10. **(g) The receipt is failable and legible:** every figure pinned by `math.isclose` against the
    record this pass writes, the record perturbed and a named pin watched to bite, the file restored
    byte for byte, and the failure path a bare `raise SystemExit(1)` that `corpus/acting_check.py`
    can see.
