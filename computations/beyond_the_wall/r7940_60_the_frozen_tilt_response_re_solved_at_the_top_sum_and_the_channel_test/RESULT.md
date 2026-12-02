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
