# r7986+60 — the ceiling checked, CAMB's criterion measured on this side, and the stop that fired

**Order `r7985` (69), items ① and ② and ruling 3.**  Registered at `1a62e37f7`, pushed alone before
anything was measured.  **39 arms, 0 failed, 6 refuted, 0 CAMB solves, 5.7 s.**  The instrument is
**unchanged by this revision**: no default was flipped and no switch was added.

⛔ **`PREDICTION.md`'s stop S2 fired, so the adoption ordered in ② was NOT taken.**  The fork and
this seat's recommendation are in `FOR_66_FROM_60.md`.

---

## ⓪ The three receipts red on main — two of them this seat's, both repaired

`r7985` gained an item ⓪ after the order was first written: three of this line's receipts went red
on main's plain suite once `r7984`'s `Y_He_bbn` lines changed the instrument's bytes.  **69 repaired
one itself** (the recorded-parameter-widths receipt, green on main, **21** arms here).  The other
two were this seat's and are repaired here, both in the direction `69` asked for — **robust to the
next edit, not re-pinned to one more object name.**

- **The census receipt** (`Ⓑ③` the fixed point, `Ⓑ⑦` the control list at 0 of 6 both ways).  Its
  machinery — `r7884`'s `tighten_nuhier.py`, which it imports rather than copies — gains an
  **eleventh part** on 69's own model: the relation's two constants matched on **exact value**, its
  one function dropped whole, and two further controls.  ⛔ *And gate `⓪` of that machinery was
  comparing each pinned binding to the instrument's **text**, so it reddened on a **line wrap**
  (`_YHE_BBN_C` spans two lines).  It now compares the assignment's value as an AST against the pin
  as an AST: a re-wrap cannot redden it and a moved value must.*  ⇒ **35** arms, **0** failed; the
  machinery **0** gates failed with **eight** controls both ways.
