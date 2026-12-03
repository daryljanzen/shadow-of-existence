# r7936 (60) — the lensing half's Σ response located stage by stage, and it is not lost

Order `r7935` (69), items ①, ② and ③. Registered in `PREDICTION.md`, pushed before the first number,
with the disclosure of what `cc66`'s `r7925` record had already shown this seat.

---

## ⇒ THE ANSWER TO THE ORDER, FIRST

**The instrument does not lose the sum's suppression of `C_L^φφ` — not in the bank, not in the
units, not in the operator, and not in the amplitude.** It carries it at every stage, and it
carries it *slightly more strongly* than the reference does on the largest scales. ⇒ So the order's
default hypothesis — *"the model does not yet carry the free-streaming suppression into the lensing
potential, or loses it in the operator"* — is **refuted at every stage of the chain**, and the
`+14.11` against `-0.71` that the order reasons from cannot be a missing suppression.

**What it is instead:** the `-0.71` is a reading *along the profile*, where the other five
parameters are re-optimised at every node. At the control's **fixed** point the same term gains
**`+6.7203`** of `χ²` — `2.48` times the `2.71` a limit is — where along the profile it gains
`-0.7071`. **The two differ in sign and by a factor of `9.5`.** The suppression reaches the score;
the fit then spends it.

---

## ⓵ STAGE (a) — THE BANK CARRIES THE FREE-STREAMING SUPPRESSION, AND CARRIES IT SCALE-DEPENDENTLY

`d ln C_L^φφ / dΣ` on the bank's own bytes, at the four sums, per bandpower:

```
     Σ     L=28     L=64     L=106    L=151    L=195    L=240    L=286    L=331    L=377
  0.00   -0.2290  -0.2370  -0.2498  -0.2640  -0.2756  -0.2837  -0.2893  -0.2924  -0.2968
  0.06   -0.2424  -0.3037  -0.3403  -0.3649  -0.3818  -0.3929  -0.4006  -0.4047  -0.4111
  0.15   -0.2260  -0.3346  -0.4005  -0.4404  -0.4661  -0.4825  -0.4939  -0.5002  -0.5090
  0.30   -0.1014  -0.2015  -0.2990  -0.3644  -0.4066  -0.4340  -0.4528  -0.4647  -0.4765
```

**Negative on all thirty-six entries, and its magnitude grows MONOTONICALLY with `L` at every
sum** — which is the free-streaming signature itself: power is erased below the free-streaming
scale, so the suppression deepens toward small scales.

⛭ *Asserted as a monotone sequence at every sum rather than as a comparison of the two ends: a
two-end test passes on a sequence that dips in the middle, and a dip is exactly what would say the
suppression is not scale-ordered.*

## ⓶ STAGE (a) → (b) — THE UNITS DIVISION CANNOT CHANGE A Σ RESPONSE, AND DOES NOT

Worst difference across all thirty-six entries: **`9.498e-14`**. The four sum nodes carry one
declared primordial factor, `8.404284135e-10`, and `model6._units` refuses a grid whose sum nodes
carry more than one — so this is nearly a theorem rather than a measurement, and it is asserted as
the theorem plus the refusal that enforces it.

## ⓷ STAGE (b) → (c) — THE AMPLITUDE, AND THE MECHANISM THIS SEAT REGISTERED IS REFUTED

```
     Σ      amp_cmb            d ln amp / dΣ
  0.00    5.423956826e+03         -0.01815
  0.06    5.418333197e+03         -0.01662
  0.15    5.410369077e+03         -0.01650
  0.30    5.395212398e+03         -0.02211
```

⛔ **I registered the amplitude as RISING with the sum** — the CMB half's own spectra fall with Σ,
so the closed-form fit should compensate. **It falls**, by about two per cent per eV at every node.
So it cancels *none* of the bank's suppression: it **deepens** it, by a median `5.01` per cent.

`pp_model` is a product, so stage (c)'s response must be stage (b)'s plus the amplitude's — asserted
and measured at **`9.259e-14`**, which is what makes this a decomposition rather than a story.
⇒ **Stage (c) therefore carries the whole of stage (a)'s fall.** The chain loses nothing.

## ⓸ AGAINST THE REFERENCE — ONE SPLINE ON BOTH SIDES, AND THE SHAPES PART AT LOW `L`

