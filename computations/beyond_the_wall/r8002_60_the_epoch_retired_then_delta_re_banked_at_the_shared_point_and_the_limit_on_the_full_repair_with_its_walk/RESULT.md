# `r8002` (60) — RESULT

*Order `r8001` (69), `FOR_60.md`: ① re-bank Δ on the repaired instrument; ② the epoch retired;
③ the limit on the full repair with the walk's diagnosis; ④ the fit-derived enumeration rows.
`PREDICTION.md` was committed and pushed ALONE at `949c3efd8` before any of this ran.*

---

## ⓪ WHAT THE PREMISE TURNED UP, AND WHERE IT WAS SHORT

The registration's ⓪ was written off committed artefacts, and two of its statements were narrower
than the thing they described. Both are corrected here rather than quietly repaired.

**It said the operators are derived from the banks. They are, THREE STAGES DEEP.** The chain is
`phiphi_grid_* → extend_all.py → pp_L2500 → live_operator.py → live_ratio_grid.npz →
model3.operators_at`, every path hardcoded, and the zero node is not even in `extend_all`'s tag
tuple: `r7964` extended `S000` and that file was written for the other fifteen, so
`live_operator.read_point` falls back to `r7964/extended_L2500.json` for it — **the LANDED
instrument's potential, which would have stood in for a re-solved one silently.** That is the
mixed object `Ⓢ⓵` forbids, and it would not have been caught by any check the registration named.
⇒ `r8002` adds three default-inert path knobs (`PPSRC`, `PPL2500`, `PPTAGS`, `POLSRC`,
`LIVEOUTDIR`, `LIVEGRID`), each defaulting to the path its file already used, and `PPL2500`
suppresses that fallback.

**And the cost estimate was wrong, in the direction `r7996` warned it would be.** The registration
said "about 4 hours with the threads pinned" for the `lcdm` half. It counted the spectra and the
potentials and not the extension stage, which `extend_all`'s own docstring sizes at about two hours
for fifteen points. The figure is kept rather than edited, as `r7996` kept its four.

---

## ② THE EPOCH IS RETIRED  *(done, pushed at `9ac28bbbd`)*

`r7996` made `ZREC` settable and said plainly why it could not retire the literal: the module
computed the `tau = 1` crossing seven hundred lines BELOW the quantities that read the epoch, so
retiring it meant moving the history solve, and that is a second change to a shared instrument.

**The move, and its bound.** `A_REC` and `RB_REC` are FORMED at line 453 but first EVALUATED at
line 657 (`_csi`, called by `rs_stack_of`). The optical depth needs `ag`, `eg` (line 571) and
`Jac_of` (641) and nothing below. ⇒ The Thomson opacity, the ionisation history and the optical
depth move to between `Jac_of` and `_csi`; `eta_0 = eg[-1]` moves up with them from line 797; the
epoch block follows. **The whole change lives between lines 437 and 656, and no definition above
437 changes order.** The moved block is byte-for-byte what it was — the relocation was done by
asserted line range, not by hand.

**Ⓐ④ — the relocation is INERT.** With `ZREC` pinned to the literal, the relocated file reproduces
`r7994`'s full-precision identity panel BIT FOR BIT on both arms: every background figure, every
ruler, and the sums of squares over `ag`, `eg`, `_xeg` and `_kD2inv`. So nothing below moves except
through the epoch's own resolution.

**Ⓐ② — the criterion lands.** Unset, `Z_REC` is now `1089.9200448893948`, which is
`-0.0036532440453811432` in `z` from the reference's own crossing, inside the `0.05` the criterion
asks for. `tau` from today is monotone and crosses one exactly once.

**Ⓐ③ — what it moves, and what it costs.**

| at cc66's shared point | literal `1089.9` | retired | |
|---|---|---|---|
| `r_s` | `145.1197550642528` | `145.11799824205542` | `-1.210601683e-03` per cent |
| `l_A` | `302.1150746078688` | `302.11881583111364` | `+1.238343783e-03` per cent |
| `eta_rec` | `281.6322989343327` | `281.6284294450721` | `-1.373950813e-03` per cent |
| `D_M` | `13955.617568119342` | `13955.621437608603` | `+2.772710876e-05` per cent |
| `ETA_LS` | `281.7154903065208` | `281.7154903065208` | unmoved |

`r7996` predicted `-0.001211` per cent in `r_s`; measured here, `-1.210601683e-03`, which is
`3.98e-07` from it in absolute per cent.

⛔ **THE RETIREMENT MAKES `r_s`'s ONE AGREEMENT WORSE, AND THAT IS REPORTED RATHER THAN BURIED.**
`r_s`'s gap to the reference goes `-2.2665195450466413e-06` → `-1.437250893787656e-05`: six times
further away. *The literal `1089.9` was calibrated to the reference's epoch, so it was buying that
agreement; the computed crossing is an honest quantity that nothing fits, and it does not land
where the calibration did.* ⇒ **What the retirement buys is not accuracy in `r_s` but the removal of
a fitted number from the chain**, and the two must not be confused.

⛭ **AND THE EPOCH CANNOT REACH THE DIFFUSION SCALE.** `Rb_of = CubicSpline(eg, RB_REC a / A_REC)`
and `RB_REC ∝ 1/(1+Z_REC)` while `A_REC = 1/(1+Z_REC)`, so **`R(eta)` is epoch-INDEPENDENT by
construction.** `k_D` at the reference's epoch is unchanged to the bit — not approximately, exactly
— and the retirement reaches `r_s`, `l_A`, `eta_rec` and `D_M` and nothing else in the background.
That is now asserted by a gate rather than noticed.

⛔ **"THE INSTRUMENT'S OWN `tau = 1` CROSSING" NAMED TWO OBJECTS, AND THE LABEL WAS CHECKED.**
`r7996`'s worker measures the epoch through `r7990`'s `tau_unity`, which builds helium's electrons
from an INLINE Saha; the module's own `taup_of` reads the solver's `xe_total`, which since `r8000`
consults the EVOLVED helium chain. Two constructions, one label. ⇒ The epoch below is read off
`tau_of` — the very optical depth the source is integrated against — and the two were compared:
they agree to `0.000e+00`, because helium is neutral at the epoch. *Measured, not assumed, and the
agreement is a fact about this configuration rather than about the label.*

