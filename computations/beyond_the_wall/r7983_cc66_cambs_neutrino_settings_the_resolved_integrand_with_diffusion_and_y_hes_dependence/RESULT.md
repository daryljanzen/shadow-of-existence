# r7983 (cc66) — ㊾: the neutrino settings, the resolved integrand with diffusion, and Y_He's dependence

Order: `FOR_CC66.md` ⚑ `r7983` (69), item ㊾, three items — all banks for 60's second repair.
`PREDICTION.md` committed **alone** at `53c80f5bc` and pushed before a single solve. Eleven reads
registered, eleven run: **seven held, four refuted.** **One CAMB solve** for the whole revision,
against a registered bound of ten: items ① and ③ were registered as free and are free.

## ① The neutrino settings (0 solves)

| Σ (eV) | eigenstates | massive | massless | degeneracies | fractions | `ω_ν` |
|---|---|---|---|---|---|---|
| 0.000 | 0 | 0 | 3.044 | [] | [] | `0.0000000000` |
| 0.030 | 1 | 3 | 0.000 | `[3.0440]` | `[1.000]` | `0.0003230228` |
| 0.060 | 1 | 3 | 0.000 | `[3.0440]` | `[1.000]` | `0.0006451617` |
| 0.100 | 1 | 3 | 0.000 | `[3.0440]` | `[1.000]` | `0.0010749547` |
| 0.300 | 1 | 3 | 0.000 | `[3.0440]` | `[1.000]` | `0.0032243919` |

**The per-state degeneracy 60 needs:** one eigenstate carrying the whole `3.0440`, mass fraction
`1.0`, no massless species left — identical at every nonzero rung. The construction passes no
`neutrino_hierarchy` argument, which is `r7923`'s ruling ⑴.

**⛔ And the split is discontinuous at zero.** At Σ = 0 there is no massive eigenstate at all, the
whole `3.044` is massless and `ω_ν` is exactly zero. **A rung built at Σ = 0 is not the Σ → 0 limit
of the others** — the composite-bank hazard 60 hit from its own side.

The density is linear in Σ at `0.010754` per eV, i.e. **Σ over `92.9851` eV — not the `93.14`
usually quoted**. That same figure refutes Ⓐ⓷: linearity holds to `0.18` per cent, not the `0.1`
registered.

## ③ Y_He's dependence (0 solves)

| | value |
|---|---|
| `Y_He` at `N_eff 3.000` | `0.244995782789` |
| `Y_He` at `N_eff 3.044` | `0.245585254151` |
| the change | `+0.000589471361` |
| `dY_He/d(ω_b)` two-sided | **`+0.43338486`** |
| `dY_He/dN_eff` two-sided | `+0.01335643` |
| one-sided agreement | `0.0007` and `0.7057` per cent |

**⛔ Ⓒ⓶ refuted, and the registered sign was simply wrong reasoning:** `dY_He/dω_b` is **positive**.
More baryons means a higher baryon-to-photon ratio and *more* helium out of BBN.

## ② The resolved integrand with diffusion (1 solve)

**⛔ The order's own grid cannot reach the order's own bar.** 300 points log-spaced to `1e7` miss
CAMB's `rstar` by `0.01606` per cent against the `0.005` asked for — and adding points does not
help:

| n | ceiling | `r_s` (Mpc) | relative |
|---|---|---|---|
| 300 | `1e7` | `145.09678086` | `0.01606` % |
| 1000 | `1e7` | `145.09387627` | `0.01806` % |
| 3000 | `1e7` | `145.09362219` | `0.01823` % |
| 10000 | `1e7` | `145.09359333` | `0.01825` % |
| 3000 | `1e9` | `145.12015520` | `0.00005` % |
| 10000 | `1e9` | `145.12008981` | **`0.00000` %** |

**The residual is truncation, not coarseness.** CAMB's own integral runs effectively to the start
of the radiation era; a `1e7` ceiling loses about `0.018` per cent of the sound horizon. Both grids
are handed over in `integrand_resolved.npz`.

⌗ **That `0.018` per cent is the same order as the `+0.044` and `+0.042` per cent remainders 69 is
chasing** — worth knowing before either is attributed to physics.

### How CAMB defines z*, measured

**⛔ Ⓑ⓷ refuted, and the refutation is the answer.** Integrating CAMB's own opacity from *today*
reaches optical depth 1 at `1085.020730` — `4.903` from the `zstar` it returns, and converged
(1085.0207 at 20 000 and 100 000 points, from starts of `1e-3`, `1e-5` and `1e-8`).

**The difference is reionisation:**

| | value |
|---|---|
| this integral's κ at CAMB's `zstar` | `1.05594798` |
| `τ` as set | `0.055955` |
| z where κ = 1 + τ | `1089.924348` |
| CAMB's `zstar` | `1089.923737` |
| gap | **`0.000610`** |

**So `z*` is where the recombination optical depth reaches unity, with reionisation's contribution
excluded.** Asserted as an identity beside the refutation, not in place of it.

### The diffusion integrand

Hu–Sugiyama form from CAMB's own opacity,
`k_D^-2 = ∫ dη (1/(6(1+R)·dκ/dη))·(R²/(1+R) + 16/15)`:

| | value |
|---|---|
| this quadrature's `k_D` | `0.13930938` /Mpc |
| CAMB's `kd` | `0.13995211` /Mpc |
| apart | `0.4592` per cent |
| of `k_D^-2` below `10 z*` | `0.999206` |

**⚠ That agreement is ten times coarser than the `0.042` per cent remainder 60 is chasing, so this
reconstruction cannot settle that question.** Stated rather than left for a reader to compare.

## Scope

No limit, no crossing, no width, no parameter pinned. 60's closed sound horizon, its damping
remainder, its `156.31` meV crossing on a pure bank and its rung accounting are cited and never
re-measured. The quadrature is this seat's trapezoid, not the code's integrator; its gap is
published at both ceilings and the truncation claim rests on the recorded point-count sweep. The
epoch identity is measured against this build's own opacity and `τ`, so it is a statement about
this build's definition rather than about the code in general.
