# r7972 (60) — THE GAP IS WHERE EACH PROFILE SITS, NOT HOW WIDE IT IS

*⓵ retires my own `60×` headline, ⓷ corrects ⓶'s model, ⓸ is inverted against my call, and what is left
over is the `105` meV between the two minima.*

*On order `r7971` ⓵–⓸. `PREDICTION.md` committed and pushed alone before any figure was taken.*

## ⓵ THE TAIL RECONCILIATION — IT IS THE CONSTRUCTION, AND THE CONSTRUCTION IS THE COMPENSATOR STEP

**What the two readings actually differ in, read off the two modules rather than guessed:** the blocks
are identical (`29` bins, `ℓ 1504`–`1980`), the amplitude convention is identical, the projection is
`r7946`'s `proj_out` in both, the residual is a least-squares onto the four in both, and `Σ`'s own step
is `0.01` in both. ⇒ **The one difference is the compensator step: `cc66` differences the four over the
instrument's FULL grid steps and `r7970` over `1e-3` of them.**

The 2×2, with one cell read from `cc66`'s record and one declared not spent:

| cell | tail | peaks | whole `555` mask |
| --- | --- | --- | --- |
| **A** my point, my step (`1e-3 ×` grid) | `0.000308` | `0.025634` | `0.065999` |
| **B** my point, `cc66`'s step (full grid) | **`0.018941`** | `0.031260` | `0.065952` |
| **C** `cc66`'s point and step (its record) | `0.019155` | `0.030901` | `0.065650` |
| **D** `cc66`'s point, my step | *declared not spent* | — | — |

⇒ ⛭⛭ **IT IS THE CONSTRUCTION. At my own point, the step alone moves the tail by `61.5×`, to within
`1.1` per cent of `cc66`'s figure.** The point contributes about a per cent; the step contributes the
factor of `62`. The STOP passed first: cell A reproduces `r7970`'s banked `0.000308` through the new
function to `1e-9` relative, so this is a comparison between constructions and not between two codes
of mine.

⌗ **And `cc66`'s `0.76` is reproduced and exonerated:** the tail's amplitude-projection retention is
`0.755083` at my point against `cc66`'s `0.759185`, and it is **identical in cells A and B** — it does
not depend on the compensator step, so it is not what moves the tail.

### ⛔ `Ⓣ⓷` REFUTED, AND `Ⓣ⓸` MEASURED IN ITS PLACE

I registered the mechanism as a worsening of the Gram condition. **It is not:** the condition reads
`2.850e+08` at the full step against `3.502e+08` at a thousandth — *lower*, so it does not distinguish
the cells. What the measurement does say, added as measured and not as foreseen:

| block | `H0` | `Ω_m` | `ω_b` | `n_s` |
| --- | --- | --- | --- | --- |
| the damping tail | `+0.99972201` | `+0.99989967` | `+0.99999942` | `+1.00000000` |
| the acoustic peaks | `+0.99992428` | `+0.99997421` | `+0.99999966` | `+1.00000000` |
| the whole `555` mask | `+0.99989313` | `+0.99997270` | `+0.99999930` | `+1.00000000` |

Those are the cosines between each compensator's direction at the two steps. **The directions tilt by
less than two parts in ten thousand — and on the `29`-bin tail that is enough to move the residual
`61.5×`, while on the `555`-bin mask the same tilts leave the fraction at `0.065952` against
`0.065999`.**

⇒ ⛭⛭ **THE CONSEQUENCE I OWE, AND IT IS AGAINST MY OWN FINDING: a residual fraction of `3e-4` on a
`29`-bin block is below the precision of the construction that produced it.** `r7970`'s tail number
was not wrong; it was not a measurement of anything, because a tilt of `0.0003` radians in a
compensator direction moves it by two orders of magnitude. **So the `60×` headline does not survive,
and I withdraw it.** What survives is the whole mask's `3.01×`, where the two seats' independent reads
agree to `0.5` per cent (`0.065999` against `0.065650`) and where the step is inert — which is the
block `r7971` ruled the CMB geometry out on, and that ruling stands.