**The knob.** `ZREC=literal` (or `coded`) reaches the pre-retirement instrument exactly; an
explicit float still reads the rulers there; unset is the computed crossing. There is no third
state. ⌗ *`PREDICTION.md`'s `Ⓢ⓶` as registered said "unset (the literal, bit for bit) or the
computed crossing", which describes the PRE-retirement switch — the polarity of `unset` is exactly
what this item moves. The clause it was protecting, that there is no half-retired state, is
unchanged and is what the gate asserts.*

**The gate.** `corpus/check_recombination_change.py` gains an eighth arm for the epoch's own off
end, and its docstring now records that the rulers each row prints are read at that row's own
computed epoch — a change in what the rows MEAN, stated rather than left to be inferred.
**8 arms, 0 failed.**


### ⛭⛭ THE FIRST THING THE RETIREMENT CHANGED THAT WAS NOT IN THE ORDER: HELIUM NOW REACHES `r_s`

`check_radiation_content`'s `⓼` went red on the current head, and it is this revision's own doing
rather than anyone else's. That arm asserts **"the repair reaches the DAMPING scale and NOT the
sound horizon — `r_s` is identical to the last bit across all four settings, which is the claim that
made it adoptable alone"**, and it was true because `r_s` was integrated up to a literal epoch that
nothing could move. ⇒ *With the epoch computed, helium moves the ionisation history, the history
moves the crossing, and `r_s` is integrated to the crossing: four helium settings now give four
sound horizons.*

**Measured, both ways, in the gate itself:**

| | `YHE=literal` | `YHE=bbn` | |
|---|---|---|---|
| `r_s` at the pinned literal epoch | `144.2474912137` | `144.2474912137` | identical to the last bit |
| `r_s` at the computed crossing | `144.2466206986` | `144.2456737546` | `-6.5648e-04` per cent |

⇒ **`r7984`'s separation is a claim about the sound SPEED, and it survives**: helium enters the
ionisation history and the opacity and not `c_s`, which is why the two agree exactly at any fixed
epoch. *What it is NOT is a claim about `r_s` as the instrument now reports it.* The gate makes both
claims rather than loosening the first: `⓼` reads the four settings with `ZREC` pinned to the
literal — the condition the adoption's own argument was made under, now stated instead of
inherited — and a new `⓼ᵇ` measures the reach the retirement opened, with the pinned pair as its
control. **13 arms, 0 failed.**

⌗ *This is the shape every member of the retirement's reddening class is expected to take: not a
figure that moved, but a SEPARATION that held only because one endpoint was fixed. `Ⓐ⑥`'s
enumeration is what finds the rest; two `P15` receipts of mine were ALREADY red on the head that
carried `PREDICTION.md` alone, before any instrument change, so that pre-existing red must not be
inherited by this item.*

### Ⓐ③ THE SECOND HALF: WHAT THE RETIREMENT MOVES IN THE SPECTRA, AND WHY THE REORDER WAS RIGHT

The registration promised that `Ⓐ③`'s second half would measure the thing that would have made the
sequence departure unnecessary: *if retiring the epoch moved the spectra by less than the bank's own
self-consistency floor, item ① could have gone first and this revision would say so.* It does not.

**One solve each at the bank's own `lcdm` centre** (`67.40 / 0.3150 / 0.0224 / 0.965`, `MNU = 0`),
identical in every other switch, one with `ZREC` pinned to the literal and one at the retired
default:

| | pinned literal | retired | |
|---|---|---|---|
| `r_s` | `144.2474912136901` | `144.2456737545694` | `-1.259958912e-03` per cent |
| `l_A` | `301.9502557701387` | `301.95414759601977` | `+1.288896368e-03` per cent |
| `D_M` | `13864.167531842508` | `13864.171541528483` | `+2.892121700e-05` per cent |

| spectrum | worst relative move | at | rms relative |
|---|---|---|---|
| `TT` | `2.225548e-05` | `ℓ 1692` | `8.124802e-06` |
| `TE` | `1.999352e-03` | `ℓ 1588` | `1.902836e-04` |
| `EE` | `2.839390e-05` | `ℓ 572` | `9.342539e-06` |

⇒ **Nine to eleven orders of magnitude above any precision floor.** A Δ banked before item ② would
have been superseded by it inside this same revision, and cc66's `(55)` ② template fit would have
had to run twice. **The sequence departure stands, and now on a measurement rather than on an
argument.**

⛔ **AND THE TWO RUNS CARRY BYTE-IDENTICAL `config` RECORDS.** `_SWITCH_SNAPSHOT` has no `ZREC` key
and no recombination key, so two spectra that differ at `2e-03` relative in `TE` are provenanced
identically — the premise's finding, demonstrated directly rather than inferred from the absence of
a key. *By `r7864`'s own ruling, quoted in the instrument itself, "a bank that does not record a
switch cannot stand in for either side of it."*

⌗ **The remedy taken here, and the one deferred, with the reason.** `Ⓑ①` already requires a MANIFEST
beside the leg carrying the instrument blob, the solver blob and now the epoch — which is the shape
`r7996` used for the solver blob for exactly this reason. **Adding `ZREC` and the ten recombination
switches to `_SWITCH_SNAPSHOT` is the right repair and it is NOT made inside this revision**: the
leg's points were already being solved when this was measured, and adding a key mid-bank would give
one bank two config shapes. ⇒ *It is named here as the first act of the next revision rather than
done badly now, and the manifest carries the fact in the meantime.*

### ⛭⛭ THE REMEDY FOR THE PROVENANCE GAP ALREADY EXISTS ON THIS TREE, IN THE OTHER WRITER

The premise said the banked `config` cannot state the solver or the epoch, and `Ⓐ③` showed that
directly. **What the premise did not establish is that the POTENTIAL writer already records what the
SPECTRUM writer does not.** Every `lcdm_*.json` this revision solved carries, beside its switches:

    "recombination": {"RECLEV": true, "RECALPHA": true, "RECGAUSS": true, "RECSTART": true,
                      "RECNE": true, "RECTM": true, "RECMH": true, "HEMASS": true,
                      "HEEVOLVE": true, "recorded": 9,
                      "solver_blob": "a7437a43b6a286067fe51460e2c21a22d216f52c"}

