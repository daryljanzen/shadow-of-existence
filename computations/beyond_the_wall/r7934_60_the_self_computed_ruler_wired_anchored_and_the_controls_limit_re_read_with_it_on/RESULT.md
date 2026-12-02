# r7934 (60) — the self-computed ruler wired, anchored, and the control's limit re-read with it on

Order `r7933` (69), items ① and ②. Registered in `PREDICTION.md`, pushed before the first number.

---

## ⓿ THE CORRECTION OWED UPWARD, AND IT IS THE MOST IMPORTANT THING IN THIS REVISION

**The order prices information that the limit of record was never missing.** `69` ordered this
switch because the control's ruler was taken to be frozen, and because `r7926`'s split showed the
BAO term almost flat in the sum — `14.484 → 14.463` from `0` to `0.30` eV. Both halves of that
ground are this seat's error, and `split_by_ruler.py` measures each.

**⓵ Neither column of the limit of record evaluates a frozen ruler.** `RDFIX` — the frozen mode —
appears nowhere in `r7884/limits_nuhier.py`, `r7870/envelope_closed.py` or `r7864/limits.py`, and is
unset in the limit's environment. The two columns take their rulers from somewhere else entirely:

- the **minimised** column minimises `χ²` over `r_d` at every point, through
  `model3.chi2_bao`'s spline over `bao_direct`;
- the **calibrated** column takes `r7864`'s banked `rd_grid_nufd.npz`, which is
  `r_d(ω_m, ω_b, Σ)` on a `17×9×7` grid — **already a function of the sum and of the parameters** —
  and across every point `split_by_ruler.py` reads it at, its own clip counter stays at `0`, so it
  is interpolating and not saturating. `limits_nuhier.py` builds that `Ruler` once and `attach`es it once, both read
  off the parse tree.

**⓶ `r7926`'s split read a model with no ruler attached at all.** `limit_split.py` makes **0**
`attach` calls and **5** `mod.chi2` calls, so its BAO column is the *unattached* model's. On the
attached model — the one the limit of record actually scored — the BAO term spans **`0.959285`**
across the four nodes where the unattached one spans **`0.021161`**: a factor of **45**. *The number
that made the switch look necessary is a number about a model the limit never used.*

**⓷ And the banked grid is a good ruler, not a placeholder.** At the control's fixed point its own
sum trend is `+0.532181` per cent over `0.30` eV against the reference's `+0.530739` — agreement to
**`0.2717`** per cent of the trend, against the self-computed ruler's `0.9448` per cent. Its level
sits inside **`0.1220`** per cent of the reference's at every node, **with no anchoring at all**,
where the self-computed ruler needs a `2.585` per cent anchor to get there.

⇒ **So the defect is mine and not the order's, and the switch is an improvement to a different
column than the one the order names.** What `RDSELF` can reach is settled next.

---

## ⓵ THE SWITCH REACHES ONE COLUMN, AND IT IS NOT THE CALIBRATED ONE

`r7864/limits.py`'s `attach(mod, ruler, M3, DI)` **assigns** `mod.cmb.chi2 = chi2_cal`, and
`chi2_cal` calls `DI.chi2_bao(...)` on its own ruler's `r_d`. `model3.chi2_bao` — where `RDSELF`
lives — is never reached on that column. *So the calibrated column cannot see this switch, and the
registered `Ⓐ⓷` (a move of `1` to `30` meV in the calibrated crossing) is refuted by construction
rather than by a reading: the move is exactly zero, and `limit_rdself.py` measures it as a control
on the switch's inertness rather than asserting it.*

And on the column the switch does reach, it does not price a frozen ruler either: that column was
**minimising** over `r_d`, so a computed ruler can only raise its `χ²`. **With `RDSELF` on, the
minimised column stops being a minimised column and becomes a third thing — a computed-ruler
column** — and the direction its limit moves is a question about the SHAPE of that rise, not about
information being restored.
