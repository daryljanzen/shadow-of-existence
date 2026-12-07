# `r7963` (cc66) item ③ RESULT — THE PROVENANCE MAP, AND IT COMES BACK EMPTY

Generated from `provenance_map.json`, so no figure here is typed by hand.

## The verdict, first

**Of the 6 commits that touch `clpp`'s import closure between the bank point's own commit and today, NONE changes what `clpp` returns at the bank's recorded switches.** `Phi(k)` at the bank's own write-time switches is reproduced by today's instrument **bitwise** — a worst relative deviation of `0.000000e+00` over 220 modes at the carry's own `ETAREF = 4000`.

⇒ So `60`'s residual tilt is **not** a landed code change in this window. The bounded search `r7963` rules is a search over **values**, and this map hands it the values rather than the range.

## The two anchors

| anchor | commit | date | what it is |
| --- | --- | --- | --- |
| the bank point's own bytes | `3724cd74c` | 2026-11-25 | `r7870`: the separating grid's lensing half, first four points |
| the committed, hash-pinned copy | `527337deb` | 2026-12-05 | `r7958` ①: the bank the crossings read is committed and hash-pinned |

The map is given from the **earlier**: a change landed between the two is a change the bank cannot have seen. The two copies are byte-identical (`sha256 883c99afa831`), so `_legs/pp_full` is a **copy** and the write-time switches are the source grid's generator's.

## Where the missing switches went

`lcdm_S000` is in `limits_nuhier.json`'s `manifest.carried`, copied from `bank/phiphi_grid_eta4000_bvel1_primnorm1_nufd_only` — **`r7884`'s own generator did not write it**, so `r7884`'s switches are not its switches. Its writer was `r7870`'s `gen_phiphi_nufd_only.sh`.

The file records 9 keys: `ARM`, `HIER`, `LH0`, `LMAXL`, `LOM`, `LSTEP`, `MNU`, `NS`, `WBH2`.

Its writer **declares** 21, so 12 declared keys are absent: `BVEL`, `CRH0`, `CROM`, `LEAFGEOM`, `LEAFSCALES`, `LMAXNU`, `NQ`, `NUFD`, `NUHIER`, `PRIMNORM`, `QMAXNU`, `ZSTART`.

**And the reason is datable.** The seven names `BVEL`, `LMAXNU`, `NQ`, `NUFD`, `NUHIER`, `PRIMNORM`, `QMAXNU` were added to `phiphi_point.py` at `feb88bb3d` (2026-11-27). The declaration before that commit is 14 keys, and the file's nine are a subset of it — so the bank was written by a `phiphi_point.py` from **before** that commit, and the three switches the order names were **UNRECORDED, not unset**.

## ⛭ THE VALUES, read off the generator that ran

`r7870`'s `gen_phiphi_nufd_only.sh`, lcdm arm, plus `phiphi_point.py`'s own `setdefault`s:

```
BVEL=1  NUFD=1  PRIMNORM=1  NOPROJ=1  NK=4  ETAREF=4000
ARM=lcdm  LH0=67.40  LOM=0.3150  WBH2=0.0224  NS=0.965  MNU=0.00  HIER=1  LMAXL=2000  LSTEP=8
NKP      unset, so phiphi.py's own default of 220
NUHIER, NQ, LMAXNU, QMAXNU, NUPERT, NUSHOFF, NUPARTS, NUCA   all unset
```
That generator's whole history is **one commit**, so the env line above is the line that RAN. The three switches `69` names therefore have declared write-time values and are **not free parameters** of the search; `NKP`, the fourth, is set by neither the generator nor the caller.

## The closure, and the window

`clpp` reaches **five** files, not four:

- `computations/beyond_the_wall/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers/phiphi_point.py` — 1 commit(s) in the window
- `computations/beyond_the_wall/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers/phiphi.py` — 0 commit(s) in the window
- `computations/beyond_the_wall/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers/growth_kdep.py` — 0 commit(s) in the window
- `computations/beyond_the_wall/ACOUSTIC_two_arm.py` — 5 commit(s) in the window
- `storyboard_receipts/RD_diffusion_direct.py` — 0 commit(s) in the window

`phiphi.py` and `growth_kdep.py` — where `clpp`, the Limber integral, `PRIMNORM` and the growth all live — carry **no commit in the window at all**, and nor does the ionisation history the right-hand sides read. Every commit in the window is in `ACOUSTIC_two_arm.py`, bar one in the caller.

