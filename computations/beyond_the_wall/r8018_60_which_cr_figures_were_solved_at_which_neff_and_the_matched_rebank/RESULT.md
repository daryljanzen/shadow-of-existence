# r8018 (60) — item ⓪: which `cr` figures were solved at which `N_eff`, and what the rebank actually costs

**⛔ No solves were run for this item.** Every number below is read off a tracked artefact — a
point's own recorded config, a generator's own invocation line, or `r8002`'s own leg source
table — or off the instrument's own source. Nothing is inferred from a bank's NAME.

## ⒜ The criterion, from the instrument rather than from prose

`computations/beyond_the_wall/ACOUSTIC_two_arm.py` states its own numbers:

* `_n0_file = FNU / (1 - FNU) / 0.22710731766` — **the file's own `FNU` codes `N_eff = 2.9996276551`**,
  and the file says so on that line.
* `DNEFF` means "add this much to the `N_eff` this file's own `FNU` codes".
* `NEFF_DEFAULT = 3.044`, and `_dneff = os.environ.get('DNEFF', repr(NEFF_DEFAULT - _n0_file))`.

So a point recording `DNEFF = 0.04437234493939579` ran at **3.044 exactly**; one recording
`DNEFF: None` ran at **2.9996276551**; one recording no `DNEFF` key at all — the whole lensing
side — **does not state its setting**, and only the generator does.

Two dates, read from the repository's own history, not from memory:

| what | where | consequence |
|---|---|---|
| `DNEFF` the knob arrived | `r7801+70.2`, `dfe54d9c3` | before it, there was no knob: every solve sat at `2.9996276551` |
| `3.044` became the DEFAULT | `r7982+60.5`, `8e2955760` | before it, an unset knob still meant `2.9996276551` |

## ⒝ What every `cr` bank was solved at

`_neff_audit.py` reads all 23 banks holding `cr` points. The polarisation side splits exactly
on the second date; the lensing side states nothing at all.

| banks | `cr` points | `N_eff` as the points state it |
|---|---|---|
| `pol_grid`, `…_bvel1`, `…_nufd_dneff`, `…_nufd_dneff044`, `…_nufd_only`, `…_nuhier` | 16/16/16/16/16/5 | **2.9996276551** (`DNEFF: None`) |
| `pol_…_nufd_only_r7996`, `…_r8002`, `…_nuhier_r7996`, `…_r8002`, `…_nuhier_crdirs_S030_r8014` | 16/16/5/5/8 | **3.0440000000** |
| every `phiphi_…` bank (12 of them) | 16/16/16/16/16/16/16/5/8/4/5/5 | **not stated by the point** |

⚠ Two bank NAMES contradict their own contents: `pol_grid_bvel1_nufd_dneff` and
`…_nufd_dneff044` both record `DNEFF: None` on their `cr` points. The name is the *control*
arm's setting.

## ⒞ Why: no generator ever gave the `cr` arm the knob

`_gen_audit.py` parses the invocation lines of all 19 generators that solve a `cr` point.
**Not one passes `DNEFF` on the `ARM=cr` line.** Four pass it on the `ARM=lcdm` line of the very
same loop:

| generator | `cr` | `lcdm` |
|---|---|---|
| `r7866/gen_pol_nufd.sh`, `gen_phiphi_nufd.sh` | no `DNEFF` → `2.9996276551` | `DNEFF=0.0293` → `3.0289276551` |
| `r7866/gen_pol_nufd_dneff044.sh`, `gen_phiphi_nufd_dneff044.sh` | no `DNEFF` → `2.9996276551` | `DNEFF=0.044` → `3.0436276551` |

This was written in deliberately. `gen_pol_nufd_dneff044.sh`'s own header says it: *"`DNEFF=0.044`
added to the `lcdm` one"*, on `r7867`'s order for **the control** at `DNEFF = +0.044`. The order
named one arm and the arm it did not name never got the knob. Note also that neither `0.0293`
nor `0.044` is `3.044`: as written they give `3.0289276551` and `3.0436276551`.

