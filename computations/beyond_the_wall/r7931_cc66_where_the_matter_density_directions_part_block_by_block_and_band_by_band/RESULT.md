# `r7931` (cc66) — ㉘① WHERE THE `Ω_m` DIRECTIONS PART

Order `r7931` (69) item ㉘①. `PREDICTION.md` committed **and pushed** at `9306ca50c` before a line
of the computation existed. Record `band_split.json`. Receipt: **13 arms, 0 failed**.
**㉘② is not begun** — the order gates it on 60's RDSELF, which does not exist yet.

---

## THE TWO SIDES ARE AT ONE POINT, EXACTLY, AND 60's STEP REPAIR IS REAL

60's `r7930` re-banked at *"the STAMPED `r7884/limits_nuhier.json`, calibrated column"* — the same
source `r7927` read. The two points agree at **`0.000e+00`** on every one of the five coordinates, so
㉘ needed **no new CAMB solve**. And the `Ω_m` amplitude ratio now reads **`1.236826`** straight from
the bank, where `r7929` had to multiply by the grid step `0.0150` to reach an O(1) number at all.

Full-mask, from 60's new bank: `Ω_m` **`0.939730`**, Σ **`0.990802`**, against `r7929`'s own
at-my-point column `0.938701` / `0.990813` — the like-for-like baseline, since that is the point 60
re-banked at.

## ⛔ MY REGISTERED CALL IS REFUTED, AND THE ALTERNATIVE I NAMED IN THE REGISTRATION WINS

| ℓ band | bins | `cos Ω_m` | `cos Σ` (control) |
|---|---|---|---|
| `100`–`500` | 132 | **`0.989063`** | `0.998516` |
| `500`–`1000` | 168 | `0.969765` | `0.994519` |
| `1000`–`1500` | 168 | `0.918680` | `0.983705` |
| `1500`–`1996` | 87 | **`0.905880`** | `0.991266` |

I registered the lowest `Ω_m` cosine in `100`–`500`, where the matter–radiation transition's
signature sits. It is **highest** there and **lowest in the damping tail**, falling
**monotonically** with ℓ — measured, not asserted — with the departure concentrated in the two
highest bands and the four genuinely separated at a spread of `0.083182`.

⇒ The registration named this alternative in terms: *"if the instrument's lensing smoothing is what
differs — `model6.py:18` carries the separable approximation as a named limitation, and `r7926` left
the `49.8 %` normalisation drift standing — then the departure sits in `1500`–`1996` instead, and
`Ω_m`'s late-time potential term is the defect rather than its transfer function. The two readings
point at different repairs, which is why the order asks."* **The measurement picks the second.**

## BY BLOCK MY CALL HELD

| block | `cos Ω_m` | `cos Σ` |
|---|---|---|
| TT | **`0.928601`** | `0.988139` |
| TE | `0.954306` | `0.992580` |
| EE | `0.970052` | `0.995880` |

TT is lowest, as registered — `Ω_m`'s temperature-side signature, with no polarisation counterpart
for the early-ISW contribution.

## THE Σ CONTROL IS WHAT MAKES ANY OF THIS A STATEMENT ABOUT `Ω_m`

Every block and band keeps Σ's cosine above `0.983`; its own worst is `0.983705`. ⇒ The departure is
a property of `Ω_m` and not of a band, a mask edge or the binning. And Σ is **not merely flat** — its
worst band resolves structure of its own — so `Ω_m`'s fall is more than **fivefold** the control's
across the same four bands, which is why the uniformity means something.

## ⛔ A DEFECT IN MY OWN BAND RULE, WHICH GATED THE WHOLE READING

`(lo >= a) & (hi <= b)` is **not a partition**: it drops every bin that straddles a band edge. It
covered **549 of 555**, and the reconstruction residual was exactly that loss at `1.0e-02` — not a
metric subtlety. A split that silently discards the boundary bins could have been the very thing
that moved the lowest band, so nothing was readable until it was fixed. Bins are now assigned by
their own **centre** into half-open intervals, all `555` are covered exactly once, and the
reconstruction is exact at **`0.000e+00`** for both partitions and both parameters.

⚠ **And two more bars of mine were anchored to the wrong baseline**: I compared against `r7929`'s
readings at 60's **old** (`r7888`) point, where 60 has since re-banked at the stamped one. Corrected
to `r7929`'s own at-my-point column, read out of its record rather than retyped.

## WHAT IS NOT CLAIMED

- ⚠ A band-localised departure is a **candidate** for a repair, as the order says, and **not** what
  sets the limit now: `r7929` measured the limit's Σ sensitivity sitting in the frozen ruler.
- ⚠ This compares two **derivatives**. Neither side is right by virtue of a higher cosine, and
  nothing here says CAMB's damping tail is correct and the instrument's is not.
- ⚠ The restriction is the **sub-matrix of `F`**, declared as a choice because it makes the
  decomposition additive and exact. A marginal reading — the inverse of a covariance sub-matrix —
  would weight the bands differently, and nothing is claimed of it.
- ⚠ A per-piece cosine is a cosine of the **restricted vectors** and not a share of the total. The
  cross terms are printed and are not small: `Ω_m` carries `+3.906e+04` across the bands and
  `−2.003e+05` across the blocks.
- ⚠ ㉘② is not begun.
