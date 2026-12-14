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

~~The limit of record on nuhier (69's ruling 3)~~ — **read, in section ② below.** What is still
carried: the one enumeration (`r7982` onward, standalones and the two `ORPHYS='0'` pins included),
the integrand comparison, and the `cr` arm's pin re-fit.

---

## ② THE LIMIT OF RECORD ON `nuhier` — THREE LEGS, AND THE MINIMUM WALKS

`69`'s ruling 3. **The limit of record is `213.48083061` meV, and it moved OUTWARD by more than its
own Fisher width because `Σ_min` itself walked from `0.060` to `0.150` eV.**

**Nothing in the read is retyped.** Each leg is `r7884`'s own `limits_nuhier.main()` with its four
bank directories re-pointed — the assembly, the five plumbing gates, the refusal that stands ahead
of any number, both envelope reads, the registered fork and the record are that file's. Each width
is `r7972`'s own `fisher_live.py` with its assembly re-pointed. The decomposition is `r7972`'s
arithmetic, and its identity is checked against `r7972`'s own record before it is used.

| | control | lensonly | repaired |
|---|---|---|---|
| calibrated crossing [meV] | `142.41785401` | `133.46655052` | `213.48083061` |
| `Σ_min` [eV] | `0.060` | `0.060` | `0.150` |
| minimised crossing [meV] | `123.72486139` | `115.18519921` | `202.15325473` |
| `Σ_min` [eV] | `0.030` | `0.030` | `0.100` |
| Fisher `σ`, halved [eV] | `0.051330540817` | `0.051656536058` | `0.016923399063` |
| gap to the reference's `33.98026` | `108.43759795` | `99.48629445` | `179.50057454` |
| LOCATION | `60.0` | `60.0` | `150.0` |
| BOUNDARY | `41.24678846` | `41.24678846` | `41.24678846` |
| WIDTH | `9.20418171` | `9.74039617` | `-47.39053020` |
| NONLINEARITY | `-2.01337223` | `-11.50089018` | `35.64431628` |
| closes to | `0` | `0` | `0` |

**THE THIRD LEG IS WHY THE MOVE SPLITS.** `lensonly` holds the CONTROL's CMB pair with the REPAIRED
lensing pair, so `repaired − lensonly` is the CMB half and `lensonly − control` the lensing half,
and the two add to the whole move exactly:

    the whole move    +71.06297660 meV
    the CMB half      +80.01428009 meV
    the lensing half   -8.95130349 meV   — 12.60 per cent of the total

⛭ **AND THE LENSING HALF WAS MEASURED BEFORE IT WAS TRUSTED.** One lensing point solved twice on
one tree, the nine switches on and then off, moved its bandpowers by `3.0937e-04` relative, against
`8.3401e-03` for the whole drift since the landed bank. That is what decided to re-solve the lensing
grids rather than carry them, and what put a third leg in the read.

### THE REGISTERED CALLS, AS THEY FELL

- **`Ⓓ①` HELD, and it was the STRONG call.** Location moves: `Σ_min` walks `0.060 → 0.150` eV,
  `+90.0` meV of location, registered and pushed before the number existed. The negative was stated
  as location holding at `0.060` to within `0.002`.
- **`Ⓓ②` IS REFUTED, and so is the reasoning under it.** The crossing moves `+71.06298` meV against
  the control's own width of `51.33054` — `1.3844` of one. `Ⓓ②` argued that sub-per-cent repairs on
  the RULERS cannot shift a limit whose width the DATA sets. **The move does not come through the
  rulers at all**: it is the minimum relocating. Restated as `Ⓓ②ᵃ`, which passes.
- **`Ⓓ③`** holds: both treatments are named beside every figure and neither is quoted alone, and the
  minimised column is an envelope crossing and never a limit.
- **`Ⓓ④` IS REFUTED AS REGISTERED, and that is a fact about the object.** It asked for the chains'
  Gelman–Rubin direction and effective sample size. **There are no chains**: this limit is a profile
  over a closed envelope, fitted node by node under cross-seeding until no node improves. Restated on
  the statistic the object HAS — every leg and column reached its fixed point inside the six passes
  allowed (calibrated `2`, `2`, `5`) and no profile dips anywhere above its minimum.
- **`Ⓓ⑤`** holds: `93.14` eV per `ω_ν h²` here against the reference's own `92.98510750`, so each
  crossing is `0.16630` per cent high on the reference's axis — `0.35502` meV on the repaired one.
  ⚠ *The sentence first written here called the axis "the LARGER correction of the two". On the
  control leg alone that would have been true; against a `71` meV move it is wrong by a factor of
  `200`. The gate now DERIVES which is larger instead of asserting it.*

### WHAT `r7972`'s OWN WIDTH GATES SAY, REPORTED RATHER THAN REPAIRED AWAY

On the repaired assembly, `r7972`'s `Ⓗ⓵` and `Ⓗ⓶` FAIL. They compare the halved width against
`r7966`'s profile curvature and `r7967`'s `144.05` meV crossing — figures of the bank `r7972` read.
On an assembly whose minimum has walked and whose crossing is `213.48` meV those comparisons are
against the wrong row, and making them pass would mean re-pinning them to the data they exist to
test. The copy control and the PLATEAU gate pass on all three legs, so the width itself is sound.
⇒ *What they expose is real: the repaired width is `3.03×` NARROWER while the crossing moved
OUTWARD, so that profile is far from the Gaussian its own curvature would draw — which is what
`NONLINEARITY` carries, and it goes `-2.01 → +35.64` meV.*

### THE FOUR BANKS, AND WHAT THEY COST

All four are this revision's own re-solve, each committed WHOLE with its hashes, each pure on one
instrument blob `a20fb12138e78f155a08dec2383721342b7bd341` and one solver blob
`bc88c41dc16bd93ba1d551d7df1598c46417eb64`. Together they are the **first single-instrument
assembly this line has read a limit on**; `r7884`'s spans two (22 points at `0421f687…`, 10 at
`661b45d3…`).

    pol_grid_bvel1_nuhier_r7996                            10 points, about 2.8 h
    pol_grid_bvel1_nufd_only_r7996                         32 points, about 5.6 h
    phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r7996       10 points, about 1.5 h
    phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r7996    32 points, about 1.1 h

