# r7966 (60) — THE LENSING OPERATOR MADE LIVE FROM THE INSTRUMENT'S OWN TWO BANKS

*On order `r7965` ①–③. `PREDICTION.md` was committed and pushed before one potential was extended.*

⛭⛭⛭ **THE OPERATOR IS LIVE AT EVERY NODE AND EVERY DIRECTION, THE ANTI-ALIGNMENT IS GONE, AND THE
LIMIT LOOSENS ON ALL EIGHT COLUMNS.** The three items land. Of the twelve calls registered before any
of it ran, nine HELD and three are REFUTED; two of the three refutations are worth more than their
fates, and both are stated below with the arithmetic that refutes them.

---

## ① THE BUILD — the operator formed from the instrument's own spectra and its own potential

**Fifteen potentials extended to `L = 2500`, one solve each, each committed as it landed**, joining
`r7964`'s own `S000`: sixteen `lcdm` points, the eight sum nodes from `−0.12` to `0.60` and the eight
one-step parameter directions. Each point's own two undeclared switches are found by BYTE-IDENTITY to
the committed source grid it came from, not by one global declaration — which matters, because two of
the sixteen are byte-identical only to the `nufd_only` grid, whose generator passes `NUFD=1`, and sit
at `mnu = −0.06` and `−0.12`, a state `r7964`'s inertness measurement does not cover.

**The four registered gates on the build, and two more the build turned out to need:**

| gate | what it asserts | measured |
|---|---|---|
| `Ⓖ⓵` **THE STOP** | the operator at the reference node IS the kernel on that node's own banked spectra and its own potential | `0.0` against a bar of `1e-10` |
| `Ⓖ⓶` | byte-identical with the switch OFF, **measured in two worktrees** and not read off the diff | same digest `c31c0864…`, shape `[8, 613]` |
| `Ⓖ⓷` | the one-argument call returns what it returned | identical, bit for bit |
| `Ⓖ⓸` | the convention is a number the gate can see | normalised `0.074337777`, raw `4.412006882e-07`, factor `1.684897e+05` |
| `Ⓖ⓸ᵃ` | the switch ON is not a no-op wired in the wrong place | digest moves to `eee93ee1…` |
| `Ⓖ⓹` | **the generalised units identity WITH the switch on** | worst `6.883383e-15` over `8` direction-and-sign pairs |

⛔ **`Ⓖ⓹` exists because of a defect that two passing gates could not see.** The offsets were wired
into `operators_at` while `Model3.__init__` still called it with one argument, so every direction was
binned through the operator at offset ZERO and the parameter response reached nothing. The switch-on
digest moved and the baseline moved, so `Ⓖ⓶` and `Ⓖ⓸ᵃ` both passed. **What caught it was item ②: the
shares came back within one per cent of the frozen ones, which a live operator cannot do.** At offset
zero the corpus units gate's identity coincides with the switch-on one, so the corpus gate cannot
catch this class either; `Ⓖ⓹` asserts the identity one level up, where it can.

**The bank's axis is not a dense spectrum, and the rule for it is measured rather than chosen.**
`pol_full/lcdm_S000.npz` carries `238` multipoles on a sliced axis, `l = 100` to `1996` by `8`, where
the kernel reads `4001`. Against CAMB's own lensing ratio on the scored range, a cubic spline in
`log l` inside the bank's reach with CAMB's own shape rescaled to join outside it reproduces the ratio
to `8.039363e-06` — `1.094e-04` of what the operator itself does — while flat continuation is
`71,386` times worse. The potential's two edge rules differ by `4.403e-04` (TT) and `7.797e-04` (EE).

**The three registered calls on the operator's own shape** (`live_shape.py`, no solve spent):

- `Ⓛ⓵` **HELD.** The live TT operator at the zero node differs from the frozen template's by
  `0.331` per cent at worst on the scored range, at `l = 1571`, against the one per cent registered.
