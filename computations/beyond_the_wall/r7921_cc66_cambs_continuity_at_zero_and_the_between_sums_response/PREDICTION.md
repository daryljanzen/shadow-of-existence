# r7921 ㉔ — CAMB's continuity at Σ → 0, and the information between nonzero sums

**Registered by cc66 before a line of the computation exists.** Order: `r7921` (69), item ㉔.
Reference point read from my own banked `r7853` record, not restated by hand:
`H0 = 68.62482286766249`, `Om = 0.29900393654003676`, `ombh2 = 0.022497781492944166`,
`ns = 0.9681166502661205`, `tau = 0.05621002637166085`. Total `ω_m = 0.140812`, held, with
`ω_c = ω_m − ω_b − ω_ν` taking the whole move — the same convention as ㉑①, ㉓ and the bank.

## What is at stake, stated so the registration can be wrong

69's candidate for the `0.56` halving at 0.06 eV: **every information figure on both sides is a
difference from Σ = 0**, and on CAMB's side Σ = 0 is the *massless* configuration while Σ > 0 switches
to three massive species. A difference taken across a configuration change would inflate the
response at the smallest step and fade at larger ones — which is the shape CAMB shows.

⌗ **The arithmetic that makes me doubt it carries the halving.** At Σ = 1e-4 eV,
`ω_ν ≈ 1.075e-6`, so `ω_c` moves by `ω_ν/ω_m ≈ 7.6e-6` — and each species, at `3.3e-5` eV, is below
today's `T_ν ≈ 1.7e-4` eV, so it is relativistic *at every epoch*. The physics at 1e-4 is therefore
the massless physics to parts in `1e-6`. **Any change larger than that is CAMB's numerical treatment,
not its cosmology** — massless species are evolved as a free-streaming hierarchy, massive ones on a
momentum grid of `neutrino_q_boost` momenta, and the two agree only to the grid's truncation.

## ㉔① — registered: CONTINUOUS, and the discriminator is the RATIO and not either size

| quantity | registered central | registered band |
|---|---|---|
| `max\|C(1e-4) − C(0)\|/C` over TT, TE, EE on the 555 mask | `3e-5` | **`[1e-7, 1e-3]`** |
| `max\|C(1e-3) − C(0)\|/C` | `3e-4` | **`[1e-6, 3e-3]`** |

**The registration proper is the RATIO, because that is what separates the two hypotheses and neither
size does.** A physical response scales with Σ, so the 1e-3 change should be about ten times the
1e-4 change. A **configuration switch is a step independent of Σ**, so the two changes would be
comparable.

⇒ **I register `ratio = max|C(1e-3) − C(0)| / max|C(1e-4) − C(0)| ≥ 3`**, i.e. scaling and not a step.
**A ratio near 1 refutes this and supports 69's candidate**, and I will say so in those words.

⌗ *So I am registering AGAINST the order's candidate on this part, with the grounds above: the
species is relativistic at all epochs at these masses, so there is almost nothing for a jump to be
made of beyond the grid switch — and a grid switch is a step, which the ratio detects.*

⚠ **What would make me wrong in a way I should name now.** If CAMB sets `num_nu_massive = 0` at
`mnu = 0` and three massive species at any `mnu > 0`, the switch happens between my first and second
points, so the *step* sits entirely inside `C(1e-4) − C(0)` and would push the ratio **below** 1 —
the registered arm fails low, not high. I will read which configuration CAMB actually builds at each
of the three sums, from `num_nu_massless` / `num_nu_massive` / `nu_mass_eigenstates`, and report it
**before** the ratio, so the number is read against a known configuration rather than an assumed one.

## ㉔② — registered: the between-sums informations are comparable to each other and to the upper from-zero figures

Fisher form of ㉑②/⑳②: `A` and `P` built at Σ = 0 from the lensed model and **held**, unlensed
per-bin response, amplitude projected, 555 mask — so every figure here is comparable to the banked
`3454.61 / 3282.57 / 3869.20` at 0.06 / 0.15 / 0.30 from zero.

| quantity | registered central | registered band |
|---|---|---|
| `F` of `[C(0.15) − C(0.06)]/0.09` | `3400` | **`[1500, 8000]`** |
| `F` of `[C(0.30) − C(0.15)]/0.15` | `3800` | **`[1500, 8000]`** |
| their ratio | `0.9` | **`[0.5, 2.0]`** |

**The registration proper:** the two between-sums informations agree with each other within a factor
of two, **and** each sits within `±25 %` of the from-zero figure at the upper end of its own interval
(`3282.57` for 0.06→0.15, `3869.20` for 0.15→0.30). Grounds: ㉑② measured the per-bin responses at
0.06 and 0.30 correlating at `0.983886`, so the response direction barely turns across the band; a
near-constant direction with slowly varying magnitude makes a secant between two sums close to the
secant from zero at the upper sum.

⌗ **And I register the reading this is FOR, in advance:** if the between-sums figures come out close
to the from-zero figures above 0.06, then **differencing from zero is not distorting the upper sums**,
and whatever is special about 0.06 is special at 0.06 alone. *That is consistent with 69's candidate
without confirming it* — the candidate needs the zero node itself to be the culprit, and ㉔② cannot
see the zero node at all because it never uses it. **I will not report ㉔② as evidence for or against
the candidate**; only ㉔①, and 60's side, can speak to it.

## Refusing controls

1. **total ω_m held** across all five runs (`0`, `1e-4`, `1e-3`, `0.06`, `0.15`, `0.30`) to `< 1e-12`;
2. **ω_b, H0, n_s, τ identical** by exact equality, not tolerance;
3. **`A` and `P` built once at Σ = 0 and held**, so the informations are comparable — asserted, not assumed;
4. **the amplitude projector's scale invariance** re-checked here as in ㉒Ⓓ, so no normalisation enters `F`;
5. **CAMB's neutrino configuration reported at every sum** (`num_nu_massless`, `num_nu_massive`,
   `nu_mass_eigenstates`, `omnuh2`), so ㉔①'s ratio is read against a known configuration;
6. **the 555 mask re-derived** from `(BIN_LO >= 100) & (BIN_HI <= 1996)` and asserted to be 555 bins,
   185 per block, rather than taken from a stored index;
7. **determinism**: the Σ = 0 run repeated gives bit-identical spectra.

## What this does not claim

Nothing about the instrument. 60 computes ㉔② on the instrument within the `nuhier` rung alone, and
the comparison is 69's. I do not read 60's figures before banking mine, as the order requires.
