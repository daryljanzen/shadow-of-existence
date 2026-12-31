# r8028 (60) — the conversion figure corrected, and what carries `δ(0)` in the damping tail

Built on `r8027` (69)'s order, all three items. `⓪` corrects a figure this line itself put into
circulation; `①` decomposes `δ(0)` where `r8027` located it and **fixes nothing**; `②` solves one
base-ladder node at `Σ = 0.10`.

---

## ⓪ — the conversion figure: the reference has no single figure, and `92.98510750` is not it

The order: *"For the comparison's own invocation (`'normal'`, camb 2.0.4) CAMB's eV per `ω_ν h²`
is your measured 93.035 to 93.042, and it drifts with `Σ`. So `92.98510749970866` is wrong for
`_live.solve`, and the conclusion it served (that the axis convention is negligible) survives at
0.05 to 0.11 meV."*  Measured and applied, `11` arms, `0` failed (`_conv.py` → `conv.json`).

* **The live conversion, on the build the comparison runs.**  Under `_live.solve`'s own
  invocation — `num_massive_neutrinos = 3`, `neutrino_hierarchy = 'normal'`, camb `2.0.4` — CAMB
  returns, rung by rung, `93.02357799` at `Σ = 0.030`, `93.03777037` at `0.060`, `93.02400277` at
  `0.100`, `93.03537717` at `0.150`, `93.04079363` at `0.300`, `93.04141119` at `0.375`,
  `93.04174541` at `0.450`, `93.04194664` at `0.525` and `93.04207716` at `0.600`.  **On the
  ladder of record's own five rungs the interval is `93.035377` to `93.042077`,** a rescale of
  `+0.105246` to `+0.112455` per cent against the coded `93.14`.  It is **not a constant**.
* **No setting returns the banked figure.**  Enumerated, not asserted: `3/normal`,
  `3/degenerate`, `3/inverted`, `1/degenerate` and the interface default — **five settings, nine
  rungs, and `92.98510750` is not returned at any of the forty-five.**
* **What the figure actually is.**  Reproduced exactly from cc66's own `r7983` ladder:
  `1/mean(ω_ν/Σ)` over its four rungs is `92.98510749970866`, the banked value **to `1e-12`**.
  So it is a **ladder statistic over a `'degenerate'` build**, not a conversion.  Every one of
  its rungs reproduces under `3/degenerate` to `0.000e+00` and **none** under `3/normal`.
* **Where the `0.050270` eV between it and the live floor comes from.**  `74.7` per cent is the
  single rung at `Σ = 0.030`, which the comparison's ladder does not carry; the remaining
  `25.3` per cent is the build.  ⚠ **The registered form of this arm was WRONG and is recorded
  as such:** it predicted the reciprocal mean lands below *every* rung, and it lands below three
  of four and **above** the lowest (`92.87270`).  The arm was restated as the arithmetic
  decomposition above, which is what the measurement supports.
* **The asymptote, and the `N_eff` the figure implies.**
  `neutrino_mass_fac / (N_eff/3)^0.75 = 93.04250326` at `3.044`, which the top rung
  (`93.04207716`) reaches.  Run backwards, `92.98510750` implies `N_eff = 3.0465055` —
  **a value neither code carries.**
