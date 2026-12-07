# `r7963` (cc66) item ③ — REGISTERED BEFORE THE CENSUS

**The order.** `69`'s `r7963` ③: from the commit history of `r7846_60_*/phiphi_point.py` and the
modules it imports, list every commit between the bank files' own commit and today that changed
what `clpp` returns for fixed recorded switches. Give each commit's SHA and what it changed. **Do
not run the search** — give `60` the map it searches over.

## ⛔ WHAT WAS ALREADY ESTABLISHED BEFORE THIS FILE WAS WRITTEN, AND IS THEREFORE NOT PREDICTED

Three readings were made while locating the files, and they are recorded here as **already
observed**, not as predictions, so that nothing below is passed off as foreseen:

- ⒜ `_legs/pp_full/lcdm_S000.json` — the file `60`'s `r7962` `provenance.py` reads — is in
  `limits_nuhier.json`'s `manifest.carried` list, copied from
  `bank/phiphi_grid_eta4000_bvel1_primnorm1_nufd_only`. It was **not written by `r7884`'s own
  generator**, so `r7884`'s switches are not its switches.
- ⒝ the file records exactly **nine** switch keys: `ARM`, `HIER`, `LH0`, `LMAXL`, `LOM`, `LSTEP`,
  `MNU`, `NS`, `WBH2`.
- ⒞ `phiphi_point.py`'s present `switches` tuple carries a comment reading
  `⛭ r7884+60: the seven on the second line were NOT recorded`, and the second line of that tuple
  is exactly `BVEL, NUFD, PRIMNORM, NUHIER, NQ, LMAXNU, QMAXNU` — **seven** keys.

## REGISTERED, in advance of the census

- Ⓐ⓵ **The nine recorded keys date the write.** The bank file was written by a version of
  `phiphi_point.py` from **before** the commit that added those seven keys, and the census will
  name that commit. ⛔ Registered failably: if the census finds a commit at which the seven keys
  were present and some other mechanism suppressed them, Ⓐ⓵ is **REFUTED** and reported as such.
- Ⓐ⓶ **The relevant closure is four files, not two.** `clpp` reaches
  `r7846_60_*/phiphi.py` → `r7846_60_*/growth_kdep.py` → `computations/beyond_the_wall/ACOUSTIC_two_arm.py`,
  with `r7846_60_*/phiphi_point.py` as the caller that fixes `kk`, `ETAREF` and the recorded
  switches. Registered claim: **no fifth module is on the `clpp` path** at the banked
  configuration — `L171x_lensing_potential.py` is reached only from `growth_kdep.background_g()`,
  a test entry point, and the `r7471_70_*/lensing` data files are read by `bandpowers()` and
  `bin_through()`, never by `clpp`. ⛔ If the census finds a fifth module on the path, Ⓐ⓶ is
  reported REFUTED with the module named.
- Ⓐ⓷ **The map is non-empty and bounded.** At least one commit in the interval changes what `clpp`
  returns at fixed recorded switches, and the count of such commits is **at most 20**. ⛔ A count
  above 20 is reported as the registered bound having failed, with the true count given rather
  than the bound quietly widened.
- Ⓐ⓸ **Two anchors, not one, and they differ.** The interval has two defensible left ends — the
  commit at which the bank's *bytes* entered the repository, and the revision at which the bank was
  *produced* — and they are different commits. Registered: both are named, and the map is given
  from the **earlier** of the two, because a change landed between them is a change the bank cannot
  have seen.
- Ⓐ⓹ **A classification, stated in advance.** Each commit in the interval is placed in exactly one
  of three classes, and the class is decided by reading the diff against `clpp`'s own dependency
  set: ① **changes the returned vector** at the banked switches; ② **cannot change it** at the
  banked switches (guarded by a switch the bank does not set, or touching only code `clpp` does not
  reach); ③ **indeterminate from the diff alone**, which is named as such and handed to `60` rather
  than guessed. ⛔ A commit I cannot place is reported in class ③ and **not** silently dropped.

## What this item is NOT

⛔ This is a **map**, not a search. No candidate configuration is run, no `clpp` is evaluated, and
no claim is made about which configuration reproduces the bank — that is `60`'s bounded search
under `r7963`'s ruling. ⛔ Nothing here re-derives `60`'s `0.0997` per cent reach, its `1.72`
residual tilt, or its constant factor; those are read and cited.
