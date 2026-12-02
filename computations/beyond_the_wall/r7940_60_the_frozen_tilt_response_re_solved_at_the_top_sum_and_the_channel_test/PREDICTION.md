# r7940 (60) — REGISTERED BEFORE THE FIRST NUMBER

Order `r7939` (69), items ①, ②, ③ and ④. `69` merged `r7938`, accepted that the tilt carries the
largest lensing **term** while `tau` is what **moves**, accepted the re-routed Σ degeneracy, and
ordered the candidate checked DIRECTLY rather than argued: the parameter responses in the lensing
half are solved at `Σ = 0` and carried Σ-independently, so the question is whether that freezing is
what produces the tilt's size.

---

## ⛔ DISCLOSURE, FIRST — WHAT WAS SEEN BEFORE THIS REGISTRATION WAS WRITTEN

Writing a bar that is a `χ²` and not a slogan meant opening the landed records and probing one
landed module. Named exactly:

1. **The two bars' arithmetic.** From `r7934`'s `limit_rdself.json` (`calibrated.x_at_node`) and
   `r7934`'s `split_by_ruler.json` (`rows`): the fixed point `r7936` and `r7938` hold is the
   `Σ = 0.06` row, and the `Σ = 0.30` profile point is `x4 = [0.5295492499940487,
   -0.014689129143852672, 0.0002329014803641438, 0.008154342416764323]`, `tau = 0.0590081745507542`.
   **The two records name the SAME point** — the displacements agree to every digit, so there is one
   locus here and not two. The displacement from the fixed point is `Δx_NS = 0.01468086689412629`
   and `Δx_WB = 0.00033721021402506520`, each in its direction's `STEP` unit
   (`STEP['NS'] = 0.020`, `STEP['WB'] = 0.0008`).

2. **That `r7938`'s `ω_b` column is the model's own REFUSAL and not a response.** Every `ω_b` entry
   in `r7938`'s `split_by_parameter.json` — all four terms, both columns, all four sums — reads
   `gradient = 0.0`, with a CMB curvature of `7.999999995659024e+14` and a lensing curvature of
   `-8483.367988553435`. Those two numbers are arithmetic on the wall: `800 · (1e12 - c0)` and
   `(0 - 2 c0 + 0) / 0.05²` with `c0 = 10.604209985691842`. **Probed directly** on
   `Model6('cr')` at the fixed point: at `h = 0.05` in the `ω_b` direction **130 to 134 of the
   binned CMB bandpowers go non-positive**, so `model3.chi2_cmb` returns `1e12` on BOTH probes and
   `r7938`'s central difference is that refusal differenced against itself. Inside the box the
   direction is ordinary and the gradient converges by `h = 1e-4`: the lensing gradient in `ω_b` at
   the fixed point reads `-1225.7` at `Σ = 0` and `+3064.3` at `Σ = 0.30` per unit `x`, against
   `-1225.6` and `+3064.4` at `h = 2e-5`.

**⇒ So `r7938`'s `rank_at_top_sum` — `NS, tau, OM, H0, WB` — is wrong in its last place, and this
revision carries that as an erratum rather than leaving it to be found again.** The erratum is a
measurement already made; it is reported as such below and NOT registered as a call.

**⇒ And no call is registered about the per-bandpower size or sign of the re-solved directions
themselves**, because the eight spectra that would settle them have not been run. The calls below
are about the RATIO to the carried direction, about the two `χ²` bars, and about the three held
crossings — none of which has been computed.

---

## THE SEPARABLE APPROXIMATION, STATED AS THE THING UNDER TEST

`model6.Model6.__init__` builds, over `b0 = g['S000']`:

```
pp_g[k] = (g[f'{k}p'] - g[f'{k}m']) / 2.0 / b0
pp_h[k] = (g[f'{k}p'] - 2.0 * b0 + g[f'{k}m']) / b0
```

and `pp_shape(x4, sum_ev)` applies them as `base(s) · [1 + Σ_k (pp_g[k] x_k + ½ pp_h[k] x_k²)]`.
Every `kp`/`km` file in the bank the limit reads carries `mnu = 0.0`. So the parameter responses are
measured at a zero sum and carried to every sum. **That is the frozen approximation.** `r7884`'s
generator argues the offsets may be carried because at a zero sum the hierarchy switch is provably
inert — and that argument is sound **about the spectra**. It is silent about whether the RESPONSE
those spectra define is the same response at `Σ = 0.30`, which is the question here.

The re-solved direction is the same two lines with the sum changed:
`pp_g030[k] = (g[k p 030] - g[k m 030]) / 2 / g['S030']`, from eight new points this revision runs
at `MNU = 0.30` with `r7884`'s own generator, centres and step sizes — `n_s` and `ω_b` only, on both
arms, because `r7939` ① names the tilt and names `ω_b` conditional on its factor being built the
same way, and it is: the same two lines, the same `b0`.

---

## ① THE DIRECT CHECK — THE CALLS

**Ⓡ⓵ — STRONG.** Per bandpower, the ratio `pp_g030[NS]_i / pp_g[NS]_i` departs from `1` by **more
than 1 per cent in at least one of the nine bandpowers, on both arms**. *Reachable negative:* all
nine within 1 per cent on both arms — the frozen direction is then the re-solved one to that
tolerance and the approximation is exact where it is used.

