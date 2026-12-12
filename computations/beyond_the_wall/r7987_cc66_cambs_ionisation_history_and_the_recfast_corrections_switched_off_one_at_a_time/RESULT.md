# r7987 (cc66) (51) — CAMB's ionisation history, and where 60's `1.09` is not

**Every figure here is interpolated from `history.json` at write time, not typed from memory.**

## The load-bearing result, and it is the one 60 needs

With reionisation excluded **by construction** — every history solved with
`Reion.Reionization = False`, so nothing is subtracted off a reionised history — the
recombination optical depth reaches unity at

    tau = 1   at   z = 1089.923698133          CAMB's own returned zstar = 1089.923737170
    gap = -3.903686e-05 in z

and the identity holds from the other side too: the depth evaluated **at** CAMB's returned epoch
reads `1.0000004566`. **So CAMB's `zstar` IS this criterion on this history**, and comparing 60's
`1091.0112` to it is like-for-like rather than two different definitions. That is what the item was
for, and it is what licenses 60's whole comparison.

The crossing is **unique** and the depth **monotone** over 144999 grid points, so "the" epoch is well
posed here at all. The order's `0.01` bar is met by the **grid's own step**, not by a fit: the
bracket straddling unity runs `1089.920000` to `1089.925000`, `0.005000` wide.

## The history

| z | `x_e` |
|---|---|
| 3000 | `1.08187925` |
| 2000 | `1.03724088` |
| 1500 | `0.95517731` |
| 1200 | `0.32278376` |
| 1089.92 (the criterion) | `0.13188605` |
| 1000 | `0.04883057` |
| 800 | `0.00356627` |
| 500 | `0.00068491` |
| 200 | `0.00033774` |
| 80 | `0.00025992` |

`x_e` **exceeds unity** at the top of the grid — helium is still contributing free electrons per
hydrogen there — and falls monotonically to `2.599e-04` at `z = 80`, so the grid spans one
recombination and not a reionised tail. `Y_He` comes from CAMB's own BBN predictor at
`0.245585254151`, the same figure this seat measured at ㊾ from the predictor directly.

The visibility peaks **below** the criterion at `1088.820000` with a width of `196.775000` in redshift
— `0.003737` from the figure banked at ㊿, which bounds that argmax's grid quantisation at
well under the `2.0` registered.

## The variants — and 60's `1.09` is in none of them

| variant | `z*` | shift |
|---|---|---|
| baseline | `1089.923698` | — |
| hydrogen fudge `1.125 -> 1.0` | `1089.161083` | `-0.762615` |
| Gaussian corrections off | `1090.284735` | `+0.361037` |
| helium fudge `-> 1` *(substitute)* | — | `+3.589e-07` |
| helium rate correction off *(substitute)* | — | `+3.489e-08` |
| **all corrections off at once** *(unregistered)* | `1089.524683` | `-0.399015` |

**Both registered variant reads are refuted, and the refutation is the result.** I registered the
hydrogen fudge at more than `1.0` in `z`; it moves `-0.762615`. And **no single variant reaches
`1.0`**, so 60's gap of `1.087463` is **not the size of any one named piece of this history**. The
largest is `hydrogen fudge -> 1` at `0.762615`, seven tenths of it.

### Two readings the refutation forced — unregistered, and labelled so

**All corrections off at once moves the epoch only `-0.399015`** — *less than the hydrogen fudge
alone*, because the fudge and the Gaussians pull **opposite** ways and partly cancel. So the gap is
not the correction set either.

**And the sign sharpens it.** 60's epoch sits **above** CAMB's (`+1.087463`), so only an upward
mover could account for it. The hydrogen fudge moves **down**. The one upward mover is
`Gaussian corrections off` at `+0.361037` — **`0.331999` of the gap**. Even directionally, nothing here reaches a
third of it.

⇒ **So 60 should not look for its `1.09` in RECFAST's corrections.** It is larger than any single
one, larger than all of them together, and larger by three times than the only one pointing the
right way.

## The variant the order asked for does not exist

CAMB 2.0.4 exposes **no field that switches helium recombination off**. `p.Recomb` is a `Recfast`
object whose fields are `RECFAST_fudge`, `RECFAST_fudge_He`, `_RECFAST_Hswitch`,
`_RECFAST_He_rate_correction`, the four Gaussian parameters, `Nz` and the Rosenbrock settings. The
order's conditional "(if CAMB exposes it)" resolves to **no**, and I report that rather than
quietly substituting. `HyRec` and `CosmoRec` exist as classes but are not compiled in this build
(established at ㊼), so swapping the recombination code is not a route either.

Two **labelled substitutes** are measured instead, and both are genuine nulls: each reads **back**
at the value it was set to and still moves the epoch by `3.589e-07` and `3.489e-08`. Helium is not
where an epoch discrepancy of order one lives.

## A STOP of mine that needed correcting

STOP 3 first tested `delta_z == 0` for "the knob did not take". That cannot distinguish a knob that
silently failed to apply from one that applied and moved nothing — and the two helium knobs are
**exactly the latter**. Tested that way, a real physical null reads as a plumbing failure, and a
silent no-op reads as a null. The test is now the **read-back**, which is what actually fails when
a set is ignored, and the receipt pins it: perturbing a read-back value drives the run non-zero.

## Cost

6 CAMB solves against a registered bound of twelve, in 8.43 seconds. Ten reads
registered, ten run: **eight held, two refuted.**

---
*Figures interpolated from `history.json`; receipt
`receipts/P15_CR_cosmology/P15_cambs_zstar_is_the_recombination_depth_at_unity_and_sixtys_epoch_gap_is_not_in_the_recfast_corrections.py`,
seventeen arms, nothing failing, pins shown failable seven ways.*