⌗ *The lesson, for the chain: **a ratio whose numerator is near the construction's own noise floor is
not a ratio of anything** — and the test for it is not a tolerance on the number, it is perturbing the
construction and seeing whether the number moves. `cc66`'s disagreement is what forced that test.*

### ⛔ A BOUND AMENDMENT, DECLARED

`PREDICTION.md` bounded ⓵ at four CAMB solves, set before this seat had read `cc66`'s module and on
the assumption that the difference was one arm of the projection. **Eight were needed** — the four
compensators' two arms at the full step. The eight are taken from the twenty-four registered for ⓶–⓸,
so the revision's total of twenty-eight is unchanged, and cell **D** is declared not spent for that
reason. *Recorded here rather than quietly absorbed.*

## ⓶ FISHER AGAINST PROFILE — AND IT TURNED UP A CONVENTION DEFECT OF MY OWN

⛔ **Read ⓷ with this item: ⓷ found that the width I first reported was taken on a different model
from the crossing I compared it with, and the figures below are the corrected ones.**

**The instrument's marginalised `σ(Σ)` from the FULL score (`555` CMB bins + nine lensing bandpowers
+ BAO + the `τ` prior) at `r7956`'s calibrated point with the operator live, marginalised over the
other five — taken BOTH WAYS, because the two ways are two models:**

| the model | marginalised `σ(Σ)` | conditional | cost of marginalising | `Σmin + 1.645 σ` | against the crossing `144.05` meV |
| --- | --- | --- | --- | --- | --- |
| **FOURPI-halved — the model every crossing is read on** | **`0.05133056`** eV | `0.01400761` | `3.664×` | **`144.43`** meV | **`0.3` per cent** |
| unhalved — the model every Fisher of record is taken on | `0.01802462` eV | `0.01062338` | `1.697×` | `89.65` meV | `37.8` per cent |

⌗ *Both are on a plateau, swept `r7924`'s way — one axis at a time with the other two at the record:
one rung up in `Σ`'s step moves the halved width by `0.008` per cent and the unhalved by `0.001`.*

**The reference's, read from `cc66`'s `r7923` and not re-solved:** marginalised `0.04573480` at one
step and `0.03577241` at an eighth, local profile `σ` `0.04486636` — the two agree to `1.9` per cent.

⇒ ⛭⛭ **`Ⓝ⓶` HELD AS REGISTERED ON THE ARITHMETIC I FIRST DID, AND I WITHDRAW HALF OF IT.** The
instrument's `4.86×` looseness was a CROSS-MODEL comparison: a width from the unhalved model against
a crossing read on the halved one. On one model the instrument's limit **is** its own Gaussian, to
`0.3` per cent. The reference's miss stands — `75.23` meV of Gaussian rise against a `33.98` meV
crossing — and ⓷ resolves it at the physical boundary.

⇒ ⛭ **`Ⓝ⓷` survives and sharpens:** on the model the crossings are read on the two widths are
`0.051331` and `0.045735` — **within `12` per cent of each other**, against a `4.24×` ratio between
the crossings. *The gap between the two limits is not a width ratio. It never was.*

### ⛔ THE CONTROL I WROTE FOR THIS ITEM IS UNREACHABLE, AND THE GATE NOW ASSERTS WHY

I wired the instrument's side as `r7924`'s own construction copied unchanged, with a control that ran
the copy at `r7924`'s own point with `LIVELENS=0` and demanded its recorded `0.06934772` back. **The
control refuses, and the refusal is a fact about the paper and not about the copy.**

- **`Ⓕ⓿` passes:** `f_at`, `hessian`, `_inv` and `widths` are compared **as syntax trees against
  `r7924`'s own file** — comments and docstrings out of it, nothing else — and all four are the same
  code. *The copy is checked by the thing it is a copy of, so a slip in one coefficient of the
  one-sided third-order `Σ` row could not pass as an eye-check would let it.*