* **`r7988`'s bracketing clause survives and is strengthened.**  `92.704706 < 93.0354…93.0421 <
  94.064375` still holds, and the derivation is now **`3.16` to `3.45` times** further from the
  reference than the coded literal where the superseded figure made it `1.81`.  ⛔ So `r7989`'s
  ruling 2, that the literal stays, is **reinforced, not disturbed**.
* **What the conclusion it served is worth.**  Read off the `r8023` bank's own crossings —
  `46.29968784` meV on the `camb` CMB half and `102.78593926` on the `lcdm` one — the rescale is
  worth **`0.0487` to `0.0521` meV** and **`0.1082` to `0.1156` meV**: the order's `0.05` to
  `0.11`, confirmed on the bank rather than on a printed read.
* **Applied in one pass.**  The instrument's comment at `ACOUSTIC_two_arm.py:942` (the figure
  itself stays at `:969`) and **five** live receipt sentences were corrected, and **every one of
  the five is green**: `29`, `45`, `29`, `15` and `17` arms, `0` failed.  ⛭ **A comment-only edit
  still moves the instrument's object name, so the blob class was swept rather than assumed:**
  `3` receipts recompute that name live (`10`, `23` and `29` arms) and all three are green —
  one reports it rather than requiring a match, one asserts the banked names *differ* from it,
  and one accepts a tree that reduces to the banked blob, which a comment does.  No receipt pins
  the literal digest.  The revision directories `r7986`, `r7988`, `r7996` and
  cc66's `r7983` are left as the records of what was measured then, and **no banked value was
  edited** — the pins that read them stand, and only the sentences that called the figure the
  reference's own moved.
* **The `NUHIER` half is an enumeration that comes back EMPTY.**  `45` live files mention the
  switch; `5` mentions sit beside mass-hierarchy wording and **`0` of them confuse the two** —
  each states the distinction.  All `11` `hierarch` hits in `corpus/CR_cosmology.tex` are the
  **photon** hierarchy, and the `mass hierarchy` hits elsewhere are the **fermion mass**
  hierarchy, a third object again.  No switch was renamed.

### ⓪'s own correction to this line's record

`r8026`'s `INDEX` row stated the live interval as `+0.105` to `+0.112` per cent and the meV cost
as `+0.0509` / `+0.1142` off cc66's **printed** reads (`46.289` / `102.790`).  Those figures are
re-derived here from the **bank's own** `crossing_meV` (`46.29968784` / `102.78593926`), which is
why `⓪` quotes `0.0487`–`0.0521` and `0.1082`–`0.1156`.  The conclusion is identical; the source
is now the record rather than a transcript of it.

---

### ⚠ What every local green in this revision is worth

`corpus/check_env_fingerprint.py` is **red in this container and green at CI**: the gate reads the
live interpreter, `receipts/ENV_FINGERPRINT.txt` records `python = 3.11` /
`python_patch_swept_on = 3.11.16`, the workflow pins `3.11.16` in every job, and this container now
runs **`3.13.18`**.  The file is not stale — the container is different.  It is not this seat's to
edit and was not edited.  ⇒ **Every receipt run green here, the five `⓪` touched and the new one,
ran on an interpreter the tolerance class was never swept on**, which is `PO-60`'s third class
exactly; CI's `3.11.16` is the only reading that counts, and the matter is routed in
`FOR_66_FROM_60.md` rather than settled here.

---

## ① — `δ(0)` in the damping tail: which `δ(0)`, and what carries it

The order: *decompose `δ(0)` on `ℓ 800–1988`, TT/TE/EE separately, onto the templates the
recombination-and-radiation line owns; report each template's fraction of the whitened norm, what
remains unexplained, and the leading candidate ingredient.*  ⛔ **Fix nothing yet** — and nothing
is fixed (`_tail.py` → `tail.json`; no CAMB call, no bank written, no switch touched).

### ⒜ The registered validation fired, and it fired as a finding

The construction registered that if `r7977 (cc66)`'s banked `delta` and this line's own live
build of `δ(0)` disagreed by more than `1` per cent of the norm, the fit would not be reported.
**They disagree by more than the whole norm.**

| | `|W v|` all | `|W v|` tail |
|---|---|---|
| `r7977 (cc66)` banked `δ(0)` | `7.33148292` | `4.97687264` |
| **LIVE** `δ(0)`, `r8023` `S000` | `1.38267658` | `1.12860563` |

The cosine between them is `0.153902` over all bins and **`−0.337328`** on the tail.  They are
**two different objects wearing one label**: `r7977` banked `δ(0)` *before* `r7982`'s `N_eff`,
`r7986`'s epoch and `Y_He`, `r7996`'s recombination chain, `r8000`'s helium channels and
`r8002`'s epoch retirement — every one of which closed part of this very gap.  Between them the
zero-mass disagreement fell by a factor of **`5.30`** in whitened norm and what is left turned
**`81.1` degrees** away.  ⇒ **`r7977`'s fractions (joint `0.9507`, primary `N_eff`) are not this
object's and are not reused.**  The two codes' spectra are nonetheless commensurate: `r7977`'s
template base agrees with the live CAMB leg to `8.66e-03` rms relative on `TT`, so the banked
**templates** are sound even though the banked **`δ`** is stale.

### ⒝ The shares, on the live object, in the tail

Whiten with `r7977`'s own `W`, then restrict — its primary construction.  Fraction ALONE is
`1 − ‖d − c·t‖/‖d‖`; jointly, `lstsq` over the set.  The **owned eight** are `A_L`, `N_eff`,
`Y_He`, the recombination trio, `reion width` and `tau`; the other six are reported beside them
and never inside their joint.

| window | bins | `|δ(0)|` | largest alone | owned jointly | unexplained |
|---|---|---|---|---|---|
| tail `TT` | 107 | `1.00709357` | `N_eff` `0.428849` | `0.731154` | `0.268846` |
| tail `TE` | 107 | `0.43682251` | `ombh2` `0.073740` (owned: `N_eff` `0.069631`) | `0.682518` | `0.317482` |
| tail `EE` | 107 | `0.26210555` | `recomb fudge_He` `0.576231` | `0.842809` | `0.157191` |
| **tail TT+TE+EE** | **321** | **`1.12860563`** | **`N_eff` `0.235811`** | **`0.528992`** | **`0.471008`** |

All fourteen jointly reach `0.800764` / `0.842708` / `0.893293` / `0.756581`; the five that move
`k_D` at all span `0.517127` / `0.305211` / `0.630626` / `0.315903`.

* **Registered and CONFIRMED:** over the three blocks together **no single template takes more
  than half** (largest `N_eff`, `0.2358`) and **the unexplained remainder exceeds the largest
  single share** (`0.4710 > 0.2358`).
* ⚠ **Registered and REFUTED per block:** the registration carried no block qualifier, and on
  `EE` a single template takes `0.576231` — more than half — while on `TT` and `EE` the
  remainder is *smaller* than the largest single share (`0.2688 < 0.4288`; `0.1572 < 0.5762`).
  The prediction holds on the object the order asked about and fails on two of its three blocks.

⛭ **And the joints are not what eight directions take by accident.**  Eight columns fitted to a
107-bin vector always take something, so the floor was fixed two ways: `200` isotropic draws and
the closed form `1 − √(1 − p/n)`.  The draws' 95th percentiles are `0.0718` / `0.0755` / `0.0802`
per block and `0.0241` over the three, their means (`0.0392` / `0.0372` / `0.0383` / `0.0132`)
agree with the closed form (`0.0381` / `0.0381` / `0.0381` / `0.0125`), and **every measured joint
clears the 95th percentile by more than `0.50`** — smallest margin `0.504914`.

### ⒞ `∂/∂k_D` and `∂/∂z*` are not knobs, and are answered as directions

Neither code has either as a parameter, as registered before the fit.  `z*` is answered through
the recombination trio rescaled to **unit `dz*`** off `r7977`'s own recorded `d_z_star`:
`recomb AGauss1` moves `z*` by `2.149e-02` per step and takes `0.032331` of the tail;
`recomb fudge` by `1.107e-01` and takes `0.030920`; `recomb fudge_He` by **`5.163e-07`** — that
is, not at all — and takes `0.007109` of the tail yet **`0.576231` of `EE`**.  ⇒ **The largest
single share in the tail belongs to a direction that does not move last scattering.**

### ⒟/⒠ The `EE` block is ONE direction, not four ingredients

`reion width` and `tau` *are* the order's `x_e` below `z ≈ 800` (reionisation sits at `z ≈ 8`
and `tau` is its integral), and on `EE` they take `0.459424` and `0.550387` alone — but before
four templates are counted as four ingredients the count's many-to-oneness has to be checked.
Pairwise `|cos|` among the five `EE` leaders runs `0.878` to `0.989`, the singular values are
`198.90, 11.82, 6.42, 0.284, 7.81e-05` for an **effective rank of `1.09` out of `5`**, and the
five **jointly** take `0.637192` where `recomb fudge_He` **alone** takes `0.576231` — the other
four add `0.0610`.  ⇒ **It is one ingredient reported five ways.**

What the bank holds **no** template for is cc66's `1.17e-03` residue in `x_e` at `z = 1953`.
That sits **above** `800`, so it is a recombination-era residue and not this tail at all; it
stays the known unattributed piece.

### The leading candidate, stated once

Over the three blocks together it is **`N_eff` — the radiation density at the damping epoch** —
at `0.235811` alone, and the owned eight jointly leave `47.1` per cent unexplained, so **no
ingredient in the bank is the cause of `δ(0)` in the tail.**  The structure is block-dependent
and that is the result's substance: `TT` is carried by the expansion-rate set (`N_eff` `0.4288`,
`theta*` `0.3929`, `H0` `0.3668`, `Om` `0.3523`, `ombh2` `0.3148`, all mutually degenerate),
`EE` by a single helium-recombination direction that **does not move `z*`**, and `TE` by nothing
alone (largest `0.0737`) yet `0.682518` jointly — a shape only the combination reaches.


---

### ⚠ One thing the landing itself taught, measured not assumed

`Ⓐ①`/`Ⓐ②` read the instrument's comment block. The honest way to find that block is off the
**parse tree** — locate `ONU`'s assignment as an AST node, walk up over the contiguous comment
lines — rather than by searching for the block's own opening sentence, because slicing on
`'`93.14` IS A PHYSICS VALUE'` pins two sentences the arms make no claim about just to reach the
one they do.

Doing that the obvious way, `head = '\n'.join(LINES[j:i])`, **silently took the three string tests
out of the corpus's adjudicated class.** The quote-pin instrument follows a haystack back to the
`src(path)` that read it; a re-join of a line list breaks that trace. Measured, both ways, on the
same arms:

| haystack built as | quote-pin sites the instrument reports in this file |
|---|---|
| `'\n'.join(LINES[j:i])` | **1** |
| `S[a:b]`, a slice of the file's own bytes | **6** |

So the arms were identical and green either way, and one of the two spellings had quietly left the
protection behind. The fix is to keep the AST for *where* and take the block as `S[a:b]` for *what*
— the line numbers decide the range, the file's own bytes are still the object. The six keys are
adjudicated in `corpus/quote_pin_baseline.tsv` as `DELIBERATE`, because `r8027` ordered a corrected
**sentence** and a reword should therefore redden the arm; the five target annotations that were
needed while the trace was broken have been **removed**, since `R*` decides them again.

This is worth one line to the others: a receipt can lose a gate's cover without failing anything,
and the only way to see it is to ask the instrument what it reports, which is a cheap call.

---

## ② — one base-ladder node at `Σ = 0.10`, both arms and both legs

`r8027` asked for one node, matched setting, the sum named before solving. Four solves landed:

| leg | arm | what it banked |
|---|---|---|
| polarisation | `lcdm` | `Dl` on 238 bins, `l_A = 301.574800` |
| polarisation | `cr` | `Dl` on 238 bins, `l_A = 301.694074` |
| lensing | `lcdm` | 9 bandpowers, `1.4130e-07 .. 2.7320e-08` |
| lensing | `cr` | 9 bandpowers, `1.2755e-07 .. 2.6220e-08` |

The ladder of record carries `0.06`, `0.15`, `0.3`, `0.45`, `0.6`. `0.10` falls strictly inside the
first gap and halves it: `0.09` becomes two of `0.04` and `0.05`. The massive species' share of the
budget comes out `0.00750248` on `lcdm` and `0.00784038` on `cr`, and the sum is still divided by
three at two sites, which is the registered impossibility this line has carried since `r7919`.

**Matched setting was checked as a diff, not asserted.** Against the ladder node of the *same arm*,
each point differs in the sum, in the four stepped parameters `r8018 ⓪` made a polarisation point
record, in `DNEFF` on the lensing leg — and in nothing else. The recombination block differs in **no
key on either leg**, which is the check that would have shown the node and the ladder are not on one
instrument whatever their filenames say.

### The control, which is the part that was not free

An existing ladder point re-solved here came back at `9.823436e-11` worst field against its banked
self. `r8002 Ⓑ⑤` measured this bank's self-consistency floor as exactly `0.0` — one tree, one
machine, the threads it had — and **this comparison holds none of those three**, so the residue is
not at the floor and the floor is not a tolerance. Reporting it and moving on would have been the
easy option. Instead:

| comparison | `Dl` | `Dl_TE` | `Dl_EE` |
|---|---|---|---|
| banked ladder → here | `2.322e-11` | `9.823e-11` | `1.218e-15` |
| the same point again, same tree, different thread count | `0.000e+00` | `0.000e+00` | `0.000e+00` |

The second row does two things at once. It makes `⓪`'s comment edit **inert as a measurement rather
than an assertion** — the tree before the edit and the tree after it give byte-identical spectra at
this point — and it shows this machine is deterministic here, so the first row is not run-to-run
noise. The earlier reading of the `TT`/`EE` asymmetry as *accumulation order* does not survive it
and is **withdrawn**: an accumulation difference would have appeared between these two solves.

That leaves exactly two candidates for the `9.823e-11`: the one commit between the banked tree and
the solving tree, or the environment the two solves ran in. The commit is settled by reading **both
blobs** rather than anyone's description of them — `git cat-file` each, AST-parse each, locate every
differing line against that file's own `_SWITCH_SNAPSHOT` span. Changed line ranges outside the
recording dictionary: **none**. A commit that only adds keys built from values the run has already
computed cannot move a spectrum.

⇒ **By elimination the residue belongs to the environment**, and that makes it a measured consequence
of this revision's own fingerprint finding rather than a second hypothesis: this container's
interpreter is not the one the tolerance class was swept on, and what that costs here is `1e-10` on
`TT` and `TE` with `EE` untouched at `1e-15`. It is also the right *form* for the warning already
routed to `69` — "the local green is weaker than it was" is supported; "the local green is wrong" is
not, and only the measurement could tell those apart.

⛔ **No third solve was run** to separate the two candidates on a checkout of the banked tree.
Reading two blobs is cheaper *and* stronger than re-solving, and the standing rule against
re-running a long job for reassurance binds a control as much as it binds anything else.

⚐ One operational note, because it cost an hour: the first attempt at the lensing `cr` point was
launched detached from this seat's task tracking and was reaped at about 58 minutes, five minutes
short of finishing, leaving no output and no exit line. Re-run under tracking it completed in
`3007 s` against the `lcdm` point's `6285 s` under four-way contention. A long solve belongs under
the tracking, not beside it.

---

## The correction this revision owes itself: an enumeration that counted the wrong class

`⓪` changed a comment in the instrument, which moves its git object name whether or not any number
moves. `Ⓐ④` was written to name the receipts that could redden from that, *before* calling the edit
inert. It matched `hash-object` and reported **three**.

**It was wrong, and CI found the member it missed.** `P15_the_composite_the_limit_reads_...` builds
the same object name from the same bytes with `hashlib.sha1(b'blob %d\x00' ...)` — a second spelling
of exactly the same behaviour, which the pattern never looked for. Two of that receipt's arms and one
of its pin-board figures went red on the scoped tolerance job at head `44312ef3bd`, after this
revision had reported the class enumerated.

Widening the sweep to both spellings does not find one more member. It finds **six**:

| | spelling |
|---|---|
| `P15_the_calibrated_case_on_the_ref…` | the hash built by hand |
| `P15_the_composite_the_limit_reads_…` | the hash built by hand |
| `P15_the_damping_scales_omega_m_res…` | the tool |
| `P15_the_epoch_retires_and_the_limi…` | the tool |
| `P15_the_fitted_comb_moves_nine_tim…` | the tool |
| `P15_the_recorded_parameter_widths_…` | the hash built by hand |

So the class was **twice** what the arm reported, and three members had never been looked at.
*Before two stretches are identified by a label, check how many-to-one the label is:* the label was
the behaviour, the pattern was one way of writing it, and the arm read the second as the first.

⛔ **The claim that followed the count is withdrawn.** It said none of the class requires the live
name to equal a banked digest. One did — in two arms and a pin board. The repair there is not a
re-pin to the new name, which would be the same defect one edit later; it is to stop asking whether
the *bytes* are the record's and start asking whether the *program* is: two files with identical
parse trees are the same program, because a comment is the one thing `ast` does not carry. A
default argument, a name or a test still cannot move without reddening the arm.

⚐ **And the deeper correction is that counting is not clearing.** An enumeration says which receipts
are in a class; only running them says whether the class is inert. All six are run on the live tree
here and all six are green — which is a different sentence from the one `Ⓐ④` used to imply, and it
is the one that was owed.

The same shape of defect, found the same way and repaired the same way, sits in
`P15_the_cr_arms_twenty_new_points_…`: its `Ⓕᵃᵃ` says what the matched rung carried **before**
`r8022`, a fact about a time, but counted whatever the bank held when it ran with only `r8022`'s own
two nodes removed. This revision banked a node at `Σ = 0.10` on that rung and the count read six, so
an arm about `r8022` went red for something `r8022` neither did nor could have known about. Adding
`0.10` to the exclusion list would redden again at the next node; the repair reads the **revision
stamp** off each bank directory and counts only what existed at or before `r8022`.