⇒ **Every `cr` solve in the corpus sat at the instrument's default of the day.** `2.9996276551`
before `r7982+60.5`, `3.044` after. That single rule places every printed `cr` figure.

## ⒟ The named figures

| figure | its `cr` solve | `N_eff` | does its pair compare arms at different `N_eff`? |
|---|---|---|---|
| the refitted χ² pair `186.85` / `186.51` | `r7749_70_leafgeom_refit`, whose launcher passes no `DNEFF` and predates `r7801` | `2.9996276551` | **no** — the knob did not exist, so both arms sat at `2.9996276551`. The pair is internally matched and simply not at `3.044`. |
| the comb at `299.10` | `r6784_cr_crossing_hier`, likewise pre-knob | `2.9996276551` | **no**, same reason |
| `l_A` and `r_s` | per point: `POLSAVE` writes `l_A`, `r_s`, `D_M` into each `.npz`, so each carries its own bank's setting | by ⒝ | **wherever read through `r8002`'s leg, YES** — see ⒠ |
| `r8002`'s reported `l_A` / `r_s` moves, and every δ_cr the repaired leg carries | the leg's `cr` arm | `2.9996276551` | **YES** |

So the pairs that compare arms at different `N_eff` are exactly two families: anything drawn from
the `r7866` grids (`lcdm` at `0.0293`/`0.044`, `cr` at `2.9996276551`), and **everything drawn
through `r8002`'s repaired leg**.

## ⒠ The finding that changes ①'s cost: the leg reads the pre-repair banks, and matched points already exist

cc66's `"repaired leg, cr"` is not a bank. It is
`r8002_60_*/_legs/repaired/pol_full/cr_S030.npz`, a file the leg assembly copies. `r8002`'s own
`_leg.py` names its sources:

```
SRC[('cr',   'carry')] = 'pol_grid_bvel1_nufd_only'          # pre-repair
SRC[('cr',   'new'  )] = 'pol_grid_bvel1_nuhier'             # pre-repair
SRC[('lcdm', 'carry')] = 'pol_grid_bvel1_nufd_only_r8002'    # repaired
SRC[('lcdm', 'new'  )] = 'pol_grid_bvel1_nuhier_r8002'       # repaired
```

and its own row field reads `carried=(arm == 'cr')`. The leg pairs a repaired `lcdm` arm with a
**carried, pre-repair** `cr` arm, by its own declaration. That is the whole of the mismatch
cc66 measured, and it also explains the two other recorded differences cc66's table shows on the
same file — `instrument_blob 661b45d3…` against `3b163851…`, and `YHE: null` against
`0.2456699685624532`. The difference is wider than `N_eff` alone.

**But `r8002` did solve the `cr` half.** `_leg_sources.py` checks every tag the leg needs —
`CARRY_TAGS = (S000, Sm06, Sm12, H0p, H0m, OMp, OMm, WBp, WBm, NSp, NSm)` and
`NEW_TAGS = (S006, S015, S030, S045, S060)`, both lifted off `limits_nuhier.py`'s parse tree —
and finds, measured not assumed:

* **16 of 16** `cr` tags exist in `pol_grid_bvel1_nufd_only_r8002` / `pol_grid_bvel1_nuhier_r8002`
  at `DNEFF = 0.04437234493939579`, on instrument blob `3b163851…`, with `Y_He` from `bbn`;
* **16 of 16** exist on the lensing side too, in the `_r8002` twins, on the same blob;
* **0** tags missing, and **0** differ on the cosmology keys **the record carries** — ⚠ six keys
  (`CRH0`, `CROM`, `WBH2`, `NS`, `HIER`, `LSTEP`) are ABSENT from every polarisation config, so a bare
  equality test on them compares `None` with `None` and asserts nothing. The four stepped parameters
  are exactly the absent ones. They are witnessed instead where they ARE recorded — the lensing twin —
  and **all eight directions sit at exactly one grid step** from the same centre `r8014` used,
  `(68.570730, 0.291246, 0.021643, 1.015066)` with steps `(2.0, 0.0150, 0.0008, 0.020)`.