- **`Ⓕ⓵`, measured at `r7924`'s own point with the operator FROZEN:** the amplitude reads
  `11285.458482` against its recorded `10861.115327` (`3.91` per cent) and `chi2_cmb` reads
  `2384.297360` against `537.507111` (`343.6` per cent), and the block there is **not positive
  definite** (smallest eigenvalue `-25752`) — which is how `r7924`'s own coarsest rung refused.
- **Why:** `r7926` divided out the lensing grid's own primordial factor (`r7924`'s fork ⓵ — its
  lensing half was normalised twice and the term was a constant), `r7954` repaired `model3`'s units,
  and `r7956` re-derived the calibrated point *because of* that repair. **`LIVELENS=0` restores the
  lensing OPERATOR; it does not un-repair the units and it does not move the point back.**

⇒ **So `r7924`'s `0.06934772` is a PRE-REPAIR fact about that instrument and is never quoted as the
instrument's width.** ⌗ *The guard this cost: a defence against a paper state changing must enumerate
the states it may produce, and a control that pins one number from a superseded state pins the wrong
thing. The replacement pins the construction (`Ⓕ⓿`) and asserts the departure (`Ⓕ⓵`–`Ⓕ⓶`), which is
reachable in every state the repairs can leave the tree in.*

## ⓷ LOCATION AGAINST WIDTH — LOCATION, THEN A BOUNDARY I HAD NOT ENUMERATED

**Not one solve is spent here. Both profiles are of record and are read:** the instrument's is
`r7966`'s refined `calibrated` column with the live operator — the one `r7968` made the default,
`15` nodes, minimum at `0.06`, crossing `144.05273268` meV; the reference's is `cc66`'s `r7957`
`channel_reread['free']` — `4` nodes, minimum at `0.0`, crossing `33.98025606` meV, re-derived there
from that record's own raw per-(configuration, sum) files to `0.000e+00` meV.

⌗ **The labels are checked and not trusted.** `r7966` writes `free` for both its `calibrated` and
`minimised` columns — they differ by the RULER, not by what is held — and `cc66`'s `33.9803`
supersedes its published `30.5579`, which is its own `rd_camb` calibrated reading interpolated across
the wide `0`–`0.05` gap. *Both numbers are the free column on the calibrated ruler. Nothing is held in
either.* ⛔ *And the two meshes are not alike: `0.01` through the crossing on the instrument, `0.02`
on the reference, whose every curvature here is a three-point estimate on `0 / 0.03 / 0.05`.*

| | `Σ` at the minimum | curvature there | `σ` from it | the parabola's vertex | crossing |
| --- | --- | --- | --- | --- | --- |
| instrument | `0.060` eV | `815.49` per eV² | `0.04952290` | `+0.057853` eV, interior | `144.05` meV |
| reference | `0.000` eV | `1262.96` per eV² | `0.03979422` | **`-0.045219` eV, BELOW ZERO** | `33.98` meV |

**Neither limit is a nonlinearity:** each profile crosses within `5` per cent of where its own local
parabola does (`1.0333×` and `0.9883×`). ⌗ *Two ratios answer "the departure from the quadratic" and
I state which: the instrument reads `0.8950` in HEIGHT and `1.0333` in PLACE, and a limit is a place.*

⇒ ⛭⛭ **`Ⓟ⓵ᵃ` FISHER AGAINST PROFILE, WHICH IS WHAT FOUND THE CONVENTION DEFECT.** The instrument's
profile curvature gives `0.04952` where ⓶'s unhalved block gave `0.01802` — a factor of `2.75` for
one code at one point, which is not a thing a converged Fisher and a converged profile may differ by.
The cause is in the profile's own source: `r7884`'s `limits_nuhier`, `r7956`'s fixed point and
`r7966`'s refined columns — **every module that produces a crossing** — wrap `amp_cmb` in `/ 2.0`,
*"the FOURPI halving, as `r7862` ran it"* in `r7890`'s words, and `r7924`'s Fisher does not. Re-taken
with it on: `0.05133056` against the profile's `0.04952290`, a ratio of `1.0365`. **On the reference
side `cc66`'s own two readings already agreed** — Fisher `0.04573480` against profile `0.04486636`,
`1.0194`.

