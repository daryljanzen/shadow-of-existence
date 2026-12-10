# r7977 (cc66) — ㊻: what the zero-mass code difference looks like, and the r7971 pointer

Order: `FOR_CC66.md` ⚑ `r7977` (69), item ㊻, two items.
`PREDICTION.md` committed **alone** at `c24e7af1f` and pushed before a line of either instrument
existed. Seven reads registered on ①, seven run: **two held, five refuted.**

## The STOP, spent before any fit — and it earned its keep

`r7976` banked Δ's norm and projection but not Δ itself, so ① had to rebuild it. The rebuild
reproduces 60's own two figures exactly:

| | rebuilt here | 60's banked | relative |
|---|---|---|---|
| `\|Δ\|_F` | `7.331482922268` | `7.331482922268` | `0.000e+00` |
| Δ's projection | `−0.704246715110` | `−0.704246715110` | `0.000e+00` |

Zero CAMB solves: the reference side is read from 60's `camb_zero_mass.npz`, the instrument side
rebuilt from the instrument's own model.

**⛔ The first run failed it, and the half that caught the fault is the half a looser receipt would
not have had.** `model3` reads `POL_DIR` from the environment and defaults to `bank/pol_grid`;
`r7976` ran on `pol_full` and recorded that. Under the default:

| | mine, wrong bank | 60's |
|---|---|---|
| `\|Δ\|_F`, relative | `3.8e-05` | — |
| Σ direction surviving the compensator span | `0.5238` | `0.0260` |
| the residual's projection | `+0.1471` | `+0.7914` |

**The norm alone would have waved it through.** The bank is now set in the module before the import
and recorded in the output.

## ① The templates

Δ whitened, restricted to the order's window: `ℓ < 800` in TT and TE, **156 of the 555 bandpowers**,
78 each. Fourteen templates, one-sided at declared steps, 14 CAMB solves against a registered 30.

| template | alone | cosine | | template | alone |
|---|---|---|---|---|---|
| `N_eff` | **`0.401254`** | `0.800939` | | `ns` | `0.110634` |
| `H0` | `0.356156` | `0.765157` | | `A_L` | `0.109230` |
| `Ω_m` | `0.333152` | `0.745193` | | `reion width` | `0.012008` |
| `Y_He` | `0.298091` | `0.712266` | | `Σ` | `0.008021` |
| `AGauss1` | `0.292546` | `0.706759` | | `τ` | `0.000656` |
| `θ*` | `0.269564` | `0.682981` | | RECFAST fudge | `0.000638` |
| `ω_b` | `0.127115` | `0.487925` | | fudge_He | `0.000438` |

**Jointly `0.950685`, leaving `0.049315` over.** The six-parameter span alone takes `0.631956`.

**The answer: it looks like the damping scale and the thermodynamics that set it** — the
relativistic species, the expansion rate, the matter density, the helium fraction and RECFAST's own
Gaussian correction, every one a quantity that moves where and how sharply the spectrum damps.

**⛔ And the sharpest line is a non-correspondence.** Of the three recombination knobs, the plain
RECFAST fudge shifts the recombination redshift **the most** (`z* +0.110736`) and takes almost
none of Δ (`0.000638`), while `AGauss1` shifts it **five times less** (`+0.021490`) and takes
`0.292546`. So what Δ resembles is the *shape* of that correction, not a shift in when
recombination happened.

**The recombination CODE switch is UNMEASURED, not measured-and-null:** HyRec is not compiled into
this container's CAMB, and the module, the record and the receipt all say so. `AGauss1` and
`fudge_He` are an **unregistered addendum**, chosen after the single fudge direction came in near
zero; the two registered recombination reads are judged on the object they were registered against.

### The five refutations

| read | registered | measured |
|---|---|---|
| Ⓐ⓵ | the six-parameter span takes < half | **`0.631956`** — largely parameter-like |
| Ⓐ⓶ | the recombination pair is the largest non-parameter fraction | `0.000638` against `N_eff`'s `0.401254` |
| Ⓐ⓷ | `θ*` beats any single one of the six | `0.269564` against `H0`'s `0.356156` |
| Ⓐ⓹ | `A_L` takes under 5 per cent | `0.109230` — lensing reaches below ℓ 800 further than allowed for |
| Ⓐ⓺ | `Y_He` and `N_eff` each take less than the recombination pair | both beat it |

### The read that holds, and it is the one 60 needs

**Ⓐ⓻ holds: the window's two halves are not explained by one template in common.** TT's best single
template is `N_eff` at `0.439712`; TE's is `Ω_m` at `0.570445`, 78 bins each. That is the shape of
60's open question — the residual's pull is largest in TE while Δ is largest in TT.

Ⓐ⓸ also holds: the joint leftover is `0.049315`, under the registered 30 per cent.

**The two readings of the window disagree about the top template** — whiten-then-restrict (the
order's own construction, the primary) puts `N_eff` first at `0.401254`; restrict-then-whiten puts
`AGauss1` first at `0.370857`. Reported, not resolved by preferring one.

## ② The r7971 pointer, as ruled

The landed `r7971` row keeps **every figure exactly as measured** and gains one pointer forward to
the `r7975` row, naming the stale part as the *conclusion* and not the figures. Verified by set
comparison against `origin/main`: one row main has that this tree lacks (the row before the edit)
and two rows added (the row after it, and the new `r7977` row).

## Scope

A fit and a pointer; no limit, no crossing, no width, and no quantity of record moves. The
registered `1e-12` bar on 60's cached spectrum was **not met and its replacement is derived**: 60's
own reference module, run here at 60's own point, misses that cache by the same `8.580e-07`, so the
drift is this container's CAMB. The bar that means *one configuration* is in-process agreement with
that module, which comes in at `0.000e+00`, and the drift is measured on the only thing it can
reach — it moves the fitted vector by `1.081e-06` relative, five orders below the smallest fraction
reported.

The alone-fractions are one-template least squares and are **not a partition**: the templates are
near-degenerate by construction (`θ*` against `H0`, `N_eff` against the damping), and nothing sums
them.

## Defect recorded

`get_derived_params()` returns `100·θ*` while `set_cosmology(thetastar=)` wants `θ*`; CAMB refused
the first with "theta looks wrong", which is how it was caught.