⇒ *So the deferred repair is not "add a key this corpus has never had". It is **"the lensing writer
already has it and the spectrum writer does not"**, which is a much narrower thing to ask for and a
much harder one to argue against.*

⌗ **And the existing record is itself one revision behind**, which is the same failure one layer
down: `recorded: 9` names the nine parts `r7996` landed, and neither `RBSOLV` (`r8000`) nor `RBPHYS`
(`r7998`) is in the list — so a potential file solved on the ten-part solver says `9`. *That is
reported rather than repaired here for the same reason the spectrum key is: both halves of the leg
were already solving when it was found, and a key added mid-bank gives one bank two shapes.*

⌗ *Both halves of this leg do agree on the instrument: all sixteen potentials and all twenty-one
spectra record `3b163851ea82381b7eebbfcb54ac8a66ed2dbc8e`, and the potentials additionally record
the solver blob `a7437a43b6a286067fe51460e2c21a22d216f52c`, which is the live solver's.*

## ① Δ IS RE-BANKED, AND THE CONTROL CAUGHT A DEFECT OF MINE FIRST

**⛔ THE KNOB I CALLED DEFAULT-INERT WAS NOT.** `shape.py` set `POL_DIR` and `PPGRID` by
assignment; I made it `setdefault` so a leg could be named. But `envelope_closed`, imported three
lines ABOVE, already sets both from `RUNG` (its lines 57–58) — so `setdefault` was a no-op and that
file silently began reading `bank/pol_grid_bvel1_nufd_only` instead of the assembled `_legs/pol_full`.
**⒜ moved from `-0.7042467151104972` to `-0.6898582664191558` and nothing else would have said so.**
⇒ *The control run on the LANDED leg is what caught it, which is the only reason it was run.* The
repair gives the override names this file owns — `SHAPE_POL_DIR`, `SHAPE_PPGRID` — and leaves the
default the unconditional assignment it always was. ⌗ *`setdefault` and `=` differ in exactly one
case: the variable is already set. That case was three lines away and I did not look.*

**Ⓑ④ — THE CONTROL, after the repair.** On the landed leg with the landed operators, `⒜` returns
`-0.7042467151104908` against `r7976`'s `-0.7042467151104972`, apart by `6.44e-15`, and all
**22 arms pass with 0 failed**. So the pipeline is the one `r7978` ran, and what follows is the
instrument moving and not the plumbing.

**Δ ON THE REPAIRED INSTRUMENT.**

| | landed leg | the `r8002` leg | |
|---|---|---|---|
| `⒜` one cosmology | `-0.7042467151104972` | `-0.6429872383118418` | `+0.0612594768`, `8.70` per cent smaller |
| `⒝` best fit against best fit | `-1.1652135281314282` | `-1.064682550610545` | `+0.1005309775`, `8.63` per cent smaller |
| the residual's own projection | `0.7914345264083306` | `0.5881380463642462` | `-0.2032964800`, `25.69` per cent smaller |
| the two optima's contribution | `-0.4609668130209369` | `-0.42169531229870405` | |
| bins kept | `555` | `555` | unchanged, and the bank's bins identical in both |

⇒ **The repaired instrument's Δ is smaller by about a twelfth on both forms, and the residual it is
compared against is smaller by a quarter.**

### ⛭⛭ AND IT IS A DIFFERENT OBJECT IN SHAPE, NOT ONLY IN SIZE — WHICH IS WHAT cc66's `(55)` ② NEEDS TO KNOW

Nine of `r7978`'s twenty-two arms FAIL on the re-banked leg, and they are the shape arms, not the
plumbing ones. The one that matters most for a template fit:

| the three templates' explained share | landed leg | the `r8002` leg |
|---|---|---|
| `TT` | `0.902949` | `0.363701` |
| `TE` | `0.860873` | `0.584662` |
| `EE` | `0.961108` | — |

**`r7978` ③ concluded "the difference IS these three shapes" because they left only `4` to `14` per
cent. On the repaired instrument they leave `64` per cent in `TT` and `42` in `TE`.** And `TE`'s
largest single share is no longer the shift (`0.094586` declared against `0.748782` on the landed
leg): the one order-free shape statement `r7978` had does not survive.

⇒ *So the answer to the order's `①` is not only a re-banked number. **The shift–amplitude–width
basis that `r7978` established, and that cc66's `(55)` ② template fit is built on, explains less
than two thirds of Δ on the instrument the fit is now supposed to run on.*** That is reported to
cc66 as part of the hand-off rather than left to be discovered when the fit returns a poor one.

⌗ *The remaining failures are `Ⓛ⓵ᵃ`, `Ⓛ⓶ᵃ`, `Ⓕ⓵ᵃ`, `Ⓕ⓷ᵃ` and `Ⓔ⓵` — the `ell`-range ranking and the
restatement bookkeeping, all downstream of the same move. `Ⓔ⓵` fails because two of `r7978`'s own
refutations no longer fire on this leg, so their restatements have nothing to restate: the file is
asserting a refutation that is not there, which is the right thing for it to complain about.*

⌗ **`r7978`'s own `shape.json` is a landed record and `shape.py` rewrites it in place.** The driver
hashes it before, restores it from git after, and asserts the hash came back; `delta.json` records
both hashes and the restoration. *That is the shape `r8000` used for the pre-change solver it
materialised out of git.*

### ⛭⛭ Ⓑ② Ⓑ③ Ⓑ④ — THE MASK INDEX-FOR-INDEX, THE KNOTS EXACTLY, AND THE CARRY MEASURED RATHER THAN ARGUED

Δ as reported above rests on three things that a count, a tolerance and an argument would each have
left open. All three are now measured, by `_carry_and_knots.py`, and recorded in `carry_and_knots.json`.

**Ⓑ② — the kept-bin mask is the SAME MASK, not merely the same weight.** `555 == 555` is satisfied
by any two masks of that weight, so the count is not the claim. `np.flatnonzero(mod.ok)` is compared
element by element between the landed composite and this revision's leg:

| | landed composite | this revision's leg |
|---|---|---|
| kept bins | `555` | `555` |
| the index vector itself | identical, element for element | |
| the sum nodes the mask is formed over | `-0.12, -0.06, 0.00, 0.06, 0.15, 0.30, 0.45, 0.60` | the same eight |
| the operator grid `_SG` | 21 points, `0.00` to `0.60` | the same 21 |

