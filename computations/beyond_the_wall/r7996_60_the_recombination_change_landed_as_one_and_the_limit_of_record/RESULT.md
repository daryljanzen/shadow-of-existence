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

---

## ③ THE INTEGRAND COMPARISON, THE `cr` ARM'S PIN, AND THE ONE ENUMERATION

Registered ALONE at `c40266857` before a single number below was taken; items ① and ② were already
landed and pushed. **Seventeen calls, three held outright, four refuted and restated, one diagnostic
reported as a diagnostic.** No CAMB solve; every reference figure is read out of `cc66`'s banks.

### Ⓘ THE `k_D` REMAINDER IS THE OPACITY, AND THE OPACITY IS HELIUM

**Ⓘ⓪ HELD, and it is asserted before any number is compared.** The module's diffusion integrand,
read off the parse tree rather than retyped, is
`(_Rg**2/(1+_Rg) + _POLC)/(6.0*(1+_Rg)*np.maximum(_tp, 1e-30))` — Hu–Sugiyama term for term, with
`_POLC = 1.0666666666666667` exactly `16/15`. So the two sides are the same expression and the
numbers below are about the instrument and not about two formulas.

**The one-at-a-time swap, on one quadrature.** `k_D^-2 = ∫ f(R)/κ' dη` has three factors, and each
is exchanged for the reference's with the other two held:

| what is swapped for the reference's | `k_D^-2` moves | `k_D` moves |
|---|---|---|
| the OPACITY `κ'` | `-3.141178e-03` | **`+0.15706` per cent** |
| `R` | `+3.245292e-05` | `+0.00162` per cent |
| `H` | `+3.162108e-10` | `+0.0000000158` per cent |

⇒ **The gap of record is `-0.15662` per cent, and the opacity swap alone moves `k_D` by `+0.15706`
per cent — `100.3` per cent of it.** `R` and `H` are not assumed out, they are measured out.

⚠ **Disclosed so the table is read for what it is:** this file's trapezoid, run on `cc66`'s OWN
inputs, lands `+0.22172` per cent from `cc66`'s own `k_D^-2`. So the ABSOLUTE offsets against CAMB's
`kd` are this quadrature's and only the INTERNAL differences are the measurement — which is why the
table is a difference table and not a list of values.

**Partitioned by redshift, and the three are additive to `1e-09`:**

| window | `k_D^-2` share of the opacity swap | per cent of it |
|---|---|---|
| `1700 ≤ z < 5000` | `-2.782720e-03` | **`88.59`** |
| `z ≥ 5000` | `-3.419623e-04` | `10.89` |
| `z < 1700` | `-1.649580e-05` | `0.53` |

**Ⓘ⑤ — NOT REGISTERED, reported as the diagnostic Ⓘ③'s answer points at.** `κ' = x_e n_H a^-2 σ_T`,
so the next question is which factor, and `cc66`'s `r7987` bank holds CAMB's own `x_e(z)` from
`z = 3000` down:

| `z` | `x_e` here | CAMB's | apart | `κ'` apart |
|---|---|---|---|---|
| `1500` | `0.9551752536` | `0.9551773073` | `-2.15e-06` | `+2.6e-03` |
| `2000` | `0.9999983154` | `1.0372408820` | **`-3.59` per cent** | `-3.60` per cent |
| `2500` | `1.0442394326` | `1.0735984634` | `-2.73` per cent | `-2.75` per cent |
| `3000` | `1.0818797783` | `1.0818792547` | `+4.84e-07` | `-1.3e-04` |
| `6000` | `1.0819687740` | — | — | `-4.70` per cent |
| `10000` | `1.0819687740` | — | — | `-7.06` per cent |
| `20000` | `1.0819687740` | — | — | `-7.06` per cent |

⇒ **Two named pieces, and both are helium ABOVE the epoch:**
- **above `z ≈ 5000` the second electron is simply absent.** `xe_total` is `xH + f_He·x_HeII` and
  there is no `He III` term anywhere in the module, so `x_e` saturates at `1 + f_He = 1.081968774`
  where the reference carries `1 + 2 f_He = 1.163937548`. The ratio those two predict is `1.07576`
  against the measured opacity ratio `1.07599` — **the missing electron accounts for the whole
  high-`z` difference to `2.2e-04`.**
