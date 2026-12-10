# r7975 (cc66) — the first segment of the sum profile, and the Σ response banked for 60

Order: `FOR_CC66.md` ⚑ `r7975` (69), item ㊺, four items.
`PREDICTION.md` committed **alone** at `df5e341fd` and pushed before a line of any of the four
instruments existed. Eleven reads registered, eleven run: **seven held, four refuted.**

## ① The gradient at zero (`node_runner.py`, `first_segment.py`)

Two new free nodes on `r7939`'s own machinery, warm-started, `xatol=1e-3`, `fatol=5e-3`,
`maxfev=500`, mode `rd_camb`:

| Σ (eV) | `nfev` | converged | wall |
|---|---|---|---|
| 0.010 | 129 | on tolerances | 222 s |
| 0.015 | 143 | on tolerances | 270 s |

Neither hit the evaluation ceiling, so both are **nodes** and not stopped searches; the runner
banks `nfev` and `hit_maxfev` so that is a field and not a reading.

**The first segment rises at `54.8342` per eV against the `76.0539` average of the `0 → 0.030`
span it replaces — `0.7210` of it.** The three measured segments rise monotonically through the
mesh (`0→0.010` < `0.010→0.015` < `0.015→0.030`), so the profile is **convex at the origin** and
leaves zero with a finite slope, not a flat shelf the coarse sampling missed. Δχ²(0.010) =
`0.548342`.

Four-term split on that segment: CMB `0.572244`, BAO `0.310436`, lensing `0.111565`,
τ prior `0.005755`.

**Ⓐ⓹ refuted by the minimiser's own resolution.** Of the five compensators only `H0`'s shift
(`−0.051944852` of a grid step) clears the `1e-3` the minimiser was run at. The signs of `Om`,
`ombh2`, `ns` and `tau` are **not results** on a segment this narrow and are not reported as such.

Curvature, the order's own question, measured on **three** triples rather than one:

| triple (eV) | `C` (per eV²) | σ (meV) | 1.645σ (meV) | miss vs `33.980256` |
|---|---|---|---|---|
| 0, 0.010, 0.015 | `2803.6312` | `18.885981` | `31.067439` | `0.0857` |
| 0, 0.010, 0.030 | `2121.9573` | `21.708593` | `35.710636` | `0.0509` |
| 0, 0.030, 0.050 | `1262.9610` | `28.138765` | `46.288268` | `0.3622` |

It **more than doubles** across the mesh: a curvature quoted without its nodes is not a number.

## ② The bank for node 60 (`bank_for_sixty.py`)

`555` bins, `185` per spectrum, binned spectra at the profiled amplitude, residual, whitened
residual, Σ response and that response with the four compensators' span projected out — by
spectrum and by ℓ block, in `bank_for_sixty.npz`. The whitened residual's own norm-squared
reproduces the quadratic form at `543.074369` to better than one part in a million, so the
whitening banked is the scorer's. Eleven solves, `46.9` s; the Σ arm is one-sided at `h = 0.01`.

**Ⓑ⓶ refuted, and the arithmetic that refutes it is recorded beside it.** A projection shrinks the
**whole** vector, not every block. Global norm falls to `0.809081` of itself, TT to `0.798295`,
EE to `0.380262` — and **TE rises to `1.108063`**. The projection itself is right: the projected
response is orthogonal to all four compensators to better than `1e-14`, which is what makes the
refutation the read's and not the instrument's.

## ③ Σ alone against the compensators (`compensator_split.py`)

Raising Σ to `0.010` with all five parameters held at the Σ = 0 optimum costs `0.682582` in the
CMB term; re-profiled it costs `0.313786`. **The compensators therefore contribute `−0.368796`** —
they subtract, as registered, absorbing a little over half.

**But no single parameter compensates.** Moved one at a time *every* parameter **raises** the CMB
term: `H0` `+0.918807`, `Om` `+1.654140`, `ombh2` `+0.088615`, `ns` `+0.001024`,
`tau` `−0.000120`. The five sum to `+2.662467` against a joint `−0.368796`, leaving `−3.031263`
in cross terms. **The absorption is entirely a joint effect** — the same shape 60 found on its own
side at `r7968`, where four single-freeze shares summed to 4.4 rather than to 1. No partition is
quoted on either side.

## ④ The two widths (`two_widths.py`)

| scorer | `a` | `C` | σ (meV) | 1.645σ (meV) | miss |
|---|---|---|---|---|---|
| 613-bin, **profiled** | `40.8161` | `2803.6312` | `18.885981` | `31.067439` | `0.0857` |
| 555-bin, **re-scored** | `39.1880` | `1478.0865` | `26.010582` | `42.787407` | `0.2592` |

**Ⓓ⓵ holds** — more bins, less width. The `555`-bin number is a **re-score** of the `613`-bin
profile's minima, carried as a field (`the_555_is_a_rescore`) and not as prose, because the
`555`-bin optimum need not sit where the other's does.

**Ⓓ⓶ refuted, and it corrects this seat's own input to 69 at `r7971`.** See below.

## The correction owed to 69

At `r7971` this seat told 69 that *"the crossing therefore cannot be quoted as a Gaussian 95 per
cent limit at that curvature."* **That statement was conditioned on a curvature read from nodes
`0.03` apart.** With the gradient at zero resolved, the Gaussian 95 per cent point of the profiled
width is `31.067439` meV against the crossing of record `33.980256` — a miss of `0.0857`, and
`0.0509` on the `{0, 0.010, 0.030}` triple. **Both fine triples land inside a tenth where the
coarse grid gave `0.3622`.** The curvature was badly estimated at `r7971`, not the crossing; the
mesh dependence (`18.886` / `21.709` / `28.139` meV) is the quantity, and the `r7971` warning
should be read as a statement about that mesh rather than about the profile.

## Scope

Four measurements, none of them a limit. The `33.980256` meV crossing is **read** from `r7939`'s
banked record and is not re-derived; no crossing of this revision's own is claimed as a limit, and
the width in ④ is a width, not a bound. Nothing of 60's is computed: its own split, its halved mesh
and its `r7976` projection are cited and never re-run. The τ term at the four older nodes was
**computed here** at one solve apiece, because `r7939` banked only CMB, lensing, BAO and the total;
the record names which four nodes were re-scored, so no value is passed off as banked that was not.

## Defect recorded

`first_segment.py` read a `chi2_tau` key `r7939` never banked and died on it. That is why the four
older nodes are re-scored here, with `tau_computed_here` naming them in the record.