- `Ⓛ⓶` ⛔ **REFUTED, and this is the revision's most consequential number outside the limit.** One
  grid step moves the live operator **more** than one whole sum node does, not less: `H0` by
  `16.07` times, `Ω_m` by `8.35`, `ω_b` by `3.13`, and only the tilt is smaller at `0.64`. My ground
  was that a grid step is a smaller move than a sum node; it is not, because `0.06` eV enters the
  potential only through the growth suppression, which at that mass is small, while `H0` and `Ω_m`
  move the geometry and the growth normalisation together. ⇒ **The operator's parameter dependence is
  not a correction on top of its sum dependence — it is the larger part of it, and it is exactly the
  quantity the frozen template held at identically zero.**
- `Ⓛ⓷` **HELD, checked where its own argument points.** The quantity is finite for all sixteen points
  everywhere on the scored range, including at the `10` loci where the bank's own unlensed `C_TE`
  changes sign. The registration said "three crossings"; that was a description and not a count, so
  the count is measured. The clause reasons from the denominator being `C_TT` and not `C_TE`, so those
  loci are where it has to be checked.

---

## ② THE SHARES WITH THE SWITCH ON — the repair works, and the metric I named does not measure it

`r7960`'s own module carried with the switch on and **three marked edits** — one of them the removal of that revision's own registered-clause block, which printed false sentences with the operator live — seven gates, none failed.
Lensing is a real part of the reference's own spectrum there: `2.706` per cent of the tail against
`1.140` on the peaks.

- `Ⓐ⓵` **HELD, decisively — the anti-alignment is REPAIRED on every pair measured:**

  | block | parameter | frozen | live |
  |---|---|---|---|
  | the damping tail | `Ω_m` | `−0.589961789` | `+0.992958768` |
  | the damping tail | `H0` | `−0.565458178` | `+0.997073221` |
  | the acoustic peaks | `Ω_m` | `+0.072127414` | `+0.995421938` |
  | the acoustic peaks | `H0` | `+0.088130886` | `+0.995391103` |

  The frozen template could not move with `Ω_m` at all, so its "response" was the residual of a
  constant. The instrument's own potential carries it.

- `Ⓐ⓶` ⛔ **REFUTED, AND REFUTED BY ITS OWN STATED REASON.** The share does not fall from
  `0.680868245`; it rises to `1.686377963`. But the reading the call names has for its numerator the
  REFERENCE's lensing response with the instrument's set to zero — **measured here to be unmoved to
  exactly `0.000e+00` relative across all four pairs.** No operator can move that numerator; the
  operator can move only the denominator. And the ground I registered for the fall — that a live
  operator removes part of the disagreement it was charged with — shrinks exactly that denominator,
  to `0.403746` of its value on the tail, and therefore RAISES the ratio. ⇒ **The direction I called
  contradicted the mechanism I called it from.**

  ⌗ *And the reading that does answer the question falls on all four pairs:* the one whose numerator
  is the part the two codes' lensing parts DIFFER by goes `0.739276777` to `0.229550185` on the tail
  `Ω_m` — `0.3105` of its frozen value, worst of the four — while the instrument's own lensing
  response goes from `0.092581319` to `1.787577123` of the disagreement. It had almost none; it now
  has one of the right size.

---

## ③ THE LIMIT RE-READ — eight columns, all one way

Three of `r7954`'s and `r7956`'s own modules carried with the switch on, **fourteen marked edits in
all**, each with its reason at its site. The coarse and refined runs of this revision name ONE point:
identical at the fixed node, worst `1.428e-05` in `chi²` elsewhere, `2.390e-04` meV at this column's
own slope of `59.74` `chi²`/eV. The re-derived point is the polished one at `559.26456598`, every pull
below `4e-04` against the old point's worst of `75.47`.

| construction | column | the order's figure | this run | move |
|---|---|---|---|---|
| free | calibrated | `131.92` | `144.0527` | `+12.1328` |
| free | minimised | `114.10` | `126.6809` | `+12.5814` |
| held at the LANDED values | `n_s` | `153.54` | `156.9298` | `+3.3888` |
| held at the LANDED values | `ω_b` | `144.72` | `155.7905` | `+11.0662` |
| held at the LANDED values | both | `153.41` | `157.1061` | `+3.6914` |
| held at the OPTIMUM | `n_s` | `114.16` | `120.0358` | `+5.8758` |
| held at the OPTIMUM | `ω_b` | `120.82` | `128.1541` | `+7.3341` |
| held at the OPTIMUM | both | `108.99` | `113.5630` | `+4.5730` |