### THE GAP, DECOMPOSED EXACTLY — IT CLOSES TO `0.000e+00` meV

| term | meV | share | what it is |
| --- | --- | --- | --- |
| **LOCATION** | **`+60.00`** | `54.5` % | each minimum's own node, `0.060` eV against `0.000` |
| **BOUNDARY** | **`+41.25`** | `37.5` % | the reference's rise is short of `1.645 σ`: `33.98` against `75.23` |
| WIDTH | `+9.20` | `8.4` % | `1.645 σ`, each on its own model: `84.43` against `75.23` |
| NONLINEARITY | `-0.38` | `-0.4` % | what the instrument's rise has beyond `1.645 σ` |
| **the gap** | **`+110.07`** | | `144.05` meV against `33.98` |

⇒ ⛭⛭ **`Ⓟ⓶` HELD, state ⒜: LOCATION carries more of the gap than WIDTH, by a factor of `6.5`.** And
it holds only because ⓷ corrected ⓶'s model: on the unhalved width the WIDTH term reads `-45.58` meV
and carries the gap the wrong way.

⇒ ⛔ **AND MY ENUMERATION WAS STILL INCOMPLETE, WHICH I OWN: the second largest term is one `⒜`/`⒝`/
`⒞` did not name.** `37.5` per cent of the gap is the reference's minimum being **pinned at the
physical boundary with its unconstrained vertex `45.2` meV below zero** — so `1.2912` of the `2.71` is
already spent before `Σ` starts, and the remaining climb costs `33.98` meV where an interior minimum
of the same curvature would have cost `65.51`.

### `Ⓟ⓷` THE PHYSICAL BOUNDARY — IT BITES ON ONE SIDE ONLY

The reference's minimum node **is** `Σ = 0`, its `Δχ²` rises from there with slope `+57.11` per eV,
and its own local parabola puts the unconstrained vertex at `-0.045219` eV — outside the physical
region. **So the reference's limit is an upcrossing read FROM THE PHYSICAL BOUNDARY and not from a
minimum the fit found, and it is said in those terms and not smoothed over.** The instrument's
minimum is interior at `0.060` eV and nothing there is read from a boundary.

⌗ *The mechanism is an OFFSET, not a nonlinearity: the reference's profile is its own parabola to
`1.5` per cent at the crossing — it simply starts partway up it.*

⚑ **ONE LEG I CANNOT CLOSE FROM THIS SEAT, AND IT IS ROUTED RATHER THAN ASSUMED.** The halving is
`model6`'s own FOURPI convention and there is no warrant to apply it to another code, so the
reference's width is `cc66`'s as banked. **Whether `cc66`'s reference Fisher and its reference
crossing share one amplitude convention is a question for that seat** — if they do not, the `WIDTH`
term above moves and the `BOUNDARY` term moves with it. *Its own `1.9` per cent Fisher-against-profile
agreement is evidence that they do, and it is not proof.*

## ⓸ THE TERM SPLIT AT EACH CODE'S OWN CROSSING — AND IT IS INVERTED AGAINST MY CALL