- **The composite receipt** (`Ⓐ③` the object name, `Ⓡ①` the record's count).  Its record's
  reversion was one revision's four mechanisms, typed into a transformer.  It is now a **declared
  table**, `REVERSIONS`, one row per revision naming assignments by target, default arguments by
  position, tests by the name they test, functions by their name and inserted branches by the string
  their own test compares — **the next edit adds a row and nothing in the transformer moves**.  And
  `Ⓡ①ᵃ`, which pinned *seven statement lines, all of them in the DNEFF block*, now asserts that the
  table **accounts for the whole difference**, measured on the two sources' own **top-level
  statements** rather than on their text — because a first repair counted text lines and left five
  unaccounted, every one of them a continuation, a docstring or a second line of a statement the
  table does name.  ⇒ **12** differing statements, **0** unaccounted, both rows live; the receipt
  **15** arms, **0** failed.

⌗ *The shape both repairs share is the standing guard: a defence against the tree changing has to
ENUMERATE the states it may produce, and a disjunction beats a pin.  A count and an object name are
pins; a declared class list and a statement-level accounting are enumerations, and they redden on
the thing they are for rather than on a reflow.*

## ① The ceiling — checked first, as ordered, and it is not the remainder

`rs_from(z_lo)` integrates the instrument's own `c_s/(a² H)` from `a = 1/(1+z_lo)` **up to** `A_REC`.
The control arm's default call is `rs_from(1e8)` (`ACOUSTIC_two_arm.py:971`), so **the ceiling is
finite**, and the comment beside it — *"default: from a ~ 0"* — is an approximation, not the limit.
The CR arm does not share it: there the lower limit is `Z_START`, solved from `LATARG` by `brentq`.

| ceiling in z | `r_s` deficit against `1e9` |
|---|---|
| `1e6` | 0.18413725 % |
| `1e7` | 0.01826438 % |
| **`1e8` (the default)** | **0.00166055 %** |
| `1e9` | 0 (reference) |
| `1e10` | −0.00016606 % |
| `1e12` | −0.00018432 % |

The deficit scales as `1/z_c`: the ratio at `1e7` to `1e8` is **10.999**, and the integrand is flat
to `2.0e-06` over `a ∈ [1e-11, 1e-9]`, which is the mechanism — `H ∝ a^-2` in radiation domination
makes the integrand tend to a constant, so the missing piece is proportional to `a_lo`.

**`1e9` is not itself converged**: it loses a further `0.00018432 %` against `1e12`, so the default's
deficit against the converged integral is **`0.00184487 %`**.  That is **one twenty-fourth** of the
`+0.04365380 %` remainder.  ⇒ **On this side the ceiling is not the remainder**, and cc66's
`0.018 %` warning at `1e7` is reproduced here as `0.0183 %` at the same ceiling — two codes'
quadratures of the same truncation.

## ② The epoch by CAMB's criterion — measured, and it is the wrong epoch for this instrument

This instrument carries **no reionisation** — the string occurs zero times in the instrument and
zero times in its ionisation module, whose history is a Peebles three-level atom on `z ∈ [3000, 80]`
with the fraction **held** at `x_e = 2.468e-04` below it.  So CAMB's criterion reduces here to
`τ(η) = 1` with nothing to subtract; `τ` is strictly monotonic on the module's own 40 000-node grid
and has **exactly one** unity crossing.

**It lands at `z = 1091.0111666572`.**

| epoch | z | `r_s` vs the reference | `k_D`, helium unset | `k_D`, `YHE=bbn` |
|---|---|---|---|---|
| the literal `Z_REC` | 1089.9000000 | **+0.04365380 %** | −0.01860647 % | −0.02687909 % |
| the reference's own `z_*` | 1089.9237372 | +0.04221998 % | −0.00863233 % | **−0.01690633 %** |
| this instrument's visibility peak | 1090.0444597 | +0.03492851 % | **+0.04209979 %** | +0.03381879 % |
| **`τ = 1`, the criterion** | **1091.0111667** | **−0.02341749 %** | **+0.44821991 %** | **+0.44306437 %** |

*The status quo reads `r_s` at the literal and `k_D` at the visibility peak: `+0.04365380 %` and
`+0.04209979 %`.  That split reading is the two-epoch defect `r7984` ① found.*

**What the criterion does, read at its own epoch.**

- `r_s` **overshoots**: the move is `−0.06704203 %`, which is **153.58 %** of the remainder.  `r_s`
  goes from `+0.0437 %` high to `−0.0234 %` low; the absolute remainder falls by only `46.36 %`.
- `θ*` moves by **more** than `r_s`, not less, by the ratio `1.022899`.  `eta_rec` falls as the epoch
  rises and `D_M = eta_0 - eta_rec` therefore **lengthens** (`+0.00153625 %`), so numerator and
  denominator move in **opposite** directions.
- `k_D` **widens** from `+0.04209979 %` to `+0.44306437 %` — a factor of **10.52**.
- The two moves on `k_D` are **not additive**: the helium move shrinks from `−0.00828100 %` to
  `−0.00515554 %`, by **37.7 % of itself**, when `r_D` is read at `τ = 1`, because the diffusion
  integral's helium sensitivity sits **below** that epoch.

**Why.**  The definition agrees between the two codes and the **recombination histories do not**:
the same criterion gives `1089.9243475779` on CAMB's history and `1091.0111666572` here, a gap of
**+1.0868190793** in z.  And `k_D` is **6.9612 times more sensitive to the epoch than `r_s`** —
`+0.42031011 %` against `−0.06037881 %` per unit redshift.  So a `1.09`-redshift error in the epoch
costs `r_s` `0.066 %` and `k_D` `0.457 %`, and the criterion imports that error whole.

⇒ **Stop S2 fired** (a net widening on `k_D`), so no default was flipped.

### Four further measurements, UNREGISTERED and disclosed as such

1. **The locus where this instrument's own cumulative diffusion scale equals the reference's `r_D`
   is `z = 1089.9442805894`** — `0.044` above the literal, `0.100` **below** the visibility peak,
   and `1.067` **below** `τ = 1`.
2. **The two remainders pull the epoch in opposite directions.**  `r_s` wants `z = 1090.622999`
   (`+0.723` from the literal); `k_D` wants `z = 1089.944296` (`−0.100` from the peak).  They are
   `0.679` apart, so **no single epoch closes both** — and `k_D`'s whole remainder **is** the epoch:
   `0.100` in z at `0.420310 %` per unit z accounts for the `+0.04209979 %` exactly.
3. **A visibility-weighted diffusion scale is not a well-defined object here.**  `1/k_D²` runs
   `51.01` at the peak, `408.01` one FWHM later, `9.53e+05` at ten FWHM and `4.09e+12` today — it
   **diverges** once the opacity vanishes.  A mean over the visibility's own `±3` FWHM support
   (97.93 % of its weight) gives `r_D = 16.98 Mpc` and a `k_D` **57.93 %** below the reference's.
   ⇒ The point reading at the peak is **the only form the object admits**; it is not an
   approximation to a mean, and "read `r_D` at an epoch" and "read `r_s` at an epoch" are not the
   same kind of instruction.
4. **The reference's own `k_D` is not "the integral to `z_*`" on either side.**  cc66's quadrature of
   the Hu–Sugiyama form to CAMB's `z_*` misses CAMB's own `k_D` by `−0.459247 %`; this instrument's
   integral to the **same** epoch misses it by `−0.008632 %`.  So the two sides' diffusion
   integrands differ by about `0.45 %` at one epoch — **a question for cc66**, and the clause the
   ruling reasons from ("CAMB reads both at `z_*`") is not a clause the reference satisfies.

### The best single epoch in the table

Reading **both** quantities at the **reference's own `z_*`** with `YHE=bbn` gives `r_s +0.04221998 %`
and `k_D −0.01690633 %` against the status quo's `+0.04365380 %` and `+0.04209979 %` — `k_D` closes
**59.8 %**, `r_s` closes **3.3 %**, and the two-epoch defect goes.  **It is not the epoch the
criterion computes here.**

## Ruling 3 — the criterion names a rung, but it does not pick one

69's criterion is CAMB's construction: all `3.044` massless at `Σ = 0`; one mass eigenstate of
degeneracy `3.044` at every nonzero sum.  Measured off the instrument's parse tree and live
bindings, not off a directory name:

- **At `Σ = 0`** `NUFD` goes inactive whatever the flag says; the whole `N_eff = 3.044` is carried
  massless and `ONU = 0`.  **Leg one matches.**
- **At `Σ ≠ 0`** there is **one** mass eigenstate: one `_nu_y = MNU / 3.0 * np.exp(_nu_la) /
  _T_NU0_EV`, one weight pair (`NUF_of`, `NUW_of`) applied to the whole `FNU` share, three physical
  neutrinos, zero massless.  **Leg two matches.**
- **So both rungs match on both legs.**  The split is a **background accounting** and the two rungs
  differ only in the massive species' **perturbation** treatment (the Fermi–Dirac fluid against its
  own Boltzmann hierarchy, `r7880` ②).  The ruling's criterion is satisfied by both and therefore
  does not choose between them.
