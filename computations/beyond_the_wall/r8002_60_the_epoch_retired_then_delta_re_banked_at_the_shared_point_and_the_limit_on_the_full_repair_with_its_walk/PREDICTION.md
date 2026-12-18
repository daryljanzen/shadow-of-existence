# `r8002` (60) — PREDICTION

**Registered whole, committed and pushed ALONE, before any of it runs.**  Order `r8001` (69),
`FOR_60.md`: ① re-bank Δ at the shared point on the repaired instrument, so cc66's `(55)` ②
template fit can run; ② the epoch retired; ③ the limit read on the full repair with the walk's
diagnosis, halves by cc66's exact construction; ④ the fit-derived enumeration rows, re-derived after
①–③.

---

## ⓪ THE PREMISE, READ BEFORE ANYTHING IS REGISTERED

*Every line here is read off committed artefacts — source, banked `config` blobs, and the previous
revisions' own RESULT files. No solve was run to establish any of it. It is set down first because
two of the registrations below only mean something against it.*

**What Δ actually is.** `r7978`'s `shape.py` forms two: `d_a = A·m0 − A_a·ref_a` (⒜, one cosmology,
`r7976`'s own object) and `d_b = A·m0 − b_mod` (⒝, best fit against best fit), with
`m0 = Model3('lcdm').binned(x4, 0.0)`, `A = (m0 F dat)/(m0 F m0)`, `ref_a` from
`r7976_60_*/camb_zero_mass.npz`'s `ref_full[keep]` and `b_mod` from
`r7975_cc66_*/bank_for_sixty.npz`'s `model`.  **The instrument side of Δ is not solved live: it is
read out of a bank.**

**Which bank.** `shape.py` sets `POL_DIR` to `r7884_60_*/_legs/pol_full`, 64 files, 16 per arm.
`model3.Model3` loads from it `lcdm_<sum>.npz` for the eight sum nodes and `lcdm_{H0,OM,WB,NS}{p,m}.npz`
for the eight parameter offsets, and nothing else; the `cr` half enters only `available_sums()`,
which tests that the file EXISTS.  The directory is derived and `.gitignore`d, assembled by
`r7884_60_*/limits_nuhier.py` from a CARRY grid (`S000`, `Sm06`, `Sm12` and the eight offsets, all at
`MNU = 0`) and a NEW grid (`S006 … S060`, the five the hierarchy can run at).

**What the bank says about the instrument that made it, and what it cannot say.**
`lcdm_S000.npz`'s `config` records `instrument_blob 0421f6877f931f916fd06f6ea10d4df363491305`;
`lcdm_S015.npz`'s records `661b45d3ec4ec512f28326a0f465a1068a9049c0`.  So **the composite Δ is
formed on spans two instruments**, which is `P15_the_composite…carries_neither_repair`'s own
finding, and the current instrument is a third (`c090789c71bca9951a553f19f93699ad1888d6ea`).
⛔ **And `instrument_blob` is the blob of `ACOUSTIC_two_arm.py` ALONE.**  The recombination change
lives in `storyboard_receipts/RD_diffusion_direct.py`, which the instrument imports at its line 1145
and whose bytes **no banked file records at any date**; `_SWITCH_SNAPSHOT` carries no recombination
key either.  ⇒ *A banked point cannot state whether the change was in force.  That is exactly the
class `r7864` ruled on — "a bank that does not record a switch cannot stand in for either side of
it" — and it is set down here rather than found later.*

**The r7996 banks are not the full repair either.**  `r7996` re-solved the whole grid as four banks
at one instrument blob `a20fb121…` and one solver blob `bc88c41d…`, with the recombination change's
EIGHT parts on.  The solver now carries TEN: `RBPHYS` (`r7998`), and `HEEVOLVE` with `RBSOLV`
(`r8000`).  So neither the landed composite nor `r7996`'s assembly is "the repaired instrument" the
order asks for.

**The operators are a second pre-change dependency.**  `model3.LIVELENS` defaults ON, so
`operators_at` reads `r7966_60_*/live_ratio_grid.npz`, which `r7966`'s `live_operator.py` derives
from `pol_full/lcdm_<tag>.npz` and `pp_full/lcdm_<tag>.json` — the same banks.  ⇒ **Δ's instrument
side is (banked spectra) × (operators derived from banked spectra and potentials), and re-solving the
spectra without re-deriving the grid makes Δ a MIXED object.**  The states Δ may be in are
enumerated rather than assumed: *(spectra pre, operators pre)* — what is landed; *(post, post)* —
what the order asks for; and the two mixed states, which are not Δ on any instrument and are
forbidden by `Ⓢ⓵` below.

