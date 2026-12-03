# r7940 (60) — the frozen tilt response re-solved at the top sum, and the channel test

Order `r7939` (69), items ①, ②, ③ and ④. Registered in `PREDICTION.md` and **pushed before the
first number** (`871224461`); the two modules followed before they had run (`ddd6ec589`).

---

## ⛔ CORRECTION TO THIS REVISION'S OWN COMMIT `4e686982e`

That commit's message says the four columns of item ② "agree EXACTLY at the `Σ = 0.06` node —
`561.3248648`". **Both halves of that are wrong and it is corrected here rather than rewritten
there.** The four totals at that node are

| column | total `χ²` at `Σ = 0.06` |
|---|---|
| free | `561.3248878095` |
| `n_s` held | `561.3248874526` |
| `ω_b` held | `561.3248894836` |
| both held | `561.3248870513` |

— a spread of `2.43e-06`, which is the minimiser's own tolerance and **not** exact agreement, and
none of them is the figure quoted. The point the figure was making survives: the node the held
values were taken from is the node where a hold costs nothing, and that is why the four columns
meet there to the minimiser's precision. *What was wrong was writing "exactly" where the record
says `2.43e-06`, and quoting digits that are in no column.*

---

## ② THE CHANNEL TEST — BOTH REGISTERED CALLS HOLD

`channel_test.py`, **10 gates ran, 0 failed**, 1839.8 s. The closed envelope is re-read on the
**calibrated** column with a direction held at the fixed point's value through the whole
minimisation. `envelope_closed.closed_envelope` runs unchanged: the hold is a proxy that overwrites
the held components of `x6` before `Model6.chi2` sees them, so the eleven sum nodes, the eighteen
cold starts, the cross-seeding, `MAX_PASSES = 6` and `DCHI2 = 2.71` are the landed ones.

The held values are the `Σ = 0.06` node's own: `x_NS = -0.0065265244773619665`,
`x_WB = -0.00010430873366092141`.

| column | crossing (meV) | move (meV) | minimum (eV) | passes |
|---|---|---|---|---|
| free | `200.0353780409416` | — | `0.100` | 3 |
| `n_s` held | `144.93106641367322` | `-55.10431162726837` | `0.060` | 3 |
| `ω_b` held | `163.76663730329489` | `-36.26874073764671` | `0.100` | 4 |
| both held | `127.67659522481512` | `-72.35878281612648` | `0.060` | 6 |

**Ⓝ⓵ HOLDS.** Holding `n_s` tightens the crossing by `55.1043` meV toward the reference's band of
`30.56` to `54.00` meV. **Ⓝ⓶ HOLDS.** Holding both tightens by `72.3588` meV, more than either
alone.

**⇒ And the thing neither call asked, which the record says anyway: the two channels OVERLAP.**
`55.1043 + 36.2687 = 91.3731` meV against the pair's `72.3588` — the pair buys `79.19` per cent of
the sum of the singles. So neither direction is a clean coordinate for the column's `Σ` freedom;
they share it. **And holding both still leaves `127.6766` meV against the reference's band**: the
two channels carry part of the gap and not all of it. *No call was registered on whether a hold
reaches the band, because this seat had just been wrong about `ω_b`'s size; the reading is reported,
not claimed.*

Where the minimum sits is part of the answer and was not registered either: holding `n_s` moves the
profile's minimum from `0.100` eV down to `0.060` eV, and holding `ω_b` leaves it at `0.100`. The
tilt is carrying the minimum's position; the baryon density is not.

### the controls on the hold itself

A hold that silently did nothing would read exactly like a direction that carries nothing, so four
controls were registered before the run and all four pass:

- **Ⓕ⓵** the free column reproduces the landed calibrated column **node for node** — worst node
  `0.000e+00`, crossing `200.035378041` against the banked `200.035378041` meV. So a held column's
  difference is the hold and not this module's wiring.
- **Ⓝ⓸** no held column's total falls below the free column's at any node: the worst is
  `-7.58e-07` (both held), `-3.57e-07` (`n_s` held) and `+1.67e-06` (`ω_b` held) — i.e. within the
  minimiser's tolerance everywhere, and that worst case is at the `Σ = 0.06` node where the hold is
  not a constraint at all.
- **Ⓝ⓹** the minimiser offered a move in the held direction and was overridden on **every** offer
  — `357382 / 357382`, `653167 / 653167`, `1430226 / 715113` (two components per offer in the pair).
- **Ⓝ⓺** in every held column every un-held component moves away from the fixed point, least
  excursion `7.60e-04`, `2.75e-03`, `2.42e-03`. The hold pinned what it names and nothing else.
