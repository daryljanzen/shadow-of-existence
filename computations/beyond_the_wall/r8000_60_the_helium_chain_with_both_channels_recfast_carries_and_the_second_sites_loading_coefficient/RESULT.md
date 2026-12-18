# r8000+60 ① — RESULT

Order `r7999` (69) ①: **rulings 1 and 2 as ONE change.** Registered in `PREDICTION.md`, committed
and pushed ALONE at `80fefa3ac` before a line of the worker, the edit or the receipt existed. Every
bar below was a bar; three are reported as refuted, each restated by what was measured instead.

## WHAT LANDED

The solver's **ninth** recombination part, `HEEVOLVE`, was declared at `r7996` and did nothing:
helium was one Saha stage, with no He III term and no evolved branch. It is now **RECFAST's chain as
`cc66`'s `(56)` ① found it** — He III → He II by Saha on a self-consistent `x_e`, He II → He I
evolved with the He fudge, and **both of the channels RECFAST carries beside the prescribed singlet
one**: the hydrogen-continuum opacity on the He I 2¹P line, and the 2³P triplet with its own
continuum. A **tenth** part, `RBSOLV`, carries ruling 2: `R`'s loading coefficient at the module's
two `Rb_rec` sites, formed as `3 ω_b / (4 ω_γ)` on the module's own photon density instead of the
rounded `31500/(T/2.7)⁴` the file coded twice. Both are **ON by default**; each reaches the
pre-change statement exactly when it is off.

⛭ RECFAST's own `Heswitch` is threaded as `he_flag` so that the **channel set is a measurable of
this module and not of a copy of it** — `0` the prescribed singlet chain, `2` with the continuum
opacity, `6` with the triplet as well. The landed chain is `6`, which is CAMB's own default.

## ⛭⛭ THE FINDING: THE NINTH PART CLOSES THE DAMPING-SCALE REMAINDER

`r7996` ① turned up that `k_D`'s old agreement with the bank was an accident of the retired epoch,
and that the honest, epoch-independent gap was **−0.157 per cent**, of which the opacity carried
100.28 per cent — and that the opacity IS helium above the epoch in two named states, He II
recombining too early under Saha (88.59 per cent) and no He III term at all (10.89). **Landing those
two states is measured here to close that gap**, through `r7996`'s own criterion, with nothing else
changed:

| | the ninth part OFF | the ninth part ON |
|---|---|---|
| `k_D` at the reference's epoch | `0.13973063999275684` | `0.13995122654230271` |
| the gap against the reference | `-1.5824639e-03` | `-6.3065473e-06` |
| `k_D` at this side's own epoch | `0.13972848609791294` | `0.1399490624299895` |
| the gap at this side's own epoch | `-1.5978542e-03` | `-2.1769782e-05` |
| `r_s` against the reference | `-2.2665195e-06` | `-2.2665195e-06`, unmoved |

**99.6015 per cent of the remaining damping-scale gap is closed at the reference's epoch**, and
98.6376 per cent at this side's own — against the `99.48` per cent `r7996` ① attributed to the two
helium states before either was written. `k_D` itself moves `+0.157866` per cent, and `r_s` does not
move at all, which is what a change confined to the opacity must do.

## Ⓐ — THE CHAIN, AGAINST cc66's BANK

At `cc66`'s own shared point, on `cc66`'s own 6501-point unit grid from `z` 8000 down to 1500, read
from `helium_for_sixty.npz` and cited. The grid is the bank's.

| state | worst absolute residual | at `z` | the bar |
|---|---|---|---|
| **Ⓐ① `x_HeII`** | `1.8656e-07` | 1867 | `1e-05` — **HELD**, fifty times inside |
| **Ⓐ② `x_HeIII`** | `7.3658e-08` | 8000 | `1e-05` — **HELD** |
| **Ⓐ③ `x_H`** | `5.6389e-04` | 1500 | `1e-05` — ⛔ **REFUTED**, see below |

* **Ⓐ④ HELD.** The total `x_e = x_H + x_HeII + 2 x_HeIII` against CAMB's own `x_e`: worst relative
  miss **`1.1656480e-03` at `z` = 1953**, against the `1.1657591e-03` at `z` = 1953 `cc66` measured.
  The bar was `1.20e-03`; the two reproductions agree **to four significant figures at the same
  redshift**.