The ratio `(d ln C/dΣ)_instrument / (d ln C/dΣ)_reference`, both sides' four banked rows through the
same cubic spline so the comparison is of the instruments and not of two stencils:

```
     Σ     L=28     L=64     L=106    L=151    L=195    L=240    L=286    L=331    L=377
  0.00   1.0958   1.0342   1.0144   1.0133   1.0140   1.0047   0.9956   0.9826   0.9767
  0.06   1.2614   1.1088   1.0375   1.0070   0.9901   0.9760   0.9658   0.9537   0.9505
  0.15   1.4897   1.2138   1.0952   1.0390   1.0064   0.9845   0.9700   0.9552   0.9508
  0.30   2.4723   1.7068   1.3942   1.2447   1.1604   1.1040   1.0662   1.0349   1.0165
```

⛔ **The band registered at `[0.5, 2.0]` is refuted at exactly ONE of thirty-six entries** — the
lowest bandpower at the largest sum, `2.4723` — **and the locus is the finding.** The ratio falls
from the lowest `L` to the highest at every sum, monotonically at every nonzero sum (the zero row
has one rise of `7.17e-04` in a run spanning `0.1192`). ⇒ **This instrument suppresses the LARGEST
scales more than the reference does and meets it at the smallest.** The two suppressions differ in
*shape*, not by a factor — and the excursion grows with Σ, so it is the place a repair would start.

⌗ The LEVEL ratio is **reported and not registered**, because this seat had already seen it: band
means `1.031385`, `1.031170`, `1.030141`, `1.023150`. The instrument sits about three per cent above
the reference and that offset barely moves with the sum.

## ⓹ ITEM ③ — THE MASS ENTERS THE BANK'S GROWTH, SCALE-DEPENDENTLY

`phiphi.clpp` builds `growth_kdep.GrowthKDep(mnu_ev)`, so the mass is in the growth and not only in
the background. Measured through the module's own `ratio(k, a, a_ref)` — which its docstring names
as *"what the lensing potential is actually carried by"* — from Σ = `0` to `0.30` eV:

| `k` (h/Mpc) | suppression |
|---|---|
| `0.005` | `-4.1681` per cent |
| `0.300` | `-7.9086` per cent |

with `f_nu = 0.02250686` at `0.30` eV and `0` at zero, and a free-streaming scale
`k_fs(a=1, m_each=0.10 eV) = 0.05202195`. ⇒ **Nothing is missing from the bank's growth.** The
order's item ③ asked what is missing if massive species do enter; the answer is that they enter, and
the place the two instruments differ is the `L`-shape of ⓸, not the presence of the physics.

⌗ *Compared through `ratio` and not through `g_of`: `g_of` is on "the quadrature's own
normalisation", so a ratio of two instances' `g_of` would be a ratio of two normalisations as much
as of two growths — the same category error as comparing a raw span with a projected one.*

---

## ⓺ THE DRIFT CLAUSE — WHAT IT MEASURES, AND THAT THE NUMBER IS CARRIED BY PROSE ALONE

**In plain words.** Each of the nine bandpowers, taken alone, implies the one normalisation that
would put this instrument's `C_L^φφ` shape exactly on that bandpower's measured value,
`A_i = data_i / shape_i`. If the shape were right those nine numbers would agree up to noise. The
"drift" is how far apart they are across `L`. ⇒ **It is a statement about the SHAPE of the predicted
potential power, not about its amplitude, and an amplitude fitted to the bandpowers cannot remove
it.**

⛔ **And the figure cannot be reproduced.** The two modules that assert it — `lensing_informative.py`
and `model6.py` — state it in their docstrings and **compute nothing like it**: it appears in no
numeric constant of either file's code, read off their parse trees. The record that carries its
companion figure holds no drift of any kind. Measured as the words describe it, end to end across
`L = 28`–`377`:

| grid | end to end | spread | monotone |
|---|---|---|---|
| `r7846`'s own default grid, Σ = 0 | `+26.0313` per cent | `64.5155` per cent | **no** |
| the bank the limit reads, at the control's point | `-14.3511` per cent | `35.0760` per cent | **no** |

Neither is `49.8`; one has the opposite sign; and **"monotonically" is false on both**, which is a
statement about the quantity's shape and cannot be a matter of definition. The companion figure IS
reproducible — `16.389449912869942 / 8 = 2.048681` — so the pair was not simply left uncomputed.

