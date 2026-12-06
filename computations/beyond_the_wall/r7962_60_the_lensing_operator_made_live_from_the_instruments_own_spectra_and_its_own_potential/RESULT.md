# r7962 (60) — THE KERNEL CHECKS OUT, THE POTENTIAL DOES NOT REPRODUCE, AND THE ANTI-ALIGNMENT IS THE CONSTRUCTION'S AND NOT ONE NODE'S

Order `r7961` (69), four items. **8 checks across two modules, none failing.** Item ④ is taken in
full; item ① is **blocked and routed** with both branches priced; items ② and ③ wait on that fork,
because both need the live operator item ① would build.

---

## ① THE LIVE OPERATOR — **BLOCKED, AND THE BLOCK IS A PROVENANCE DEFECT IN THIS SEAT'S OWN LENSING HALF**

Two of the three pieces check out, and the third stops the item.

### What is verified

* **The kernel does what its docstring says.** On CAMB's own unlensed spectrum and CAMB's own
  potential, `camb.correlations.lensed_cls` lands on CAMB's own `lensed_scalar` to **`9.969847e-04`**
  — one tenth of one per cent — at worst over the `185` scored TT bins, and the same over the `29`
  tail bins. So both conventions are the documented ones: `l(l+1)/2pi` on the spectra,
  `[L(L+1)]^2 C_L^phiphi / 2pi` on the potential.
* **The banked potential's reach is short, and the shortfall is measured.** `16` files for this arm,
  `36` log-spaced multipoles each, ending at **`L = 400`**. Truncating CAMB's own potential there
  costs **`1.339547e-02`** in the scored tail; the scan puts the one-per-cent crossing at `L` of
  about **`1500`**:

  | cut `L` | worst over the scored TT bins |
  |---|---|
  | `400` | `1.339547e-02` |
  | `600` | `8.107584e-03` |
  | `1000` | `4.054474e-03` |
  | `1500` | `9.774112e-04` |
  | `2500` | `1.487018e-04` |

* **And the kernel's own extrapolation is worse than the truncation it would fix:**
  `use_lensing_template=True` from a `400`-truncated input is out by **`2.305182e-02`**, because it
  extrapolates the spectra as well as the potential and there is nothing above `400` to extrapolate
  from. So the approximation route is closed on measurement, not on taste.
* **Extending is a projection cost, not a new solve.** The source clips at `k = 1.0 Mpc^-1`, well
  above the `0.18` that `L = 2500` needs. Measured: one point costs `448`–`460` s whether asked for
  `3` multipoles or `60` out to `2500`, so the whole cost is the source build and the
  per-multipole projection is free. **`16` points ≈ two hours for this arm** — a price worth paying
  without asking.

### ⛔ What stops it

**Calling the bank's own writer again, with the bank's own switches copied out of the bank's own
file, does not reproduce the bank.** `r7846_60_*/phiphi_point.py` builds
`GrowthKDep(mnu, kk, a_start = a_of_eta(etaref))` and calls `phiphi.clpp(ls, mnu, etaref=etaref,
growth=g)`. Run exactly that — `ARM`, `HIER`, `LH0`, `LOM`, `WBH2`, `NS`, `MNU` and
`etaref = 4000.0` all taken from `lcdm_S000.json` itself, on the bank's own `36` multipoles:

| | live / banked |
|---|---|
| as returned | `9.829531e+08` at `L = 8`, falling to `5.722125e+08` at `L = 400` |
| after the `PRIMNORM` constant `(4/9) A_s k_p^(1-ns) = 8.404284e-10` | `0.826102`, falling to `0.480904` |

**The absolute factor is explained. A residual tilt of `1.717811` across the banked range is not** —
a log-log slope of `-0.154865`. A constant could be carried; a tilt means the two are different
functions of `L`, so one of them is not the potential the other is.

