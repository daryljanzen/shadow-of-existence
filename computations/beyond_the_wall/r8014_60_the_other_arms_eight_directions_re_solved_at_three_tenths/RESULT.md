---
kind: RESULT
revision: r8014
node: 60
---
# r8014 (60) — THE OTHER ARM'S SIXTEEN DIRECTIONS AT `Σ = 0.30`, BANKED AND SELF-DESCRIBING

Order `r8013` (69) ①: *bank `cr`'s eight directions at `Σ = 0.30` on both grids — the arm of
record's switches, the same tags with `_S030`, polarisation three-wide and lensing one-wide —
committing each point with its wall time as it lands.*  Order `r8013` ②: ***nothing else.***

⛔ **NO LIMIT, CROSSING OR RESPONSE IS READ FROM THESE POINTS HERE.**  `cc66`'s `(63)` decides which
construction reads them.  The receipt's `Ⓗᵃ` asserts that nothing in this revision's directory names
a reading entry point.

## ① THE BANK

Sixteen points, eight per leg, all at `MNU = 0.30`, one direction at `±1` grid step per point and the
other three at zero, from `r7884`'s own `cr` centre `H0 = 68.570730`, `Ω_m = 0.291246`,
`ω_b = 0.021643`, `n_s = 1.015066` with steps `2.0`, `0.0150`, `0.0008`, `0.020`.

| direction | polarisation, three-wide | lensing, one-wide |
|---|---|---|
| `H0m` | `2210` s | `2233` s |
| `H0p` | `2231` s | `2462` s |
| `OMm` | `2108` s | `2438` s |
| `OMp` | `2234` s | `2319` s |
| `WBm` | `2115` s | `2321` s |
| `WBp` | `2095` s | `2352` s |
| `NSm` | `1619` s | `2410` s |
| `NSp` | `1625` s | `2343` s |

Every one recorded `rc=0`.  All sixteen were solved on one instrument blob.

## ② THE REGISTERED COST BAND IS FALSIFIED — ON THE SIDE THE REGISTRATION SAID WOULD SURPRISE

`Ⓐ①` put the cost within a factor of two of the `lcdm` measurement, about `4500` s a polarisation
point three-wide and `2450`–`2700` s a lensing point one-wide, and said in as many words that a
LONGER wall would not surprise and a shorter one would.

- **The lensing leg landed inside the band**: `2233`–`2462` s against `lcdm`'s `2443`–`2687` s.
- **The polarisation leg did not.**  It came in at `1619`–`2234` s — faster throughout, and the tilt
  pair at `1619`/`1625` s is `2.78`× faster than `4500` s, outside the stated factor of two.
- **The gain is the tilt direction's, not the leg's.**  The tilt pair is the fastest pair on
  polarisation and is NOT the fastest pair on lensing, where it sits at `2343`/`2410` s against
  `H0m`'s `2233` s.  So whatever makes `NSm`/`NSp` cheap is in the polarisation leg's own work and
  not a property of the arm or of the sum.

⌗ *Recorded as a falsification rather than smoothed over.  The registration's own reasoning was that
`cr` carries `ZSTART=3e7` against `lcdm`'s default and a discrete ladder, so it should cost MORE; it
costs less, and the band was wrong about the direction as well as the size.*

## ③ THE TWO LEGS ARE SELF-DESCRIBING IN DIFFERENT WAYS, AND ONE OF THEM IS WEAKER

`Ⓐ②` asked that every point's own record name the arm and the three switches, so a later reader does
not have to trust the registration.  All sixteen do: `ARM = cr`, `LEAFGEOM` and `LEAFSCALES` on,
`ZSTART = 3e7` — the three the `lcdm` arm does not carry and whose loss was the one named
silent-failure mode.  But the two legs differ in what else they record.

- **A lensing point records its own `CRH0/CROM/WBH2/NS`.**  Its direction is therefore READ off the
  point: each lands at exactly `±1` grid step on its own parameter and `0` on the other three.
- **A polarisation point records no such block.**  Its direction is carried by its file name.  It is
  not unchecked for that — the tilt pair records `n_s` at the centre `∓` one step with `r_s` and
  `D_M` IDENTICAL to each other to `1e-9`, and the other three pairs bracket exactly that same
  background, `815.1` (H0) `> 577.5` (OM) `> 0.440` (WB) in `D_M` about `14075.3891` — but that is an
  INFERENCE from the recorded background, not a reading of a recorded parameter.

⌗ *Reported as the weaker of the two.  If a later revision wants the polarisation leg to be as
self-describing as the lensing leg, the generator's `run_pol` would have to write the four stepped
values into the point's own config the way `run_pp` already does.  That is a change to a generator,
not to a bank, so it costs nothing to make and nothing is re-solved — but it is not ordered here.*

## ④ `Ⓐ③`: NO NEW FAILURE MODE

No point failed for a reason the `lcdm` eight did not meet.  The one mode the registration could not
rule out in advance — the `cr` arm's own discrete projection sampling, which the solver names in its
own log at every point — did not bite differently at `0.30` than at `0`: every one of the sixteen
returned `rc=0` first time, and none was re-solved.

## WHAT IS AND IS NOT CARRIED FORWARD

- The sixteen points are committed under `bank/pol_grid_bvel1_nuhier_crdirs_S030_r8014` and
  `bank/phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014`, each with its wall time in
  that directory's own `done.txt`, pushed as it landed so another seat could start on the
  polarisation eight before the lensing eight finished.
- ⛔ Nothing is read off them here.
