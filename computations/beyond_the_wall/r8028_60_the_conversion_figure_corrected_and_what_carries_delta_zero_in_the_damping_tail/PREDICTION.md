# `r8028` (60) — REGISTERED BEFORE ANY SOLVE

Order `r8027` (69), three items: ⓪ the conversion-figure and `NUHIER`-label pass; ① `⒦`, the
decomposition of `δ(0)` on the damping tail onto the templates this line already owns; ② `⒥`, one
base-ladder node at `Σ = 0.10` on both arms and both legs.

## ⓪ what the pass expects to find — registered before the sweep

- The live claim in the instrument is `ACOUSTIC_two_arm.py:944`'s *"the reference's own construction
  gives `92.98510750` (cc66's measurement)"*, and the `+0.166578` per cent rescale that is derived
  from it. **Expected: both figures move, and the conclusion they serve does not.**
- **Registered expectation about WHERE `92.98510750` comes from.** It is not expected to be any
  CAMB constant or any value `set_cosmology` returns: the prediction is that it is a RECIPROCAL
  MEAN of `ω_ν/Σ` over a ladder of rungs, so that it lands BELOW every rung it was taken over
  (the mean of a ratio is not the ratio of a mean), and that cc66's own `r7983` receipt already
  recorded the ladder's non-constancy as a FAILED arm. If instead it reproduces as one CAMB call,
  the item is reported as refuted on that point.
- **The `NUHIER` label.** Expected: nothing to correct. `ACOUSTIC_two_arm.py:1057` already names it
  *"the massive species' own Boltzmann hierarchy"* and `r8026`'s own receipt already carries the
  two-to-one warning, so the pass is expected to be an ENUMERATION that comes back empty rather
  than a repair. An enumeration that comes back empty is reported as such, with the files counted,
  and not as a repair performed.

## ① `⒦` — registered before the decomposition

- The order's template list names `∂/∂k_D` and `∂/∂z*`. **Neither is a knob either code has.**
  `k_D` and `z_*` are DERIVED quantities: nothing in CAMB's interface sets them, and the banked
  template set (`r7977` cc66, 14 templates with their steps) holds no column for either. So the
  prediction registered here is that the two are answered as the DIRECTIONS THAT MOVE THEM —
  each template's own motion in `(r_s, z_*, θ_*, k_D)` reported beside its share — and that any
  reading which treats `∂/∂k_D` as an independent template is a reading of a label rather than of
  the object.
- **Expected leader:** the damping-scale direction, carried by `Y_He` and `N_eff` together, with
  `A_L` second on the smoothing and a remainder that no single template takes. Registered: I expect
  NO single template to take more than half of `δ(0)`'s whitened norm on `ℓ 800–1988`, and I expect
  the unexplained remainder after the joint fit to be LARGER than the largest single share.
- **Registered before reading:** that the share ordering differs between TT and EE, because the
  damping enters the two with different weights, and that TE is the noisiest of the three.

## ② `⒥` — registered before the solves

- **The exact sum is `Σ = 0.10` eV**, named here before anything runs, on both arms (`lcdm`, `cr`)
  and both legs (`pol`, `pp`): four solves, at the matched setting, nothing read from them in this
  revision.
- ⚠ **A clause of the order that the node cannot deliver, stated before the node is built.** The
  order asks for the node *"so the crossing region has a node where both codes carry two
  eigenstates"*. At `Σ = 0.10` CAMB's `'normal'` build does carry two (degeneracies `2.0293` and
  `1.0147`). **The instrument carries three EQUAL eigenstates of `Σ/3` at EVERY sum** — that is
  `r8026`'s own finding at `ACOUSTIC_two_arm.py:1095` — so no choice of sum gives it two. The node
  is therefore predicted to deliver the LOCUS (a sum inside the crossing region where the
  reference's split is non-degenerate), not the agreement; the agreement waits on `⒤`, which this
  same order ruled LAST. This is registered now so that it is not discovered afterwards.

---

## ① — the construction, registered before the fit is run

The window and the arithmetic are fixed here so that no choice below is made after seeing a
number.

* **The object.** `δ(0)` is `r7977 (cc66)`'s banked `delta` (555 kept bins), which is the
  two codes' `Σ = 0` spectrum difference at the `lcdm` centre. It is **validated against this
  line's own live construction** — `amp_inst · m_inst − amp_camb · m_camb` off
  `r8023_cc66_*/_d66_lcdm/S000.json` — before any share is quoted. If the two disagree by more
  than `1` per cent of the norm in the window the fit is not reported.
* **The window.** `ℓ ≥ 800` on the bin midpoints, which on this ladder is `800–1988`: the
  order's own damping tail. `TT`, `TE`, `EE` are cut by `blk` and fitted **separately**, and
  the three together are reported beside them.  ⚠ This is **NOT** `r7977`'s window
  (`ℓ < 800`, `TT` and `TE`), so none of its fractions carries over and none is assumed.
* **The arithmetic.** Whiten with `r7977`'s own `W`, then restrict — its PRIMARY construction,
  so the two revisions' numbers are comparable in method even where the window differs. A
  template's fraction ALONE is `1 − ‖d − c·t‖/‖d‖` with `c = (t·d)/(t·t)`; jointly it is
  `1 − ‖d − M s‖/‖d‖` from `lstsq`. Cosine is reported beside every fraction, because a large
  fraction with a small cosine is an amplitude accident.
* **Owned and not owned.** The order names the recombination-and-radiation line's templates.
  Of `r7977`'s fourteen, the **owned eight** are `Y_He`, `N_eff`, `A_L`, `recomb AGauss1`,
  `recomb fudge`, `recomb fudge_He`, `reion width` and `tau`; the other six (`H0`, `Om`,
  `ombh2`, `ns`, `Sigma`, `theta*`) are the compensator set and are reported **beside** the
  owned ones, never inside their joint.
* **The two the bank does not hold.** `∂/∂k_D` and `∂/∂z*` are not knobs in either code, as
  registered above. They are answered as the **directions that move them**: `z*` through the
  recombination trio, each rescaled to **unit `dz*`** off `r7977`'s own recorded `d_z_star`;
  `k_D` through the five templates that move the diffusion scale at all, as the span they
  jointly reach.