⚠ **THE SIZING WAS WRONG FOUR TIMES AND EVERY FIGURE IS KEPT.** Five hours first, by counting only
two of the four banks; then eight to twelve; then thirteen; then, after the lensing grids looked
slow, "about seventeen" with the slowness blamed on expensive high-sum points — **which was the
wrong diagnosis.** The cause was THREAD OVERSUBSCRIPTION: the generators do not pin BLAS threads, so
four points each spawned four threads on four cores, the load average sat at exactly `16.00`, and
each process burned `80` minutes of CPU on work a single-threaded probe had done in about `30`. The
first lensing attempt was stopped after `90` minutes with NO point landed. With the four thread
variables set, the first batch of four landed in `36` minutes. ⇒ The wall-clock figures above
include that overhead on the two CMB grids, which ran unpinned, and are reported as wall clock and
not as the cost of the work. A container restart also killed two points mid-solve, and the base
lensing grid turned out to be `32` points rather than the `16` I had told myself — but `22` of them
sit at `MNU = 0`, where there is no hierarchy to solve, so it finished in about an hour against the
five to six the batch count implied. **The fourth correction is downward.**

### WHAT THE LEGS NEEDED BEFORE THEY WOULD RUN AT ALL

`units.resolve` refused them: a grid whose files RECORD `PRIMNORM = 1` is ABSOLUTE, and an absolute
grid needs the amplitude and pivot to divide out, which no banked file records at any date. ⌗ *Note
the direction — the new banks were refused BECAUSE they declare more than their predecessors; the
old lensing bank records no `PRIMNORM` at all and sails through on its adjudicated row.* So
`PHIPHI_UNITS.tsv` gained two rows, each citing the generator it came from and neither arguing from
anything a bandpower prints. **And `Ⓤ⓹` was found ALREADY RED on the tree**, before this revision
touched anything: it read "the nuhier bank resolves from ITS OWN FILES and the others from the
adjudication", which `r7940`'s `off030` bank made false the moment it landed. It now asserts the
property the resolver reasons from — files that record the switch resolve from the file, files that
do not are resolved from the table — with a control that both kinds exist.

### ⛔ STILL CONDITIONAL

`r7879` requires the validation on BOTH fitters and `r7882` is one of them. Until `cc66`'s second
fit returns, nothing in this section is settled. The module says so in every run, and this
RESULT repeats it rather than letting the table stand alone.
