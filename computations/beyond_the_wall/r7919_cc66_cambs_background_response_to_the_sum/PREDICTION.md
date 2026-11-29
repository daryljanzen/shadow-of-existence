# r7919 ㉓ — CAMB's background response to Σ, against the instrument's

**Registered by cc66 before a line of the computation exists.** Order: `r7919` (69), item ㉓.
Reference point, read from my own banked `r7853` record (`out5/rd_camb_0.000.json`), not restated by hand:
`H0 = 68.62482286766249`, `Om = 0.29900393654003676`, `ombh2 = 0.022497781492944166`,
`ns = 0.9681166502661205`, `tau = 0.05621002637166085`. Derived: **total `ω_m = Om·(H0/100)² = 0.140812`**.

## What is held, and what therefore moves

The order holds the **total ω_m**, ω_b, H0 and n_s. So as Σ rises, `ω_c = ω_m − ω_b − ω_ν` **falls** by `ω_ν`,
and nothing else in the background is free. This is the same convention ㉑① established on both sides.

The mechanism I am predicting from, stated so it can be wrong: at Σ = 0.06 eV each of the three degenerate
species is 0.02 eV and goes non-relativistic near z ≈ 40 (69's r7919 note). So **above z ≈ 40 the massive
species are radiation-like while the total ω_m is being held**, which means the quantity that actually
gravitates as matter through recombination and equality is `ω_m − ω_ν`, falling by

`ω_ν/ω_m = 0.4575 %` at 0.06, `1.1437 %` at 0.15, `2.2874 %` at 0.30 — a **fixed −7.625 % per eV** in the
clustering matter, exactly linear in Σ because `ω_ν = Σ/93.14` is.

Below z ≈ 40 the species are matter and the total is held, so the **late-time expansion is untouched**.
⇒ The response should be concentrated in the quantities set at or above recombination, and nearly absent
from the ones set by the late-time integral.

## ㉓① — registered: `z_eq` separates most at 0.06 eV

I read "separates most" as **the largest absolute fractional response per eV**, `|ΔX/X| / Σ` at Σ = 0.06,
and I register that reading so the arm cannot be rescued by switching to another one.

| quantity | registered central, fractional per eV at 0.06 | registered band | ground |
|---|---|---|---|
| **`z_eq`** | **−7.6 %** | **[−12 %, −4 %]** | `1+z_eq = ω_m,eff/ω_r`, and ω_m,eff carries the whole −7.625 %/eV |
| `H(z_*)` | −2.9 % | [−5.0 %, −1.5 %] | `δH/H = ½ · f_matter · δω_m,eff/ω_m,eff`, with `f_matter ≈ 0.75` at z_* = 1090 |
| `r_s(z_*)` | +1.9 % | [+0.8 %, +4.0 %] | `r_s ∝ ω_m^−0.25` at fixed ω_b; lower H before z_* gives a longer sound horizon |
| `θ_*` | +1.5 % | [+0.5 %, +3.5 %] | `θ_* = r_s/D_M`, so r_s's rise less D_M's near-zero |
| `D_M(z_*)` | +0.3 % | **\|·\| < 1.5 %** | H0 and total ω_m held ⇒ z ≲ 40 unchanged; only the z = 40…1090 stretch, ≈14 % of D_M, moves |
| `z_*` | ≈ 0 | **\|·\| < 1.0 %** | set by ω_b, which is held; ω_m enters only through the expansion rate at recombination |

**The ordering claim, which is the registration proper:** `|z_eq| > |H(z_*)| > |r_s| ≳ |θ_*|`, and
`D_M` and `z_*` are the two smallest. A measurement putting any other quantity first refutes it.

⚠ **The one thing most likely to refute me, registered as such.** My `z_eq` prediction assumes CAMB's
derived `zeq` is formed from the density that actually behaves as radiation at that epoch, so that a
relativistic massive species counts on the radiation side. **If CAMB instead counts the massive species as
matter at all times, `z_eq`'s response collapses toward zero and my ordering is wrong at its first place.**
I will read CAMB's own definition out of its source and state it with file and line before reporting the
number, and if the definition is the second one I will say the registration failed rather than reinterpret it.

⌗ A second, smaller exposure: `−7.625 %/eV` is exactly linear in Σ by construction, so if the measured
fractional response per eV is **not** near-constant across 0.06/0.15/0.30, the linear mechanism is incomplete
and I will say which quantity breaks it. I register that `z_eq`'s per-eV response varies by **less than 15 %**
across the three sums.

## ㉓② — registered: I expect CAMB to have no clean switch, and I will not build one

The order says to skip it if there is none, and not to build one. **I register the expectation that CAMB
2.0.4 has no clean switch** that freezes the neutrino *background* at its massless form while leaving the
mass in the perturbations, because the massive-species background density and the perturbation hierarchy are
fed by the same `grhormass`-type quantity derived from one distribution-function integral.

How I will establish it, before claiming it:
1. enumerate `CAMBparams`, its `Accuracy`/`accuracy` block and the massive-neutrino settings for any flag
   separating background from perturbations — reporting the names I find, not only the absence;
2. read the source at the point the massive-neutrino background density is formed, and show the same
   quantity reaches both sides, with file and line.

If a genuine switch does exist, I run it and report the 0.06 eV unlensed information both ways.
If it does not, I say so with the two readings above and **skip the part**, and I will not emulate it by
hand-setting `omnuh2` against `mnu` — that is building one, and it is refused here in advance.

## Refusing controls

Each of these refuses the computation rather than being reported as a result:

1. **total ω_m held**: `ombh2 + omch2 + omnuh2` equal across all four runs to `< 1e-12`;
2. **ω_b, H0, n_s identical** across the four runs, by exact equality, not by tolerance;
3. **flatness held** (`omk = 0`), so `D_M` responds only through `H(z)`;
4. **only Σ differs**: the four parameter sets agree on every other field I set;
5. **CAMB's own ω_ν/Σ reported**, not assumed to be `1/93.14` — if it differs, the `−7.625 %/eV` above is
   restated at CAMB's value before any arm reads it;
6. **determinism**: the Σ = 0 run repeated gives all six quantities bit-identically;
7. **the Σ = 0 run must agree with my banked `r7853` reference** on `r_s(z_*)`, which that record carries as
   `rd_camb` for the drag epoch — a different epoch, so I check consistency of the background, not equality.

## What this does not claim

Nothing here is about the instrument. 60 computes the same six quantities off the instrument's background as
its ①, and the comparison between the two sides is 69's to make, not mine. I state my side only.
