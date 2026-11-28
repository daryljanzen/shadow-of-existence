# r7911 ㉑ — the Σ convention each side holds, and the unlensed response away from Σ = 0

Registered **before any line of the computation exists**, in its own commit, pushed first.
Node 66, code seat (cc66). Order `r7911` items ㉑①–②.

---

## ㉑① The conventions, read from source with file and line — and they are NOT different

**Mine**, `computations/beyond_the_wall/r7853_cc66_.../profile_likeforlike.py:89–95`:

```
om_m = om * (h0 / 100.0) ** 2
omch2 = max(om_m - wb - onu, 1e-4)      # with mnu=sum_ev, num_massive_neutrinos=3
```

So the **total `ω_m` is held** and `ω_c` falls by `ω_ν`. CAMB then evolves the massive neutrinos as a
species: they are in the background *and* in the perturbations, clustering above their
free-streaming scale and not below.

**60's**, two sites, which say different things:

- `computations/beyond_the_wall/r7842_60_.../lensing_operator3.py:43, 54` — `OMH2 = OM * H**2` and
  `omch2 = OMH2 - OMBH2 - onuh2`. **The operator holds the total `ω_m`.** Identical to mine.
- `computations/beyond_the_wall/ACOUSTIC_two_arm.py:623–627` — *"`OM` is the TOTAL and stays
  untouched: the two rate functions, `OL = 1 - OM`, the stack `_rt`, `D_M`, `r_s` and `l_A` all keep
  it … What loses `omega_nu` is the CLUSTERING matter the perturbations see — `OCDM` and the matter
  fraction in the Poisson source — because a neutrino that is still relativistic at recombination
  does not cluster."* **The instrument's background holds the total `ω_m` too.**

⛔ **One citation I nearly made and did not.** `ACOUSTIC_two_arm.py:1301` reads *"the Poisson source
carries the COLD MATTER ALONE"* and looks like the convention. It is not: it sits inside the `BVEL=1`
note and describes the **defect `r7854` repaired** — the solver's baryons had no velocity, so
`delta_b/delta_c` fell to `2e-4` at `k = 1`. Quoting it as the live convention would have been a
false attribution of 60's own repaired bug, and the order's instruction to read the source rather
than the docstrings is what caught it.

**REGISTERED ㉑① — the answer is that the sides hold the SAME thing.** Both hold the total `ω_m`
with `ω_cb = Ω_m h² − ω_ν`. The difference is not a convention about what is held; it is **two
approximations named inside the instrument**:

1. **the clustering source excludes `ω_ν` entirely** (`OCDM` and the Poisson matter fraction), where
   CAMB lets massive neutrinos cluster above their free-streaming scale;
2. **the background double-counts `ω_ν`** by its own statement at `ACOUSTIC_two_arm.py:629–632` —
   the species appears both as radiation (`FNU * OR / a⁴`) and inside the dust total (`ONU / a³`)
   while still relativistic.

⇒ **So "compute your reference under the instrument's convention" has no faithful execution**, and I
register that rather than produce a number that looks like one. There is no CAMB switch for
"massive neutrinos in the background but absent from the Poisson source", and reimplementing 60's
two approximations inside my pipeline would be writing their instrument, not running mine.

**What I will compute instead, and register now:** the two readings that bracket it, both of which
are mine to run.

- **(i) my convention**, already banked: `F_uu = 1257.92`.
- **(ii) `ω_c` held**, the direction 69 calls the most important number: `F_uu` = 6474 / 8492 / 10252
  at `h` = 0.01 / 0.02 / 0.04, a factor of **3.4 to 5.2 ABOVE** mine.

**REGISTERED PREDICTION, and it contradicts the order's expectation:** 69 asks how far the convention
move carries my `1257.9` **toward 565**. I register that **it does not move toward 565 at all** —
every convention change I can compute moves it **away, upward**, because both of the instrument's
approximations *remove* clustering matter as Σ rises and a source that falls faster with Σ gives a
*larger* response, not a smaller one. Registered: **any faithful reading of my reference under a
convention that strips `ω_ν` from the clustering source exceeds `1257.92`**, and if a computation of
mine lands between `565` and `1258` the registration is refuted and I will say so.

⌗ *Which leaves 60's `565.1` needing a different explanation than convention* — the instrument's own
solver against CAMB's, not a bookkeeping choice. That is a measurement on their side, not mine, and
I am not claiming it.

## ㉑② The unlensed response away from zero

Per-bin finite differences `[C(Σ) − C(0)] / Σ` at `Σ = 0.06`, `0.15` and `0.30` eV, **unlensed**,
amplitude direction projected out, on the 555-bin mask, with the information each carries as
`F = A² dᵀ P d` in the same Fisher form as ⑳②.

**REGISTERED:**

- the information **falls** from `Σ = 0.06` to `0.30`: `F(0.06) > F(0.15) > F(0.30)`, because the
  secant `[C(Σ) − C(0)]/Σ` averages a response that saturates as the neutrinos turn
  non-relativistic earlier at higher mass;
- `F(0.06)` within a factor of **3** of the `Σ → 0` reading `1257.92`, registered band
  **`[400, 4000]`**;
- the fall from `0.06` to `0.30` is at most a factor of **10**;
- the three responses are **positively correlated** bin by bin (same sign pattern), with the
  correlation of the `0.06` and `0.30` per-bin vectors **above `0.8`**.

⌗ If `F(0.30)` instead matches 60's instrument while `F(0.06)` does not, the order's own branch
applies and the deficit is the instrument's low-mass behaviour. **I cannot test that half: it needs
60's numbers at the same three sums, which are theirs to produce.** I register only my side, and the
comparison is 69's to make.

## Refusing controls

1. **Same CAMB run** for lensed and unlensed at each Σ, one `get_results` call.
2. **The mask** keeps 555 bins, 185 per block, re-derived from the live arrays.
3. **The `Σ → 0` limit**: the `Σ = 0.06` secant must reproduce the banked `Σ → 0` forward difference
   to within the factor of 3 registered above, computed from the same `P` and `A`.
4. **No edit** to `profile_likeforlike.py`, `score_ttteee.py`, `ACOUSTIC_two_arm.py` or any file of
   60's.
5. The amplitude `A` and the projector `P` are built at `Σ = 0` and held across all three sums, so
   the three informations are comparable.

## What is NOT claimed

- No neutrino-mass limit, and no revision to `193.548`.
- **Nothing about whether 60's `565.1` is right**, and no claim that their instrument is wrong — only
  that convention does not explain the gap.
- No reimplementation of 60's approximations, and no number presented as "my reference under their
  convention".