* **Ⓐ⑤ HELD.** The He II → He I midpoint lands at **`2019.5907`** against `cc66`'s `2019.5901` —
  `6.2e-04` in `z` apart, against the 5 registered.
* **Ⓐ⑥ HELD.** The He III → He II midpoint lands at **`5898.97209`** against `5898.97207` —
  `1.6e-05` in `z` apart.
* **Ⓐ⑦ HELD, and it reproduces `cc66`'s three numbers.** The channel sets, each the worst relative
  miss against CAMB's total:

  | set | here | `cc66`'s | at `z` |
  |---|---|---|---|
  | the prescribed singlet chain | `1.6660279e-02` | `1.6660251e-02` | 1798 |
  | `+` the H continuum opacity on the 2¹P line | `6.9567534e-03` | `6.9568428e-03` | 1997 |
  | `+` the 2³P triplet | `1.1656480e-03` | `1.1657591e-03` | 1953 |

  **The two channels carry `93.003` per cent of the singlet-only miss**, against `cc66`'s `93.0`.
* **Ⓐ⑧ HELD.** Replacing the read `RECFAST_fudge_He = 0.8472367977` by `1.0` moves the He II
  midpoint by **`-59.6803` in `z`**, against `cc66`'s `59.6798`, inside the registered 1–200 and
  without relocating the transition.

⌗ `f_He` differs from the bank's by `8.99e-07` relative, which is the helium-to-hydrogen mass ratio:
this module forms it from its own atomic masses (`3.971422`) and CAMB carries `3.971426`. That is
`r7995`'s ruling 2 and is not re-opened here.

### ⛔ Ⓐ③ IS REFUTED, AND THE REFUTATION IS LOCATED BY MEASUREMENT

`x_H` misses the bank's by `5.6389e-04`, fifty-six times the bar, and the miss is at the **bottom**
of the range, where hydrogen recombination is live and helium is finished. The cause is not the
chain. **Running the same chain with the same four read Gaussian numbers applied to `α` instead of
to the escape rate `K` brings `x_H` to `9.7433e-07` of the bank** — inside the bar, and **578 times
closer** — while the total against CAMB is unchanged at `1.1656480e-03` either way.

So the whole of Ⓐ③'s miss is **where the double Gaussian multiplies**, and nothing else. `r7994`
put it on the escape rate and `69` ruled that split right at `r7995`; `cc66`'s reproduction of CAMB
puts it on `α`, which is where RECFAST's own `Hswitch` fudge multiplies. **That is a landed part `69`
has ruled on, so it is not changed here**: it is routed with this measurement and this seat's
recommendation in `FOR_66_FROM_60.md`.

## Ⓑ — THE OFF END, EXACTLY

* **Ⓑ① HELD.** With `HEEVOLVE=0`, the returned `z` and `x_H` arrays are **byte-identical** to the
  solver as the registration left it (`80fefa3ac`, materialised from git and removed in a `finally`
  whose removal is asserted), on **both** `RECTM` branches, over all 4000 points.
* **Ⓑ② HELD.** `xe_total` is byte-identical on 97 points spanning the history, and so are `n_H0` and
  `f_He`.
* **Ⓑ③ HELD, measured on the solve and not asserted.** `solve_ivp` was wrapped and the length of the
  initial state read off:

  | | `RECTM=0` | `RECTM=1` |
  |---|---|---|
  | `HEEVOLVE=0` | **1** | **2** |
  | `HEEVOLVE=1` | **2** | **3** |

  Exactly one greater with the part on, which is what carrying He II as its own component means.
* **Ⓑ④ HELD.** `corpus/check_recombination_change.py` runs green on the all-off and the eight-on
  configurations: the all-off epoch is still `+1.101200` in `z` and the eight-on still `-0.003653`,
  so no part's individual off end moved.

## Ⓒ — THE SECOND SITE

* **Ⓒ① HELD.** With `RBSOLV=0` both sites are bit-identical to the literal expression the file
  codes; with it on both are bit-identical to the repair.