- **between `z ≈ 1700` and `3000` the `He II` Saha recombines too early**: at `z = 2000` this side
  has `x_e = 0.9999983` — helium entirely neutral — against the reference's `1.0372409`.

⇒ ⛭ **So the ninth part, evolved helium, which ① landed DEFAULT OFF because `the epoch` could not
see it (`+0.0000232` in `z`), is `88.59` per cent of the damping scale's remainder.** The reason it
was landed off was measured and correct about the epoch; the damping scale is a second observable
and it CAN see it. `HEEVOLVE=1` is byte-identical on every row above, which confirms ①'s own report
that the ninth part is a name with no chain behind it yet.

**Ⓘ① HELD on its clause and its named cause, and the FIGURE I registered was wrong by `1.71×`.**
`c_s` does not agree to `0.01` per cent and the cause is the rounded literal, as registered: the
module forms `R` with `31500/(T/2.7)^4 = 30337.57513792605` where `3/(4 ω_γ) = 30327.839906569996`
at the module's own `ω_γ = 2.4729753332598068e-05`. **Measured excess `+3.209998e-04`, not the
`5.5e-04` registered** — I divided `31500` by `1.03800` instead of `1.038316` and used a textbook
`ω_γ` instead of the module's own. `R` comes out high by `3.209976e-04` and `c_s` low by
`6.125754e-05` at the epoch, against `1.1e-04` registered. Reported as mine.

**And the counterfactual Ⓘ① asks for and does not take:** `rs_from(1e9)` with the coefficient formed
from the module's own photon density is `145.12216372521738` against the reference's converged
`145.12008981415832` — `+1.4291e-05`, from `-1.6487e-05`. ⇒ **The rounded `31500` is the whole
remaining `r_s` remainder**, and correcting it slightly overshoots. `RB_REC` is restored in a
`finally` and the restoration is asserted; nothing is repaired in this revision.

**Ⓘ② HELD by ten orders.** `H(z)` agrees with the reference pointwise to `9.825e-10` over the whole
overlap, against `0.005` per cent registered. The `H` swap's `3.2e-10` is the same statement reached
a second way.

**Ⓘ④ HELD.** On `cc66`'s CONVERGED grid the `r_s` comparison is `-1.6487e-05` from `1e9` and
`-3.3085e-05` at the module's default ceiling, so the remainder is not a truncation artefact of
either side.

### Ⓟ THE `cr` ARM'S PIN — THE ANSWER IS A DISJUNCTION ON THE INPUT, AND I REGISTERED THE WRONG LIMB

**Ⓟ⓪ REFUTED AS REGISTERED, twice, and restated twice.**
- `Ⓟ⓪ᵃ`: the ladder is monotone decreasing only on the solve's OWN domain. `rs_from(z)` integrates
  from `a(z)` UP to `a_rec`, so below the epoch the integral reverses sign and `ℓ_A(1000)` is
  `-5186.7`. On `z ≥ 1500`, which is the bracket's own lower end, it is monotone. Passes as restated.
- `Ⓟ⓪ᵇ`: saturation is slower than the `1e-03` registered — `1e8` to `1e9` moves `ℓ_A` by
  `5.06e-03`. Restated on what decides the question: that is `1.7e-03` per cent, and `1716` times
  smaller than the margin below. Passes as restated.

**Ⓟ① HELD.** The repairs move the asymptote UP, as registered and in `69`'s own direction for the
control: `292.3557034549 → 292.9056775232`, **`+0.5500`**, against `+0.3` registered. `D_M` is
unmoved to the last bit (`13004.555185538089` both ways); it is `r_s(∞)` that falls,
`139.7442038972 → 139.4818133249`.

**Ⓟ② REFUTED: I registered ⒝ and the answer is ⒜ at the arm's held inputs and ⒝ at its re-fit ones.**
The arm runs at the corpus's `H0 = 73`; `r6760+cc66.2` measured the LEAF ruler itself preferring
`68.6` from DESI BAO and `68.55` from the acoustic angle. Both states, measured:

