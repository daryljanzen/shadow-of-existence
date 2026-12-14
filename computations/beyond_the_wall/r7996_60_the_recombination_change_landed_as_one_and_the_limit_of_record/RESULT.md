# r7996 (60) — THE RECOMBINATION CHANGE IS IN THE INSTRUMENT, AND IT TURNS AN ACCIDENT INTO A RESIDUAL

**The module's own `tau = 1` now lands `-0.003653` in `z` from the reference's own crossing — the
worker's `-0.003878` reproduced to `2.3e-04`. And the change shows that the damping scale's apparent
agreement was a coincidence: `k_D` read at the reference's epoch agreed to `-0.00012` per cent while
the same quantity at this side's own crossing was `+0.4625` per cent out. With the history repaired
the two readings agree with each other to `0.0015` per cent and both sit at `-0.1566`: an
epoch-independent residual where there had been two numbers.**

Registered alone at `PREDICTION.md` before the first number. Fourteen arm-checks on item ①, 0 failed,
two refuted and restated; a new gate at seven arms, 0 failed.

---

## ⓪ THE DISCREPANCY THE REGISTRATION NAMED FIRST

`r7995`'s ruling 1 lists five parts plus ruling 2's mass ratio. The `-0.003878` was measured on
EIGHT flags in `r7990`'s worker, and **"helium evolved, not Saha" is not among them** — the worker
never evolved helium. Three of the eight (the Saha start, the electron density, the matter
temperature) are not in ruling 1 at all. So the module change is **nine** parts, the figure belongs
to **eight**, and the ninth is measured on top rather than folded in. That was written down in
`PREDICTION.md` before anything was run.

## ① THE NINE PARTS, EACH A SWITCH WITH ITS OFF END

In `storyboard_receipts/RD_diffusion_direct.py`, which is where the instrument's ionisation history
is solved:

| switch | what it carries | worth, alone, in `z` |
|---|---|---|
| `RECLEV` | the two hydrogen levels as RECFAST's measured wavenumbers | `-0.506769` |
| `RECGAUSS` | fudge `1.125` and the double Gaussian on the escape rate `K` | `-0.360987` |
| `RECALPHA` | the Pequignot fit RECFAST encodes, wired right | `-0.289131` |
| `RECTM` | the matter temperature evolved | `+0.046861` |
| `RECMH` | RECFAST's hydrogen mass | `-0.002278` |
| `HEMASS` | `m_He4/m_H` in `f_He`, against the flat `4` | `+0.000023` |
| `RECNE` | helium's electrons in the recombination term | `+1.28e-09` |
| `RECSTART` | the Saha start with helium's electrons | `-1.77e-09` |
| `HEEVOLVE` | helium evolved rather than Saha | **not landed — see below** |

**With all nine OFF the instrument is the pre-change one bit for bit**, on both arms, over 29
full-precision fields each, measured against the module as `origin/main` carries it in a detached
worktree. ⛔ *The system's DIMENSION is part of that off end: `solve_ivp`'s error norm runs over
every component, so with the temperature off the solve is the one-dimensional system the file had,
not a two-dimensional one with a constant second component.*

The parts are **not additive**: they sum to `-1.112280` where the epoch moves `-1.104853`, a cross
term of `+0.007427` — so no figure in the table is a share of a total, and each is read with the
other seven standing.

⛔ *The two helium-electron parts are `+1.28e-09` and `-1.77e-09`, which is this solver's own
round-off floor and **not** an exact zero. An earlier wording of this record, and of the driver's
own arm, said "exactly zero"; it is corrected here and in the arm, because the claim being made is
not a cancellation but an inertness, and the two are different claims. What they are is **inert at
the epoch**, and that is a fact about where the epoch sits: helium is already neutral at `z = 1090`,
so neither its electrons in the recombination term nor its electrons in the Saha start can reach the
crossing.*

## WHAT THE MASS RATIO TURNED OUT TO BE — AND A CORRECTION OF THIS SEAT'S OWN READING

69's ruling 2 gives CAMB's `mass_ratio_He_H = 3.971425883512839`, measured off CAMB's own fully
ionised `x_e`. **The solver forms it from atomic masses and lands on it**: the helium-4 ATOM mass
`6.6464731e-27` kg over RECFAST's hydrogen mass `1.673575e-27` kg is `3.971422314506`, which is
`-9.0e-07` relative from CAMB's, and `f_He` then lands on 69's measured `0.08196825` to `+6.4e-06`.
So the ratio is not a read datum: it follows from the two masses, and the hydrogen mass is the one
`RECMH` already carries.

