# r7979 (cc66) — ㊼: CAMB's thermodynamics at the shared point, and three response vectors for 60

Order: `FOR_CC66.md` ⚑ `r7979` (69), item ㊼, two items — both **banks for 60**, not analyses of
this seat's own. `PREDICTION.md` committed **alone** at `adda7e32e` and pushed before a single
solve. Ten reads registered, ten run: **five held, five refuted.** Twelve CAMB solves against a
registered bound of thirty.

## ① The thermodynamic bank, at 60's shared ⒜ point

Σ = 0, `H0 = 68.0372665`, `Ω_m = 0.30267205`, `ω_b = 0.0222067339`, `n_s = 0.9572983225`,
`τ = 0.0559551232`, in the configuration `r7923`'s reference module builds.

| quantity | value |
|---|---|
| `z*` | `1089.923737` |
| `H(z*)` | `1552893.527462` km/s/Mpc |
| `r_s(z*)` | `145.120084` Mpc |
| `r_D(z*) = π/k_D` | `22.447626` Mpc (`k_D = 0.13995211` /Mpc) |
| `100 θ*` | `1.03985911` |
| `100 θ_D` | `0.16084864` |
| **`θ_D/θ*`** | **`0.15468311`** |
| `z_drag`, `r_drag` | `1059.397232`, `147.850284` Mpc |
| visibility in **z** | peak `1088.823737`, FWHM `196.770653` (`981.796516`–`1178.567168`) |
| visibility in **η** | peak `281.837716` Mpc, FWHM `38.767065` Mpc (`265.569872`–`304.336938`) |
| `η(z*)`, `η_maxvis`, `η₀` | `281.627716`, `281.882455`, `14237.372581` Mpc |
| `T_CMB`, `N_eff`, `Y_He` | `2.7255` K, `3.044`, `0.2455852542` (CAMB's own BBN value, not an input) |

**The conversion 60 asked for:** `d(θ_D/θ*)/dN_eff = +0.0037573423`, two-sided at a step of `0.1`,
with the one-sided estimate `0.4501` per cent away. So a damping-ratio difference divided by that
number is an equivalent `N_eff` shift.

**The ratio is the length ratio.** `θ_D/θ*` equals `r_D/r_s` to a relative `0.000e+00` — the common
angular diameter distance cancels exactly. That is also *why* my registered band was wrong rather
than the number being odd.

### Three refutations, all three my arithmetic and not CAMB's

| read | registered | measured |
|---|---|---|
| Ⓐ⓵ | the visibility peak sits **above** `z*` | `1088.823737` against `1089.923737` — it sits **below** |
| Ⓐ⓶ | `θ_D/θ*` between `0.2` and `0.5` | `0.15468311`, under the floor |
| Ⓐ⓹ | FWHM in z between `50` and `150` | `196.770653` — my band was set from a **half** width |

Held: Ⓐ⓷ (the derivative is positive) and Ⓐ⓸ (two-sided and one-sided `0.45` per cent apart).

**Two declared cross-checks**, carried as cross-checks and not promoted to reads: the ratio identity
above at `0.000e+00`, and this module's grid peak in conformal time against CAMB's own `tau_maxvis`
at `1.587e-04`.

## ② The three response vectors, at this seat's Σ = 0 optimum

A **different cosmology** from ①: `H0 = 68.62531028`, `Ω_m = 0.29899472`, `ω_b = 0.02249767`,
`n_s = 0.96811913`, `τ = 0.05620504` (r7939's banked free node). Whitened with the **same** `W`, `F`
and 555-bin mask the r7977 pass used, read from that revision's own `delta.npz` so the metric cannot
drift. Handed over as `responses_for_sixty.npz`.

| direction | `\|v\|_W` | ℓ<800 | ℓ≥800 | TT | TE |
|---|---|---|---|---|---|
| `θ*` (`H0` at fixed `ω_b`, `ω_c`) | `1.0698e+01` | `0.533207` | `0.845985` | `0.716032` | `0.605068` |
| `A_s` | `3.0404e+11` | `0.688751` | `0.724998` | `0.910389` | `0.190928` |
| damping (`N_eff` at fixed `θ*`) | `3.0398e+01` | **`0.746231`** | `0.665687` | `0.766420` | `0.336709` |
| `Y_He` (the alternative) | `2.3853e+02` | `0.453788` | `0.891110` | `0.895235` | `0.337861` |

Whitened cosines: `θ*·A_s = −0.13727139`, `θ*·damping = +0.31965941`, `A_s·damping = −0.13656752`,
`damping·Y_He = +0.54322322`, **`A_s·model = +0.99946999`**.

**The constructions are proved, not named.** On the damping arms `100 θ*` is held at `1.04130578`
and `1.04130628` against a base of `1.04130447` — a part in a million — while on the acoustic arms
it moves `1.03981852` → `1.04278598`. So one pair is a damping direction and the other a geometry
one, measured.

**The damping choice, reasoned before the fact.** The order left it to this seat; the registration
took `N_eff` at fixed `θ*` because `N_eff` took `0.401254` of 60's Δ below ℓ 800 at r7977 against
`Y_He`'s `0.298091`. `Y_He` is banked **beside** it, not discarded, and the reason sits in the
record's own field.

### Two refutations, and the first is the one 60 needs

**Ⓑ⓵ refuted: the amplitude direction *is* very nearly the model itself** — whitened cosine
`+0.99946999` against the `0.999` I registered. So once the amplitude is profiled, that direction
is almost entirely absorbed, and orthogonalising against the model will leave 60 very little of it.
That is worth more to 60 than the read holding would have been.

**Ⓑ⓸ refuted: the damping direction lives *below* ℓ 800**, `0.746231` against `0.665687`. Only `θ*`
(`0.845985`) and `Y_He` (`0.891110`) sit mostly in the tail, where I had registered everything but
the amplitude there.

Held: Ⓑ⓶ (`θ*` and damping not near-degenerate), Ⓑ⓷ (the two damping knobs agree at `+0.543`), and
Ⓑ⓹ (all four carry more norm in TT than TE).

## Scope

Two banks handed over. No limit, no crossing, no width of the sum, and no parameter of the fit is
pinned. 60's pull, its shape difference, its ℓ-range split and its conclusions are cited and never
re-run. **The four directions are for 60 to orthogonalise: this pass orthogonalises nothing and
draws no conclusion from them beyond the registered reads.**

Three limits stated rather than worked around: the visibility in z and in η are different functions
and their peaks are never averaged; the four directions are **not a basis** and nothing is summed
over them, two of them being alternative readings of one physical direction; and `Y_He` is CAMB's
own BBN value here rather than an input, so moving it moves a quantity the configuration otherwise
derives — which is why it is the alternative and not the primary.
