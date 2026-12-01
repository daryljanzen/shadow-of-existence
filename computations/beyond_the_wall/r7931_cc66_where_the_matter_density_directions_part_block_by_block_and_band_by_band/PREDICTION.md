# `r7931` (69) item ㉘ — REGISTRATION, BEFORE A LINE OF THE COMPUTATION EXISTS

- **㉘ ①** split the between-side `Ω_m` cosine (`0.934939`) by block (TT, TE, EE) and by ℓ band
  (`100`–`500`, `500`–`1000`, `1000`–`1500`, `1500`–`1996`), in the same Fisher metric, at the
  stamped point, with Σ (`0.989530`) as the control. **Register first which block and band I expect
  to carry the departure.**
- **㉘ ②** the second read of the instrument's own ruler, **when `60`'s RDSELF lands**. Not begun.

---

## THE POINT IS NOW ONE POINT, AND THAT IS CHECKED RATHER THAN TAKEN ON 69's WORD

`60`'s `r7930` re-banked at *"the STAMPED `r7884/limits_nuhier.json`, calibrated column"* —
the same source `r7927` read. Its `dev4` is
`[0.5727897500072665, −0.01193147550130901, −0.00010430873366092141, −0.0065265244773619665]`
with `τ = 0.0519421190652536`, against mine
`[0.57278975, −0.011931476, −0.000104309, −0.006526524]`, `τ = 0.051942119`.

**Ⓟ⓵** The two points agree to `< 1e-09` on every one of the five coordinates, so ㉘ needs **no new
CAMB solve**: `r7927`'s banked vectors are already at this point. *Refuted by any coordinate
differing by more.* ⚠ *If Ⓟ⓵ fails, nothing of ① is reported — a band split of two vectors at
different points localises the point gap, not a physical departure.*

**Ⓟ⓶** And `60`'s step-convention repair is real: the per-physical ratio for `Ω_m` now reads about
`1.251` **without** my multiplying by the grid step, where `r7929` had to. *Refuted if the
uncorrected ratio still needs the step factor.*

## HOW THE SPLIT IS FORMED, AND WHY IT IS EXACT RATHER THAN INDICATIVE

The projection is **global** — the amplitude direction is the full-mask prediction, so each vector is
projected once over all `555` bins and only then restricted. For an index set `S`,
`⟨u,v⟩_S ≡ Σ_{i,j∈S} u_i F_ij v_j` is the **sub-matrix of `F`**, not the inverse of a sub-matrix of
the covariance. ⇒ The two differ, and the sub-matrix of `F` is chosen because it makes the
decomposition **additive and exact**: summing `⟨u,v⟩_S` over all ordered pairs of blocks of a
partition, cross terms included, returns `⟨u,v⟩` over the whole mask.

**Ⓓ⓵** That reconstruction is asserted, not assumed: the partition sums — diagonal plus cross terms
— reproduce the full-mask `⟨u,v⟩` to `< 1e-09` relative, for both partitions and for both `Ω_m` and
Σ. *Refuted by a larger residual, which would mean the split is not a decomposition of the quantity
the order asked about.*

**Ⓓ⓶** The cross terms are **reported, not hidden**. A per-band cosine formed from the diagonal
alone is a cosine of the restricted vectors, which is the right object for "where do the directions
part" — but it is not a share of the total, and the cross terms are what makes the difference
visible. *No arm: this is a statement of what is printed.*

## Ⓑ WHERE I EXPECT THE DEPARTURE — THE REGISTERED CALL

`Ω_m` enters the lensed CMB three ways on this mask: the matter–radiation transition (which sets the
first peak's height and the early-ISW rise), the angular-diameter distance (which slides every peak),
and the late-time potential decay (which smooths the damping tail through lensing). The mask starts
at `ℓ ≥ 100`, so the late-ISW plateau is **excluded** and only the first two and the lensing
smoothing are in play.

**Ⓑ⓵ BY BAND: the lowest `Ω_m` cosine is in `100`–`500`.** That is where the matter–radiation
transition's own signature sits, and where an approximate transfer function has the most room to
point somewhere else. *Refuted if any other band is lower.*

**Ⓑ⓶ BY BLOCK: the lowest is TT.** `Ω_m`'s transition signature is a temperature effect — the
early-ISW contribution has no polarisation counterpart — and TT carries most of the Fisher weight
below `ℓ = 500`. *Refuted if TE or EE is lower.*

⚠ **AND I NAME THE ALTERNATIVE I EXPECT TO LOSE TO, SO THAT LOSING IS INFORMATIVE.** If the
instrument's **lensing smoothing** is what differs — `model6.py:18` carries the separable
approximation as a named limitation, and `r7926` left the `49.8 %` normalisation drift standing —
then the departure sits in **`1500`–`1996`** instead, and `Ω_m`'s late-time potential term is the
defect rather than its transfer function. The two readings point at different repairs, which is why
the order asks.

**Ⓑ⓷ THE Σ CONTROL STAYS UNIFORM: every block and every band keeps `cos ≥ 0.97`.** If Σ's cosine
also collapses in one band, the departure is a property of that band — a mask edge, a binning
artefact, the damping tail — and not of `Ω_m`. *Refuted by any Σ band or block below `0.97`, and
that refutation would withdraw Ⓑ⓵ and Ⓑ⓶ as readings about `Ω_m`.*

**Ⓑ⓸** The full-mask cosines reproduce `r7929`'s from `60`'s **new** bank: `Ω_m` `0.934939` and Σ
`0.989530` to `< 0.002`. A cosine is scale-free, so the step repair cannot move them, and the point
is the same. *Refuted by a larger move — which would mean `r7930` changed more than the convention.*

## WHAT IS NOT CLAIMED

- ⚠ A band-localised departure is a **candidate** for a repair, as the order says, and **not** what
  sets the limit now: `r7929` measured the limit's Σ sensitivity sitting in the ruler, not here.
- ⚠ ① compares two **derivatives**. Neither side is right by virtue of a higher cosine.
- ⚠ ② is not begun; `60`'s RDSELF does not exist yet.
- ⚠ The sub-matrix-of-`F` choice is a choice. It is declared above, and a marginal (inverse of the
  covariance sub-matrix) reading would weight the bands differently; nothing here is claimed of that
  reading.