| `CRH0` | asymptote `ℓ_A^∞` | reaches `301.6` |
|---|---|---|
| `73.00` — the arm's held value | `292.9056775232` | **yes** |
| `69.00` | `301.1345296236` | yes |
| `68.80` | `301.5741134665` | yes |
| `68.60` — DESI BAO | `302.0165634901` | **no** |
| `68.55` — the acoustic angle | `302.1276270134` | **no** |
| `68.5456` — the control's point | `302.1374092745` | **no** |
| `68.0372665002` — the shared point | `303.2770835759` | **no** |

- **At `H0 = 73` the pin HAS a determinate root**, and the module's own unforced solve returns it:
  **`z_onset = 65421.431055644876`**, at `ℓ_A = 301.59999999999997`. That onset is ABOVE the `60000`
  bracket `r6760+66.1` found truncating the answer, which is exactly why widening it mattered. The
  root sits `8.694` multipoles — `2.97` per cent — clear of the asymptote, **not within `0.076` per
  cent of it.**
- **At `H0 = 68.5456` there is NO root**: `brentq` fails on the whole `(1500, 5e6)` bracket and the
  smallest `ℓ_A` the arm reaches is **`302.1374092745`**, `0.178` per cent above the target, at
  `z_onset → ∞`.
- The threshold is solved, not interpolated: **`H0 = 68.788257`**. Above it the pin has a root;
  at or below it, none. **Both of the leaf ruler's own preferred values lie below it.**

⇒ **So `69`'s ruling-1 premise names the right phenomenon and attaches it to the wrong input state.**
Re-fit to what the leaf ruler itself prefers, the pin is not merely near an asymptote — **it is
unreachable**, and the arm as published reaches `301.6` only at an `H0` the same ruler rejects. On
the stacking ruler at `H0 = 73` the root is `z_onset = 6760.98115058716`, which is the record's
`6764` moved by the repairs.

**Ⓟ③ HELD, and "at which inputs" is answered by derivatives rather than by a grid re-fit.** At the
arm's own point, on the asymptote:

| | `dℓ_A^∞/dx` | one-sided pair agrees to | change alone that lifts the asymptote to `301.6` |
|---|---|---|---|
| `H0` | `-1.9317581552` | `2.21` per cent | `-4.5007` (`-6.17` per cent) |
| `Ω_m` | `-137.4257723991` | `1.63` per cent | `-0.0633` (`-20.63` per cent) |
| `ω_b h²` | `+1250.3482575238` | `0.19` per cent | `+0.0070` (`+31.04` per cent) |

All three are monotone over the range quoted, so the single-parameter form is available and the
negative that would have withdrawn it did not occur.

**Ⓟ④ REFUTED, and the refutation is an UPDATE rather than an error.** The control's `ℓ_A` at the
repaired defaults is **`301.9595952700`**, `+0.1381` from `69`'s `301.8215` — because `301.8215` was
quoted at `r7982`'s repair alone and `r7986`, `r7994` and `r7996` have landed since. `301.9596` is
the figure of record.

### Ⓔ THE ONE ENUMERATION — SIX ROWS MEASURED, SEVEN FIT-DERIVED, FOUR UNRESOLVED, AND S9 FIRES

Every row is OLD and NEW off ONE tree: the old figure is re-measured with
`DNEFF=0 ORPHYS=0 YHE=0.2454`, which earlier revisions gated as byte-identical to the pre-repair
instrument, rather than read out of a paper and trusted. **No paper is edited.**

| paper | line | what | quoted | this side, pre-repair | repaired |
|---|---|---|---|---|---|
| `CR_cosmology` | `1270` | the control's `ℓ_A` | `301.375` | `301.3748169557` | **`301.9595952700`** |
| `CR_cosmology` | `483` | `r_s`, this side against the reference | `144.0` / `144.4` | `144.5280762677` | `144.2430296915` |
| `CR_cosmology` | `693` | the same pair restated | `144.0` / `144.4` | `144.5280762677` | `144.2430296915` |
| `CR_cosmology` | `922` | `Y_P` as a literal | `0.2454` | `0.2454` | `0.2456699686` |
| `cosmology_prd` | `197` | `Y_P` as a literal, standalone | `0.2454` | `0.2454` | `0.2456699686` |
| `CR_cosmology` | `293` | `N_eff`, quoted as the reference's | `3.044` | `2.9996276551` | `3.044` |