⚠ **The systematic itself is real and large**, so what is refused is the figure and the word, not
the caveat: the nine implied normalisations spread by `64.52` per cent on `r7846`'s grid and
`35.08` per cent on the bank the limit reads.

**⇒ The restatement this revision proposes, in reproducible terms:** *the nine bandpowers scored
against this instrument's own shape give `χ²/dof = 2.049` at their own best normalisation, and the
normalisation the nine imply one at a time spreads by `35.1` per cent across `L = 28` to `377` on
the bank the limit reads — a shape systematic, not an amplitude one, and one an amplitude fitted to
the bandpowers cannot remove.*

---

## ⌗ WHAT THE COMPOSITE IS, AND WHY IT IS REBUILT HERE

`.gitignore` excludes the limit's own assembled grid directory, so this revision **rebuilds it from
the tracked banks**, on the limit module's own `NEW_TAGS`/`CARRY_TAGS` and bank names read off its
parse tree, and asserts every assembled file byte-identical to the tracked bank file it came from —
`30` pp points, `0` mismatches. The four sums come from two banks: `S000` from the `nufd_only` bank
and `S006`, `S015`, `S030` from the `nuhier` one, which is the composite the limit reads and is
stated rather than left to be inferred.

---

## WHAT IS NOT CLAIMED

- ⚠ **No repair.** `69`'s order says repairing is the next revision once the place is named; the
  place named here is the `L`-shape of the suppression at low `L` and large Σ, not an absence.
- ⚠ **One arm, one configuration:** the `lcdm` control, and `cc66`'s rows at `cc66`'s own point —
  which is why ⓸ was registered WEAK.
- ⚠ **The separable approximation stands.** The `φφ` grid's parameter directions sit at Σ = 0, so the
  parameter response is carried Σ-independently. This revision measures the Σ response and does not
  touch that approximation.
- ⚠ **`cc66`'s rows are read as committed** and nothing here re-derives them.
- ⚠ **Why the fit spends the suppression is NOT measured here.** `r7926`'s `Ⓣ⓷` already showed the
  other five parameters absorbing almost all of this term's preference along the profile; which
  parameter absorbs it, and whether the reference's fit can absorb it the same way, is the next
  question and is not answered.
- ⚠ The `χ²/dof` on the nine bandpowers and the shape systematic stand, now in reproducible terms.
- ⚠ **The arm of record still waits** on a control that agrees with the reference like for like, and
  `72`'s batch waits on the arm.

⌗ `69`'s note is **carried**: an erratum appended to `r7932`'s record says that at full precision
the worst-agreeing elasticity there is `ω_b` and not `H0`. The under-three-per-cent conclusion
stands.

---

## WITHDRAWAL, ADDED AT `r7946` ON 69's STANDING RULING

`Ⓐ⓵` asserted that the bank's own `d ln C_L^φφ/dΣ` grows **monotonically with `L` at every sum**.
That clause is now withdrawn **at `Σ = 0` and nowhere else.**

`r7942` found that the banked lensing bandpowers carry a quadrature floor; `r7944` ④ showed that a
perfectly coherent level error cancels **exactly** in a derivative across the four sums, because the
spline's derivative weights sum to zero, so only the part that varies ACROSS SUMS survives; and
`r7946` ① measured that incoherence from two tightened points at `8.363217e-05`.  Propagated by each
sum's own `Σ|w|` that is a bound of `0.005947` at `Σ = 0`, `0.001422` at `0.06`, `0.002904` at
`0.15` and `0.008177` at `0.30`.

This row's finest adjacent step at `Σ = 0` is `3.130872e-03` — **inside** the bound there.  At the
three nonzero sums the finest steps are `4.0958e-03`, `6.2927e-03` and `1.1754e-02`, each clear of
its own bound.  So the ordering stands at every nonzero sum and is not resolvable at zero.

**What the withdrawal does not touch.**  The response's NEGATIVITY on all thirty-six entries stands:
its weakest entry is `0.101429`, which clears the largest of the four bounds by a factor of `12.4037`.
The ratio's own adjacent ordering at the nonzero sums stands.  And every end-to-end fall stands, at
every sum, by at least a factor of `20.04` — which is the form this revision's finding was restated
in at `r7936` itself.