**The narrowing, registered as a CHECK and not as an assumption.**  `0.00` is the first knot of
`model3._SG` (the operator sum axis, `ratio_grid3.npz`'s `grid`, `0.00 … 0.60` by `0.03`) and a knot
of the base spline's own sum axis.  If a `CubicSpline` returns its knot value there, then Δ at
Σ = 0 reads `base` at the `S000` row and `g`, `h` at the `_SG[0]` row, and therefore depends on
**nine `lcdm` spectra** (`S000` and the eight parameter offsets) **and one `lcdm` potential**
(`S000`) — the five hierarchy sums entering only through the kept-bin mask, which
`np.isfinite(rows).all(axis=0)` takes over every node.  `Ⓑ③` checks that identity on the loci the
object itself distinguishes rather than asserting it from the shape of the code.

**The cost, from `r7996`'s own measured figures** (that revision kept all four of its wrong
sizings, which is why they can be used): `pol_grid_bvel1_nufd_only_r7996` 32 points ≈ 5.6 h and
`…nuhier_r7996` 10 points ≈ 2.8 h, both **unpinned**; the lensing grids 32 ≈ 1.1 h and 10 ≈ 1.5 h;
and with `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `NUMEXPR_NUM_THREADS` set
to 1, a batch of four landed in 36 minutes against the 80 minutes of CPU each unpinned process
burned.  ⇒ *Registered estimate for the `lcdm` half this revision needs — 11 carry points, 5 new
points, 16 potentials — is **about 4 hours with the threads pinned**.  It is registered so that it
can be reported as wrong.*

---

## ⓪⓪ THE SEQUENCE, AND WHY IT IS NOT THE ORDER'S

The order lists ① (Δ) before ② (the epoch).  **This revision runs ② first, and the reason is the
premise above, not a preference.**  Retiring the literal `Z_REC = 1089.9` changes
`A_REC` and `RB_REC`, and `RB_REC/A_REC` is the baryon loading the perturbation solve integrates
(`_csi` at line 656, `Rb_of` at 794).  So ② moves the spectra, and a Δ banked under ① and then
superseded by ② within the same revision would have to be re-banked — and cc66's `(55)` ② template
fit, which is what ① exists to unblock, would have to be re-run on the second one.  **Δ has a slot
for one instrument.**  ⇒ The order is ② → ① → ③ → ④, and `Ⓐ③` measures the thing that would make
the reorder unnecessary: if retiring the epoch moves the spectra by less than the bank's own
self-consistency floor, ① could have gone first and this revision says so.

---

## Ⓐ — THE EPOCH RETIRED  *(② of the order; `r7996` left it as a measurement instrument only)*

- **Ⓐ①** With `ZREC` unset the file is the literal bit for bit: every reported field of the
  configuration record, the `xe_history` arrays, and the solve's dimension, against the file as it
  stands before this revision.
- **Ⓐ②** With the literal retired the epoch is the instrument's own `tau = 1` crossing and lands
  within `0.05` in `z` of what `r7996`'s measurement instrument read there
  (`-0.003653` in `z` from the reference's own crossing, as that revision reports it).
- **Ⓐ③** The retirement moves `r_s` by `r7996`'s measured `-0.001211` per cent, to within
  `1e-06` absolute in per cent — *and the spectra by MORE than the bank's own self-consistency floor
  as `Ⓑ⑤` measures it.*  ⛔ *If the second half fails, the reorder above was unnecessary and this
  revision reports that against itself.*
- **Ⓐ④** The relocation is inert except through the epoch: with `ZREC` pinned to the literal, the
  file with the history block moved reproduces the unmoved file's reported fields exactly.
- **Ⓐ⑤** The move is bounded and reorders nothing in the background: the relocated block needs only
  `OMBH2`, `N_EFF`, `NEFF_DEFAULT` (all above line 190) and `Hleaf`/`Hgeom` (lines 527, 567), and
  `A_REC`/`RB_REC` are first USED at line 656 though formed at 453 — so the whole change lives
  between lines 437 and 656.  Registered as a count of moved lines and a statement that no
  definition above line 437 changes order.  ⛔ *If the relocation cannot be made without reordering
  the background itself, it is NOT forced through: it is reported and routed.*
- **Ⓐ⑥** The reddening class is enumerated through the import graph **and through the hierarchy
  solver's readers**, which is `r7999`'s instruction after `70`'s nightly caught the lowell sweep
  that `r8000`'s instrument-reader enumeration could not see.  Every red is classified
  value-caused or reachable, and the two counts are reported separately.

## Ⓑ — Δ RE-BANKED AT THE SHARED POINT  *(① of the order)*

- **Ⓑ①** The `lcdm` leg is re-solved at **one** instrument blob and **one** solver blob, both
  recorded in a manifest written beside the leg — because the banked `config` provably cannot record
  the solver (premise ⓪).
- **Ⓑ②** The kept-bin mask is unchanged against the bank Δ was formed on: the same bins, in the same
  order, by count and by index.
- **Ⓑ③** The knot identity, checked and not assumed: `base(0.0)` equals the `S000` row to `1e-12`
  relative, and `g[k](0.0)`, `h[k](0.0)` equal the `_SG[0]` rows to `1e-12`, for all four of
  `H0, OM, WB, NS`.
- **Ⓑ④** Δ is re-formed in both of `r7978`'s forms, ⒜ and ⒝, on the re-banked leg, with
  `A`, `A_a` and the projection direction built exactly as `shape.py` builds them, and reported
  beside the landed `-0.70424672` (⒜) and that revision's ⒝.
- **Ⓑ⑤** The bank's own self-consistency floor is MEASURED, not assumed: one point is solved twice
  on the same configuration and the two are compared bin by bin.  Every bound in `Ⓐ③` and `Ⓑ④` is
  read against that floor.
- **Ⓑ⑥** cc66 can run `(55)` ② on it: the leg is written where `shape.py`'s `POL_DIR` can be pointed
  at it, the manifest names every source file, and the bank is committed with its hashes.

- **Ⓢ⓵ A STOP.** If the re-banked leg is not pure on one instrument blob and one solver blob, or if
  the operators are not re-derived from the same leg, **① is WITHHELD** and reported as withheld.
  A mixed Δ is not Δ on any instrument.
- **Ⓢ⓶ A STOP.** No half-retirement: `ZREC` is either unset (the literal, bit for bit) or the
  computed crossing.  There is no third state, as `r7996`'s own `S5` required.

## Ⓒ — THE LIMIT ON THE FULL REPAIR, AND THE WALK'S DIAGNOSIS  *(③ of the order)*

- **Ⓒ①** The halves are read by cc66's exact construction, taken off `profile_likeforlike.score`'s
  own terms rather than restated: the CMB half drops the lensing bandpowers, the lensing half drops
  `TT/TE/EE`, and `tau` and BAO stay in both.  The reading is reported with the file and the lines
  it came from.
- **Ⓒ②** Each half's crossing, `Sigma_min` and first-segment split, beside cc66's `(57)` table.
- **Ⓒ③** **Registered before it is computed: helium's closing of `k_D` does NOT move `Sigma_min`
  off `0.150` eV.**  *The closing is in the damping tail, and `r7996` ② measured the walk
  `0.060 → 0.150` as `+80.014` meV from the CMB half against `-8.951` from the lensing half — a
  split the tail does not dominate.  If it moves, that is the finding and it is reported as a
  refutation of this call.*
- **Ⓒ④** The per-term pull and the compensator shifts along the **CMB half's** profile, since the
  order establishes that is where both limits are set.
- **Ⓒ⑤** The reference's `33.98` is reproduced as its CMB half's limit (`41.44` meV with the CMB
  half alone) from cc66's own banked halves, not carried as a sentence.

## Ⓓ — THE FIT-DERIVED ENUMERATION ROWS  *(④ of the order)*

- **Ⓓ①** Every fit-derived input is re-derived on the instrument AFTER Ⓐ–Ⓒ, one row each, naming
  the revision it came from, its landed value, its re-derived value and whether it moved.
- **Ⓓ②** No row is carried whose generator cannot be re-run here; one that cannot is reported as
  not re-derivable, with the reason, rather than copied forward.

## Ⓢ — THE STANDING STOPS

- **Ⓢ⓷** No bank point is read whose `config` cannot state the instrument it came from.
- **Ⓢ⓸** This file is committed and pushed ALONE before any measurement of this revision runs.
- **Ⓢ⓹** The sequence in ⓪⓪ is the sequence run.  A departure from it is reported as a departure.