⌗ *The comparator is the composite `shape.py` reads by its own line 74, not `envelope_closed`'s rung
bank — which is the distinction the `setdefault` defect above turned on, and it is made explicitly
here so this check cannot repeat that mistake in the other direction.*

**Ⓑ③ — the knot identity, and it is EXACT.** `Model3.base`, `Model3.g` and `Model3.h` are cubic
splines, and a spline equals the data it was built from **only at its knots**. Every quantity
`shape.py` forms is evaluated at `Sum = 0`, which is a knot — so the identity is load-bearing and
was registered at `1e-12` relative. Re-derived from the bank files through the same
`_bin_through(operators_at(·), *_load(·))` the constructor uses:

| | `base(0.0)` | `g[k](0.0)` | `h[k](0.0)` |
|---|---|---|---|
| `H0` | `0.000000e+00` | `0.000000e+00` | `0.000000e+00` |
| `OM` | — | `0.000000e+00` | `0.000000e+00` |
| `WB` | — | `0.000000e+00` | `0.000000e+00` |
| `NS` | — | `0.000000e+00` | `0.000000e+00` |

⇒ **Not "inside `1e-12`" — exactly zero**, on all nine comparisons, at `_SG[0] = 0.0`.

**Ⓑ④'s swap — the carry is measured irrelevant.** 32 of the leg's 64 polarisation files are the
`cr` half, carried from the pre-change bank and named as carried. That they cannot reach Δ was an
**argument**: `Model3('lcdm')` loads `lcdm_*` alone, and the `cr` files enter only
`available_sums()`, which tests that a path exists. ⛔ *An argument is not a measurement.* So the
whole `cr` half is **permuted** — the eight sum nodes rotated among themselves and the eight
direction files among themselves, each carrying its `_tt` partner, with an assertion that **no `cr`
file was left in place** — and Δ is re-formed on the permuted leg:

| | re-banked leg | leg with the `cr` half permuted | identical |
|---|---|---|---|
| `⒜` | `-0.6429872383118418` | `-0.6429872383118418` | **bit for bit** |
| `⒝` | `-1.064682550610545` | `-1.064682550610545` | **bit for bit** |
| residual projection | `0.5881380463642462` | `0.5881380463642462` | **bit for bit** |
| optima | `-0.42169531229870405` | `-0.42169531229870405` | **bit for bit** |

`32 of 32` `cr` files moved; `r7978`'s own `shape.json` restored and its hash asserted back, as in
item ① above.

⛔ **A defect of mine in the first form of this check, recorded rather than quietly widened.** The
first swap rotated only the 16 sum-node files and left the 8 direction files untouched — so the
perturbation did not cover the half the claim is about, and a `cr` direction leaking into Δ would
have passed it. The driver now asserts the count, which is what makes the second form a measurement
of the whole carry rather than of a sample of it.

### ⛭⛭ Ⓑ⑤ — THE BANK'S OWN SELF-CONSISTENCY FLOOR IS **EXACTLY ZERO**, AND EVERY BOUND ABOVE IS READ AGAINST IT

Every number in `Ⓐ③` and `Ⓑ④` is a difference between two solves, so "is this difference real" has
no answer until the bank's repeatability is a **number**. `lcdm_S000` was therefore solved a second
time **on the same configuration** — the banked directory copied, that one point deleted from the
copy, and `r7870`'s own `gen_pol_nufd_only.sh` pointed at it, so the second solve takes the same
invocation, environment and thread pinning as the first rather than a retyped command's.

| save | arrays | every array bit-identical | worst relative |
|---|---|---|---|
| `POLSAVE` (`lcdm_S000.npz`) | `D_M`, `Dl`, `Dl_EE`, `Dl_TE`, `l_A`, `ls`, `n_modes`, `ns`, `r_s`, + `arm`, `config`, `sliced` | **yes** | `0.000000e+00` |
| `SAVE` (`lcdm_S000_tt.npz`) | `D_M`, `Dl`, `l_A`, `ls`, `r_s`, + `arm`, `config` | **yes** | `0.000000e+00` |

⇒ **The floor is `0.000000e+00`** on this point, this configuration, this machine, with the threads
pinned. `Ⓐ③`'s worst spectrum move — `1.999352e-03` relative, `TE` at `ℓ 1588` — therefore sits
`1.999e-03` **above** a floor of zero, and the reorder that put item ② before item ① is licensed by
a measurement rather than by the assumption that the solver is deterministic.

⛭ **And one thing this pair says that the pair in `Ⓐ③` could not.** The two solves here carry
byte-identical `config` records — which is correct, since nothing about them differs. But `Ⓐ③`'s
two `lcdm_S000` solves, which differ by `1.999e-03` relative in `TE`, **also** carry byte-identical
`config` records. ⇒ *So `config`'s byte-identity is byte-identity whether or not the physics moved:
it discriminates nothing, and the provenance gap named in premise ⓪ is not a missing field but a
field that cannot distinguish the two cases at all.*

### ⛭⛭ Ⓐ⑥ — THE REDDENING CLASS, AND ONE MEMBER WHOSE CAUSE IS ESTABLISHED BUT WHOSE MECHANISM IS **NOT YET LOCATED**

The class is built from the import graph and the instrument's published names — **209 members**, of
which exactly **one** imports the instrument and 208 read names it publishes — and then every member
is RUN, twice: once at the default and once at `ZREC=literal`, the arm `r7994` proved bit-identical
to the pre-change instrument. *Red at both is pre-existing and named as such; green at `literal` and
red at the default is this revision's.* ⛔ *A first form of the enumerator scored a TIMEOUT as a red,
which would have put a member in `pre_existing` on no evidence at all; a timed-out arm is now its own
bucket, undecided by name.*

**Member one, repaired.** `P15_the_potential_decay_term_carries_this_band…` — red at the default,
green at `literal`. What the retirement broke was not its disjunction but a **pin standing beside
it**: two states were enumerated on the radiation axis while `z_end` was pinned at `53.545 ± 5e-04`
outside the enumeration. `ETA_END` is set from the epoch, so retiring it moves `eta_end` by
`-0.0204` and `z_end` by `+1.047e-03`, with `eta_0` unmoved. The repair enumerates the **product**
of the two switches and moves `z_end` into the state tuple; all fifteen arms pass on all four states.

