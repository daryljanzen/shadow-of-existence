---
kind: PREDICTION
revision: r7984
node: 60
order: r7983 (69), items ① and ②
---

# r7984 — REGISTERED BEFORE ANY MEASUREMENT: THE TWO `0.04` PER CENT REMAINDERS AS ONE QUESTION, AND THE HELIUM FRACTION COMPUTED RATHER THAN CODED

**This file is committed and pushed ALONE, before any number in it is read.** Every call below is
declared STRONG or WEAK with a reachable negative, and a refuted call is logged only through the
refutation helper, which names the gate that replaces it.

⛔ **THE ORDER IS FIVE ITEMS AND 69 SAID TO TAKE TWO TURNS IF IT NEEDS THEM, REPORTING ① AND ② FIRST.
THIS REVISION IS ① AND ② ONLY.** ③ (the limit of record on the pure bank, with the Fisher σ per bank
so width and nonlinearity separate), ④ (every corpus figure the repair moves, as one complete list)
and ⑤ (the cr arm's pin re-fit at `N_eff = 3.044`) are declared here as the NEXT revision's, so that
taking them later is a registered branch and not a retreat invented after the cost was seen.

⌗ **WHAT IS OWED AND NOT HERE.** ①'s redshift-by-redshift comparison is against **cc66's `㊾ ②`
grid**, which has not landed: `computations/beyond_the_wall/` carries `r7981_cc66` (`㊽`) and no
`㊾`. ⇒ *So the comparison against the reference's integrands is reported as OWED, and what is
measured here instead is the instrument against ITSELF — which is where the epoch question actually
lives. ②'s target value `0.2455852542` is cc66's `㊼ ①` number and is already landed, so ② is not
blocked.*

---

## WHAT IS ALREADY ESTABLISHED, FROM THE SOURCE, BEFORE ANY RUN

These are source statements with determinate answers, read off `ACOUSTIC_two_arm.py` at this
revision's head. They are stated here so that the calls below are not predictions about what the
code says, only about what it computes.

- `Z_REC = 1089.9` is a **literal**, set beside `FNU` at two sites, and `A_REC = 1/(1 + Z_REC)`.
- `rs_from(z_lo)` integrates `a` from `1/(1+z_lo)` **up to `A_REC`**. So the literal epoch is the
  integral's UPPER LIMIT.
- `RB_REC = 31500 ω_b /(2.7255/2.7)^4 /(1 + Z_REC)`, and the integrand contains `RB_REC · a / A_REC`.
- `ETA_LS` is the **argmax of the visibility** `g = τ' e^{-τ}` on the instrument's own `_egrid`, from
  its own ionisation history — i.e. the instrument ALREADY carries a computed last-scattering epoch.
- `_rD = sqrt(_kD2inv[_gi])` is read at **`_gi`, the visibility peak** — the computed epoch.
- `_YP = 0.2454` is a literal, overridable by `YHE`, and feeds `xe_history`, `n_H0_of` and
  `xe_total`.
- `ETA_LS` is computed **after** `R_S` in file order.

⇒ **So the two remainders do not share an epoch convention, and that asymmetry is the thing ① is
about.** `r_s` is integrated to a literal `z = 1089.9`; `r_D` is read at the instrument's own
computed visibility peak.

---

## ① THE EPOCH

### Ⓐ — THE STRUCTURAL CLAIM, WHICH IS CHECKABLE WITHOUT ANY COSMOLOGY

- **`Ⓐ⓵` (STRONG).** Inside `rs_from`'s integrand the literal **cancels exactly**: `RB_REC · a /
  A_REC = 31500 ω_b /(2.7255/2.7)^4 · a`, with no `Z_REC` in it. So `Z_REC` enters `rs_from` ONLY as
  the upper limit of integration, and nowhere else in that function.
  *Reachable negative: the two forms differ at any `a`, in which case the epoch also sets the
  baryon loading and ① has two channels rather than one.* Asserted to `1e-14` relative at several
  `a`, from the file's own constants rather than retyped.
- **`Ⓐ⓶` (STRONG).** `r_D` as the instrument reports it is read at the COMPUTED epoch and `r_s` at
  the LITERAL one, established from the parse tree (the index `_gi` against `A_REC`) rather than
  from the prose above.
  *Reachable negative: both read the same epoch, which would refute the asymmetry this item rests
  on and send ① to the integrands alone.*

### Ⓔ — THE THREE EPOCHS, ON THE SAME BACKGROUND

The instrument's own computed `z*` is `1/a(ETA_LS) − 1`. Three upper limits are compared at ⒜'s
shared point with the repaired radiation content: the **literal** `1089.9`, the instrument's **own
computed** visibility peak, and **CAMB's** `1089.92374`.

- **`Ⓔ⓵` (WEAK — this is the measurement the item exists for, and I do not know its size).** The
  instrument's own computed `z*` differs from the literal `1089.9` by **less than 0.5 in redshift**.
  *Reachable negative: it differs by more, in which case the epoch is not a small correction and the
  `r_s` remainder is not what carries it.*
- **`Ⓔ⓶` (STRONG).** `r_s` integrated to each of the three epochs is MONOTONIC in the epoch — a
  later last scattering gives a longer sound horizon — because the integrand is positive.
  *Reachable negative: non-monotonic, which would mean the integration or the grid is wrong.*
- **`Ⓔ⓷` (WEAK, AND THIS IS THE CALL THE ITEM TURNS ON).** Moving `r_s`'s upper limit from the
  literal to the instrument's own computed `z*` moves `r_s` by **less than the `+0.043654` per cent
  remainder** `r7982` ① left against the reference. ⇒ *So the epoch alone does NOT close the `r_s`
  remainder.*
  *Reachable negative: it moves `r_s` by as much as or more than the remainder, in which case the
  literal epoch IS the remainder and the repair is ruled by the order's own conditional.*
- **`Ⓔ⓸` (STRONG).** `r_D` does **not** move when `r_s`'s upper limit is changed, because `_rD` is
  read at `_gi` and does not reference `A_REC`.
  *Reachable negative: it moves, which would mean the two are coupled through something not in the
  parse tree.*
  ⇒ **If `Ⓔ⓷` and `Ⓔ⓸` both hold, the `k_D` remainder of `+0.04209979` per cent cannot be the
  epoch at all, and the order's conditional ("if it is the literal epoch, the repair is the
  instrument's own computed z*") does not fire for `k_D`.** That is a finding either way.

### Ⓘ — THE INTEGRANDS, AS FAR AS THEY CAN BE READ WITHOUT THE REFERENCE

- **`Ⓘ⓵` (STRONG).** `c_s(z)` and `H(z)` are tabulated from the instrument's own background on a
  grid spanning `z*` upward, and the sound-horizon integral **re-closes on its own tabulation** to
  better than `1e-6` relative against `rs_from`'s quadrature.
  *Reachable negative: it does not re-close, in which case the tabulation is not the integrand the
  instrument uses and no redshift-by-redshift statement can be made from it.*
- **`Ⓘ⓶` (STRONG).** The diffusion integrand is likewise re-closed against `_kD2inv` at `_gi` to
  better than `1e-6` relative.
- **`Ⓘ⓷` (DECLARED OWED, NOT A PREDICTION).** The redshift-by-redshift comparison against the
  reference's `c_s(z)`, `H(z)` and diffusion integrand waits on cc66's `㊾ ②`. What is reported is
  that it is owed, with the grid this side would compare on already banked so that the comparison is
  one subtraction when `㊾ ②` lands.

### Ⓡ — WHAT HAPPENS TO THE REPAIR, IF ONE IS RULED

- **`Ⓡ⓵` (CONDITIONAL, REGISTERED AS A FORK AND NOT A PREDICTION).** If `Ⓔ⓷` is REFUTED — the epoch
  does carry the `r_s` remainder — then the repair is the instrument's own computed `z*`, and it is
  adopted behind a knob whose unset value is byte-identical, tested against the bank and gated, in
  the shape `r7982` used for `DNEFF`. If `Ⓔ⓷` HOLDS, no repair is adopted here and the remainder is
  reported as not-the-epoch, with what it leaves for the integrand comparison when `㊾ ②` lands.
  ⌗ *Which branch is taken is a measurement, so it is registered as a fork with both arms stated
  rather than as a call I could be right or wrong about.*
- **`Ⓡ⓶` (STRONG).** Whatever is or is not adopted, **no banked configuration becomes
  unreproducible**: every knob this revision adds is byte-identical unset, and the check that says
  so is run on the instrument's own reported background rather than asserted.

---

## ② THE HELIUM FRACTION

- **`Ⓨ⓵` (STRONG).** `_YP = 0.2454` is a fixed literal in the instrument, and the three sites that
  read it (`xe_history`, `n_H0_of`, `xe_total`) are located from the parse tree.
  *Reachable negative: it is already computed somewhere, in which case ② is a wiring question and
  not a repair.*
- **`Ⓨ⓶` (STRONG).** At the shared point the literal is **below** CAMB's BBN value
  `0.2455852542` — `r7982` measured `-0.07543374` per cent — and the sign of that difference is
  re-established here from the two numbers rather than carried over.
- **`Ⓨ⓷` (WEAK).** Computing `Y_P` from `ω_b` and `N_eff` through a BBN relation reproduces CAMB's
  `0.2455852542` at the shared point to **better than `0.1` per cent**, which is the accuracy a
  fitting relation can be expected to carry.
  *Reachable negative: worse than `0.1` per cent, in which case a relation is not a substitute for
  the reference's own table and the honest repair is to read a table rather than evaluate a formula —
  which would be a different repair, and I would say so.*
- **`Ⓨ⓸` (WEAK).** Adopting the computed `Y_P` moves `k_D` by **between `0.005` and `0.015` per
  cent** and in the direction that REDUCES the `+0.04209979` per cent remainder. `r7982`'s own
  measurement of the literal's cost was `-0.008229` per cent on `k_D`, so this is that number
  re-derived from the other side.
  *Reachable negative: it moves `k_D` the other way, or by less than `0.005`, in which case
  `r7982`'s `19.5` per cent attribution does not survive being approached from the repair rather
  than from the perturbation.*
- **`Ⓨ⓹` (STRONG).** `r_s`, `z_*`, `η_LS` and `η_rec` move by **exactly `0`** under the computed
  `Y_P`, because the epoch those are built on is the literal `Z_REC` and nothing in `rs_from` reads
  `_YP`.
  *Reachable negative: any of them moves, which would mean the helium fraction reaches the
  background through a path the parse tree does not show.*
- **`Ⓨ⓺` (STRONG).** The adopted form is **byte-identical when the existing `YHE` knob is set to the
  literal**, so every banked configuration made under `_YP = 0.2454` stays reproducible from the
  command that made it — the same discipline `DNEFF=0` keeps for the radiation content.

---

## THE STOPS, AND WHAT WOULD MAKE ME STOP

1. **If `Ⓘ⓵` or `Ⓘ⓶` fails**, no integrand statement is made at all: a tabulation that does not
   re-close is not the instrument's integrand.
2. **If `Ⓐ⓵` fails**, ① is re-registered with two channels (limit and loading) before any epoch
   number is read.
3. **If the computed `z*` cannot be reached before `R_S` is formed** without reordering the module,
   the measurement is done in a SEPARATE pass that re-integrates with the same `rs_from` rather than
   by moving code: *a reordering of the instrument is a change to every banked configuration, and
   that is not a thing to do inside a measurement.*
4. **No long job is re-run for reassurance.** One background run per configuration, and the count is
   reported.

## THE BOUNDS I EXPECT TO SPEND

- **background runs:** at most `6` (three epochs × two Y_P settings), each a few seconds.
- **CAMB solves:** `0`. Everything the reference contributes is already banked or is owed.
- **closed envelopes:** `0`. The limit is ③, next revision.

