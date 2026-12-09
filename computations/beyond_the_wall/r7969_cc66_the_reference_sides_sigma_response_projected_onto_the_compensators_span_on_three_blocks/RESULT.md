# `r7969+cc66` ㊷ ② — RESULT

**The reference half of `60`'s `r7970` ②, at this seat's own point.** Fourteen CAMB solves, the
registered bound exactly. Five registered reads: **four held, one REFUTED.**

## The point, and why it is not `60`'s

    SUM 0.06   H0 68.398611536   OM 0.301316597   WB 0.022526822   NS 0.968718454   TAU 0.058107579

`r7923`'s profile minimum at the sum node — the point `r7967` ⑤ measured on. `60` reads
`r7956`'s fixed point, which differs in all four parameters. Two points is the independence ㊷
② asks for; it is also a stated limit on comparing the two sets of numbers.

## What was measured

Per block: Sigma's whitened, amplitude-projected lensed response, its residual after least squares
onto the span of the four compensators' amplitude-projected responses, and the pairwise cosines.
Conventions all taken from the code — `r7960`'s blocks and solve, `r7968`'s profiled amplitude and
central difference, `r7946`'s `proj_out`, `60`'s five steps.

| block | bins | norm | residual | residual / norm | keeps of raw norm |
|---|---|---|---|---|---|
| the damping tail | 29 | `1.640973e+01` | `3.143289e-01` | `0.019155` | `0.759185` |
| the acoustic peaks | 122 | `3.167554e+01` | `9.788110e-01` | `0.030901` | `0.997420` |
| the whole mask | 555 | `5.511224e+01` | `3.618111e+00` | `0.065650` | `0.999999` |

Cosines of Sigma with each compensator:

- the damping tail: `H0` `+0.972779`, `Omega_m` `+0.961199`, `omega_b` `-0.919633`, `n_s` `+0.536861`
- the acoustic peaks: `H0` `+0.924380`, `Omega_m` `+0.881202`, `omega_b` `-0.937601`, `n_s` `-0.321737`
- the whole mask: `H0` `+0.913409`, `Omega_m` `+0.862422`, `omega_b` `-0.871143`, `n_s` `-0.250725`

The compensators are strongly collinear — `H0` with `Omega_m` at `+0.9936` on the whole mask — so the
residual is well determined (rank four, Gram condition `1.066e+04`) while the **attribution** to one
compensator is not. No attribution is claimed.

## The four reads that hold

- **Ⓐ⓵** every block whitened by its own factor, all five responses finite and nonzero,
  and the amplitude projection strictly reduces Sigma's norm on each.
- **Ⓐ⓶** the residual fraction is below the registered `0.5` on the whole mask: `0.065650`.
- **Ⓐ⓷** `H0` is Sigma's largest single cosine on the whole mask in absolute value.
- **Ⓐ⓹** step stability: the tail's residual fraction moves `0.0089` relative between the
  central difference and the one-sided estimate at twice the sum step, and `cos(Sigma, H0)` on the
  whole mask `0.0008` absolute between `H0`'s whole step and half of it.

## ⛔ The read that is REFUTED

**Ⓐ⓸ — the tail is where Sigma is MOST absorbed, not least.** `0.019155` on the tail against
`0.030901` on the peaks. Registered the other way round, on the ground that Sigma's lensing signature is
strongest in the tail; the measurement says the compensators follow it there better than they do in
the peaks.

## The addendum (NOT registered), and what it changes about quoting the refutation

Written after the result, and it refuted its own first hypothesis too.

| block | bins | residual / norm | isotropic null | ratio |
|---|---|---|---|---|
| TT only | 185 | `0.055117` | `0.989130` | `5.572e-02` |
| TE only | 185 | `0.036831` | `0.989130` | `3.724e-02` |
| EE only | 185 | `0.043698` | `0.989130` | `4.418e-02` |

ⓐ **Polarisation is not where the information sits**: at equal dimension the TT block's fraction
is the LARGEST of the three.

ⓑ **Dimension orders the blocks**: by residual fraction they come out non-decreasing in bin
count. A residual fraction is in part a fit of `n` whitened bins by FOUR free directions — `29` on
the tail, `122` on the peaks, `185` per spectrum, `555` on the whole mask.

ⓒ **But dimension does not fix the figure**: the three spectra are tied at `185` bins and still
spread `0.036831` to `0.055117`. And against the one null that makes dimensions commensurable, Sigma's
fraction is smaller by a factor between `15` and `50` on every block, the spread of those factors
being `3.19` — so Sigma sits deep inside the span everywhere.

⇒ **The caution:** a residual fraction is comparable between two CODES on one block, which is
what `r7970` ② asks for. It is **not** comparable between blocks of different dimension, which
is what the refuted read compared. Nothing in the receipt or the INDEX row makes a cross-block
statement.

## Records

- `sigma_projection.py` / `.json` — the registered item, five reads, fourteen solves.
- `block_decomposition.py` / `.json` — the addendum, labelled `addendum, NOT registered`, importing
  the registered instrument so no convention can drift.
- receipt: `receipts/P15_CR_cosmology/P15_the_references_sigma_response_sits_deep_inside_its_compensators_span_on_every_block_and_the_residual_fraction_is_not_comparable_across_blocks.py`
  — seventeen arms, nothing failing, pins failable at one part in `10000`.
