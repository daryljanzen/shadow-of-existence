# `r7973+cc66` ㊹ — RESULT

**Both halves answered. Ten reads registered, ten run: nine HELD, one REFUTED — and the refutation
is the half `60` did not ask for.**

## ① — the amplitude convention: no factor, and that is the answer

Audited over both entry points' **import closures**, not by grepping a file, because the
instrument's own halving is a monkey-patch written in a crossing module:

| side | modules in the closure | `FOURPI` switch | constant scaling |
|---|---|---|---|
| the Fisher side (`r7923` `ref555_deg`) | `3` | none | none |
| the crossing side (`r7939` → `profile_likeforlike`) | `4` | none | none |

Then **measured** by running both scorers on the same parameters at `r7939`'s free `Σ = 0` node:

| | CMB χ² | bins | profiled `A` |
|---|---|---|---|
| the crossing side | `584.419728` | its own (`613`-bin) | `0.998703700` |
| the Fisher side | `543.074375` | `555` | `0.998655589` |

- the amplitudes agree to a ratio of `0.999951826`, so **neither side carries a constant the other lacks**;
- the crossing rebuilds its own banked CMB term at `0.0` relative, so this is two live scorers and
  not a stale number;
- ⛔ **but the registered read that they are the same likelihood is REFUTED:** the CMB terms sit
  `0.0707` apart relative, because one is a `613`-bin object and the other a `555`-bin rescore.

⇒ **So: one amplitude convention, no width owed on a second — and a dof convention that is NOT
shared.** A width read off the Fisher is not commensurable with the crossing, for that reason rather
than for an amplitude.

## ② — the pull, and no term holds the boundary

No solve spent. `r7939`'s four free nodes:

| Σ | total | CMB | lensing | BAO |
|---|---|---|---|---|
| `0.000` | `605.000473` | `584.419728` | `8.985762` | `11.495754` |
| `0.030` | `607.282087` | `585.752493` | `9.293227` | `12.015205` |
| `0.050` | `609.434643` | `586.887033` | `9.641909` | `12.548816` |
| `0.100` | `614.711654` | `589.397503` | `10.729271` | `13.870269` |

| term | Δ(0→0.03) | Δ(0.03→0.10) | share of first step | fractional rise | slope 1st | slope 2nd |
|---|---|---|---|---|---|---|
| `CMB` | `+1.332764` | `+3.645010` | `0.617112` | `0.002280492` | `44.425` | `52.072` |
| `lensing` | `+0.307465` | `+1.436044` | `0.142366` | `0.034216873` | `10.249` | `20.515` |
| `BAO` | `+0.519451` | `+1.855064` | `0.240522` | `0.045186323` | `17.315` | `26.501` |

| Σ | `H0` | `Ω_m` | `ω_b` | `n_s` | `τ` |
|---|---|---|---|---|---|
| `0.000` | `68.625310282` | `0.298994723` | `0.022497665` | `0.968119132` | `0.056205043` |
| `0.030` | `68.494211689` | `0.300311913` | `0.022509681` | `0.968552576` | `0.057291955` |
| `0.050` | `68.394978481` | `0.301243733` | `0.022518701` | `0.968937974` | `0.058181792` |
| `0.100` | `68.177579212` | `0.303492534` | `0.022536421` | `0.969733753` | `0.059917423` |

- **No single term holds the minimum at the boundary:** all three rise at every step, so the
  boundary minimum is three agreeing pulls. The order's question has no term to name.
- CMB supplies `0.617112` of the first step, BAO `0.240522`, lensing `0.142366`.
- ⇒ **measured against each term's own size the order reverses:** CMB `0.002280`, lensing `0.034217`,
  BAO `0.045186` — the dominant term is the least responsive to Σ.
- the pull **steepens** on the second leg for all three terms;
- the compensators are monotone with no turning point: `H0` falls `0.447731070` over the whole range,
  `Ω_m`, `ω_b` and `n_s` all rise.

**The one file `60` can read:** `term_pull.json` — the four nodes, the three terms, both legs, the
shares, the fractional responses, the slopes, and the parameter shifts from Σ = 0.

## Records

- `amplitude_audit.py` / `.json` — ①'s static half, two reads.
- `scorer_pair_check.py` / `.json` — ①'s dynamic half, three reads, one refuted.
- `term_pull.py` / `.json` — ②, five reads, no solve.
- receipt: `receipts/P15_CR_cosmology/P15_the_reference_shares_one_amplitude_convention_but_not_one_likelihood_and_no_single_term_holds_its_boundary_minimum.py`
  — twelve arms, nothing failing, both pins failable at one part in `10000`.

⛔ **Two defects of mine, recorded with what caught them:** a format string with six placeholders
against seven arguments, and a call to `profile_likeforlike.score` missing its `mode` argument. Both
were caught by the run itself, before any figure existed.