| # | commit | date | what it changed | why it cannot move `clpp` here |
| --- | --- | --- | --- | --- |
| 1 | `d3a5c68e4` | 2026-11-26 | `r7876+60` ③: adds `NUPERT` and `NUSHOFF` and the Fermi-Dirac fluid right-hand side | the whole right-hand side is behind `if NUPERT:`; the only UNCONDITIONAL edits multiply the species' shear and density weight by `_nush(e)` at 6 sites, and that helper returns the float `1.0` when `NUSHOFF` is unset — `x * 1.0` is exact in IEEE-754 |
| 2 | `058761342` | 2026-11-26 | `r7878+60` ①: adds `NUPARTS` and `NUCA`, splitting that right-hand side into separately selectable parts | every site it touches sits inside `if NUPERT:` |
| 3 | `15862d0cd` | 2026-11-26 | `r7878+60`: the exact adiabatic sound speed divided by the right clock | inside the `NUCA` ternary, inside `if 'E' in NUPARTS`, inside `if NUPERT:` — the commit's own subject says the correction is a no-op here |
| 4 | `bfcab72f2` | 2026-11-26 | `r7882+60`: adds `NUHIER`, `NQ`, `LMAXNU`, `QMAXNU` and the massive species' own Boltzmann hierarchy | `_NH` is `(NQ * (LMAXNU + 1)) if NUHIER else 0`, so with the switch off `NV`, `I_DB`, `I_PN` and `NVH` reduce to the landed expressions term for term; and the potential reads `_dnp = _DNH if NUHIER else dn`, i.e. the landed contrast |
| 5 | `5979fae76` | 2026-11-26 | `r7882`: seeds the hierarchy on both arms and routes the projection's quadrupole through it | all 7 call sites of `_nuhier_sigma`, `_nuhier_moments` and `_nuhier_seed` are under `if NUHIER:`, so the helpers are defined and never called |
| 6 | `feb88bb3d` | 2026-11-27 | `r7884`: the lensing half's provenance gate — the seven switch names added to the recorded `switches` dict | exactly ONE changed line of code, and the dict is built from `os.environ` after `clpp` has already returned |

## ⛔ THE REGISTERED READS, AGAINST WHAT CAME BACK

- Ⓐ⓵ **TAKEN.** The nine recorded keys date the write: the seven were added at `feb88bb3d`, the pre-commit declaration is 14 keys, and the file's nine are a subset of it.
- Ⓐ⓶ **REFUTED, and the refutation is the useful half.** I registered that the closure is four files and that **no fifth module is on the `clpp` path**. There is one: `storyboard_receipts/RD_diffusion_direct.py`, imported at `ACOUSTIC_two_arm.py`'s top level for the ionisation history that `taup_of` carries into every right-hand side. The rest of Ⓐ⓶ held — `L171x_lensing_potential.py` is reached only from `growth_kdep.background_g()`, and the `r7471_70_*/lensing` data files are read by `bandpowers()` and `bin_through()`, never by `clpp`. The fifth module carries no commit in the window, so the refutation costs the map nothing; but my closure was wrong and is recorded as wrong.
- Ⓐ⓷ **REFUTED.** I registered that the map is non-empty — at least one commit changing `clpp`'s return, at most twenty. The count is **zero**. The bound held trivially and the non-emptiness did not, and I am not widening the claim to fit: the window is clean.
- Ⓐ⓸ **TAKEN.** Two anchors, `3724cd74c` and `527337deb`, different commits, and the map is given from the earlier.
- Ⓐ⓹ **METHOD REPLACED, and saying so is the point.** I registered a three-class line-level classification decided from the diff. I built it, ran it, and it reported **109 “reached” lines** — because a docstring's continuation lines, a line that merely MOVED under reindentation, and a guard-only helper's `def` at module level all read as reached while changing no number. It was the wrong instrument and its verdict was meaningless. It is replaced by (a) a named-mechanism audit that verifies the specific guard and the specific identity per commit, in source, and (b) the arithmetic arm — one evolve of the instrument at the bank's own switch set on each tree. The class-③ “indeterminate, handed to `60`” bucket is **empty**: every commit is settled, and the arithmetic settles all six at once.

## What this is NOT

No candidate configuration is run; no `clpp` is evaluated at any configuration but the bank's own; no lensing operator is formed. `60`'s `0.0997` per cent kernel reach, its constant factor and its residual tilt are read from `r7962` and cited, never re-derived. Ⓑ② of item ㊶ stays **NOT EVALUABLE** pending `60`'s `r7964` ③, as `r7963` rules.

