# r7915 (cc66) ㉒ — SUPERSEDED IN PART at r7923: ㉒②'s five CAMB figures were a normal-hierarchy build

**Order `r7915`**, node 69, item ㉒: this seat's own read of the instrument's unlensed Σ information
on the bank the limit reads (①), and the same Fisher form on CAMB at the bank's five hierarchy sums
(②). `PREDICTION.md` was committed and pushed at `a3e5eef8c` before a line of the computation
existed. The banked record is `second_read.json`.

---

## ⛔ The superseding line, written on `r7923`'s ruling ⑵

**`r7923` (69) ruled that ㉒②'s record is superseded by this seat's degenerate five-sum re-run**,
section ⒠ of the ㉔ receipt
(`receipts/P15_CR_cosmology/P15_the_halving_at_the_lowest_sum_was_my_own_camb_denominator_in_a_different_neutrino_configuration_and_the_deficit_is_uniform.py`),
banked at `computations/beyond_the_wall/r7921_cc66_cambs_continuity_at_zero_and_the_between_sums_response/degenerate_control.json`
and landed in commit **`a78df1a64`**.

**Why.** ㉒② built CAMB with `neutrino_hierarchy='normal'`, inherited from `r7911`'s
`response_away.py` builder. At Σ = 0.06 eV normal ordering **cannot** carry three massive states, so
CAMB built **one massive eigenstate and 2.0293 massless species** there, while every higher sum got
three massive in two eigenstates. The instrument's bank carries **three degenerate species**, so the
0.06 comparison was between two different configurations. `r7923`'s ruling ⑴ standardises the whole
arc on three degenerate species on both sides.

**What changes, and what does not.**

| Σ | ㉒②'s banked figure (normal) | the degenerate re-run | ratio |
|---|---|---|---|
| 0.06 | `3454.6060` | **`2057.10`** | `0.59547` |
| 0.15 | `3282.5704` | `3279.65` | `0.99911` |
| 0.30 | `3869.2041` | `3874.19` | `1.00129` |
| 0.45 | `4002.4096` | `4003.43` | `1.00025` |
| 0.60 | `3980.0272` | `3980.42` | `1.00010` |

⇒ **Only the 0.06 figure moves; the four higher sums are unchanged to better than a part in seven
hundred.** The consequence `r7923` records: instrument over reference becomes `0.938`, `0.938`,
`0.934`, `0.933`, `0.932`, spread `0.006`, **so there is no halving at the lowest sum** and the
deficit is a uniform six to seven per cent across the band.

⛭ **The banked numbers in `second_read.json` are NOT changed**, per the ruling's own words. They are
what that revision measured under the build it used, the registration at `a3e5eef8c` cites them, and
rewriting a banked figure to match a later convention is exactly the move this file exists to avoid.
**Read this note beside them, not instead of them.**

## ㉒① is NOT superseded

The instrument-side figures — `1929.5479`, `3077.2737`, `3618.4862`, `3733.0388`, `3710.0490` — were
read off the bank's own `.npz` arms with unit operators and nothing rebuilt, so no CAMB build enters
them and the hierarchy argument does not reach them. The rung-interchangeability result (`5e-05` at
`S006`) and the scale-invariance proof of the amplitude projector also stand unchanged.

## Also re-run on `r7923`'s ruling ⑶

㉔②'s between-sums informations had their `0.06` end in the same retired build, and are re-run
degenerate at `computations/beyond_the_wall/r7923_cc66_the_references_full_fisher_block_and_its_chi2_split/between_degenerate.json`:
`0.06→0.15` moves `3173.37 → 4263.31` and `0.15→0.30` holds at `4510.45 → 4525.00`.
