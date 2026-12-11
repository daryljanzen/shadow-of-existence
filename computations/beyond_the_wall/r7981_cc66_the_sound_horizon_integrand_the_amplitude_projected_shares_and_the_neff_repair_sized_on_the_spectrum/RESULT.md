# r7981 (cc66) — ㊽: the sound-horizon integrand, the amplitude-projected shares, and the N_eff repair sized on the spectrum

Order: `FOR_CC66.md` ⚑ `r7981` (69), item ㊽, three items and two questions.
`PREDICTION.md` committed **alone** at `7eec85cab` and pushed before a single solve. Twelve reads
registered, eleven run: **eight held, three refuted, one withdrawn.** Four CAMB solves against a
registered bound of fifteen; item ② spent none.

## The two questions

**60's projection question, asserted as an identity rather than claimed.** CAMB's `thetastar`
equals `rstar/DAstar` at a relative `0.000e+00`, and `DAstar` equals the comoving radial distance
to `z*` at `0.000e+00` (`13955.744867` Mpc both ways). **So θ\* is `r_s(z*)` over the comoving
radial distance — the `D_M`-like one. 60's reading is right.**

**60's ㊻ question: no.** ㊻'s shares were read *without* the amplitude direction removed — each a
one-template least squares with nothing projected out. Item ② is the re-read.

## ① The integrand (2 solves)

30 log-spaced redshifts from `z*` to `1e6`, `c_s` from `R = 3ρ_b/4ρ_γ` with both densities from
CAMB's own background, at `N_eff = 3.044` and the instrument's `3.000`.

| | value |
|---|---|
| `r_s` at `N_eff 3.044` | `145.12008398` Mpc |
| `r_s` at `N_eff 3.000` | `145.34287308` Mpc |
| **the switch alone** | **`+0.153521` per cent** |
| against 69's `+0.151` sketch | `1.0167` of it — the sketch holds to under 2 per cent |
| against 60's `+0.196` (cited) | `0.7833` of the whole |
| remainder | `+0.042479` per cent |
| `R`, `c_s`, `c_s²` at `z*` | `0.61735046`, `0.45398061`, `0.20609839` |
| this trapezoid vs CAMB's integrator | `145.04152565` Mpc, `0.0541` per cent apart |

**⛔ The remainder is a subtraction, not a measurement** — 60's figure minus this one — so it
carries whatever the two constructions differ by. 60's own test settles it. The trapezoid gap is
published because a remainder test on this grid inherits it.

All four registered reads held, plus both identities.

## ② The ㊻ shares re-read with the amplitude removed (0 solves)

Same fourteen members, same Δ, same metric and window; the amplitude (the model vector) removed
from Δ **and** from each template. The raw column reproduces ㊻ at `0.000e+00`, so this is a re-read
of that table.

| template | raw | amp removed | | template | raw | amp removed |
|---|---|---|---|---|---|---|
| `N_eff` | `0.401254` | `0.407151` | | `ns` | `0.110634` | `0.139208` |
| `H0` | `0.356156` | `0.421355` | | `A_L` | `0.109230` | `0.109052` |
| `Ω_m` | `0.333152` | `0.492458` | | `reion width` | `0.012008` | `0.017264` |
| `Y_He` | `0.298091` | `0.532483` | | `Σ` | `0.008021` | `0.010397` |
| `AGauss1` | `0.292546` | **`0.547875`** | | `τ` | `0.000656` | `0.039984` |
| `θ*` | `0.269564` | `0.269116` | | `recomb fudge` | `0.000638` | `0.000031` |
| `ω_b` | `0.127115` | `0.126743` | | `fudge_He` | `0.000438` | `0.000003` |

Six jointly `0.631956` → `0.633309`; all fourteen `0.950685` → `0.952497`.

**The two facts pull apart, and that is the answer.** Removing the amplitude barely touches Δ — its
window norm falls `3.693530` → `3.691250`, keeping `0.999383`, because Δ is already almost
orthogonal to the model (whose own share is `0.000617`). **Yet the ranking is reshuffled**: the top
member goes from `N_eff` to `AGauss1`. What the amplitude removes from the *templates* is large
where what it removes from the *target* is negligible.

**Two refutations and one withdrawal:**

- **Ⓑ⓶ refuted** — shares were registered to fall or stay equal; most **rise**. Projecting a shared
  direction out of both sides can *improve* the alignment of what remains. The reasoning in the
  registration was wrong, not just the number.
- **Ⓑ⓸ refuted** — the six-parameter joint share rises (`0.631956` → `0.633309`).
- **Ⓑ⓷ withdrawn as unevaluable, and it is my error.** It was registered against an `A_s` member
  **㊻ does not have** — its fourteen are the six parameters, `θ*`, three recombination knobs,
  `Y_He`, `N_eff`, `A_L` and the reionisation width. The `0.724998` I quoted beside it belongs to
  `r7979` item ②'s `ℓ ≥ 800` norm share, at a different cosmology. Two tables were conflated when
  the registration was written. The withdrawal is in the record's own field with its cause, and the
  model direction's own share (`0.000617`) is reported in its place as a **substitute**.

## ③ The switch carried to the spectrum (2 solves)

CAMB at `N_eff 3.000` minus `3.044` at 60's point, whitened on the 555 mask.

| | value |
|---|---|
| its whitened norm, against Δ's | `0.731515` |
| fraction of Δ, whole mask | `0.278823` |
| **fraction of Δ, below ℓ 800** | **`0.422641`** |
| cosine with Δ, whole mask | **`+0.69275136`** |
| cosine with Δ, below ℓ 800 | **`+0.81649063`** |
| its own norm: ≥ ℓ 800 / < ℓ 800 | `0.835073` / `0.550140` |
| its own norm: TT / TE / EE | `0.708104` / `0.614372` / `0.348045` |

**Ⓒ⓸ refuted, in the direction that makes the repair worth making.** I registered a negative
cosine; it is strongly positive. With the sign convention stated in the module — Δ is
`A·m_instrument − A_ref·reference`, and the difference is `3.000 − 3.044`, both the instrument's
side minus mine — **positive is what it should be**: the switch points *along* the difference 60
measured. The registered sign was my reasoning, not a measurement.

Ⓒ⓵, Ⓒ⓶, Ⓒ⓷ held: larger below ℓ 800, under `0.5` on both so one knob cannot account for most of Δ,
and well over the `0.02` bar at which the repair earns its trouble.

## Scope

No limit, no crossing, no width, no parameter pinned. 60's `+0.196`, its range split and its
conclusions are cited and never re-measured. Δ is read from the record `r7977` built
bit-identically to 60's own banked figures. The amplitude direction is the model vector, which is
what profiling removes; ㊻'s table has no `A_s` member to offer as an alternative reading, and none
is invented.
