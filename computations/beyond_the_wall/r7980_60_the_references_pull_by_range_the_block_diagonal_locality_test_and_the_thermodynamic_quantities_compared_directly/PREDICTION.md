# `r7980` (60) — REGISTRATION ONLY, BEFORE THE NUMBERS

Order `r7979` ①–③, on `r7978`'s findings: form ⒝ puts the reference's pull at `-0.37377900` where mine
is `+0.79143453`, the two optima add `-0.46096681` almost entirely in `TE`, and **my pull peaks in
`ℓ 500`–`800` while ⒜'s shape difference peaks in `ℓ 200`–`500`**. `cc66`'s `㊻` finds that difference
`95` per cent explained by CAMB's own templates, the largest single ones being `N_eff` (`0.40`),
`H0` (`0.36`), `Ω_m` (`0.33`), `Y_He` (`0.30`) and RECFAST's Gaussian correction (`0.29`) — *the
quantities that set where and how sharply the spectrum damps relative to the acoustic scale* — while
the plain recombination-timing knob takes `0.0006`.

**This file is blind.** What has been looked at is **structure only**, and it is named so no one has to
wonder: the keys and array shapes of `cc66`'s `r7975` and `r7977` banks, the three quantities its
`DERIVED::` triples hold (`thetastar`, `zstar`, `rstar`), the per-range bin counts already reported at
`r7978`, and the signatures of `r7948`'s own `instrument()` and `camb_at()` helpers. No projection, no
whitening, no difference and no thermodynamic value has been evaluated.

---

## ⛭ WHAT IS RUNNABLE HERE AND WHAT IS OWED, DECLARED BEFORE THE ITEMS

`r7979` ② says *"`cc66` banks CAMB's values at the same point (`㊼ ①`)"*. `㊼` is **unanswered**. But
`r7948`'s `camb_at()` already reads `thetad`, `thetastar`, `zstar`, `kd`, `rstar` and `DAstar` from
CAMB's own `get_derived_params()`, so **the comparison does not have to wait**: one solve at ⒜'s
shared point gives CAMB's side directly.

- `Ⓨ⓵` **STRONG.** Every quantity `r7979` ② names is reported from **one** instrument background run
  and **one** CAMB solve at ⒜'s shared point, except the ones neither code exposes as a derived
  scalar, which are named as **NOT EXPOSED** rather than estimated. ⇒ Reachable negative: a quantity
  turns out to need a second solve or a fit, in which case it is reported as owed on `㊼ ①`.
- ⌗ *Where `㊼ ①` later lands, it is a CHECK on this revision's CAMB side and not a replacement for
  it; nothing here is withheld pending it.*

## `Ⓢ` — THE STOPS

- `Ⓢ⓵` `cc66`'s `r7975` bank and its `r7977` `delta.npz` must agree with this instrument's mask bin
  for bin and with each other: `bin_lo`, `bin_hi`, `block` identical, and both `data` vectors equal
  this instrument's `d` to `1e-12` relative. ⇒ If it fires, ① is not a like-for-like comparison and
  is withheld.
- `Ⓢ⓶` The dense-whitening projections rebuilt here must reproduce `r7978`'s four range numbers for
  my residual (`-0.21858902`, `+0.04308195`, `+0.80171166`, and `ℓ 2`–`30` unreadable) to `1e-10`.
  ⇒ If it fires, the locality test is being run against a direction that is not the one whose
  localisation is in question.

## `Ⓟ` — ITEM ①, THE REFERENCE'S PULL AND THE LOCALITY TEST

The reference's pull comes from `cc66`'s banked `whitened_residual` and `sigma_perp`, read in the
same four ranges. Then both projections are redone with a **block-diagonal** whitening — each range
whitened by its own `F` sub-block, the cross-range covariance dropped — and the peaks compared.

- `Ⓟ⓵` **STRONG.** Under the **dense** whitening the reference's pull peaks in a **different** range
  from mine. ⇒ Reachable negative: the same range, which would put the parting in the shape
  difference and close the question this item was opened for.
- `Ⓟ⓶` **STRONG.** Under the **block-diagonal** whitening **at least one** of the two peaks moves.
  Basis: `r7976` measured only `2.5956` per cent of the whitened `Σ` direction surviving the
  compensator span, so the surviving direction is a small residual of a dense `555 × 555` operator
  and its per-bin weight is not local. ⇒ Reachable negative: neither moves, and then the dense
  whitening is not spreading the direction and `r7978`'s two peaks are a fact about the spectra.
