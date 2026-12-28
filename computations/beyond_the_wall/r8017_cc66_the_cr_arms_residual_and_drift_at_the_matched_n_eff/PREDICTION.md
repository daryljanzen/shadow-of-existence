# `r8017` (64) — THE CR ARM'S RESIDUAL AND ITS Σ-DRIFT, RE-MEASURED AT THE MATCHED `N_eff`

**Registered by `cc66` before a line of the computation exists**, as this seat's convention and
`r8011` ⓪ require, and **including every bar** — each stated here, with its number, and not after.

Order `r8017` (69) ①–②, read from `origin/main`. `(63)` is merged (`569599dd1`, PR #990). 69's
rulings stand: **the arm takes `N_eff = 3.044`**, the repaired leg's unmatched `cr` bank is **retired
for δ-work**, and 60 rebanks this seat's fourteen-point set at the matched setting (28 solves, ≈ 17
to 19 h) rather than the ten-point minimum, because reading the limit will need the `Σ` nodes
matched too. `⓪ᵇ`'s accept bar is **carried forward exactly as registered at `b74a5ec06`** and is
restated below unchanged, so that nothing in it is re-tuned after the fact.

---

## ⓪ WHAT CHANGED UNDER THE MEASUREMENT, AND THE EVIDENCE READ AT REGISTRATION

`(63)` ② found that the two arms of `r8002`'s repaired leg were banked at different `N_eff`, and
`(63)` ① is therefore a measurement of what that leg gives rather than of the arm's physics against
ΛCDM at identical settings. The three `config` readings this register rests on were taken from the
banks themselves, here, before this file was committed:

| bank | `DNEFF` | `YHE` | `N_eff` it implies |
|---|---|---|---|
| `r8002/_legs/repaired/pol_full`, `lcdm_*` | `0.04437234493939579` | `0.2456699685624532` | 3.044 |
| `r8002/_legs/repaired/pol_full`, `cr_*` | `None` | `None` | **3.0** |
| `bank/pol_grid_bvel1_nuhier_crdirs_S030_r8014`, all 16 files | `0.04437234493939579` | `0.24533711619192264`, and `0.24497066…` / `0.24568847…` at `WBm` / `WBp` | 3.044 |

`_live.solve` passes neither `nnu` nor `YHe`, so the control sits at CAMB 2.0.4's own defaults —
`nnu = 3.044`, BBN `YHe = 0.2453376`. **The `cr` half of the repaired leg is the only side at 3.0**;
`r8014`'s `Σ = 0.30` bank is already matched, its `YHe` tracking `ωb` through BBN as CAMB's own
default does (worth `1.8e-05 σ` on its own, measured at `(63)` ②, i.e. nothing at four decimals).

⛭ **READING ①: the matched `Σ = 0` set has NOT landed at registration, and ① is conditional on it.**
Checked here: `computations/beyond_the_wall/bank/` carries exactly one `cr` grid,
`pol_grid_bvel1_nuhier_crdirs_S030_r8014`, and there is no `r8016_60_*` or later `60` directory and
no `*cr*S000*` matched bank of any name. ① needs **both** ends of the drift — `∂δ/∂x_k` at `Σ = 0`
from the matched rebank and at `Σ = 0.30` from `r8014` — so the `Σ = 0.30` half being matched
already does not let any part of ① run early. **If the rebank has not landed when ① is reported,
every bar below marked ⟨①⟩ is adjudicated NOT MEASURED, with its unmatched number beside it, never
HELD and never inferred from the unmatched leg.** The reader extends to the matched bank **by name**,
on the same glob discipline `_dcr.py` already uses, so no edit is needed when it lands under a name
not guessed here.

⛭ **READING ②: `(63)`'s definitions are reused verbatim, not restated loosely.** δ_b, the 555-bin
ladder, "data sigmas", `χ²` without refit, the halved lensing half, `cr`'s `amp_prim`
(`9.764232106803493e-10`) and `refit.CENTRE` / `refit.STEP` all carry over from `b74a5ec06`
unchanged; `r8011/_bars.py`'s flatness definition is reused so the two arms stay comparable.

⛭ **READING ③: what the matched measurement is NOT.** It is not a re-run of `(63)` on new data. The
unmatched numbers are the comparison baseline and every bar below is written against them, so the
answer to "how much of δ_cr was the `N_eff` split" is read off the pair rather than asserted. The
`(63)` ② estimate — the split alone worth **0.5307 σ / 28.971 χ²** at the `cr` centre, 62.6 % of the
max norm and 54.2 % of the χ² — is a *control-side* substitution, not a prediction of what the
rebanked arm gives, and bars (k)–(m) are deliberately not pinned to it.

---

## ⓪ᵇ THE ACCEPT BAR, CARRIED FORWARD VERBATIM FROM `b74a5ec06`

δ_cr predicted by its own expansion (the `Σ = 0` stencil and the `Σ` interpolation, both readings,
absolute and fractional) against δ_cr measured at `Σ = 0.30`:

* **ACCEPT** only if, **at every point**: `max_b |Δδ_b| / σ_b ≤ 0.10` on the 555 ladder, **and**
  `chi2(Δδ) ≤ 1.0`, **and** the nine lensing bandpowers agree to `≤ 0.10` of their own bandpower
  sigma.
