# r7941+cc66 — ㉜ REGISTERED BEFORE COMPUTING

Order `r7941` (69), item ㉜. Committed **alone and pushed before a line of the computation exists.**

In Fisher form at my fixed point, Σ's correlation with `H0`, `Ω_m`, `ω_b`, `n_s` and `τ` (τ as the
amplitude degeneracy) for four cases: the **CMB** term alone, the **lensing** term alone, the
**BAO** term alone, and **combined**. The combined row should reproduce `r7938`'s
`−0.49 / +0.37 / +0.11 / +0.24`.

## ⌗ WHAT IS REUSED, AND WHAT IS NEW

`r7923`'s `fisher7.py` already builds a central-difference Hessian with the Σ step validated on a
four-rung ladder, and its `chi2_at` already computes `c2c`, `c2l`, `c2t` and `c2b` **separately from
one cached CAMB solve**. So the four cases cost ONE set of evaluations, not four: the same 73 points
of a 6×6 Hessian serve all of them. That is the whole reason this is affordable.

Parameters are `(Σ, H0, Ω_m, ω_b, n_s, τ)` — six, not `r7923`'s seven. The order says τ stands as
the amplitude degeneracy, so `A` is not a seventh free direction here.

⚠ Adopting `60`'s practical note from `r7941`: the threads are pinned to one per process
(`OMP_NUM_THREADS=1` and its siblings) before numpy is imported.

## ⛔ THE PROBLEM I CAN SEE BEFORE COMPUTING, AND HOW IT IS HANDLED

A correlation is read off the **covariance**, `F⁻¹`. But a single term need not constrain six
directions, and the BAO term provably does not: `DI.chi2_bao(h0, om, rd_camb, E_stack)` takes only
`H0`, `Ω_m` and the drag ruler. `n_s` and `τ` reach it through **nothing at all** — not weakly,
but not at all, except as `r_d` moves. So the BAO Hessian has near-null rows there and inverting it
would print noise dressed as a correlation.

⇒ **Every case reports its condition number and numerical rank before any correlation is read**, and
where a term does not constrain a direction the correlation is reported as **undefined for that
term**, with the rank that makes it so — not as a number. A singular matrix is never inverted to
produce a figure.

⇒ And the **combined** case is all four terms, `cmb + lens + tau + bao`, because that is the object
`r7938`'s row was read from. The τ prior has no case of its own in the order, so it appears only
there, and that is stated rather than left for a reader to infer.

## Ⓕ ㉜'s REGISTERED BAND

**Ⓕ⓵** the combined row reproduces `r7938`'s `−0.49`, `+0.37`, `+0.11`, `+0.24` for `H0`, `Ω_m`,
`ω_b`, `n_s`, each within **`0.05`** absolute. *Refuted outside; a disagreement IS the finding and no
per-term reading is interpreted through a block that cannot reproduce the row it must.*

**Ⓕ⓶** the **CMB term alone** carries most of the combined correlations — every one of its four
signs matches the combined row's, and no single correlation differs from combined by more than
**`0.30`** — because it brings hundreds of bins against the lensing's nine and the BAO's handful.
*Refuted by a sign flip or a larger gap.*

**Ⓕ⓷ THE LENSING TERM ALONE IS WHERE Σ AND `Ω_m` ARE MOST CORRELATED** of the three single terms,
because `㉚` measured `Ω_m` carrying `+16.233923` of the `+24.227122` lensing Σ-gain and both move
`C_L^φφ`'s level directly. *Refuted if the CMB or BAO term shows a larger `|corr(Σ, Ω_m)|`.*

**Ⓕ⓸ THE BAO TERM ALONE IS RANK-DEFICIENT** in `n_s` and `τ`, so its correlations with those two are
undefined, and its `Σ`–`H0` and `Σ`–`Ω_m` entries exist only through the drag ruler.
*Refuted if the BAO block comes back full rank at six.*

**Ⓕ⓹** and the Σ step is validated on a **ladder**, not asserted: the combined `corr(Σ, H0)` moves
less than **`0.02`** between the registered step and a halved one. *Refuted outside, and the
unconverged entries are flagged in the record rather than banked silently.* ⚠ *`r7904` had its whole
discrepancy in truncation at a step its own registration had named, and `r7923` needed four rungs
because two cannot show a plateau.*

## ⚠ WHAT IS NOT CLAIMED

- ㉜ gives **the reference's** block. Which term routes **the instrument's** degeneracy through `ω_b`
  and the tilt needs `60`'s `r7942` ② beside it; my half names only where the reference's sits.
- A Fisher correlation is a **local, Gaussian** statement at one point. It is not a profile, not a
  limit, and nothing here re-reads a crossing.
- The crossing of record is `33.98` meV by `r7941`'s ruling. Nothing here revisits it, and no
  crossing is quoted in this item at all.
- The `49.8` per cent normalisation drift and `χ²/dof = 2.05` stand.