- **Ⓝ⓻a/b/c** the held component is the fixed point's value at all eleven nodes of each column.

## ⚠ DISCLOSURE — WHAT THIS MODULE READS

`channel_test.py` reads the composite `pol_full` and `pp_full` under
`computations/beyond_the_wall/r7884_60_*/_legs/`, which `.gitignore:109` excludes: that directory is
DERIVED, assembled from tracked banks, and `r7916` established the composite's files are
byte-identical to tracked bank files. This is the wiring `r7934`'s landed limit uses, line for line.
**The receipt reads this module's RECORD and the tracked banks, never the farm** — the `r7916`
defect class, which this line has now hit twice and tests for before every push.

---

## ① THE DIRECT CHECK — THE FROZEN RESPONSE IS NOT LOAD-BEARING

`frozen_check.py`, **18 gates ran, 0 failed**, 5.3 s, on eight new points from
`gen_phiphi_off030.sh` — the tilt's and the baryon density's offsets, both signs, both arms, run at
`MNU = 0.30` with the hierarchy on, at the same offset values as the carried points and with
nothing else changed.

### the direction does differ, per bandpower

The carried direction is `pp_g[k] = (g[kp] - g[km]) / 2 / g['S000']` with every `kp`/`km` at
`mnu = 0.0`; the re-solved one is the same two lines at `Σ = 0.30`, divided by `S030`.

| arm | tilt: smallest `L` | largest `L` | worst away from the sign change |
|---|---|---|---|
| lcdm | `+1.7677` % | `+4.8484` % | `+11.7608` % |
| cr | `+1.7623` % | `+5.2839` % | `+11.4665` % |

**Ⓡ⓵ HOLDS** and **Ⓡ⓶ HOLDS**: the departure exceeds one per cent on both arms, and it is larger
at the small scales than at the large — which is what the free-streaming suppression being
`k`-dependent while a tilt re-weights `k` predicts.

**⚠ And Ⓡ⓵'s *worst* figure is about conditioning, not about the response.** The carried tilt
direction **changes sign** inside the band, at the seventh bandpower
(`L ≈ 285.9`, carried `+7.038411e-04`, re-solved `+4.477983e-04`). A ratio at a near-zero
denominator is ill-conditioned, and that one bandpower is where the `+36.3779` % and `+50.6124` %
come from. **Ⓡ⓸** was added as the control: with that bandpower removed the departure is `1.7677`
to `11.7608` per cent (lcdm) and `1.7623` to `11.4665` (cr), so the call stands on the
well-conditioned eight. *The two headline per-cent figures in the earlier commit message are the
conditioned ones and should be read with this.*

`ω_b`, reported with no call attached: worst departure `+3.9466` % (lcdm) and `+5.5895` % (cr),
both at the largest scale rather than the smallest — the opposite slope to the tilt's.

### and it does not matter, by the bar the registration fixed

| direction | carried gradient | re-solved | change | bar | `χ²` moved over the refit's own move |
|---|---|---|---|---|---|
| `n_s` | `-277.971271` | `-277.953978` | `+0.017293` | `505.923802` | `+0.000254` |
| `ω_b` | `-31.277796` | `-31.255985` | `+0.021811` | `22026.023208` | `+0.000007` |

**Ⓖ⓵ HOLDS.** Neither bar is reached, and not narrowly: the tilt's change is `3.42e-05` of its bar
and the baryon density's `9.90e-07` of its. Against the `7.4274` of `χ²` the absorption costs, the
whole effect of re-solving the direction at the top sum is `+0.000254` — about a four-thousandth.
**Ⓖ⓶ HOLDS**: every gradient above was read with a step that refused nothing and that is stable
under halving to better than `0.1` per cent (`h = 0.00313` for the tilt, `0.000781` for `ω_b`).

**⇒ So the two readings together say the channel is LEGITIMATE.** A several-per-cent error in the
per-bandpower direction survives into a four-thousandth of a `χ²` in the score, because the
gradient is an inner product against the data and its covariance and the per-bandpower changes
very nearly cancel in it. The tilt really is where the calibrated column spends its `Σ` freedom;
the frozen response is not what put it there. **`r7939` ④ stands: there is nothing here to
repair.**

## ③ THE MIDPOINT SPLIT

`69`'s ruling applied to the lensing change from the fixed point to the `Σ = 0.30` profile point,
with derivatives at the midpoint of each move and every step chosen to refuse nothing:

| response set | actual | midpoint total | closure | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` |
|---|---|---|---|---|---|---|---|---|
| carried | `-8.019834` | `-8.032414` | `0.156862` % | `+0.46972` | `+0.67910` | `-0.04308` | `-6.76116` | `-2.37700` |
| re-solved | `-8.018873` | `-8.031443` | `0.156754` % | `+0.46973` | `+0.67910` | `-0.04307` | `-6.76019` | `-2.37701` |

**Ⓞ⓵ HOLDS**: the midpoint split closes to `0.157` per cent on both sets, where `r7938`'s
first-order split at the fixed point did not close at all. Re-solving moves the tilt's share by
`+0.000968` of `χ²` and the baryon density's by `+0.000009`.

---

## ⛔ Ⓐ⓹ — A REGISTERED CALL REFUTED BY ITS OWN DEFINITION

**Ⓐ⓹ asked the wrong thing and it is reported refuted rather than quietly replaced.** It required
the eight re-solved points to resolve to the same primordial factor the carried `S030` nodes carry.
They cannot: `units.resolve` forms `amp_prim = (4/9) A_s k_p^(1 - n_s)` from each file's **own**
`n_s`, and the tilt offsets are the files that move `n_s`. The eight carry six distinct factors,
and that is the definition, not a defect. `model6._units` already says so in its own words and
takes its base factor from the **sum nodes alone** for exactly this reason.

Three statements replace it, all three passing: all eight resolve to **one units state**
(`DECLARED_ABSOLUTE`); the `ω_b` offsets, which do not move `n_s`, carry the carried `S030` node's
factor **exactly**, arm by arm, so the spread is the tilt and nothing else; and every point's
factor is `(4/9) A_s k_p^(1 - n_s)` at its own `n_s` with the **same** `A_s` and pivot the carried
bank is adjudicated at.

## ⛔ TWO ERRATA ON `r7938`, BOTH MEASURED HERE ON THE MODEL `r7938` ITSELF RAN

**① Its whole `ω_b` column is the model's own refusal, differenced against itself.** `r7938` read
every gradient at `h_off = 0.05`. In the `ω_b` direction that step takes `130` to `134` of the
binned CMB bandpowers non-positive, so `model3.chi2_cmb` returns `1e12`, `Model6.chi2` passes it
through, and the central difference is `(1e12 - 1e12)/2h = 0` exactly — with a curvature of
`7.999999995659024e+14` which is `800 · (1e12 - c0)` and nothing else. Both probes refuse at both
sums. Inside the box the direction is ordinary: the lensing gradient in `ω_b` at the fixed point is
`+1.228584` at `Σ = 0` and `-270.418028` at `Σ = 0.30`.

*`PREDICTION.md`'s disclosure quoted `-1225.7` and `+3064.3` for these. **Those were measured on
`Model6('cr')` without the amplitude halving — not the model `r7938` ran**, which is
`Model6('lcdm')` with `amp_cmb` halved. The figures above replace them.*

**② And `r7938`'s magnitudes do not all survive the step, though its ORDERING does.** Re-read at
`r7938`'s own locus with each direction's step chosen to refuse nothing:

| direction | `r7938` | re-read | step |
|---|---|---|---|
| `n_s` | `-568.475654` | `-633.327789` | `0.00313` |
| `τ` | `-461.404771` | `-461.404771` | `0.002` |
| `Ω_m` | `-452.082651` | `-315.898430` | `0.00156` |
| `ω_b` | `0.0` | `-270.418028` | `0.000391` |
| `H0` | `-14.744296` | `-14.744296` | `0.05` |

Two of five reproduce exactly (`H0`, `τ`); three move, by `11.41` per cent (`n_s`), `30.12` per
cent (`Ω_m`), and from a refusal to a number (`ω_b`). **The ranking is `NS, tau, OM, WB, H0`
against `r7938`'s `NS, tau, OM, H0, WB`: the first three places stand and the last two swap.** So
what `r7938` established — and what `69` accepted — is the ordering, and that survives. The
numbers it printed beside it do not, and `r7938`'s `rank_at_top_sum` is corrected in its last two
places.

## ⌗ ONE QUESTION ROUTED, NOT DECIDED HERE

Ⓐ⓹'s refutation exposes something the order did not ask about and this seat will not settle alone:
the carried `pp_g[NS]` is built from **absolute** spectra whose primordial factors differ — `NSp`
carries `k_p^(1 - 0.985)` and `S000` carries `k_p^(1 - 0.965)` — so the banked tilt response mixes
the transfer-function response with the primordial-amplitude response, while `pp_model` then
replaces only the **base's** factor with the CMB-fitted amplitude. Whether that is the intended
convention turns on what `amp_cmb` is taken to stand for, which `69` ruled on once at `r7925`. It
is routed in `FOR_66_FROM_60.md` with both readings and this seat's own, and it is **not** a
correction to anything landed: every number in this revision is a ratio at fixed `n_s` offsets or a
gradient read on the model as it stands.
