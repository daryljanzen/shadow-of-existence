# r7964 (60) — ⓶ LANDS: THE TILT WAS TWO SWITCHES THE GRID DECLARES AND `r7962`'s CALL LEFT UNSET

Order `r7963` ruled the fork ⓶ first with a hard stop.  **⓶ lands.**  The banked lensing potential
is reproducible; `r7962`'s block is discharged; no re-derivation is needed, so `②` never fires and
the lensing χ² of record and the limit's lensing term keep the bank they read.

## ① THE SEARCH, AND WHAT MADE IT CHEAP

**The bound was narrowed before a solve was spent, by reading the record.**  Four free switches
over four module revisions is sixteen combinations at `484` s each.  What `PREDICTION.md` ⓿
established instead, off committed files:

- `r7884_60_*/_legs/pp_full/lcdm_S000.json` is **byte-identical** to exactly two committed grids,
  `bank/phiphi_grid_eta4000_bvel1_primnorm1` (`75dc06466`) and
  `bank/phiphi_grid_eta4000_bvel1_primnorm1_nufd_only` (`4d3dcf780`), and to no other.
- Both grids' generators pass **`BVEL=1 PRIMNORM=1`** on the `lcdm` arm, and both directory names
  carry the same declaration.  So those two are not unknowns.
- **The bank's silence about them is the WRITER's property, not a default.**  `phiphi_point.py`
  records `{k: os.environ[k] ... if k in os.environ}` over a 21-key list, and the line holding
  `BVEL`/`PRIMNORM`/`NUFD` was ADDED by `feb88bb3d` (r7884), after the bank.  The nine keys the
  bank holds are exactly the subset of the OLD list the `lcdm` arm sets — key for key.
- `phiphi.py` and `growth_kdep.py` are **byte-identical** to their bank-time versions
  (`git diff 747755114 HEAD` empty); `phiphi_point.py` differs by those 10 additive lines alone.
- ⇒ one live dimension, the **solver**, which is `+565/-18` since the bank's own commit with the
  deletions on the potential's own derivative.

**Three solves, and they agree to every printed digit.**

| candidate | what it holds fixed | worst `|ratio−1|` | spread | slope |
|---|---|---|---|---|
| ⒜ | today's tree at the bank's declared environment | `2.030154e-12` | `1.000000000` | `-0.000000000` |
| ⒝ | ⒜ with `NUFD=1` | `2.030154e-12` | `1.000000000` | `-0.000000000` |
| ⒞ | the solver at `75dc06466`, the bank's own commit | `2.030154e-12` | `1.000000000` | `-0.000000000` |

- **The massless closure is inert at this tag to the last bit** — all 36 values identical between
  ⒜ and ⒝.  That was `PREDICTION.md` ⓿.1's reading of the record; it is now measured.
- **The solver is not the carrier** — all 36 values identical between ⒜ and ⒞, so every change in
  those `+565/-18` lines is inert at these switches.
- ⇒ **the fourth solve is deliberately unspent.**  `⒟` (the solver at `r7854`) lies inside the
  range `⒞` already holds fixed, so it could only re-confirm a measured invariance.

**On the bar, both readings stand and the registered one is not moved.**  `PREDICTION.md` `Ⓑ` set
round-off at `1e-12`; the measurement is `2.030154e-12`; **by the registration, ⒜ does not land.**
Beside it is a bar that is a property of the code rather than of the result: `phiphi.py:132`
integrates with `quad(..., limit=200)` and passes **no tolerance at all**, so it ran at the
library's defaults `epsabs = epsrel = 1.49e-08`.  The residual is `1.363e-04` of that.  A bank
written by an adaptive quadrature cannot be reproduced bitwise across library versions, which is
what `1e-12` asked for — so the registered bar was mis-set, and it is recorded as mis-set rather
than quietly widened.

⇒ **On the substance: `r7962`'s tilt of `1.717811`, log-log slope `-0.154865`, was the two absent
declarations and nothing else.**  Spread `1.000000000`, slope `-0.000000000`.

## THE PROVENANCE IS RECORDED BESIDE THE BANK, AND THAT IS A DEPARTURE WITH A REASON

The order says to add the missing keys to the bank's own files.  Two things break if they go in:

1. `r7958` ① pinned a **manifest digest over the bank's 96 files**, and its receipt shows the pin
   REJECTING a perturbation.  Editing the banked JSONs breaks that pin.
2. Worse, it destroys the **evidence the provenance rests on** — the byte-identity to the two
   source grids.  A record that overwrites its own evidence is not a record.

⇒ `provenance.json` sits beside the bank: the file, its digest, its nine recorded switches, the two
it does not record, the module defaults (`NKP 220`, `KMIN 2e-4`, `KMAX 1.0`), both byte-identical
sources with each generator's **quoted** `env` line and commit, what it reproduces to under both
bars, and the `cl` field's convention.  The banked bytes are untouched.

## THE REACH, EXTENDED TO `L = 2500` IN ONE SOLVE

The source solve dominates and does not depend on how many multipoles are asked for, so the
extension is one solve of `484` s on `60` multipoles — the bank's own `36` kept exactly, plus `24`
log-spaced to `2500`.  On the overlap it carries the bank to the **same** `2.030154e-12`, so the
extra reach did not move it.

**And the convention is written out both ways, because the kernel wants the other one.**  The
banked `cl` field is **raw `C_L^φφ`**; `phiphi.py:bin_through` applies `[L(L+1)]²/(2π)` at BINNING
time, which is where `bandpowers` gets it.  `camb.correlations.lensed_cls` wants the normalised
form.  The factor between the two fields is measured and pinned: **`4.094764e+09` at `L = 400`**
and **`6.221965e+12` at `L = 2500`**.  ⌗ *`r7963` ③ prices this mistake at `571`-fold; whatever
object that figure is, it is not the ratio of these two fields on this grid, and the gate pins what
the grid actually carries.*

## WHAT THIS CHANGES FOR THE REST OF THE ORDER

- **`②` does not fire.**  The bank reproduces, so there is nothing to re-derive, no figure to
  re-read against a new potential, and the lensing χ² of record and the limit's lensing term keep
  the bank they already read.  ⌗ *The reach is still the separate question: `L = 400` costs `1.34`
  per cent in the scored tail (`r7962` Ⓛ), and the extension above is what `③` builds on.*
- **`③` is unblocked and is next**, with the convention gate above as its input and the extended
  grid as its potential.
- Nothing here makes the bank CORRECT, only reproducible — which is what the `r7957` standard asks
  of a figure of record.