- `Ⓡ⓵` **HELD:** `+12.1328` meV against the `1` meV registered, so the operator's parameter
  dependence is not inert where the crossing lives — and `Ⓛ⓶` measured why it could not be.
- `Ⓡ⓶` **HELD:** the `Ω_m` entry of the Gauss-Newton row stays NEGATIVE, `−0.403788439` to
  `−0.504763027`, strengthening by `1.2501`. That is the sign which DISAGREES with the reference, and
  no entry of the row flips. ⌗ *Not registered and reported:* the `H0` entry nearly vanishes, down to
  `0.1062` of itself, and the row's condition number falls `415.49` to `382.51` — the operator
  reshapes the row rather than only moving one entry.
- `Ⓡ⓷` **NO EXPECTATION WAS REGISTERED**, and the measurement is unanimous: all eight columns loosen,
  worst `+12.5814` meV, and a larger crossing is further from the reference, whose own free figure is
  `33.98` meV. Five repairs on this instrument have now moved the limit away and one toward it. I have
  no mechanism for that, so it stays a report.

⌗ **AND ONE WORD IN THE ORDER COVERS TWO CONSTRUCTIONS.** Against this revision's own free crossing
`144.0527`, holding the two parameters at the LANDED values LOOSENS all three columns while holding
them at the free column's own OPTIMUM TIGHTENS all three. Both are right about their own object: the
landed values are no longer the free column's optimum on this surface, and a hold away from the
optimum can only loosen, while a hold AT it restricts the same minimisation and must tighten. ⇒ The
structural reading `r7940` made survives, on the construction that was ever entitled to it, and the
apparent reversal was the label. *Before two stretches are identified by a label, check how
many-to-one the label is.*

The premise that reading rests on is gated rather than assumed: every held total sits at or above the
free column's own refined total at every node and meets the fixed point's `chi²` at the node to within
the BAO cache cell, so the columns differ by the HOLD and not by the minimiser. The three collapse
into a band of `14.59` meV and come out in the reference's own order.

---

## WHAT IS NOT ESTABLISHED

- **Nothing here establishes the `cr` arm.** Every figure is the `lcdm` arm's. No `cr` potential was
  extended and no `cr` point is live.
- **The reach is `L = 2500`, not infinity**, and the truncation cost there, `9.774112e-04` in the
  scored tail by `r7962`'s own scan, is carried as a known residual rather than as zero.
- **The operator carries CAMB's SHAPE outside the bank's own range**, rescaled to join — measured to
  be worth `8.039363e-06` on the scored range, which is `1.094e-04` of what the operator does, but it
  is not the instrument's own information and it is not zero.
- **The score is path-dependent at `7.963427e-05` in `chi²`** through `r7864`'s BAO cache keying on
  rounded arguments while storing the value computed at the first exact point in the cell. The whole
  cell is `0.0013` meV at the crossing, so no landed crossing moves by it. Routed, not repaired here.
- **The registered round-off bar of `r7964` is still not met and is still not moved**; this revision
  rests on `r7965`'s ruling that the substance governs, and says so rather than treating it as closed.
- **No limit is published as a limit.** Every figure above is an envelope crossing.

---

## THE RECORDS THIS REVISION WROTE

`extend_all.log` and `pp_L2500/` (15 points) · `axis_probe.json` · `live_probe.json` ·
`live_operator.json` + `live_ratio_grid.npz` · `gates.json` · `live_shape.json` · `share.json` +
`shares_verdict.json` · `crossings.json` · `refine.json` · `fixedpoint.json` · `held.json` ·
`limit_verdict.json`.

⌗ *The carried modules' records keep their ORIGIN revision in their own `revision` field, because the
modules are carried verbatim and the directory names the revision that ran them. The four verdict
records — `live_shape`, `shares_verdict`, `limit_verdict`, `gates` — are `r7966`'s own and say so.*