* **Ⓒ② HELD, and this is the clause ruling 2 reasons from.** The solver's `og_h2_phys()` and the
  instrument's, the latter executed **from the instrument's own source** rather than re-typed, both
  return `2.4729753332598068e-05` — **bit-identical**. So the two sides cannot differ on `R`.
* **Ⓒ③ HELD.** The coefficient falls from the coded `30337.57513792605` to `30327.839906569996`, a
  relative fall of **`3.2089681893809896e-04`**, and both sites fall by that same amount to the
  thirteenth figure — reproducing `r7998` ①'s `3.20896819e-04` in the instrument.

  | site | the literal | the repair |
  |---|---|---|
  | `ω_b = 0.02237`, `z_rec = 1089.9` | `0.6221024437028194` | `0.6219028130075817` |
  | `ω_b = 0.02218`, `z_rec = 1092.0` | `0.6156335009690758` | `0.6154359461369829` |

* **Ⓒ④ HELD.** On the module's own two legs the repair moves `r_D` by **`+9.890e-04` per cent**
  (control) and **`+1.011e-03` per cent** (leaf) — a fiftieth of the registered band. The ninth part
  moves the same `r_D` by `-0.15512` and `-0.16094` per cent, which is the damping finding again on
  this module's own integral.

## Ⓓ — WHAT THE NINTH PART MOVES

* **Ⓓ① HELD, and the disjunction resolves the way `cc66`'s window predicted.** The epoch's gap to
  the reference goes `-0.0036532427773` → `-0.0036532440454`: the epoch moves **`-1.27e-09` in `z`**,
  against the `0.05` registered. `cc66` measured the window where evolved and Saha He II differ by
  more than `1e-03` to be `1746 ≤ z ≤ 2775`, with the epoch 656 in `z` below its lower edge; on this
  side the consequence is that the whole chain is worth a billionth of a redshift at `τ = 1`. **The
  part cannot be validated by the epoch, and it is not.**
* **Ⓓ② HELD.** `x_e` at `z_rec` moves `+1.94e-10` on the control leg and `+9.43e-11` on the leaf —
  seven orders inside the registered `1e-03`. Helium is finished by then, which is the same fact
  Ⓓ① reports from the other side.
* **Ⓓ③ HELD.** `k_D` moves `+0.157866` per cent at the reference's epoch and `+0.157861` at this
  side's own, against the 1.0 per cent registered; signed, and the sign is towards the reference.

## Ⓔ — THE REDS, ENUMERATED THROUGH THE HIERARCHY SOLVER AS WELL

69's instruction of `r7999`, from the red `70`'s nightly caught and `69` repaired on `main`.

* **Ⓔ① HELD.** The population is the **import graph's reachable set**, closed over 4 rounds from the
  two modules this change touches: **544 modules reached, of which 162 are receipts and were RUN**.
  ⛔ *The first closure was wider and wrong: it followed a module name whose spelling several files
  share (`cost.py`, `control.py`, one per revision directory) and so pulled in the ledger sweeps,
  which read neither the solver nor the instrument. A stem carried by more than one file cannot be
  followed without saying which file was meant, so **159 ambiguous stems are recorded as not
  followed** — a disclosed narrowing, not a silent one. Receipt edges stay in the graph, because the
  red `70`'s nightly caught reaches the solver through a producer that names an owner receipt.*
* **Ⓔ③ HELD, and it is the point of the instruction.** `HIER_photon_hierarchy.py`, `HIER_CR.py`,
  `RADSCAN.py` and `ROBUST_p1p2_scan.py` are in the graph by construction, and so is
  `P15_the_lowell_sweep_…` — **the receipt `70`'s nightly caught is in the population**, where
  `r7998`'s instrument-only enumeration could not have put it. ⌗ *The revision's own receipt is
  named as EXCLUDED from the run: it reads the record this enumeration writes, so running it inside
  the population would be circular. It is run on its own afterwards.*
