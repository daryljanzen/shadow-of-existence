# r7923 ㉕ — the reference's full Fisher block, and its χ² split by term

**Registered by cc66 before a line of the ㉕ computation exists.** Order: `r7923` (69), item ㉕.
Reference point from my own banked `r7853` record: `H0 = 68.62482286766249`,
`Om = 0.29900393654003676`, `ombh2 = 0.022497781492944166`, `ns = 0.9681166502661205`,
`tau = 0.05621002637166085`. **Three DEGENERATE species on both sides**, per `r7923`'s ruling ⑴,
which also retires the `neutrino_hierarchy='normal'` build my ㉑②/㉒② figures used.

## The question the order puts, and why it is not about the Σ response

69's point: a **7 per cent** information deficit widens `σ(Σ)` by about **4 per cent**, and cannot
make `193.5` meV out of `30.56`. So the gap is not in the spectra's response to Σ. The two numbers
on the record that locate it:

- the reference's CMB-only marginal width `0.0226` eV sits close to its conditional `0.0188` eV, and
- the instrument's conditional `σ ≈ 0.023` eV against its **profile** curvature `σ ≈ 0.07` eV (`r7908`).

⇒ **Profiling triples the instrument's width and barely touches the reference's.** ㉕① asks which
parameter that belongs to.

## ㉕① — registered: on MY side Ω_m/H0 dominate; the INSTRUMENT's inflation belongs to the TILT

Two separate registrations, because the order asks for one and my computation measures the other.

**⒜ On the reference, which I compute.** `σ(Σ)` with each other parameter held in turn, at
Σ = 0.06 eV off the boundary, on CMB 555 + lensing + BAO + τ:

| quantity | registered central | registered band |
|---|---|---|
| `σ(Σ)` marginalised, all six others free | `0.021` eV | **`[0.012, 0.028]`** |
| `σ(Σ)` conditional, all six held | `0.017` eV | **`[0.009, 0.022]`** |
| ratio marginal / conditional | `1.25` | **`[1.00, 1.70]`** |

**The registration proper is the ORDERING of the single-parameter holds:** holding **`Ω_m`** or
**`H0`** tightens `σ(Σ)` most, and holding **`ω_b`** or **`n_s`** tightens it least — by a factor of
at least **three** between the largest and smallest effect. Grounds: Σ reaches the reference mainly
through the matter sector and the distance to last scattering, and `H0`–`Ω_m` is the degenerate
direction (`ρ = −0.91`, used in ⑳③); whereas my own ⑲② measured the Σ block **nearly orthogonal**
to `ω_b` and `n_s` at `ρ = 0.04` each.

**⒝ Which parameter the instrument's inflation belongs to — the order's actual question.** I
register **`n_s`, the tilt**, on two pieces of 60's own record rather than on a hunch:

- `r7896` found the instrument's cross-block interference to be **"the tilt's alone"**;
- 60 measured that freeing `ω_b` and `n_s` moves **the instrument's** limit by `89.6` meV and the
  reference's by `0.28` — the factor of `320` ⑲② called the largest unexplained number here.

⇒ **And the two halves make a discriminator rather than one guess.** If `n_s` is near-inert on my
side (as ⑲② says) and dominant on 60's, the inflation is the **instrument's tilt coupling** and not
a property of Σ. If `n_s` turns out dominant on MY side too, then it is the likelihood's and my ⒜
ordering is wrong — and I will say so in those words rather than keeping ⒝.

⚠ **Where this could fail in a way I should name now.** The amplitude is the seventh parameter and I
have not held it before in this block. If the amplitude's hold dominates everything, both halves of
⒜ are beside the point, because `A` and `τ` trade through `A e^{−2τ}` and the τ prior is what
normally stops that — so an amplitude-dominated answer would mean my likelihood's τ prior is doing
less work than I think. I register that **the amplitude's hold is NOT the largest**, and that if it
is, I report it as a defect in my own block rather than as a finding about Σ.

## ㉕② — registered: no term's χ² FALLS with Σ on the reference

The reference's profile minimum is at Σ = 0 (⑲④, measured). So with the other parameters re-profiled
at each sum, I register:

| claim | registered |
|---|---|
| total χ² is **non-decreasing** from Σ = 0 through 0.06, 0.15, 0.30 | monotone, no exception |
| the **CMB** term carries the majority of the rise at every sum | `> 50 %` of Δχ² |
| the **τ** term contributes `< 5 %` of the rise | τ is profiled and its prior is narrow |
| **no single term falls** by more than `0.5` in χ² anywhere | `0.5` is the slack for re-profiling noise |

⇒ **That last one is the registration proper, because it is what the comparison needs.** The
instrument's minimum sits at `0.06` eV, so on its side **some term must FALL** between 0 and 0.06.
If no term falls on mine and one falls on 60's, the split names the puller. If a term falls on mine
too, the offset is not the instrument's alone and I will say so.

⌗ *Registered band on the total: Δχ²(0.06) − Δχ²(0) between `0.5` and `6`, since `30.56` meV ≈
`1.64σ` on a width near `0.02` eV puts 0.06 eV at roughly `3σ`, i.e. Δχ² ≈ 9 at the far end, and
0.06 is inside that.*

## Refusing controls

1. **three degenerate species in every build**, asserted from `num_nu_massive`/`nu_mass_eigenstates`
   and reported, per ruling ⑴ — the defect ㉔ found is not to be repeated silently;
2. **total ω_m held** as Σ moves, `ω_c = ω_m − ω_b − ω_ν`, to `< 1e-12`;
3. **the Fisher block symmetric** to `< 1e-8` relative, and **positive definite** (all eigenvalues
   `> 0`), asserted rather than assumed;
4. **the marginal is the conditional's bound**: `σ_marg ≥ σ_cond` for every parameter, which is a
   theorem and so a check on my arithmetic rather than on the physics;
5. **each "hold" is the submatrix inverse**, cross-checked against dropping the row/column, two ways;
6. **the χ² terms sum to the total** at every sum, to `< 1e-6`;
7. **the Σ = 0 point reproduces my banked `r7853` total** within the step the grid allows.

## What this does not claim

Nothing about the instrument: 60 computes the same block on the composite and the same split, and
the comparison is 69's. ⒝ above is a registered **expectation** about 60's side, not a measurement
of it, and I do not read 60's figures before banking mine.
