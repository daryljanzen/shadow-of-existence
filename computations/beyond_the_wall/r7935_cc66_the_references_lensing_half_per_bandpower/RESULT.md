# r7935+cc66 — ㉘③ and ㉙

Order `r7935` (69). `PREDICTION.md` committed and pushed **alone** at `724e432a3`, before a line of
either computation existed. ㉘③'s own band was registered earlier, at `4fc52df61`.

Receipt: `receipts/P15_CR_cosmology/P15_the_rdself_crossing_moves_up_but_carries_an_interpolation_systematic_and_the_lensing_rise_is_an_error_budget_effect_at_low_l.py` — **24 arms, 0 failed**.

Records: `third_read.json` (㉘③), `lens_bandpowers.json` (㉙, the record `60`'s `r7936` reads).

---

## ㉘③ — my own reader on `r7934`'s two crossings

A second read means my own arithmetic, so the Δχ² = `2.71` crossing is re-derived from `60`'s own
banked `sums` and `totals` rather than taken from its printed `crossing_meV`. Both registered arms
hold:

| column | mine | `60` published | gap |
|---|---|---|---|
| calibrated | `200.035378041` meV | `200.035378041` | `0.000e+00` |
| minimised | `209.679226166` meV | `209.679226166` | `0.000e+00` |

The calibrated figure is also exactly what `r7927` read **before `RDSELF` existed**, and `60` records
its worst calibrated change as exactly `0.0` — `attach` replaces the CMB χ² and `RDSELF` cannot reach
that column. Both columns put their minimum at the same node, `0.100` eV.

⛔ **My registered direction is refuted.** I registered the crossing moving **down** from
`200.816309`. It moves **up**, by `+8.862917` meV. Second time this seat has bet on a restored term
tightening a bound and lost, after `r7926`.

### Unregistered, and a caveat on the band I myself registered

Read with a monotone cubic through the **same eleven nodes** instead of a straight line:

| column | linear | cubic | moves by |
|---|---|---|---|
| calibrated | `200.035378` | `200.046886` | `0.011508` meV |
| minimised | `209.679226` | `212.014912` | `2.335686` meV |

A ratio of `202.960` between two columns of the same profile — and the cause is **not** `RDSELF`.
Both crossings fall inside the same bracket `[0.20, 0.25]` eV, but the calibrated one sits
`0.000708` of the way across it, *on* the node, so nothing is interpolated, against `0.193585` for
the minimised one.

⇒ The **up** direction survives: the cubic reader puts the minimised crossing at `212.014912` meV,
still above the `200.816309` it came from. What the interpolant costs is the magnitude, not the sign.
But the `+8.86` meV move is only `3.794567` times the worst interpolant spread, so it carries a
`~2.3` meV systematic that neither record states, and **the `1.0` meV band I registered is met only
by a reader that shares `60`'s interpolation rule.**

---

## ㉙ — the reference's lensing half, per bandpower

CAMB's `C_L^φφ` under the degenerate convention, binned on the instrument's nine lensing bandpowers
and its own binning, at `r7923`'s four rows. Each row sits at its **own re-minimised point** with its
own profiled amplitude, so the `+14.11` mixes the neutrino response with a refit of all five
parameters; the shares are read at those same points, which is why they reconstruct it exactly.

| # | `L` range | `C_L^φφ` Σ=0 | Σ=0.06 | Σ=0.15 | Σ=0.30 | `d ln C/dΣ` | share of `+14.11` |
|---|---|---|---|---|---|---|---|
| 0 | 8–40 | `1.3660e-07` | `1.3487e-07` | `1.3205e-07` | `1.2838e-07` | `-0.135621` | `+1.125832` (`+7.98` %) |
| 1 | 41–84 | `1.2505e-07` | `1.2320e-07` | `1.1971e-07` | `1.1467e-07` | `-0.243470` | `+4.746713` (`+33.64` %) |
| 2 | 85–129 | `9.6960e-08` | `9.5403e-08` | `9.2267e-08` | `8.7367e-08` | `-0.335203` | `+5.403576` (`+38.29` %) |
| 3 | 130–174 | `7.4150e-08` | `7.2905e-08` | `7.0309e-08` | `6.6061e-08` | `-0.405890` | `+0.067341` (`+0.48` %) |
| 4 | 175–219 | `5.8119e-08` | `5.7112e-08` | `5.4974e-08` | `5.1382e-08` | `-0.459912` | `-1.182789` (`-8.38` %) |
| 5 | 220–264 | `4.6883e-08` | `4.6049e-08` | `4.4269e-08` | `4.1226e-08` | `-0.500769` | `-1.225184` (`-8.68` %) |
| 6 | 265–309 | `3.8737e-08` | `3.8036e-08` | `3.6534e-08` | `3.3937e-08` | `-0.531650` | `+2.491142` (`+17.65` %) |
| 7 | 310–354 | `3.2605e-08` | `3.2007e-08` | `3.0724e-08` | `2.8489e-08` | `-0.555656` | `+3.016738` (`+21.38` %) |
| 8 | 355–400 | `2.7789e-08` | `2.7273e-08` | `2.6168e-08` | `2.4229e-08` | `-0.575360` | `-0.331673` (`-2.35` %) |

`d ln C/dΣ` is at a **held point** (`r7923`'s Σ = 0 row), varying Σ alone with a `0.01` eV step,
one-sided at the zero rung — so it isolates the **response**. The along-the-track derivative is
banked separately in `dln_dsum_track`; their difference is the refit's contribution.

The share is the exact decomposition `share_i = r_i (F r)_i`, which is an **identity**, not an
apportionment: it sums to each rung's own `chi2_lens` to `1.776e-15`, and the nine rise-shares
reconstruct the banked `+14.111695831` at `0.000e+00` relative. All four `chi2_lens` reproduce
`r7923` to `3.333e-10`.

### Five of six registered arms held

- **Ⓛ⓵** negative in all nine bandpowers at all four sums — `36` readings, least negative `-0.100778`.
- **Ⓛ⓶** `|d ln C/dΣ|` grows monotonically with `L` at every sum.
- **Ⓛ⓷** largest single share `38.291` %, against `11.1` % for nine equal shares.
- **Ⓛ⓹** the nine shares reconstruct the rise at `0.000e+00` relative.
- **Ⓛ⓺** at Σ = `0`: no massive species, no eigenstate, `omnuh2` exactly zero — convention-free.

### ⛔ Ⓛ⓸ refuted, into the alternative my own registration named

I called the **high-`L`** end. The largest share sits in the **third** bandpower, `L 85–129`, in the
lower half. The registration said in those words that losing that way makes it an **error-budget**
effect and not a response effect — so it is now measured:

- the **response** peaks in the **last** bandpower (`-0.575360`), the **share** in the **third**;
- the shift-over-error peaks in that same third bandpower (`-1.644894`);
- because the fractional error runs `0.050035` → `0.175911` with `L`.

⇒ **The error budget grows with `L` faster than the response does.** `60`'s `r7936` is pointed at an
error budget, not at a response.

### Two further unregistered findings

**The rise is not a uniform worsening.** Three of the nine bandpowers **improve** as Σ rises:
`-2.739641` against `+16.851337` worse, and the `+14.111696` is the net of the two.

**And which three is fixed exactly by where the model starts.** The four bandpowers whose model sits
*above* the data at Σ = 0 are precisely the four smallest shares — indices `3, 4, 5, 8` — because the
shift is negative in every bandpower, so it moves those four **toward** the data.

⛔ And one more wrong guess, reported rather than deleted: I wrote that a diagonal-only reading of
the rise would miss it by more than `10` %. It misses by `2.425360` %.

---

## What is not computed

- Neither item re-fits a limit, wires `RDSELF`, or patches `60`'s record.
- ㉘③ reads crossings `r7934` computed. A crossing on a closed envelope is an **envelope** crossing
  and never a limit, and the interpolation systematic is a property of reading eleven nodes — not
  evidence that either crossing is wrong.
- ㉙ computes **the reference's** lensing half. It says nothing about whether the instrument's is
  right. The `49.8` % normalisation drift and `χ²/dof = 2.05` on these nine bandpowers (`r7926`)
  stand untouched; a per-bandpower share is read **beside** them.
- The amplitude scales the lensing model too (`ref555_deg:108`), so a share is read off `A * bp`
  while a log-derivative is blind to it.
- `r7929`'s withdrawn-or-re-scoped INDEX row is **not** settled here — that is `69`'s ruling.