**Ⓡ⓶ — WEAK.** The departure is **larger at the small scales than at the large**: `|R_9 - 1|` >
`|R_1 - 1|` on both arms. *Reason registered:* the free-streaming suppression is k-dependent and a
tilt re-weights k, so the two should not commute. *Reachable negative:* it is flat, or larger at
large scales.

**Ⓡ⓷ — NONE.** No call on the SIGN of `R_i - 1`, on either arm, and none on `ω_b`'s ratio: the
order asks `ω_b` be done "the same way", not that an expectation be attached to it.

**Ⓖ⓵ — STRONG, AND THIS IS THE BAR THAT DECIDES THE ITEM.** The frozen approximation MATTERS, in
the sense `r7939` ① fixes, if the change it makes to the lensing `χ²` over the displacement the
refit actually makes is comparable to the **`7.4274`** of `χ²` the absorption costs. With
`Δx_NS = 0.01468086689412629` that is

```
|Δg_NS| ≥ 7.4274 / 0.01468086689412629 = 505.9238022906978   per unit x_NS
```

and with `Δx_WB = 0.00033721021402506520`,

```
|Δg_WB| ≥ 7.4274 / 0.00033721021402506520 = 22026.023207730930   per unit x_WB
```

where `Δg` is `d χ²_lens/dx` at the `Σ = 0.30` profile point computed with the re-solved responses
MINUS the same gradient computed with the carried ones. **The call: NEITHER bar is reached.** *The
reachable negative is the whole point of the item* — either bar reached, and the frozen response is
load-bearing and `r7939` ④'s repair is the next order.

**Ⓖ⓶ — STRONG.** Both gradients are read with a step that **refuses nothing**: a gate asserts that
neither probe returns `≥ 1e11` from either column, and that halving the step moves the gradient by
less than `0.1` per cent. *Registered because the disclosure above is exactly what happens when it
is not asserted.* *Reachable negative:* no step satisfies both.

## ② THE CHANNEL TEST — THE CALLS

On the **calibrated** column only (`r7864`'s banked `r_d`, which `attach` puts beyond `RDSELF`'s
reach), the closed envelope is re-read three times with a direction **held at the fixed point's
value** through the whole minimisation: `n_s` held, `ω_b` held, both held. The hold is applied by a
proxy that overwrites the held components of `x6` before `Model6.chi2` sees them, so
`envelope_closed.closed_envelope` runs **unchanged** and the `Σ` nodes, the cold starts, the
cross-seeding, `MAX_PASSES` and `DCHI2 = 2.71` are the landed ones.

**Reading rule, `r7939`'s own:** the control's calibrated crossing is `200.0353780409416` meV and
the reference's is `30.56` to `54.00` meV. *Holding a direction TIGHTENS toward the reference* iff
the held crossing is **below** `200.0353780409416` meV.

**Ⓝ⓵ — STRONG.** Holding `n_s` tightens: the crossing falls below `200.0353780409416` meV.
*Reachable negative:* it rises, or moves by less than `1` meV.

**Ⓝ⓶ — WEAK.** Holding **both** tightens by more than holding either alone. *Reachable negative:*
one of the single holds tightens further than the pair.

**Ⓝ⓷ — NONE** on `ω_b` alone, and NONE on whether any hold reaches the reference's band: the
disclosure above has already shown this seat was wrong once about `ω_b`'s size, and a seat that has
just been wrong about a direction does not get to call it.

**Ⓝ⓸ — STRONG, the control on the hold.** In each held run the held component of the recorded
`x_at_node` is the fixed point's value **at every node**, and the un-held components are not: a gate
asserts both, so a hold that silently did nothing cannot be read as a hold that did nothing.

**⇒ WHAT THE TWO ITEMS SAY TOGETHER, registered now so it is not chosen afterwards.** If Ⓖ⓵ holds
(neither bar reached) and Ⓝ⓵ holds (the hold tightens), the channel is **legitimate**: the tilt
really is where the calibrated column spends its Σ freedom, and the frozen response is not what put
it there. If Ⓖ⓵ is refuted, the channel reading is **suspended** whatever ② says, and the repair is
the next order.

## ③ THE MIDPOINT SPLIT

Any decomposition in this revision uses the **midpoint split** — `69`'s ruling on `cc66`'s `㉚`,
which found the first-order split's closure failing on the reference side too and the midpoint
split closing to `0.019` per cent there. Its closure is **reported with it**, not assumed: a gate
asserts the midpoint reconstruction of each decomposed change closes to better than `1` per cent,
and a miss is reported as a miss.

## ④ NO REPAIR

The bank the limit reads is **not touched** and the new points are **not wired into** `model6`. The
eight spectra land in their own directory, keyed `…_nuhier_off030`, and nothing reads them but this
revision's own two modules. `r7939` ④: if ① shows the frozen response matters, the repair is the
next order, not this one.

---

## WHAT IS STILL OWED, STATED AGAIN

The arm of record still waits on a control that agrees with the reference like for like. Nothing
below closes that, and nothing below is offered as closing it.
