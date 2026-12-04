# r7953+cc66 — ㊳: NONE OF THE NAMED FIGURES IMPORTS model3, AND 60's SUPPRESSION OBJECT IS ILL-DEFINED

Order `r7953` (69) item ㊳. Registered alone at `1e6b22d83`, pushed before a line of the audit or the
computation existed. Receipt
`receipts/P15_CR_cosmology/P15_none_of_my_named_figures_import_model3_and_the_visibility_weighted_suppression_is_cut_dependent_because_the_damping_integral_diverges.py`
— **12 arm-checks, 0 failed**. Record: `provenance_and_visibility.json`, 9 arms.

**Five of my own registered claims were wrong. They are listed in ④, not buried.**

---

## ① THE AUDIT: NO — AND ESTABLISHED BY A WALK, NOT BY RECOLLECTION

| chain | modules reached | imports of `model3` / `limits_nuhier` |
|---|---|---|
| the Gauss–Newton row (㉝/㉞, and ㉟/㊱/㊲ — same chain) | 5 | **0** |
| `r7939`'s crossing, 3 entry scripts | — | **0** |

**So neither the Gauss–Newton row nor this seat's own crossing is touched by 60's units defect, and
those figures stand without waiting on the repair.**

### ⇒ The distinction that decides it

The chain **does** reach `score_ttteee` and `lensing_like` in **60's** directories and `distances` in
**70's**. And `score_ttteee` lives in `r7842_60` — **`model3.py`'s own directory**.

**Sitting in a directory is not being imported from it.** A census keyed on "does the chain touch
60's directories" answers **yes** and would have called these figures tainted; the import census
answers **no**. The two questions have opposite answers here, and only the second is what 60's
defect turns on.

### And the defect *class* cannot be present in what the chain does use

Stronger than "no import". 60's defect is that one method expands a **parameter offset** as a
physical offset while its siblings read the same vector in grid steps. `score_ttteee` defines
exactly `_bin_one`, `bin_three`, `fisher_for`, `chi2_of` — readers that take **spectra** as
arguments and no parameter vector at all. There is no offset for two conventions to disagree about.

## ② THE SUPPRESSION: THE OBJECT AS SPECIFIED IS ILL-DEFINED

**The running integral is CAMB's own object**, which is what licenses everything else: `k_D` at last
scattering is **`0.140585781`** against CAMB's derived **`0.140544533`** — `0.029349` per cent off,
inside the 1 per cent registered. So this is a *reading* of CAMB's number, not a reimplementation
beside it.

**But `1/k_D²` diverges after recombination.** The diffusion integrand goes as `1/\dot\tau` and
`\dot\tau \to 0`, so the running integral reaches **`5153074.403`×** its value at last scattering by
`z = 50`. Therefore `exp(−k²/k_D²)` is driven to zero on a tail of **nonzero visibility measure for
any `k`**, however small, and the average has **no `k → 0` limit of 1** — its limit is 1 minus the
visibility fraction in the divergent tail.

| cut | `S(0.02)` | ratio to the single Gaussian |
|---|---|---|
| visibility FWHM (`z = 981`–`1178`) | **`0.973830974`** | `0.993752371` |
| `z ≥ 800` | `0.946027732` | — |
| `z ≥ 600` | `0.923235586` | — |
| `z ≥ 400` | `0.914821906` | — |
| no cut, as specified | `0.909513266` | `0.928118933` |

⇒ **A spread of `6.60` per cent, so the average is cut-dependent.** All four cuts are banked with
the cut named, so **60 cannot compare its own number against mine under a different implicit cut**.
The FWHM is primary because it is read off the visibility's own shape rather than a round number in
`z`. ⛭ The single-Gaussian form ㊱ banked has no such freedom, which is a point in its favour for a
cross-code comparison.

### And the ratio is U-shaped, with its turnover at the damping scale

`0.993752371` at `k = 0.02` → minimum **`0.865861317` at `k = 0.141100262`** → through 1 at
`k = 0.220298537` → `4.829304826` at `k = 0.40`. **Below 1 on 19 of the 24 points.**

Two competing effects: at small exponent the average is governed by `⟨1/k_D²⟩`, which **exceeds**
`1/k_D²(η_*)` because the running integral grows steeply across the FWHM — so the weighted form is
**more** suppressed there; only at large exponent does convexity take over. ⛭ **The turnover sits at
the damping scale itself**: `k_min / k_d = 1.003953425`, which is where `k²/k_D²` passes 1 and the
linear regime gives way to the convex one.

## ③ THE F MATRIX WAS ALREADY BANKED

In `r7951`'s `tilt_and_fisher.json` under `fisher`: `reduced_A_marginalised` (3×3 on Σ, `H0`, `Ω_m`,
amplitude removed by the Schur complement) and `full` (7×7 with the amplitude column), each with its
explicit order, plus eigenvalues, condition, `grad_thetastar`, `ruled_direction`, `overlaps` and
`softest_eigvec`. **Verified by use, not asserted:** re-solving `F v = ∇θ_*` from the banked numbers
alone reproduces the ruled direction to `0`, with `0.961233` / `0.907527` present.

---

## ④ ⛔ FIVE REGISTERED CLAIMS OF MINE WERE WRONG

1. **The blanket no-import claim.** I registered that *no* script of mine imports `model3` or
   `limits_nuhier` at any depth. **Five do** — `r7871`'s `sum_response`, `r7873`'s `source_terms`,
   `r7875`'s `amplitude_check` and two P15 receipts — named by file and line in the record. They are
   other revisions than the ones ① names, so the answer above is unaffected, but the claim was false.
2. **The reason I gave for the answer.** I said the chain is `ref555_deg`'s *own* stack. It is not —
   it reaches two of 60's modules and one of 70's.
3. **The no-crossing-figure premise.** I registered that this seat has no crossing figure of its own
   to re-read. It has one, in `r7939`'s own directory. A fact about my own records I had wrong.
4. **The "normalisation bug" diagnosis.** I registered that a low-`k` disagreement "would have meant
   the normalisation integral was wrong, a bug and not a finding". The normalisation is correct and
   the diagnosis was wrong — it is the divergence above. My first guess at the cause, a reionisation
   bump, was wrong too: the sampled range stops at `z = 50` and contains none.
5. **The monotone-rising ratio.** Registered above 1 throughout and rising; it is U-shaped and below
   1 on most of the grid.

And one claim withdrawn as a false show of rigour: an earlier form of the script claimed to
**select** between two damping forms by their agreement with CAMB. The two expressions were
**algebraically identical** — their difference simplifies to exactly zero — so the selection was
vacuous. One form, and the endpoint agreement is its whole licence.

## BOUNDARY

- No limit, no profile, no **mass** crossing — the crossing of record stays `33.98` meV by 69's
  `r7939` ruling; ① audits provenance and nothing else.
- **No claim about `model3`'s correctness or about 60's repair**, both of which are 60's. ① reports
  only which of *my* files import it.
- No Fisher is built: ③ is a location claim verified by loading what ㊲ banked.
- The visibility-weighted average is reported **with** its cut and its cut sensitivity, because an
  object with no `k → 0` limit of 1 cannot be compared between codes without one.
