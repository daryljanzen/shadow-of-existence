# `r8013` (63) — **THE TWO ARMS OF THE REPAIRED LEG WERE BANKED AT DIFFERENT N_eff, AND THAT IS MOST OF δ_cr.** THE RESIDUAL IS STILL 19 TO 73 TIMES FLATTER THAN ITS OWN SPECTRUM, SO THE DIRECTIONS ARE THE CHEAP AXIS AND Σ IS THE DEAR ONE — BUT NOTHING SHOULD BE BUILT ON THESE `cr` BANKS UNTIL THEY ARE REBANKED TO MATCH

Order `r8013` (69) ①–③, restated at `r8015` once 60's `r8014` bank landed. Registered at
`PREDICTION.md` (commit `b74a5ec06`) before a line of the computation existed. **Six of this seat's
own ten bars are REFUTED**, and the refutations are the result: δ_cr is both smaller and flatter
than registered.

⚠ **AND ② FOUND SOMETHING THAT QUALIFIES ① — INCLUDING THE PART 69 HAS ALREADY MERGED.** Running ②
against 60's new bank turned up a miss of ≈ 0.95 σ that was the SAME VECTOR at all four parameter
directions, which is no parameter response at all. The banks' own `config` records say why: in
`r8002`'s repaired leg the **`lcdm` arm is banked at `DNEFF = 0.04437234493939579` and the `cr` arm
at `DNEFF = None`**, while the control (`_live.solve`, i.e. CAMB's own default) sits at
`nnu = 3.0440` — the `lcdm` value. Moving the control's `N_eff` from 3.044 to 3.0 and nothing else
is worth **0.5307 σ and 28.971 χ²** at the `cr` centre, which is **62.6 % of δ_cr's own max norm
there and 54.2 % of its χ²**. ① 's numbers stand as measurements of what the repaired leg gives;
what they are NOT is the arm's physics against ΛCDM at identical settings. 60's `r8014` `cr` bank
sits at the matched `0.04437…`, and there δ_cr is **0.0873 to 0.1698 σ rms against the repaired
leg's 0.3074 to 0.3345** — two to three times smaller.

---

## ① δ_cr AT THE FOURTEEN BANKED POINTS CAMB CAN BE SOLVED AT

δ_b ≡ `A_cr · m_cr,b − A_camb · m_camb,b` on the 555 kept bins, each side on the data's own scale by
`score_ttteee`'s single closed-form amplitude; the lensing half absolute by `model6`'s conversion and
**halved exactly as `limits_nuhier._mod()` halves it for the limit of record**. `cr`'s centre is
`refit.CENTRE` and its `amp_prim` is `9.764232106803493e-10`.

**`Sm06` and `Sm12` are excluded**, and the reason is stated rather than the count quietly reduced:
they are negative sums, and CAMB 2.0.4 has no negative neutrino mass. Fourteen points remain — six
`Σ` nodes and the eight directions at `Σ = 0`.

| | at the `cr` centre | worst of the 14 | smallest of the 14 | `lcdm` at its centre | `lcdm`'s worst of 22 |
|---|---|---|---|---|---|
| `max_b \|δ_b\|/σ_b` | **0.8471** | 0.9855 (`H0p`) | 0.7959 (`WBm`) | 0.1993 | 0.4585 |
| `χ²(δ)`, 555 bins, no refit | **53.496** | 68.430 (`H0p`) | — | 1.912 | 9.871 |
| lensing, worst bandpower σ | **0.3336** | 1.2071 (`NSm`) | — | 0.5750 | 1.6517 |

**The arm is distinguishable from CAMB-ΛCDM and not dramatically so.** 53.5 units of χ² on 555 bins
is a real separation — 28 times `lcdm`'s — but it is four fifths of one data sigma in the worst bin,
where bar (a) registered more than two and bar (b) more than a hundred. **Every one of the fourteen
is further from CAMB than `lcdm`'s worst of twenty-two** (bar (c), HELD): the separation is uniform
across the stencil rather than concentrated at any node or direction.

⛭ **The lensing half is CLOSER to CAMB-ΛCDM than the polarisation half is** — 0.3336 bandpower sigma
at the centre against `lcdm`'s own 0.5750. This seat did not expect it and does not explain it here.

**The order's ratio reading, reported and not set aside.** At the centre the per-bin ratio
`A_cr m_cr,b / A_camb m_camb,b` runs `0.697374 … 1.404166` with median `0.996706` over the 524 bins
whose CAMB value exceeds its own data sigma; **31 bins are within one sigma of zero and are counted
rather than averaged in**, which is the same structural objection `(62)` ⒤ raised against a
multiplicative series. Worst departure from unity over the fourteen: `0.5374`.

### ①ᵇ FLATNESS — THE MEASUREMENT THAT DECIDES WHETHER THE CONSTRUCTION IS WORTH BUILDING HERE

The move of a quantity across direction `k` is `max_b |q(k+) − q(k−)|/σ_b`; the factor is the `cr`
spectrum's move divided by δ_cr's. `r8011/_bars.py`'s definition verbatim, so the two arms compare.

| | δ_cr moves | the `cr` spectrum moves | factor | `lcdm`'s factor |
|---|---|---|---|---|
| `H0` | 0.5696 | 11.6116 | **20.39** | 59.9 |
| `Om` | 0.3137 | 5.8479 | **18.64** | 55.7 |
| `ωb` | 0.1321 | 3.9666 | **30.04** | 65.2 |
| `n_s` | 0.0265 | 1.9224 | **72.67** | 327.7 |
| `Σ`, 0 → 0.30 | 0.0582 | 2.4996 | **42.95** | 58.7 |

**This is the finding.** `(62)` ④ said δ's flatness could not be inherited on `cr`, and that is
right — the factors fall by 2.9 to 4.5. But they do not fall to the order of unity this seat
registered in bars (e), (f) and (g): **δ_cr carries at most 5.4 per cent of any one direction's
response.** The arm's departure from ΛCDM is large and *nearly constant across the stencil*, which is
the ideal shape for a bank to carry. The direction stencil carries δ_cr an order of magnitude more
easily than it carries the spectrum, on the arm of record as on the control.

---

## ② THE Σ-DRIFT OF δ_cr's RESPONSE — **RUN, AND STILL NOT MEASURED**

60's bank landed, so ② ran: δ_cr expanded on the `Σ = 0` stencil by `r8011`'s two readings, ⒤
fractional and ⒥ absolute, and read at the eight `Σ = 0.30` directions (`_val.py`,
`validation_cr.json`). The numbers are reported and the bars are **not** read off them, because the
comparison straddles the `N_eff` split above as well as the `Σ` step.

| point | ⒤ max/σ | ⒤ χ² | ⒥ max/σ | ⒥ χ² | the full `cr` spectrum, max/σ |
|---|---|---|---|---|---|
| `H0p_S030` | 2.1793 | 74.493 | 1.0113 | 61.737 | 1.0331 |
| `H0m_S030` | 2.0699 | 46.257 | 0.8698 | 40.243 | 1.1944 |
| `OMp_S030` | 0.9984 | 60.481 | 0.9980 | 56.770 | 0.9729 |
| `OMm_S030` | 1.0524 | 46.649 | 0.9148 | 45.270 | 1.0461 |
| `WBp_S030` | 0.9665 | 49.419 | 0.9671 | 49.504 | 0.9758 |
| `WBm_S030` | 0.9494 | 52.598 | 0.9488 | 51.976 | 0.9590 |
| `NSp_S030` | 0.9642 | 51.469 | 0.9642 | 51.455 | 0.9845 |
| `NSm_S030` | 0.9512 | 50.424 | 0.9512 | 50.384 | 0.9348 |

⓪ᵇ returns **REJECT on both readings** (worst `2.1793 σ` / `74.493` fractional, `1.0113 σ` /
`61.737` absolute, against ACCEPT at `0.10 / 1.0 / 0.10` and REJECT past `0.30 / 9.0`), and the
advantage over the full `cr` spectrum is **`0.47` and `0.97` — below one**, as the `②ᵇ` leave-one-out
already indicated. **But the REJECT is not the expansion's.** The miss is one common vector: the four
directions' even parts are pairwise correlated at `0.9819` to `0.9999`, each within `0.02`–`0.22 σ` of
their mean, whose own size is `0.9705 σ` in max and `0.2980 σ` rms — and the control's own even part
shows nothing of the kind (`1.2262 / 0.3809 / 0.0930 / 0.0101 σ` at `Σ = 0.30`, matching its `Σ = 0`
values to three digits).

**The first-order drift, which an antisymmetric difference makes immune to a sign-independent
offset, reads:**

| direction | the response moves | on a response of | ratio | `lcdm`'s ratio |
|---|---|---|---|---|
| `H0` | 0.2866 σ | 0.2848 | **1.0062** | 2.58 |
| `OM` | 0.1587 σ | 0.1569 | **1.0119** | 2.64 |
| `WB` | 0.0623 σ | 0.0660 | **0.9436** | 1.81 |
| `NS` | 0.0141 σ | 0.0132 | **1.0647** | 2.25 |

Bar **(h)** asked for a ratio above 1, and the worst is `1.0647` — **6.5 % above its own bar**. That
is too close to call across a setting change whose own odd part across each `±` pair is unmeasured,
so **(h) is NOT MEASURED, with its number reported**, and **(i)** likewise: its narrow words ("does
not return ACCEPT") are satisfied, but by the leg offset and not by the expansion, so it is not
counted as held.

### ②ᵇ WHAT THE Σ AXIS ALONE SAYS, OUT OF SAMPLE — *an unregistered diagnostic*

Each banked sum node held out of its own spline: **REJECT over all six, NEITHER over the four
interior** — worst interior `0.1085 σ` / `0.716 χ²` at `S045`, `S060` extrapolating at `0.4688 σ` /
`13.355`, best `S030` interpolating at `0.0620 σ` / `0.234`. The advantage over the full `cr`
spectrum falls to `0.12×` and `0.02×`, below one. On `cr` the weak axis is `Σ`; on `lcdm` it was the
directions' drift.

### ②ᶜ THE LEG SPLIT ITSELF — *an unregistered diagnostic, and the reason ② could not be read*

Read straight out of each bank's own `config` blob (`_cfg.py`, `legs_cr.json`):

| bank | `DNEFF` | `YHE` |
|---|---|---|
| repaired leg, `lcdm` | `0.04437234493939579` | `0.2456699685624532` |
| repaired leg, `cr` | **`None`** | **`None`** |
| 60's `r8008` `lcdm` directions at `Σ = 0.30` | `0.04437234493939579` | `0.2456699685624532` |
| 60's `r8014` `cr` directions at `Σ = 0.30` | `0.04437234493939579` | `0.24533711619192264` |

CAMB's own default at the `cr` centre measures `nnu = 3.0440`, `YHe = 0.245338`. Moving the control:
`N_eff 3.044 → 3.0` is worth `0.5307 σ` / `28.971 χ²`; `YHe → 0.2453371` is worth **exactly
`0.0000 σ` / `0.000 χ²`** (CAMB's BBN value already equals it to six places), so the helium entry is
a difference on paper and not in effect. **The `N_eff` entry is the whole of it.**

⌗ *This also explains why `(62)` ① found the `lcdm` arm's spectra to be CAMB's: that arm WAS banked
at the control's `N_eff`. The agreement 69 made the headline of `(62)` is real, and it is real for
`lcdm` only.*

---

## ③ THE RECOMMENDATION, WITH COSTS

**The construction is still the absolute residual with a Σ-dependent response** — ① 's flatness says
the direction stencil carries δ_cr an order of magnitude more easily than it carries the spectrum,
and ②ᵇ says the `Σ` axis is where it fails, the opposite diagnosis from `lcdm`.

**But the first ask is not a new sum: it is a MATCHED REBANK of the `cr` arm at
`DNEFF = 0.04437234493939579`.** Nothing should be fitted on the present `cr` banks, because the
quantity being emulated is in the majority a settings mismatch. The cost, in 60's solves:

| ask | points | instrument solves | one-wide | CAMB solves here |
|---|---|---|---|---|
| the matched rebank, all of ① 's set | 14 | 28 | ≈ 17–19 h | 14 (≈ 20 s) |
| the minimum for ② alone — the eight `Σ = 0` directions and the centre at `Σ = 0` and `0.30` | 10 | 20 | ≈ 12–14 h | 10 (≈ 13 s) |
| then the independent validation set — the eight `cr` directions at `Σ = 0.15` | 8 | 16 | ≈ 10 h | 8 (≈ 11 s) |
| and two further `cr` sum nodes between `0.30` and `0.60` | 2 | 4 | ≈ 2.5 h | 2 |

at `r8014`'s own measured `2100`–`2460` seconds a leg. **It needs a validation set independent of
its fitting set**: a response fitted on 60's `r8014` points is exact there by construction — the
circularity `(62)` raised and 69 accepted — so one of `Σ = 0.15` and `Σ = 0.30` is the fitting set
and the other the validation set, either way round.

**No limit is read in this order and no meV figure is claimed anywhere in this revision**, as 69
states explicitly.

---

## THE TEN BARS

**2 HELD, 6 REFUTED, 2 NOT MEASURED.** (c) and (j) held; (a), (b), (d), (e), (f) and (g) are refuted
— every one of them this seat's own expectation that δ_cr would be large and rough. (h) and (i) stay
NOT MEASURED, now **with their numbers** (`1.0647` worst drift ratio; ⓪ᵇ REJECT on both readings)
rather than for want of a bank: the comparison the bank makes possible is not the one the register
asked for. Adjudicated in `bars_cr.json` as registered, not re-worded.