- `Ⓟ⓷` **WEAK.** Under the block-diagonal whitening my own pull still peaks in `ℓ 500`–`800`.
  ⇒ Reachable negative: it moves, and then `r7978` ②'s headline localisation is the whitening's and
  must be restated — *which is the outcome I proposed this test to be able to find, so it is
  registered as reachable and not as a worry.*

## `Ⓣ` — ITEM ②, THE THERMODYNAMIC QUANTITIES

At ⒜'s shared point: `Σ = 0`, `H0 = 68.0372665`, `Ω_m = 0.30267205`, `ω_b = 0.0222067339`,
`n_s = 0.9572983225`, `τ = 0.0559551232`. Reported as per-cent differences, instrument against CAMB.

- `Ⓣ⓵` **STRONG.** `θ_*` agrees between the codes to better than **`0.5` per cent**, because it is
  the angle the instrument was built to reproduce. ⇒ Reachable negative: worse, and then the acoustic
  scale itself is off and every later item is reading a shifted ruler.
- `Ⓣ⓶` **STRONG.** `θ_D/θ_*` — the damping-to-acoustic ratio — differs by **more** than `θ_*` does,
  and by more than **`1` per cent**. Basis: `r7948`/`r7950` located a damping-scale gap and `cc66`'s
  `㊻` names the damping quantities as the templates that take the difference. ⇒ Reachable negative:
  it differs by less, and then the damping is not where the two codes part and `㊻`'s reading and
  mine disagree.
- `Ⓣ⓷` **STRONG.** `z_*` differs by **less** than `θ_D/θ_*` does. Basis: `㊻`'s recombination-timing
  template takes `0.0006`, so timing is not the carrier. ⇒ Reachable negative: `z_*` differs by more,
  which would contradict `㊻` from this side and make the disagreement the finding.
- `Ⓣ⓸` **WEAK.** The radiation content (`T_CMB`, `N_eff`, `Y_He`) is **identical by construction** in
  the two codes at this point, so none of the difference is a radiation-content mismatch.
  ⇒ Reachable negative: one of the three differs, and then the comparison has been run on two
  different backgrounds all along and that is reported before anything else in this item.
- `Ⓣ⓹` **STRONG.** The `θ_D/θ_*` difference converts, through **CAMB's own** `θ_*`-versus-`N_eff`
  derivative from `cc66`'s banked `DERIVED::N_eff` against `DERIVED::base`, into an equivalent
  `N_eff` shift of magnitude **greater than `0.05`**. ⇒ Reachable negative: smaller, and the gap is
  then too small to read as a radiation-content equivalent at all.
- ⌗ *`θ_D` has FOUR readings in this instrument (`r7948`: which half carries the visibility
  weighting), and the gate reports all four rather than choosing one, with the `as_is` reading as
  the headline because that is the one the instrument's own crossings are built on.*

## `Ⓝ` — ITEM ③, SIZING IT

- `Ⓝ⓵` **STRONG.** The template `㊻` names for whichever quantity `Ⓣ` shows differs most takes
  **more than `0.20`** of ⒜'s `Δ` norm alone, on the whole mask. ⇒ Reachable negative: less, and the
  quantity that differs thermodynamically is not the one that carries the spectrum difference.
- `Ⓝ⓶` **STRONG.** That same template accounts for **less** of my own pull than it does of `Δ`.
  Basis: `r7978` showed the pull and `Δ` do not share a range. ⇒ Reachable negative: more, which
  would mean the template reaches the pull better than it reaches the difference and the two
  localisations are reconciled by it.
- `Ⓝ⓷` **WEAK.** The template that takes most of `Δ` is the one `Ⓣ` names, not a different member of
  `㊻`'s fifteen. ⇒ Reachable negative: a different one, and then the thermodynamic reading and the
  spectrum reading name different physics — which is content, and would be the finding.

## `Ⓑ` — THE BOUNDS

- `Ⓑ⓵` **ONE CAMB solve** and **ONE instrument background run**, both at ⒜'s shared point. Over
  either ⇒ item ② is **NOT COMPLETED** and says so. ⌗ *`r7948`'s own worker took up to `2400` s for
  the background; if it exceeds that here the item reports the timeout rather than retrying.*
- `Ⓑ⓶` **Zero** envelope runs, **zero** minimisations, and `cc66`'s banks read and never re-derived.
- `Ⓑ⓷` A wall clock of `3000` s for the whole revision.

---

**Nothing above has been computed. Only the banks' structure, the per-range bin counts already
reported at `r7978`, and two helper signatures have been looked at.**