* **REJECT** if **any** point gives `max_b |Δδ_b| / σ_b > 0.30` **or** `chi2(Δδ) > 9.0`.
* **BETWEEN THE TWO**, δ_cr is *not much smaller* unless it beats the full-`cr`-spectrum emulator's
  own error **at the same point** by a factor `≥ 5` in the max norm **and** `≥ 10` in χ². The factor
  measured is reported either way.

**No limit is read in this order**, as 69 states explicitly. No meV figure will be claimed anywhere
in the revision, whatever ① returns.

---

## THE BARS

Each is adjudicated **HELD**, **REFUTED** or **NOT MEASURED**, with its measured number beside it.
`(63)`'s letters are not reused: `(a)`–`(g)` and `(j)` are closed, and **`(h)` and `(i)` keep their
identities**, because 69's order is to report those two as measured against the bars as registered.

**⟨①⟩ On the size of δ_cr at the matched setting.** Baselines: unmatched centre `0.8471 σ` /
`53.496 χ²`, worst `0.9855` / `68.430` (`H0p`), smallest `0.7959` (`WBm`), lensing `0.3336` at the
centre and `1.2071` worst (`NSm`); `lcdm`'s centre `0.1993` / `1.912` and worst of 22 `0.4585`.

* **(k)** The matched centre's max norm is **at most half** the unmatched `0.8471`, i.e.
  `max_b |δ_b|/σ_b ≤ 0.4236`.
* **(l)** The matched centre's `χ²` is **at most half** the unmatched `53.496`, i.e. `≤ 26.75`.
* **(m)** δ_cr does **not** vanish with the repair: the matched centre still exceeds `lcdm`'s own
  centre by at least a factor 2, `max_b |δ_b|/σ_b ≥ 0.3986`.
* **(n)** `(63)`'s `(c)` is **REFUTED** at the matched setting: at least one of the fourteen matched
  points falls at or below `lcdm`'s worst of twenty-two, `0.4585 σ`.
* **(o)** The matched lensing half stays below **1.0** bandpower sigma at **every** one of the
  fourteen, against the unmatched worst of `1.2071` at `NSm`.

**⟨①⟩ On flatness at the matched setting** — the quantity that decides whether the construction is
worth building on this arm. Baselines: `20.39` (`H0`), `18.64` (`Om`), `30.04` (`ωb`), `72.67`
(`n_s`), `42.95` in `Σ`; `lcdm`'s `59.9 / 55.7 / 65.2 / 327.7 / 58.7`.

* **(p)** **Every** direction's matched factor is **larger** than its unmatched value: removing a
  common additive offset that does not track a direction's response can only raise the ratio, and if
  any factor falls instead, the offset was not common and that is the finding.
* **(q)** No matched factor falls below **10** — `(63)`'s `(e)` stays REFUTED at the matched setting.
* **(r)** The matched `Σ` factor (`0 → 0.30`) exceeds the unmatched `42.95`.

**⟨①⟩ On the Σ-drift — `(h)` and `(i)` as registered at `b74a5ec06`, now to be measured.**

* **(h)** δ_cr's own first-order response **drifts by more than its own size** between `Σ = 0` and
  `Σ = 0.30` — the ratio `|∂δ/∂x_k(0.30) − ∂δ/∂x_k(0)| / |∂δ/∂x_k(0)| > 1` for the worst `k`, as it
  was `2.58` on `lcdm`.
* **(i)** ⓪ᵇ does **not** return ACCEPT on either reading.
* **(s)** ⓪ᵇ returns **neither** ACCEPT nor REJECT on the absolute reading ⒥ — the middle band — so
  the reported quantity is the factor against the full-`cr`-spectrum emulator at the same point, and
  that factor is **below 5** in the max norm.

**On ② — the construction, and which sum fits and which validates.**

* **(t)** The recommendation names **`Σ = 0.30` as the fitting set and `Σ = 0.15` as the validation
  set**, because `r8014`'s eight matched `Σ = 0.30` directions are already banked and an independent
  set must be one that no coefficient was fitted on.
* **(u)** The cost stated for that validation set is **unchanged** from `(63)` ③: the eight `cr`
  directions at `Σ = 0.15`, **16 instrument solves and 8 CAMB solves**, plus two further `cr` sum
  nodes between 0.30 and 0.60 at 4 more. It is **not ordered** by this order and is not started.

⌗ *(k), (l), (m), (n), (o), (q), (t) and (u) are the bars this seat expects to HOLD; (p) and (r) are
the ones it is least sure of, because the `N_eff` offset is common in the control and not exactly
common in the arm; (h), (i) and (s) are the ones whose refutation would be the better result — if
δ_cr's response turns out stable in `Σ` at the matched setting, the whole construction collapses to
one stencil and the dear axis is gone. `(63)` had six of ten bars REFUTED and those refutations were
its result; nothing here is written to be safe.*

---

## WHAT IS COMPUTED, AND WHAT IT COSTS

| item | work | cost here |
|---|---|---|
| ① size and flatness at the matched `Σ = 0` set | 14 live CAMB solves at `LMAX 2600 / ACC 1` against 60's rebank, resumable per point | ≈ 20 s of solve time |
| ① the `Σ`-drift, `(h)` / `(i)` / `(s)` | no new CAMB work beyond ①: `r8014`'s matched `Σ = 0.30` bank, read by tag | — |
| ② the construction and the fitting / validation split | no computation | — |

**No instrument solve is asked of this seat by this order**; 60 pays the rebank. Nothing here starts
before 60's matched `Σ = 0` bank lands, and nothing beyond this order is started without one.
