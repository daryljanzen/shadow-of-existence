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