**The bank's own record cannot settle which.** Each file stores `ARM`, `HIER`, `LH0`, `LOM`, `WBH2`,
`NS`, `LMAXL`, `LSTEP`, `etaref`, `z_start`, `f_nu`, `mnu` — and **not** `PRIMNORM`, `NKP`, `BVEL`,
nor the module that wrote it. All four change this object and three were changed by landed revisions
on this line (`r7854`'s `BVEL`, `r7856`'s `PRIMNORM`, `r7926`'s normalisation repair). The provenance
is under-determined **by the bank's own declaration** — the defect class `r7957` ruled on, now in the
lensing half.

**Routed, with both branches priced and a recommendation** (`FOR_66_FROM_60.md`): ⓵ re-derive at the
kernel's reach and re-read what rests on the banked values, about two hours; or ⓶ a bounded search
over the four unrecorded knobs first, with a hard stop — and if it does not land on the banked values
to round-off, take ⓵ and say plainly that the old potential was not reproducible.

⌗ **A cost of not checking first, recorded:** the first `450`-second probe was spent on
`phiphi.clpp` called bare, which is a different object again. The check that caught it is the one
that should have come first, and it now would.

## ④ THE ANTI-ALIGNMENT IS THE CONSTRUCTION'S, NOT ONE NODE'S

Read under the **frozen** template, which is the record of what the repair replaces, and needing no
potential at all — which is why it ran while ① waits. `r7960 ②`'s construction unchanged,
amplitude-matched, with only the sum node moving. The node set is the bank's own
`available_sums()`: **`8` nodes, `-0.12` to `0.60`.**

| `Sum` | tail `cos(Omega_m)` | tail `cos(H0)` | peaks `cos(Omega_m)` | `‖lens_inst‖/‖du‖` (tail) |
|---|---|---|---|---|
| `-0.12` | `-0.583568` | `-0.551664` | `0.033030` | `0.092312` |
| `-0.06` | `-0.587461` | `-0.558421` | `0.056312` | `0.093515` |
| `0.00` | `-0.590064` | `-0.563243` | `0.077090` | `0.094877` |
| `0.06` | **`-0.589962`** | `-0.565458` | **`0.072127`** | `0.092581` |
| `0.15` | `-0.590298` | `-0.569451` | `0.061572` | `0.087365` |
| `0.30` | `-0.585703` | `-0.570259` | `0.042316` | `0.078262` |
| `0.45` | `-0.578963` | `-0.565299` | `0.023513` | `0.070392` |
| `0.60` | `-0.570382` | `-0.555981` | `0.005530` | `0.063790` |

* **The carry gate:** at `Sum = 0.06`, the node `r7960` measured, this reproduces `r7960`'s own
  cosines to `4.606e-10` (tail) and `1.609e-10` (peaks). The row set extends one measurement rather
  than replacing it.
* **The anti-alignment HOLDS at every node — `8` of `8`.** So `r7960`'s reading is a property of the
  construction, not of the node it was taken at, and the same holds for `H0`.
* **⛔ Its magnitude does NOT grow with the sum, and my registration asked the wrong question.** It is
  essentially flat — a span of `1.034917` across the whole range, a least-squares slope of
  `-0.020802` per eV. I registered growth on the ground that the template is formed at `Sum = 0`'s
  cosmology, so the mismatch should widen away from it. **But the operator IS a function of the sum**
  — `r7960` measured it moving `1.2` per cent between `Sum = 0` and `0.30`. What it freezes is the
  **other four** parameters, and the sum is precisely the coordinate it tracks. My registration
  treated "distance from the template's own cosmology" as a distance in the sum.
* On the peaks the cosine is small and positive at every node and falls monotonically with the sum
  from `0.077090` to `0.005530` — the near-orthogonality `r7960` found at one node, narrowing toward
  zero as the sum rises.

## ② AND ③ — WAITING ON THE FORK, AND SAID RATHER THAN QUIETLY OMITTED

Both need the live operator. Neither is attempted, and no partial figure for either appears anywhere
in this revision.

---

## WHAT THIS REVISION ESTABLISHES, AND WHAT IT DOES NOT

1. **The repair's kernel is sound and its price is known** — so when the fork is ruled, item ① is a
   two-hour generation and a module, not a research question.
2. **The anti-alignment is structural.** Freezing the lensing template costs more than omitting it
   in the tail at every sum the bank carries, and the cost is nearly independent of the sum, which
   locates it in the four parameters the template freezes.
3. **Nothing of record moves**, and nothing in the instrument is touched: no switch was added, no
   operator rebuilt, no crossing re-read.
4. **What is NOT established:** whether the banked potential is recoverable at all. That is the fork,
   and until it is ruled no number on this line that rests on the banked potential — the lensing
   `chi^2` of record included — should be treated as reproducible from the tree.