**Member two — the cause is established and the mechanism is NOT, and that is said rather than
patched over.** `P15_the_background_returns_the_larger_stretch…` is green at `literal` and red at
the default, so the retirement causes it. Its failing arm asserts that the file's own background
reproduces the **instrument's** `D_M` to a part in `10^5`:

| | the file's own background | the instrument |
|---|---|---|
| `ZREC=literal` | `14011.458` | `14011.457` |
| retired (the default) | `14011.458` | **`14008.941`** |

⇒ the instrument's `D_M` falls **`2.516` Mpc** at that configuration. ⛔ **But the epoch cannot do
that through the distance integral, and the direct scan says so.** Holding the configuration and
stepping `ZREC` over eight values from `1089.9000` to `1089.9300`:

`D_M` rises **smoothly** by `+0.000966` Mpc per `0.005` in `z` — `+0.193` Mpc per unit `z`, so
`+0.004` Mpc across the retirement's own `Δz = 0.0209`. **Three orders of magnitude smaller than
`2.516`, and the opposite sign.**

⇒ *So the red is caused by the retirement and is NOT the distance integral responding to it. The
mechanism is configuration-specific and is not located here.* ⌗ **The receipt is therefore left RED
and named, not re-baselined**: a figure re-derived to make an arm pass, on a mechanism nobody has
found, is exactly the move this line's guards exist to prevent. ⛔ *A first attempt of mine assumed
the cause was the receipt's hardcoded `Z_REC = 1089.9` and replaced it with a live read; the control
arm — which had passed — then went red too, and the patch was REVERTED rather than carried, because
a repair built on a wrong diagnosis is worse than the red it hides.*

#### Ⓐ⑥ THE WIDE PASS, COMPLETE OVER THE CLASS: **ONE MEMBER IN TWO HUNDRED AND NINE IS THE RETIREMENT'S**

Every one of the **209** members has now been reached. The reading is in `reddening.json`, which
carries `complete`, `resumed` and `parked` so a partial record says so rather than passing as the
class.

| verdict | count | what it means |
|---|---|---|
| **caused** | **1** | green at `ZREC=literal`, red at the default — **this revision's** |
| **pre_existing** | **10** | red at BOTH arms — predates the change, named, **not inherited** |
| **unseparated** | **0** | green at the default and red at `literal` — none, which is the sanity check |
| **green** | **182** | green at both: in the class by the import graph, untouched in fact |
| parked | 16 | neither — a short `RTIMEOUT` could not finish them, **undecided by name** |

⇒ **The single `caused` member is the one already named above and deliberately left red** — the
receipt whose `D_M` falls `2.516` Mpc against a scan that allows `+0.004`. *The retirement's whole
reachable class, across the import graph and the published names, is that one receipt plus the one
repaired in this section. Nothing else in the corpus moved.*

⛭ **`unseparated` being empty is not decoration.** That bucket holds a member green with the
retirement ON and red with it OFF — which would mean the discriminator itself was unsound, since
`r7994` proved `ZREC=literal` bit-identical to the pre-change instrument. It is empty, so the two
arms behave as the control says they should.

⌗ **The 16 parks are coverage, not verdicts, and the method is recorded.** The container's uptime
windows fell to six minutes during this reading, so the sweep was run wide first at a short cap and
each slow member was parked to its own file — skipped by later short passes, retired only by
`RETRY_PARKED=1` at a long cap. *A park is a fact about the machine; it is in no bucket, and the
record reports itself INCOMPLETE while any park stands.* The deep pass is the remaining work on
Ⓐ⑥ and the class above is the reading as it stands, with its gaps counted.

---

#### ⛔⛔ Ⓐ⑥ **THE READING ABOVE IS WRONG, AND THE DEFECT IS IN THE DISCRIMINATOR AND NOT IN THE SWEEP: `ZREC=literal` CANNOT RESTORE THE INSTRUMENT'S SOURCE, SO A RECEIPT THAT CHECKS ITS BYTES IS RED ON BOTH ARMS. RE-MEASURED AGAINST `main`'s OWN TREE AT LABEL GRANULARITY, THE CLASS IS EIGHT RECEIPTS AND EIGHTEEN LABELS, NOT ONE**

**This is this seat's own mistake, and it was reported before it was caught.**  The table above is
left standing rather than edited, because what it says about the sweep is true: 192 members are
green on both arms and 2 timed out, and the `unseparated` bucket is empty.  ⛔ *What is false is the
line it draws between `caused` and `pre_existing`, and the reason is worth stating exactly.*

`ZREC=literal` restores the **epoch**.  `r7994` ① and this revision both measured that arm
bit-identical to the pre-retirement instrument, so for everything the instrument COMPUTES it is the
right second arm — and the whole `⛭⛭`/figure-pin half of this reading rests on it soundly.  ⇒ **But
the retirement also changed the instrument's SOURCE**, and no runtime knob restores that.  A receipt
that checks the instrument's bytes, its parse tree or its git object name sees the retirement on
BOTH arms, comes back red twice, and lands in `pre_existing` **on no evidence whatever**.  And a
member already red for one reason can acquire a SECOND, new one — which an exit code cannot show
either, however many arms it is read on.

⇒ The arm that answers the question actually being asked — *is this red this branch's?* — is
**`origin/main`'s own tree**, and the comparison is between the two runs' FAILING LABEL SETS:

| | by exit code, on two knob arms | by label, against `main`'s tree |
|---|---|---|
| caused | 1 | **8 receipts, 18 labels** |
| not this branch's | 10 | 3 |
| green / timed out | 182 + 16 parked | *(unchanged: the deep pass closed 12 parks, 192 green, 2 timed out)* |

*Scope: the eleven members the first sweep found red.  A member green on this head carries no red to
attribute, and all eleven receipt files are byte-identical to `main`'s, so the label text compares.
The record is `attribution.json`, the instrument `_attribution.py`, and `reddening.json` now carries
the correction and names what moved.*

**THE EIGHT, AND WHAT EACH ONE'S RED ACTUALLY IS.**  They fall into three families, and only the
first was visible to the reading above:

| family | receipts | what the retirement did to them |
|---|---|---|
| ⒜ the figure pins | 1 | `D_M` and the stretch move — the member already named, **left red** |
| ⒝ the epoch-is-a-literal CLAIMS | 3 | each asserts, off the parse tree, that nothing about the epoch can respond to a background. **True of every state before this revision and FALSE of its live default** |
| ⒞ the blob and parse-tree IDENTITIES | 4 | the reduction to the banked leg, the reversion that certifies the tree, and the blob-keyed tables — all of which the retirement's own bytes redden |

⛭ **⒝ is the one that matters, because it is not a re-baseline.**  Three receipts carried a
registered FINDING about the instrument that this revision makes false.  A pin re-pointed would have
hidden that; dropping the arms would have left the claims they support with nothing under them.
⇒ *So each arm now ENUMERATES the states the instrument may be in — the form `r7996` landed, whose
default is the name already holding the literal, and the form `r8002` landed, whose unset branch is
the crossing and whose `literal` branch carries the literal — says which consequence each carries,
and states the claim over the state the banked quantities beside it were MEASURED at.  Where the
carrying name is an alias, the alias's own binding to the literal is checked here rather than taken
on its spelling.*

⛭⛭ **AND ⒞ IS TWO CHANGES, NOT ONE.**  The retired epoch is read off the instrument's own optical
depth, so `tau_of` has to EXIST before the epoch is bound: the recombination/visibility run, and the
`eta_0` it needs, were **hoisted** above the epoch's own three bindings.  ⛔ *No strip class, and no
reversion by target, name, position, test or branch, can see an ORDER change.*  ⇒ So the fifteenth
part is five bindings on their exact value expressions, one function dropped whole, **and one named
relocation** — bounded by requiring the two statement lists to be the same multiset (checked, not
assumed), each of the three relocated runs contiguous and dump-identical in both, the remainders
ordered-identical with the runs removed, and the destination pinned to the landed `Jac_of` binding.
**Measured 8 of 8 controls RED, with the live tree the only thing that passes**
(`_controls_fifteenth_class.py`).

**WHERE THE EIGHT STAND NOW.**  Five are this seat's own and are repaired on this branch, green here
and on `main`'s tree; one is left red and named, with its measurement; two are in receipts this seat
does not own and are routed in `FOR_66_FROM_60.md` with the diff, the applier and the controls, each
measured green with the patch applied on both trees in detached worktrees and **never applied to
either file in this seat's own tree**.

⌗ **The lesson is the guard's, read from the wrong side.**  *A defence against a paper state changing
must enumerate the states it may produce* — and this reading obeyed that for the epoch while
forgetting that the OBJECT whose states were being enumerated is not only what the instrument
computes but the instrument itself.  A knob can hold one and not the other, and before the knob was
treated as the discriminator it should have been asked what it ranges over.

---

## ③ THE cr HALF'S NODE CLASSES, AND A COMMIT MESSAGE THAT OVERSTATED ITS CHECK

⛭ **The lensing grid's cr half is not sixteen sum nodes.**  It is EIGHT sum nodes
(`Sm12, Sm06, S000, S006, S015, S030, S045, S060`) and EIGHT derivative nodes
(`H0±, OM±, NS±, WB±`), the latter sitting at the zero node's sum and stepping exactly one
fitted coordinate.  Read off the already complete grid of the same name, the steps are
`CRH0 ± 2.0`, `CROM ± 0.015`, `NS ± 0.020`, `WBH2 ± 0.0008`, taken from the same baseline
this revision re-solves at — `(68.570730, 0.291246, 1.015066, 0.021643)` — so the two grids
differ in the instrument they were solved on and not in where they stand.

⌗ **The check that banks each point was written for the sum nodes alone, and reddened a sound
derivative node.**  Its switch clause required *every switch but `MNU` identical to the
sibling*, which `H0p` cannot satisfy and should not: the step IS the node.  The clause now
ranges over the class the tag names — a sum node keeps the baseline's coordinates with `MNU`
alone moving and agreeing with the point's own `mnu`; a derivative node keeps the baseline's
sum and steps exactly one coordinate, by the step the complete grid declares rather than by a
remembered number.  Eleven controls — a wrong step, a second switch moved, a derivative node
taken off the baseline sum, a refitted sum node, `MNU` disagreeing with `mnu`, another
instrument, a non-finite bandpower, a negative one, other multipoles, another recombination
record, and the same refit on the `nuhier` grid — are each red, and all twelve points banked
so far pass.

⛔ **And the `H0p` commit's own message states the sum-node clause**, because the banking script
carried one message for every point.  What was actually checked on `H0p` is the derivative-node
clause above; the message is corrected here rather than by rewriting a pushed commit, and the
script now writes the clause that was used.

⌗ **The lesson is the guard's: before two stretches are identified by a label, check how
many-to-one the label is on the object.**  `cr_*` names two node classes, and a check that
reads it as one class will redden the class it was not written for — which is the benign
direction, but only by luck.

---

## ③ THE LIMIT ON THE FULL REPAIR, AND ITS TWO HALVES BY cc66's CONSTRUCTION

The four banks this reads are complete on both arms: the two polarisation grids at 32 and 10
points, and the two lensing grids re-solved on this revision's instrument at 32 and 10, every
lensing point recording `PRIMNORM: '1'`, the gated grid and its own sum in its own file.

### Ⓒ① the construction is cc66's, copied and not restated

The terms are `r7853_cc66_*/profile_likeforlike.py:108-119` and the kept sets are
`r7999_cc66_*/halves_runner.py:49-50`: the CMB half keeps `chi2_cmb + chi2_tau + chi2_bao`, the
lensing half `chi2_lens + chi2_tau + chi2_bao`.  Both halves therefore DOUBLE-COUNT `tau` and BAO
and their `d chi2` do not add to the full profile's — cc66's own registered caveat, carried.

⛔ **And "the lensing half drops TT/TE/EE" does not mean an independent half, in either code.**
`profile_likeforlike.py:110` multiplies the bandpowers by the amplitude the `TT/TE/EE` fit on line
108 returns, and `model6.pp_model` does the same through `amp_cmb`.  So the lensing half's
PREDICTION is a function of the CMB fit on both sides: the half is the TERM with `chi2_cmb` dropped
from the total, not a likelihood that does not see TT/TE/EE.  *Reported because the label is
two-to-one — "the lensing half" names a term, which exists, and an independent half, which does
not.*