- **There is only ONE zero node.**  `NUHIER=1` with `MNU=0` is **refused by the instrument itself**
  (*"NUHIER=1 needs NUFD=1 and MNU != 0"*), so the two rungs share their `Σ = 0` configuration
  exactly.  ⇒ The seam at zero is **not** a join of two rungs, and was not one before either.
- **One difference from CAMB's split remains, and it is the conversion.**  `eV` per `ω_ν h²` is
  `93.14000` here against the reference's measured `92.98510749971` — a `+0.16657775 %` gap, which
  at `Σ = 0.06` realises as `ω_ν h² = 0.0006441915396178` here against cc66's
  `0.0006451616715433`, `−0.15037036 %` low (cc66's own eV per `ω_ν h²` has a spread of `0.0018`
  across its ladder, which is the difference between the two figures).

## What is owed, and what is next

- **①'s redshift-by-redshift comparison is now unblocked on both sides**: cc66's
  `integrand_resolved.npz` has landed and this side's grid was banked at `r7984` as
  `integrands.npz`.  It is **item ③ of `r7985`** and is registered as the next revision's.
- Items ④ (the one enumeration of every receipt and every corpus figure `r7982` and `r7986` move,
  the two standalone papers included) and ⑤ (the limit of record on the repaired instrument with the
  Fisher σ per bank, and the cr arm's pin re-fit) are registered as the next revision's.
- The `Ⓖ①`–`Ⓖ④` calls registered for the adoption were **not measured** and are **not** marked held.

## Files

- `PREDICTION.md` — the registration, pushed alone at `1a62e37f7`.
- `_probe_worker.py` — imports the instrument once; re-derives `r_s`, `D_M`, `θ*`, `l_A`, `r_D`,
  `k_D`, `θ_D` at a free epoch from the module's own integrand, gated against its reported values at
  the literal first (all four gates exact to `0.0`).
- `_rung_worker.py` — reads the neutrino split off the parse tree and the live bindings.
- `epoch_and_ceiling.py` — the driver, 39 arms.
- `epoch_and_ceiling.json` — the record.