One key moved and the exclusion is asserted rather than assumed: `NUHIER` records `None` on the
old banks and `False` on the new, and
`check_nuhier_is_a_recording_change` **PASSES** — the `lcdm` arm of the same pair, the arm the
leg already reads from `_r8002`, shows the identical `None → False` shift. It is a recording
change, not the `cr` arm's physics.

⇒ **The matched `cr` arm the repaired leg needs already exists in tracked banks and costs no
solves.** What is missing is a repointing of two lines in a source table. The 54 per cent cc66
measured is a stale source table, not a missing solve.

## ⒡ What ① therefore is: nothing to solve, because the instrument forbids the other reading

The order's fourteen are the `cr` centre, the eight directions at Σ = 0 and the five sum nodes. The
reading that would need solves is "the fourteen on ONE rung", and **the instrument refuses it**:
`ACOUSTIC_two_arm.py:1082` raises `SystemExit` on `NUHIER=1` with `MNU == 0` — *"the hierarchy IS the
massive species', and here NUFD=0 MNU=0.0"*. Measured, not read: a smoke run at `MNU=0.00 NUHIER=1`
exits `1` on that line. At Σ = 0 there is no massive species for a hierarchy to be of, so the eight
Σ = 0 directions can live on the `nufd_only` rung and nowhere else. The leg's carry/new split is forced
by what the switch means, not chosen.

So the fourteen the order names are exactly:

| the ordered points | where they already sit, matched | solves needed |
|---|---|---|
| the `cr` centre at Σ = 0 | `pol_grid_bvel1_nufd_only_r8002` / `phiphi…_nufd_only_r8002` | 0 |
| the eight directions at Σ = 0 | the same pair, and solvable nowhere else by `:1082` | 0 |
| the five `cr` sum nodes | `pol_grid_bvel1_nuhier_r8002` / `phiphi…_nuhier_r8002` | 0 |

**`①` is complete in banks already committed — 14 of 14 on both legs, at
`DNEFF = 0.04437234493939579`, blob `3b163851…`, the eight directions verified at exactly one grid step
off `r8014`'s own centre.** Re-solving any of them would be re-running a long job on a tree that did not
change. What remains is the repointing of ⒠, which is routed rather than landed because cc66's `Ⓒ②`
asserts the very sentence it changes.

## ⒢ `r8016` ② landed: the polarisation leg now describes itself

`r8017` ruled the `run_pol` change is made now. It is made in the instrument rather than the generator,
so every save site gets it: `_SWITCH_SNAPSHOT` now carries `CRH0`, `CROM`, `WBH2` and `NS` as the
**resolved values the run used** — strictly more than `run_pp`'s environment strings, and the thing a
reader of a bank actually needs. Verified on a live solve: a point stepped to `CRH0 = 70.57073` records
that number in its own config, beside `DNEFF = 0.04437234493939579`.

⚠ Two limits stated rather than left implicit: it **cannot back-fill** any point already banked, so every
polarisation bank written before this revision stays nameable only by its filename — ⒝ above says which
those are; and it **moves the `config` bytes of every future point**, so its reddening class is
enumerated in this revision rather than discovered at CI.

---

## ⒣ THE `_SWITCH_SNAPSHOT` CHANGE'S REDDENING CLASS, ENUMERATED HERE AND NOT DISCOVERED AT CI

⛔⛔ **⒣ᵃ THIS SECTION FIRST SAID "ZERO GATES", AND IT WAS WRONG. FOUR RECEIPTS REDDENED.** The fast
job does pass — **135 gates, 10 generators and the hollow-assertion lint**, the lists read out of
`.github/workflows/gates.yml` rather than remembered — and the three-build pre-sweep below is clean. But
the fast job is not the corpus: CI's scoped tolerance job ran **215** receipts and reported **4** that
did not run to exit 0 on any build, and those four are
`P15_the_1p57_has_no_parameter_address…`, `P15_the_census_counted_four…`,
`P15_the_composite_the_limit_reads…` and `P15_the_fitted_comb_moves_nine_times_less…`.
⇒ *Measured rather than argued: each of the four is **green on `main`** and was **red on this branch**,
run here on both trees, so the cause is this diff and nothing else.*