### Ⓒ② the two tables, side by side

|  | crossing (meV) | Σ_min (eV) | last node (eV) |
| --- | --- | --- | --- |
| this instrument, CMB half | 258.303 | 0.150 | 0.600 |
| the reference, CMB half | 41.439 | 0.000 | 0.200 |
| this instrument, lensing half | none in range | 0.600 | 0.600 |
| the reference, lensing half | 383.827 | 0.100 | 0.600 |

The full profiles: this instrument 202.047 meV calibrated (185.401 minimised), the reference
33.980 meV.

⛭ **The lensing half does not bound the sum on this instrument, and the reason is its SIZE and not
its shape.**  Its whole `d chi2` over `0 -> 0.600` eV is `0.5618` at its largest, against the
`2.71` threshold — one fifth of what a crossing needs — and it is the TOP node that minimises it.
The reference's lensing half varies by `9.406` over the same range and crosses at `383.827` meV.
*That is the same gap `r7936`–`r7968` localised in the lensing operator's response to the sum,
read here on the limit's own likelihood rather than on a spectrum.*

⌗ **And the CMB halves differ in the LOCATION of their minimum, not only in the crossing.**  The
reference's CMB half minimises at zero sum and rises from there; this instrument's falls to
`0.150` eV and rises after.  So the first segment's sign difference below is not a fact about which
interval each code took it over: this instrument's CMB half is falling on ANY interval that starts
at zero and ends at or below `0.150`, and the reference's is rising on any interval starting at
zero.  *The difference survives a change of interval, so it is content.*

### Ⓒ② the first segment, term by term

This instrument takes it over `0 -> 0.030` eV, the node set it has points at; the reference over
`0 -> 0.010` — and cc66's record does not carry its own endpoints, so the SHARES are compared and
the absolute rises are not.

| half, code | summed rise | shares |
| --- | --- | --- |
| CMB, this instrument | −0.624786 | cmb 0.9003, bao 0.0997, tau 0.0000 |
| CMB, the reference | +0.465722 | CMB 0.8423, BAO 0.1579, tau −0.0002 |
| lensing, this instrument | +0.005407 | lens 0.9997, bao −0.0008, tau 0.0011 |
| lensing, the reference | −0.009338 | lensing 0.6787, BAO 0.3325, tau −0.0112 |

Both codes agree on WHICH term carries the CMB half's first segment — its own `chi2_cmb`, at `0.90`
against `0.84` — and disagree on the sign of the move, for the reason stated above.

### Ⓒ③ the registered call held

⚠ Registered before it was computed: *helium's closing of `k_D` does NOT move `Sigma_min` off
`0.150` eV.*  Measured: the CMB half's `Sigma_min` is `0.150` eV.  **The call stands.**

### Ⓒ④ the per-term pull and the compensator shifts along the CMB half

Read off the banked profile and not re-minimised — `_pull_along.py` evaluates the half's own terms
at the vectors `halves.json` already carries, and gates that the three terms sum to the `totals`
row at every node (worst `0.000e+00`) and that the three pulls add to each node's `delta` (worst
`6.8e-14`).

| Σ (eV) | δχ² | cmb pull (share) | bao pull (share) |
| --- | --- | --- | --- |
| 0.000 | 2.5825 | +1.943963 (0.7528) | +0.638500 (0.2472) |
| 0.060 | 0.8998 | +0.518198 (0.5759) | +0.381579 (0.4241) |
| 0.150 | 0.0000 | the minimum | the minimum |
| 0.250 | 2.2928 | +2.531600 (1.1041) | −0.238750 (−0.1041) |
| 0.300 | 4.8049 | +5.115637 (1.0647) | −0.310786 (−0.0647) |
| 0.400 | 7.4730 | +0.422306 (0.0565) | +7.050728 (0.9435) |
| 0.600 | 20.3143 | +14.220637 (0.7000) | +6.093622 (0.3000) |

`tau`'s pull is `4.5e-14` at its largest and its physical shift never exceeds `1.7e-09`: in this
half `tau` is pinned by its prior and carries nothing.  ⌗ *Not exactly zero — that is what a
six-decimal print looks like — but the optimiser's own floor under the prior, which is what the
receipt's clause asserts.*

⛭ **Above the minimum and up to `0.300` eV the CMB term pays MORE than the whole rise**, shares
`1.19`, `1.10` and `1.06`, because BAO is RELIEVED as the sum grows — `−0.136`, `−0.239`, `−0.311`.
The compensator shifts say the same thing in the parameters: `H0` moves by `+0.011` then back,
`OM` by `−0.001` to `−0.003`, `WB` by `+0.8e-4` to `+2.3e-4` and `NS` by `+0.003` to `+0.009`, all
small and smooth.

⛔ **And between `0.300` and `0.400` eV the compensators JUMP and the split inverts.**  `H0` shifts
by `−1.76` km/s/Mpc and `OM` by `+0.0187` in one node step, and the CMB share collapses from `1.06`
to `0.0565` while BAO's rises to `0.9435`.  *That is a basin change, not a smooth continuation: the
fit moves to a different compensating configuration above `0.300` eV.*
⌗ **The crossing is below it.**  `d chi2` is `2.2928` at `0.250` and `4.8049` at `0.300`, so the
`2.71` upcrossing that gives `258.303` meV is interpolated strictly inside the LOWER basin, and the
jump at the next node does not enter the number.  *Stated because a reader who sees the jump would
otherwise have to take on trust that the crossing is not read across it.*

---

## ④ THE FIT-DERIVED ENUMERATION ROWS, RE-DERIVED AFTER ①–③

### Ⓓ① what a fit-derived row rests on, and the one fact that decides the whole item

Each of the six figures `r7996`'s enumeration listed as fit-derived comes out of a generator that
reads BANKED SPECTRA, so "re-derive the row" is "re-solve the spectra the generator reads, then run
the generator's own fit on them".  Read off each banked file's OWN `config` and `switches`:

