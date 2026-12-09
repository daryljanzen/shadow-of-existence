# `r7971+cc66` ㊸ — RESULT

**Both halves answered. Eleven reads registered, thirteen run, every one HELD.**

## ① — `㊶ ⑤` on the object `60` stated

Ten CAMB solves, the registered bound exactly, at this seat's own point, built exactly as `60`
states it: unwhitened, `max abs(d ratio_tt)` on `100`–`1996` (`1897` integer multipoles), base
`S000` at a sum of zero, denominator one sum node `S006` at `0.06` eV, arms separate.

**The denominator agrees first:** CAMB `0.001961339` against `60`'s `0.001988266` — a factor `0.986457`.

| par | step | `+` arm | `−` arm | worse | worst | ratio | `60`'s | factor |
|---|---|---|---|---|---|---|---|---|
| `H0` | `2` | `0.030914701` | `0.030818326` | `p` | `0.030914701` | `15.7620` | `16.0746` | `0.981` |
| `Omega_m` | `0.015` | `0.016430645` | `0.016972096` | `m` | `0.016972096` | `8.6533` | `8.3537` | `1.036` |
| `omega_b` | `0.0008` | `0.005869543` | `0.005835975` | `p` | `0.005869543` | `2.9926` | `3.1327` | `0.955` |
| `n_s` | `0.02` | `0.001225253` | `0.001251046` | `m` | `0.001251046` | `0.6379` | `0.6364` | `1.002` |

⇒ **Every ratio is inside five per cent of `60`'s, against a registered bar of a factor of
three.** So one grid step moving the operator more than one whole sum node is **physics**, not an
artefact of the instrument that reported it. All four of `r7967` ⑤'s unadjudicated reads HOLD
on this object: the ordering `H0 > Omega_m > omega_b > n_s` with no inverted neighbouring pair, `H0`
above one, every ratio inside the bar, `n_s` below one.

The one place the codes differ is a coin flip: three of four worse arms match `60`'s, and the fourth
is `H0`, whose two arms differ by `0.3` per cent of each other.

⛔ `r7967`'s `Ⓑ⓹` is **withdrawn as a read**, not quietly dropped: it registered the
whitening of a construction that turns out not to be the object. What it measured stays in `r7967`'s
record as the whitened question — what a step costs the *score* — which is still unasked.

## ② — the profile, and the quantity it does not have

No solve spent; `r7939`'s four nodes, four configurations. **The minimum sits at `Sigma = 0`, the
sampled boundary, on all four** — so there is no two-sided curvature and none is manufactured here.

| config | crossing meV | `C` (3 nodes) | `C` (4 nodes) | spread | quadratic crossing meV | relative miss | closer to |
|---|---|---|---|---|---|---|---|
| `free` | `33.980256` | `1262.9610` | `453.4025` | `1.7855` | `65.509559` | `0.927871` | `linear` |
| `ns_held` | `31.262441` | `1474.0213` | `520.0917` | `1.8342` | `60.638404` | `0.939657` | `linear` |
| `wb_held` | `31.874606` | `1246.2780` | `456.0123` | `1.7330` | `65.946566` | `1.068937` | `linear` |
| `both_held` | `30.189485` | `1491.4553` | `530.8985` | `1.8093` | `60.282954` | `0.996820` | `linear` |

- the one-sided curvature is `1262.9610` on three nodes and `453.4025` on four — **`1.7855` of the smaller**;
- because the profile is closer to **linear** than to quadratic in the sum: RMS residual `0.338064`
  against `1.187244`, a factor above three;
- a quadratic carrying that curvature reaches `2.71` at `65.509559` meV where the banked profile reaches
  it at `33.980256` — a relative miss of `0.9279`;
- and the departure is **signed**: beyond the nodes the quadratic OVERSHOOTS, giving `12.025743` at
  `Sigma = 0.1` eV where `9.711180` was measured;
- so the crossing **cannot** be quoted as a Gaussian `95` per cent limit at that curvature: the
  implied width is `28.138765` meV, whose `1.645` point is `46.288268`.

The free configuration's three terms at the four nodes are banked in the record for `60`'s own split.

## Records

- `sup_norm_object.py` / `.json` — ①, seven reads, ten solves.
- `sigma_profile.py` / `.json` — ②, six reads, no solve.
- receipt: `receipts/P15_CR_cosmology/P15_one_grid_step_beats_one_sum_node_in_camb_too_so_the_operator_finding_is_physics_and_the_sum_profile_has_no_usable_curvature.py`
  — eighteen arms, nothing failing, both pins failable at one part in `10000`.