⒣ᵇ **WHAT THE FIRST ENUMERATION MISSED, AND IT IS THE GUARD'S OWN CASE.** It reasoned over
*quantities* — "it rewrites no banked point, adds no figure, pins no number" — and every one of those
clauses is still true. What it never asked is what pins the instrument's **OWN BYTES**. Four receipts
compute `ACOUSTIC_two_arm.py`'s git object name from the file itself and assert that the tree REDUCES to
a banked leg's blob through a declared list of named differences. Adding four keys to `_SWITCH_SNAPSHOT`
changes the file, hence the blob, hence the reduction — and the composite receipt's own text had said so
in advance: *"a fifth mechanism in it would redden this rather than pass unnoticed"*. It did.
⌗ *The standing guard is that a defence against a paper state changing must ENUMERATE the states it may
produce. An enumeration over one axis — what a change writes — is not an enumeration; the axis it
omitted, what a change IS, is the one that carried every red.*

⒣ᶠ **THE REPAIR, AND WHY IT IS ONE CHANGE AND NOT FOUR PATCHES.** The four reductions all ask the same
module what the named differences ARE, so the class is declared once:
`r7884_60_*/tighten_nuhier.py` gains **`CONFIG_R8018`**, the sixteenth part and a FOURTH kind — not a
switch, not a default, not a block, but four CONFIG KEYS, reached by the same lever `r7882`'s Ⓚ uses.
That line alone turned the census and the comb green. Two more followed from it: the `1p57` receipt was
carrying its **own stale copy** of the strip (ported at `r7803`), the identical defect `r8002` had already
taken out of the comb — it now reads the shared declaration, and 393 lines of copy came out; and
`r7916_60_*/which_bank.py` gained the matching **reversion row** plus a `visit_Dict`, with its accounting
widened so a statement counts as *mentioning* the string keys of a dict it builds — without that it could
not see a key-only mechanism at all, and would have reported that it accounts for the whole difference
while blind to the only difference there was. `which_bank.json` was then **re-measured, not edited**: the
working-tree blob moves from `3b163851…` to `d3ccd438…` and the reversion still lands on the leg
`661b45d3…` alone. Every bank's own recorded blob is untouched.

⒣ᵍ **THE CLASS, RUN RATHER THAN SAMPLED.** Every receipt in the corpus that reads either changed module —
seven of them, found by searching the tree for both names, not by recognising titles — passes: the four
that reddened plus `P15_the_loading_coefficient…`, `P15_on_the_banks_the_limit_reads…` and
`P15_the_local_response_above_the_lowest_sum…`.

⒣ᶜ **The three reds this revision did hit were NOT this change's**, and they are named so the class is
not credited with them: `check_figures_pinned` on the INDEX row (figures of other receipts printed beside
a receipt that does not pin them — the digits are gone); `check_receipts`' assertion census on the
receipt's collector *name* (`_FAILED`, whose leading underscore defeats the rule's word boundary — now
`fails`); and `check_quote_pins` on fifteen new keys (all adjudicated, two of them repaired rather than
excused). Each is a property of the landing, not of the instrument edit.

⒣ᵈ **The three-build tolerance pre-sweep is CLEAN on both comparisons** — A↔B and A↔C, 0 flagged sites
and 0 at the precision floor, over the twenty instrumented sites of this revision's receipt.

⚠ ⒣ᵉ **One thing the enumeration does NOT cover.** Everything above is measured on the interpreter the
corpus is swept on, `3.11`, installed here deliberately: on the container's own `3.13`,
`check_env_fingerprint` is red and says so plainly (`python: 3.13 CHANGED (swept on: 3.11)`).
`receipts/ENV_FINGERPRINT.txt` is **not** touched — refreshing a fingerprint without re-running the sweep
it fingerprints is the vacuous green one level up — and the workflow pins `3.11.16`, which is why that red
is this container's and not CI's.