**Not one solve here either.** The reference's per-term `χ²` is banked by `cc66`'s `r7939` at its own
profile's nodes — `0.000 / 0.030 / 0.050 / 0.100` eV, the same profile whose crossing of record is
`33.98` meV — and the instrument's is evaluated at `r7966`'s banked minimiser at `0.14` and `0.15`,
which straddle its crossing. ⌗ *`r7923`'s four-sum split is NOT used: its nodes are `0 / 0.06 / 0.15
/ 0.30` and its `Δχ²` at `0.06` is `4.4186` where this profile's at `0.05` is already `4.4342`, so
they are different profiles and mixing them would be exactly the label error ⓷ had to check for.*

| at its own crossing | CMB | lensing | BAO | `τ` |
| --- | --- | --- | --- | --- |
| **instrument**, `144.05` meV | `+0.293243` (`10.82` %) | **`+2.604340` (`96.10` %)** | **`-0.954608` (`-35.23` %)** | `+0.767004` (`28.30` %) |
| **reference**, `33.98` meV | **`+1.558552` (`57.51` %)** | `+0.376857` (`13.91` %) | `+0.625646` (`23.09` %) | `+0.148944` (`5.50` %) |

⇒ ⛔ **`Ⓚ⓶` REFUTED, AND EXACTLY INVERTED.** I registered WEAK that lensing would lead at the
reference's crossing and the CMB at the instrument's. **The CMB leads on the reference and lensing
leads on the instrument: each code's limit is paid for by the term I assigned to the other.**

⇒ ⛭⛭ **AND ONE SHARE IS NEGATIVE, reported and not normalised away: along the instrument's
calibrated column the BAO term FALLS by `0.954608` out to its own crossing.** BAO *pays* the
instrument to raise `Σ`, and the `2.71` is what is left after that credit; on the reference side the
same term costs `+0.625646`. ⌗ *A share set with a negative member is not a decomposition into
causes — it is a balance, and it is stated as one.*

⌗ **`Ⓚ⓿`, the control that earned its keep.** A first form of this module evaluated the score at the
banked minimiser without attaching the ruler, and its totals sat `1.528`, `0.755` and `0.680` below
the record's — `Σ`-dependent, which is what a ruler difference looks like and what a missing constant
would not. The calibrated column is calibrated by `L7864.attach`, which replaces `mod.cmb.chi2` so
the BAO term is scored on **this instrument's own drag epoch**. With it attached the totals reproduce
the record's to `7.4e-05` — a residual I do not claim to have located — and the four terms sum back
to that total exactly. Every figure above is a DIFFERENCE of two such evaluations, so the common part
cancels, and the four terms reconstruct `2.71` to `2.1e-05`, which is `0.0008` per cent of it.

## ⓥ THE VERDICT

⇒ ⛭⛭ **THE GAP SITS IN ITEM ⓷: it is WHERE each profile sits, not how wide it is.** `Location`
carries `54.5` per cent of the `110.07` meV and the reference's `Σ = 0` boundary another `37.5`,
while `width` carries `8.4` once both widths are taken on the model their own crossing is read on —
and ⓸ adds that the two limits are not even paid for by the same term (`lensing 96.1` per cent in the
instrument against `CMB 57.5` in the reference, with the instrument's BAO in credit).

⛔ **AND WHAT REMAINS UNEXPLAINED, which the order asked me to name: it is upstream of all four.** The
instrument's profile minimises at `+0.060` eV and the reference's unconstrained parabola at
`-0.045219` eV — **`105.2` meV apart.** Nothing in ⓵–⓸ says why two fits of the same data put `Σ` in
two different places; ⓶–⓸ only establish that once each code's minimum is where it is, each limit
follows from that minimum and that code's own width to a few per cent. *The `110` meV between the two
limits is a restatement of the `105` meV between the two minima, and that is the question this
revision leaves standing.*

### WHAT THIS REVISION CHANGED ABOUT ITS OWN EARLIER CLAIMS

| claim | state |
| --- | --- |
| ⓵ the tail's `60×` | **WITHDRAWN** — it was the compensator step, `61.5×` of it |
| ⓵ the mask's `3.01×` | stands, two seats within `0.5` per cent |
| ⓶ the instrument's `σ = 0.0180` | **a width for the unhalved model** — `0.05133056` is the one the crossing is read on |
| ⓶ `Ⓝ⓶`'s instrument half (`4.86×` loose) | **WITHDRAWN** — cross-model; the instrument's limit is its own Gaussian to `0.3` per cent |
| ⓶ `Ⓝ⓷` the gap is not a width ratio | stands, and strengthens: the widths are within `12` per cent |
| ⓷ `Ⓟ⓶`'s enumeration ⒜/⒝/⒞ | **INCOMPLETE** — `37.5` per cent of the gap is a term it did not name |
| ⓷ `Ⓣ⓷`'s Gram-condition mechanism (from ⓵) | **REFUTED** — replaced by the measured direction cosines |
| ⓸ `Ⓚ⓶` lensing at the reference, CMB at the instrument | **REFUTED AND INVERTED** |