⇒ **`r7994`'s Ⓜ③ᵣ was too cautious.** It said the `+0.718168` per cent in `f_He` was "neither CAMB's
ratio nor a flat 4" because `4/3.9715` is `+0.717613` per cent and the two differ at the fourth
digit. The switch alone moves `f_He` by `+0.719583` per cent; the whole of it IS the mass ratio, and
the sliver was the `Y_P` difference between the two sides. Corrected here, in the open.

## THE LEVEL PAIR — WHAT IT ACTUALLY BUYS

Ⓐ③ᵇ as registered is **refuted**: the two measured wavenumbers ARE in the 3:4 ratio, to
`1.024264e-06`, because the reduced-mass correction cancels between them. What the measured pair
buys is the **absolute scale**: the ionisation level moves `-5.334654e-04` relative off the
Rydberg's `13.605693` eV, and that is the whole of the `-0.506769` it is worth. The receipt says so
rather than claiming a separation the numbers do not have.

## THE RULERS, AND WHY `r_s` DID NOT MOVE

Ⓐ② as registered is **refuted**: `r_s` is identical to the last bit across the change
(`145.11528857082595` both ways). It is integrated to the LITERAL epoch, so a repair to the history
cannot reach it. **That is Ⓒ's whole point**, and it is why the order asked for the literal's
retirement in the same breath.

| | at the literal `1089.9` | at the computed `1089.920045` |
|---|---|---|
| `r_s` | `145.11528857082595` | `145.11353185613766` |
| `l_A` | `302.12437338684776` | `302.128114613991` |
| `eta_rec` | `281.6322989343327` | `281.6284294237211` |

So the retirement is worth `-0.001211` per cent in `r_s`: the literal was calibrated well enough
that retiring it costs almost nothing, which is worth knowing before it is paid for.

**The literal is NOT retired in this revision, and the reason is structural rather than a matter of
taste.** The module forms `A_REC` and `RB_REC` at line 418, `eta_rec`, `D_M`, `R_S` and `L_A` above
line 1100, and solves the ionisation history the crossing comes from at line 1161 — seven hundred
lines BELOW the quantities that read the epoch. Retiring the literal means moving the history solve
above the background, which is a second change to a shared instrument and would merge its reddening
class with this revision's. That is the ground `r7993` ruled for landing one change at a time, and
`PREDICTION.md`'s S5 forbade a half-retirement in advance. What landed instead is the MEASUREMENT
instrument, in the shape every repair in this chain took before adoption: `ZREC` unset is the
literal bit for bit, and `ZREC=<the crossing>` reads the rulers there.

## ⛭⛭ THE FINDING: THE DAMPING SCALE'S AGREEMENT WAS AN ACCIDENT

| `k_D` against the reference's `0.13995210915690492` | before the change | after |
|---|---|---|
| read at the REFERENCE's own epoch | `-0.00012` per cent | `-0.15662` per cent |
| read at THIS SIDE's own crossing | `+0.46250` per cent | `-0.15816` per cent |

Before, one quantity had two readings 3800 times apart, because the epoch was `+1.10` too high and
`k_D` is steep in the epoch. The `-0.00012` was the reference's epoch applied to a history that was
wrong — two errors cancelling, which `r7984` and `r7986` both suspected without being able to show.
**After, the two readings agree with each other to `0.0015` per cent and both sit at `-0.1566`.**

⇒ So the change converts an accidental agreement into a stated, epoch-independent `0.157` per cent
residual in the damping scale. That residual is the next defect down, and it is now a number rather
than a coincidence.

## WHY THE NINTH PART IS NOT LANDED

Helium's whole contribution to the composition is worth `+0.0000232` in `z` at the epoch — three
orders under the margin — because the epoch sits where helium is already neutral. A `He I`
recombination chain would bring Hummer's `alpha_HeI`, its own escape rate and the triplet
correction, and **nothing the epoch can see would validate any of it**. So it is landed with its
switch default OFF and routed: cc66 is asked for CAMB's own banked `x_HeII(z)`, which is the only
thing on this tree that could check it.

## WHAT IS CARRIED

The limit of record on nuhier (69's ruling 3), the one enumeration (`r7982` onward, standalones and
the two `ORPHYS='0'` pins included), the integrand comparison, and the `cr` arm's pin re-fit.