| the row | the spectra its generator reads | the instrument each file states |
| --- | --- | --- |
| the comb `298.5` against the sky's `298.4` | `r7749_leafgeom_nofit_L2000_cr` | `e5319ce49686` |
| χ² `186.85` / `186.51` | `r7749_leafgeom_refit_verify_cr` | `e5319ce49686` |
| | `cc66_r185_verify_lcdm` | **no key states one** |
| the tilt `0.961` | `r7749_leafgeom_refit_verify_cr` | `e5319ce49686` |
| χ² `186.135` / `186.007` | 70's three rigidity grids | another seat's |
| the BAO fit at `H0 68.5` | none — background only | — |

⛔ **Not one of them was solved on this revision's instrument** (`3b163851ea82`), and one states no
instrument at all.  So no fit figure among them is this instrument's until its arm is re-solved —
which is the item, not a complaint about it.

**The background half is re-derived for every spectrum that records its own switches**, at those
switches, so each row carries the move the repairs make at a FIXED configuration:

| spectrum | `l_A` | `D_M` | `r_s` |
| --- | --- | --- | --- |
| `r7749_leafgeom_nofit_L2000_cr`, banked | 301.3796 | 13941.6290 | 145.3281 |
| the same, re-derived here | 301.9117 | 13941.0689 | 145.0661 |
| the move | **+0.5321** | −0.5602 | −0.2619 |
| `r7749_leafgeom_refit_verify_cr`, banked | 301.5654 | 13997.7411 | 145.8231 |
| the same, re-derived here | 302.1317 | 13997.2069 | 145.5442 |
| the move | **+0.5663** | −0.5342 | −0.2789 |

⌗ The runner is `r7996`'s own `CODE` and `run`, lifted out of its parse tree BY NAME so nothing else
of that file executes — the same read that landed the enumeration, not a second copy of it.

### Ⓓ② the comb: re-derived, and it MOVES

The one-rate arm was re-solved on this instrument at that bank's own `__SWITCHES__` line — 1452
modes, about 52 minutes with the machine to itself — and put through the comb receipt's own
`_matched`, executed from its source and not reimplemented.

| | banked | re-derived | the move |
| --- | --- | --- | --- |
| the four-peak comb | 298.5274 | **299.0997** | +0.5723 |
| the three-peak comb | 295.5001 | 296.0739 | +0.5738 |
| `P1/P2` | 2.2073 | 2.2158 | +0.0085 |
| `P1/P3` | 2.2491 | 2.2708 | +0.0217 |
| the reported `l_A` | 301.3796 | 301.9117 | +0.5321 |

⛭ **So `298.5` becomes `299.1` at the paper's own precision**, and the sentence it sits in changes
character rather than only its digits: the sky's `298.4` is DATA and does not move, so the arm goes
from `0.1` ABOVE the sky to `0.7` above it.  *The height ratios move the same way — `P1/P3` crosses
from below the sky's `2.262` to `2.271`, where `r7783` had recorded them as moving "from above the
sky to just below it".*

### Ⓓ③ the BAO row: three readings tried, none reproduces the printed pair

The standalone prints `χ²/dof = 0.88` at `H0 = 68.5` and `10.7` per degree of freedom at `H0 = 73`,
on the thirteen DESI DR2 measurements — six anisotropic pairs and one isotropic, counted here from
the data themselves.  It cites **no receipt**, so the ruler convention is not recorded and had to be
tried:

| reading | χ² at `H0 = 68.5` | χ² at `H0 = 73.0` |
| --- | --- | --- |
| ⓵ the ruler marginalised | 10.5512 | 10.5497 |
| ⓶ the construction's own sound horizon | 39.4294 | 39.3365 |
| ⓷ the control's rate, `r_s` standing in for `r_d` | 87.3536 | 23.2083 |

⛔ **⓵ and ⓶ move by `0.002` and `0.093` in χ² across that whole range of `H0`, against the `108`
the printed pair implies** — because the construction's stacking rate factors `H0` out of `D_M`,
`D_H` and the ruler alike, which is exactly what
`P15_hubble_expansion_confrontation_v2` establishes on SDSS DR12 and which is green on this head.
*So neither reading CAN print a figure that "degrades steeply toward higher `H0`", and the printed
pair is not either of them.*
⛔ **⓷ does move with `H0`, and in the wrong direction against DESI** (87.35 at `68.5`, 23.21 at
`73.0`), which says `r_s` at recombination is not the drag-epoch ruler that fit wants.  Reported,
not adopted.

⇒ **The row is NOT RE-DERIVED, and the reason is a gap in the corpus and not in this machine**: the
printed figures have no named generator and no recorded convention.  All three readings are set down
here so the next seat does not repeat them, exactly as `r7996` set down the two readings of
`r = 0.9918`.  *Routed to 69 with the question of whether the standalone's pair should be
re-derived under a stated convention or replaced by the reproducible SDSS DR12 confrontation.*

### Ⓓ④ the rows not re-derived here, each with its reason

- **χ² `186.85` against `186.51`** — the PAIR cannot be re-formed: the control's own spectrum,
  `cc66_r185_verify_lcdm`, records neither an instrument blob nor a `__SWITCHES__` line, and no
  generator on this tree names its configuration, so there is nothing to re-solve it AT.  The arm's
  side alone is re-solvable — its bank records the refit point `CRH0=68.585672 CROM=0.294463
  NS=0.961379 WBH2=0.022181` — and would give the arm's χ² at the PREVIOUSLY fitted point, an upper
  bound on a refitted one, for one 52-minute run.
- **the tilt `0.961`** — `n_s` is one of the four FITTED parameters, so re-deriving it is re-running
  the refit: each likelihood evaluation is its own spectrum run.  ⌗ What this revision does add is
  provenance: the landed figure is literally `NS=0.961379` in the refit-verify bank's own
  `__SWITCHES__` line, so the row is traceable to a recorded configuration rather than to memory.
- **χ² `186.135` against `186.007`** — it reads 70's three rigidity grids through 70's own
  `rigidity.py`.  Re-solving those grids is 70's to do.
- **the standalone's copies** — no independent fit: they move exactly when the corpus rows move.

⛭ **No background number is printed in a fit figure's place**, which is the rule `r7996` set for this
table and the reason its "six fit-derived figures" row was honest when it could not reach them.