* **Ⓔ② HELD. Four reds out of 162, and only ONE is value-caused.**

  | red | with both parts off | class |
  |---|---|---|
  | `C60_the_hier_composition_defect…` | red | **not value-caused** — the shallow clone's ancestry row, red at `r7998` too |
  | `P15_the_fitted_onset_is_the_wrong_clocks_artefact…` | red | **not value-caused** — the same class, red at `r7998` too |
  | `P15_the_loading_coefficient…` (`r7998`'s own) | red | **not value-caused** — its Ⓕ① asserted the second site was still carried, which ruling 2 changed |
  | `C62_the_diffusion_signature_is_a_wash…` | **green** | ⛭ **VALUE-CAUSED**, the only one |

  **The two pre-change reds are the same two `r7998` recorded**, so the change adds none of that
  class. `r7998`'s own receipt is **repaired here**: its Ⓕ① now asserts what the arm is FOR on the
  tree as it now is — one function forms `R`'s coefficient, every `Rb_rec` the solver binds is formed
  by it, and the literal survives only as that function's own off end — read off the parse tree.
  `C62` is `cc66`'s and is **routed, not edited**, with a patch measured green here and reverted.

## Ⓕ — THE CENSUS AND THE GATES

* **Ⓕ① done.** `corpus/check_recombination_change.py`'s arm ⓻ is restated to the landed default: it
  now requires **ten** parts, each reachable from the environment, the ninth and tenth ON by default
  and both reaching their off end, and it fails if `HEEVOLVE` is found still defaulting to `'0'`.
  `r7996`'s `_module_epoch.py` carries `RBSOLV` in its switch tuple, so the configuration the gate
  and the receipts read is the configuration the solver has.
* **Ⓕ② reported, not forced.** The switch census the sweep receipt asserts is a census of the
  **instrument's** names; this change adds no name to the instrument, so the count is unmoved and
  the registered "moves by exactly one" does not apply. ⌗ *Registered as a change and measured as
  none: the census is over `ACOUSTIC_two_arm`, and `r8000` edits the solver.*

## THE SWEEPS

Run on the merged tree, after `origin/main` came in.

* **The runner-read sweep: CLEAN.** Both receipts in the reads scope traced from their own
  directories; `0` flagged, `0` in triage, `0` red under the trace, `0` over budget.
* **The three-build tolerance pre-sweep: NOTHING FLAGGED on both comparisons.** 281 receipts in the
  tolerance scope, each probed on all three builds — the runner's one thread, four threads, and two
  threads on a Prescott core type — with every build finishing at `rc=0` and 281 probe logs each.
  `A` against `B`: **0 flagged sites**, 0 at the precision floor. `A` against `C`: **0 flagged
  sites**, 2 at the precision floor (`< 1e-13`), counted and not flagged.
* **What the composite verdict says, and why it is not a flag.** Both comparisons read
  `NOT A SWEEP — no site flagged, but a receipt was not measured on both builds`: 14 of the 281 are
  red on **both** builds, so their comparisons are unmeasured rather than clean, and the verdict is a
  bitfield in which `2` means unmeasured. Those 14 are named, and **none of them is a new class**:
  ten are the shallow clone's ancestry and ledger-sweep rows (`L248/R1`, `L253/S1`, `L255/E1`,
  `L259/D1` — the recurring foreign one — and six of `L_probability`'s `S` series), two are the pre-
  change pair `r7998` already recorded (`C60`, `the_fitted_onset`), one is `S13`, whose remaining red
  here is its own `git log -1` per file on a shallow clone, and one is `C62`, the single value-caused
  red, which is `cc66`'s and is routed.

⌗ *The sweep was relaunched once: a merge of `origin/main` arrived mid-run, two copies of the probe
script overlapped on the same output directories, and both were stopped and their directories removed
before the clean relaunch. No build that produced a result was re-used across the restart.*

## WHAT IS NOT CLAIMED

The residue `cc66` left unattributed — `1.166e-03` against CAMB's own total — is **not attributed
here either**. This side reproduces `cc66`'s reproduction to four figures at the same redshift;
where that reproduction departs from CAMB's internals, this change inherits the departure and says
so. No arm above rests on the residue being small.

The limit of record is **not** re-read in this item; it is `r7999` ③'s carried work and runs after
②'s re-banked `Δ`.