- **Line `1270` is confirmed as this instrument's own**: `301.3748` rounds to the quoted `301.375`,
  and the sentence reads `ℓ_A moves from 302.943 to 301.400 against the control's 301.375`.
- **Line `293` does not move as a literal.** The paper quotes the reference's `3.044`; what moved is
  the instrument's agreement with it, from `2.9996276551`.
- ⛭ **Line `483` needs a rewrite and not only a figure.** It reads *the reference the instrument is
  validated against agrees on `r_s` to `0.28%` (`144.0` against `144.4`), which is a third of the
  signature's size, so the validation holds that size to within a third of itself*. At `cc66`'s
  shared point that comparison is now `145.1135318561` against `145.1200898142` — **`0.0045` per
  cent, `62` times closer** — so the hedge the sentence builds its inference on is no longer
  load-bearing in the direction it was written.

**Six figures are FIT-DERIVED and are not guessed at here**, each named with what re-deriving it
takes: the fitted comb (`298.5`/`298.4`, eight lines), `χ² 186.85/186.51` and `186.135/186.007`, the
tilt `0.961`, the BAO fit at `H0 68.5`, and the standalone's copies of those.

⛭ **AND THE SEVENTH CAME BACK — the refit grid's base is a BACKGROUND figure after all.** The first
pass listed `ℓ_A = 302.889` as fit-derived because the arm's defaults cannot reach it (`172.84` on
the stacking ruler, `292.93` on the leaf). **`70`'s own configuration census names the command
verbatim**, and it is the only place on this tree that does:
`ARM=cr CRH0=68.60 CROM=0.2973 ZSTART=3e7 LEAFSCALES=1`. On that configuration this instrument
reproduces **`302.8890769675`** before the repairs — the paper's figure to `7.7e-05` — and
**`303.4925481314`** after, a move of **`+0.6035`**. The comoving distance is identical to the last
bit on both legs (`14011.4567`), so the move is the RULER: `r_s` falls `145.3280835` →
`145.0391114`. ⇒ **One of the enumeration's two gaps is closed, and it was closed by reading another
seat's census rather than by guessing at inputs.**

**⛔ Four rows are UNRESOLVED, and that is a finding about the corpus.** The diffusion signature
`r = 0.9918` is quoted at `CR_cosmology` `495`, `573` and `595` and at `cosmology_prd` `201`, and
its own sentence — *with both lengths carried to the visibility peak, `r = 0.9918`* — does not fix
which quantity `r` is. Two readings were tried and BOTH are reported so the next seat does not
repeat them: a bare `r_D/r_s` on the control is `0.0492247194 → 0.0494130920`, and
`(θ_D/θ_*)_cr / (θ_D/θ_*)_control` is `1.1559976628 → 1.1515816879`. Neither is within `15` per cent
of `0.9918`.

⇒ ⛭ **So the enumeration is STILL INCOMPLETE — on ONE gap now, not two — and by `Ⓔ②` and stop `S9`
the retirement of the literal `Z_REC` does NOT land in this revision.** `ZREC` stays an environment setting defaulting to the
literal, exactly as ① left it. A half-retired epoch is two epochs, and the list is not yet complete
enough to retire one.

**What the EXECUTION half of the enumeration already answers.** The repairs are landed, so the reds
they would have caused have been repaired revision by revision; the suite on this head runs `528`
receipts and names `4` red, all four other seats', each routed with both states measured. That is
classes (a) and (b) of `Ⓔ①` answered by execution on the repaired tree. What class (c) owes is the
table above, and it is complete as a LIST with its two gaps named.

---

### ⌗ TWO OF THIS SEAT'S OWN PRINTED FIGURES, CORRECTED IN THE OPEN

The first writing of this section printed the `1700`–`5000` window's share as `88.58` per cent and
the measured opacity ratio as `1.07600`. Both were truncations of this seat's own numbers: the share
is `88.5884` per cent, which prints as **`88.59`**, and the ratio is `1.0759932`, which prints as
**`1.07599`**. `check_figures_pinned` caught them at CI, as the gate is there to do, and the receipt
now pins every figure the ledger row prints in the form it prints it — eight further arms, bringing
it to **34 arms, 0 failed**. Nothing the findings rest on moves: the opacity still carries `100.28`
per cent of the gap, and the window still carries the overwhelming majority of the opacity's share.
