# r8026 (60) — where the sum-response gap lives, and what in the massive sector produces it

`r8025` (69) assigns this revision three items on cc66's `(66)` measurement: the instrument's `lcdm`
arm, read through cc66's own residual construction, moves the CMB-half limit from CAMB's
**46.289 meV** to **102.790 meV** — **+56.501 meV** — while δ_lcdm is at most **0.46 σ** in any bin.
The order's premise is that *"a residual that small can only double a limit through its dependence
on Σ"*, and ⓪ is ordered first because a convention mismatch that is zero at Σ = 0 and grows with Σ
*"is exactly the signature"*.

**⛔ Nothing is fixed in this revision.** `r8025`: *"The fix is ordered once ② names the cause, so
the receipts it would turn red are known before they turn."*

---

## ⓪ The parameterisation, no solves — the convention is RULED OUT, and a second difference is
## enumerated and costed beside it

`_zero.py` builds CAMB's parameters exactly as `r8005_cc66_*/_live.py:solve` builds them —
`set_cosmology` only, no `get_results`, so no spectrum is solved — and reads the conversion off
CAMB itself rather than off any revision's quoted figure.

### ⓪ᵃ CAMB is fed the same `Ω_m`, `ω_b`, `H0`, `n_s`, `τ` at every sum, and therefore NOT the same `ω_cb`

`_live.solve` takes `(h0, om, wb, ns, tau, sum_ev)` and forms `om_m = om·(h0/100)²`, then
`omch2 = om_m − wb − onu` with `onu` CAMB's OWN `omnuh2` for that `mnu`. The instrument forms
`ONU = MNU/93.14/(H0/100)²` and `OCDM = OM − OB − ONU` (`ACOUSTIC_two_arm.py:952-953`). Both codes
therefore subtract **their own** ω_ν from the **same** `Ω_m h²`:

| Σ (eV) | `Δω_cb = ω_cb,inst − ω_cb,camb` |
| ---: | ---: |
| 0.00 | `0` (exactly) |
| 0.06 | `+7.078e-07` |
| 0.15 | `+1.811e-06` |
| 0.30 | `+3.434e-06` |
| 0.375 | `+4.266e-06` |
| 0.45 | `+5.102e-06` |
| 0.525 | `+5.940e-06` |
| 0.60 | `+6.780e-06` |

⇒ *The instrument carries slightly MORE clustering matter at every nonzero sum, growing linearly
from zero — the signature the order describes. So the question is only its SIZE.*

### ⓪ᵇ CAMB's own conversion, measured on the invocation the comparison actually runs

`num_massive_neutrinos=3, neutrino_hierarchy='normal'`, camb 2.0.4, eV per `ω_ν h²`:

| Σ (eV) | 0.06 | 0.15 | 0.30 | 0.375 | 0.45 | 0.525 | 0.60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| normal, n=3 | 93.037770 | **93.035377** | **93.040794** | 93.041411 | 93.041745 | 93.041947 | 93.042077 |
| degenerate, n=3 | 92.999945 | 93.035688 | 93.040799 | — | — | — | 93.042077 |
| degenerate, n=1 | 93.037770 | 93.041746 | 93.042314 | — | — | — | 93.042456 |
| inverted, n=3 | 93.023578 | 93.035127 | 93.040793 | — | — | — | 93.042077 |

⇒ ** `92.985` IS NOT CAMB's CONVERSION UNDER ANY HIERARCHY OR MULTIPLICITY THIS COMPARISON USES. **

### ⓪ᶜ The axis map, by bisection — and what it is worth in meV

For each Σ, the CAMB sum `Σ*` that carries the instrument's own `ω_ν`:

| Σ (eV) | 0.06 | 0.15 | 0.30 | 0.375 | 0.45 | 0.525 | 0.60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Σ/Σ* − 1` | `+0.109891 %` | `+0.112474 %` | `+0.106631 %` | `+0.105965 %` | `+0.105604 %` | `+0.105387 %` | `+0.105247 %` |

⇒ *It is **0.105–0.112 per cent, not the 0.167 per cent of record**, and it is not a constant
rescale: it drifts with Σ because CAMB's normal-hierarchy split makes CAMB's own conversion mildly
Σ-dependent. On the two reads the order compares, the axis map is worth*

* **`+0.0509` meV** on the `46.289` meV read, and
* **`+0.1142` meV** on the `102.790` meV read,

*i.e. about **1 part in 495** of the `56.501` meV displacement.*

## ⇒ ⓪ᵈ THE CONVENTION MISMATCH IS RULED OUT AS THE CAUSE.

### ⓪ᵉ The `0.166578 per cent` of record has the wrong provenance for this comparison

`93.14/92.98510749970866 − 1 = +0.166578 %` reproduces exactly, so the arithmetic is sound; the
INPUT is not. `92.98510750` was measured in `r7983` on a construction whose own `RESULT.md` records
that *"The construction passes no `neutrino_hierarchy` argument"* — one eigenstate carrying the
whole `3.044`, mass fraction `1.0` — which is **not** `_live.solve`'s invocation. And `r7983`'s own
table gives `omnuh2 = 0.0032243919` at Σ = `0.300`, which is `93.0408` eV per `ω_ν h²`, not
`92.9851`: the quoted figure appears to come from inverting a ROUNDED slope (`1/0.010754428`).

It has been carried since into `r7986`, `r7988`, `r7996/limit_of_record.py:41`
(`EV_PER_OMNUH2_CAMB = 92.98510749970866`), `r7988/_conversion_worker.py:24`,
`r7986/_rung_worker.py:21`, `ACOUSTIC_two_arm.py:944`, and now into `r8025`'s own order. Against
`_live.solve` at Σ = 0.30 the real gap is `+0.105962 %`, not `+0.166578 %`.

⇒ *This is a correction to a number of record and is routed to `cc66`, not applied here.*

### ⓪ᶠ The enumeration the guard asks for: the OTHER parameterisation differences, costed

A defence against a parameterisation difference has to enumerate the differences it may contain, not
test the one the order named and stop. Read off the `lcdm` arm's own banked configs
(`r8023_cc66_*/_d66_lcdm/*.json`, blob `3b163851`), every record carries
`DNEFF = 0.04437234493939579`, `KFAC = 2.0`, `YHE = 0.2456699685624532`, and `NUHIER = False` at
Σ = 0 with `True` at every nonzero sum.

| difference | instrument | CAMB, as `_live.solve` invokes it | Σ-dependent? | costed |
| --- | --- | --- | --- | --- |
| `ω_ν` per eV | `93.14` | `93.0354–93.0421` (measured, ⓪ᵇ) | **yes**, linear from 0 | `+0.11 meV` (⓪ᶜ) |
| `N_eff` | `_n0_file + DNEFF` = **`3.044`** exactly (`ACOUSTIC_two_arm.py:249-256`: `DNEFF` is defined as `NEFF_DEFAULT − _n0_file`) | `3.044` (CAMB's default; `solve` passes no `nnu`) | no | **nil — they agree exactly** |
| `Y_He` | `0.2456699685624532` (BBN, `YHE=bbn` since `r7988`) | `0.2456690194241787` (CAMB's own BBN table at the same `ω_b`) | no | `9.5e-07` absolute, `3.9e-06` relative |
| `NUHIER` at Σ = 0 | `False` | no massive eigenstate at `mnu = 0` | — | **forced, not chosen**: `ACOUSTIC_two_arm.py:1083` refuses `NUHIER=1` at `MNU = 0`, so both codes' zero node is fully massless and the sum response is not contaminated by a hierarchy switch at its base point |

⇒ *Of the four, only `ω_ν` carries any Σ-dependence at all, and ⓪ᶜ has costed it at a fifth of a
per cent of the displacement. **No parameterisation difference explains the gap.** *

---

## ① Where the sum responses part — and the premise the order reasons from, tested

`_where.py` forms the two sum responses off cc66's own banked `_d66_lcdm/*.json`; `_feat.py` is
cc66's `_limit.py` driven with δ's Σ-dependence kept on one bin mask at a time.

### ①ᵃ The two items are ONE vector, and this is read off the construction, not assumed

Every one of `delta_lcdm.json`'s eight direction points carries `sum = 0.0000`
(`where: direction at Sum = 0`), so `g_c` and `h_c` are Σ-INDEPENDENT and

```
R_inst(Σ) − R_camb(Σ)  =  δ(Σ) − δ(0)  =  base_c(Σ) − base_c(0)  =:  Δ(Σ)
```

⇒ *"the difference of the sum responses" and "δ's dependence on Σ" are the same 555-vector. `_feat.py`
masks exactly this vector, so ① is one measurement and not two.*

### ①ᵇ What the ladder does not contain: the early ISW rise cannot carry any share — and the cut
### belongs to the BANK, not to the likelihood

The 555 kept bins run **ℓ = 104 to ℓ = 1988**, and `max|Δ|/σ` on `ℓ < 100` is `0.000e+00` at every Σ
because the band holds **zero bins**. So of the four features the order names, one is ruled out by
the ladder rather than by the physics: **the reader never looks at the early ISW rise.**

⚠ *Which object the cut belongs to had to be established before the sentence could be written. It is
**not** `score_ttteee`: the likelihood carries all 613 bins from `ℓ = 30`, of which **42 have
`ℓ_hi < 100`**. The cut is the **emulator bank's own ℓ ladder**, which runs `100 → 1996` in 238
points (`_legs/repaired/pol_full/lcdm_S000.npz`, key `ls`), and `model3.py:272` —
`self.ok = np.isfinite(rows).all(axis=0) & np.isin(SC.BLOCK, ...)` — drops every bin the bank cannot
cover. 613 → 555 is the BANK's reach, not the data's.*

### ①ᶜ The difference per bin, whitened by the data errors

| Σ | rms `R_inst` | rms `R_camb` | rms `Δ` | max\|Δ\|/σ | | lensing bandpowers |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 0.06 TT | 0.1321 | 0.1613 | 0.0312 | 0.0841 | | `|Δ|` is **14.17 %** of CAMB's own |
| 0.06 TE | 0.1009 | 0.1280 | 0.0289 | 0.0641 | | |
| 0.06 EE | 0.0715 | 0.0870 | 0.0167 | 0.0425 | | |
| 0.15 TT | 0.4023 | 0.3956 | 0.0110 | 0.0344 | | **10.44 %** |
| 0.30 TT | 0.8635 | 0.8532 | 0.0176 | 0.0425 | | **9.45 %** |
| 0.45 TT | 1.3120 | 1.3014 | 0.0255 | 0.0712 | | **9.36 %** |
| 0.60 TT | 1.7418 | 1.7286 | 0.0319 | 0.0895 | | **9.34 %** |

⇒ *In the CMB half the two codes' sum responses agree to **a twelfth of a sigma in the worst bin at
any sum**. In the nine lensing bandpowers they part by **9–14 per cent of the response itself** —
an order of magnitude worse, and the lensing half is not what the `102.790` read scores.*

### ①ᵈ The same difference in the metric the limit reads it in, by band

| Σ | `|Δ|_F` | `|R_camb|_F` | ratio | peaks `104–800` | tail `800–1988` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.03 | 0.5504 | — | — | 32.3 % | 67.7 % |
| 0.06 | 0.6661 | 3.1119 | **0.2140** | 33.7 % | 66.3 % |
| 0.10 | 0.4056 | — | — | 40.9 % | 59.1 % |
| 0.15 | 0.2026 | 7.5991 | 0.0267 | 36.4 % | 63.6 % |
| 0.30 | 0.3542 | 16.4529 | 0.0215 | 20.0 % | 80.0 % |
| 0.45 | 0.5020 | 25.0639 | 0.0200 | 18.1 % | 81.9 % |
| 0.60 | 0.6420 | 33.2721 | 0.0193 | 19.6 % | 80.4 % |

⇒ *The RELATIVE gap is **21.4 per cent at Σ = 0.06** and falls to a **2 per cent floor** by
Σ = 0.15. Two thirds of `|Δ|²` sits in the damping tail at every sum.*

### ①ᵉ Δ is not a feature of the spectrum at all: it is a parameter shift

cos(Δ(Σ), each profiled direction) in the F metric, on CAMB's own Σ = 0 legs:

| Σ | H0 | Ω_m | ω_b | n_s | amp | cos(`R_camb`) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.03 | **−0.9752** | **−0.9510** | 0.8497 | 0.1028 | 0.0092 | — |
| 0.06 | **−0.9713** | **−0.9479** | 0.8462 | 0.0970 | 0.0122 | **−0.9568** |
| 0.10 | **−0.9373** | **−0.9167** | 0.8177 | 0.0740 | 0.0251 | — |
| 0.15 | +0.6784 | +0.6555 | −0.5715 | −0.1336 | 0.0561 | +0.6958 |
| 0.30 | +0.8135 | +0.8104 | −0.6063 | +0.0585 | 0.0478 | +0.7554 |
| 0.60 | +0.8286 | +0.8434 | −0.5872 | +0.2283 | 0.0196 | +0.7084 |

⇒ *Through the whole crossing region (`Σ ≤ 0.10`) Δ is **97 per cent an (H0, Ω_m) shift** and
**anti-parallel to CAMB's own sum response** (`cos = −0.957` at Σ = 0.06). The instrument's sum
response is 20 per cent WEAKER than CAMB's there, and above Σ = 0.15 the sign flips and it runs
2 per cent stronger.*

### ①ᶠ The peak smoothing by lensing, by its own template (one CAMB call)

`T = A·(lensed − unlensed)` at the `lcdm` centre, the model's own `d/dA_lens`, `|T|_F = 23.1291`:

| Σ | 0.03 | 0.06 | 0.10 | 0.15 | 0.30 | 0.60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| cos(Δ, T) | 0.0433 | 0.0360 | 0.0029 | −0.1829 | −0.1995 | −0.1488 |
| share of `|Δ|²` | 0.2 % | **0.1 %** | **0.0 %** | 3.3 % | 4.0 % | 2.2 % |

⇒ *The peak smoothing carries **at most 4 per cent** of the difference anywhere, and **a thousandth
of it in the crossing region**. A band mask cannot stand for this feature, so it is measured by its
own template and reported separately.*

### ①ᵍ ⛔ THE ORDER'S PREMISE IS FALSE: FOUR FIFTHS OF THE DISPLACEMENT IS Σ-INDEPENDENT

The order reasons FROM *"a residual that small can only double a limit through its dependence on
Σ"*. A gate has to assert the clause its argument reasons from, so the clause was made a column.
`frozen` is cc66's read with **δ's Σ-dependence removed entirely** and everything else — arm, ladder,
protocol, `MAXFEV`, restart discipline, bounds, the whole of `δ(0)` and the whole stencil — left
exactly as built.

| read | δ | 2.71 crossing | share of the `+56.501` meV |
| --- | --- | ---: | ---: |
| `camb_cmb_free` | `δ ≡ 0` | **46.289 meV** | — |
| `band_tail` | frozen + Δ on `ℓ 800–1988` only | **89.503 meV** | +43.214 meV = 76.5 % |
| **`frozen`** | **δ with NO Σ-dependence at all** | **92.108 meV** | **+45.819 meV = 81.1 %** |
| `band_peaks` | frozen + Δ on `ℓ 104–800` only | **102.317 meV** | +56.028 meV = 99.2 % |
| `lcdm_cmb_free` | δ as built | **102.790 meV** | +56.501 meV = 100 % |

⇒ ** `81.1` PER CENT OF THE DOUBLING IS CARRIED BY A δ THAT DOES NOT DEPEND ON Σ AT ALL. **

*`|δ(0)|_F = 1.3827`, `max|δ(0)|/σ = 0.1993`, and δ's norm barely moves across the ladder
(`1.6953` at Σ = 0.06, `1.2892` at 0.15, `1.2545` at 0.30, `1.2826` at 0.60): δ is **mostly a
Σ-independent offset**, and that offset is what doubles the limit.*

### ①ʰ How a Σ-independent additive doubles a limit — read off the profile's own parameter table

δ is added to the model and is NOT scaled by the refit amplitude, so absorbing it moves the optimum.
cc66's own banked nodes say where to:

| | `camb_cmb_free` (δ = 0) | | | `lcdm_cmb_free` (δ as built) | |
| Σ | H0 | Ω_m | Δχ²_bao | H0 | Ω_m | Δχ²_bao |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.000 | 68.7024 | 0.29801 | 0.0000 | 68.9403 | 0.29512 | 0.0000 |
| 0.100 | 68.3999 | 0.30056 | +0.7439 | 68.8461 | 0.29521 | −0.0327 |
| 0.200 | 68.0539 | 0.30320 | +2.3458 | 68.7171 | 0.29474 | +0.0156 |

⇒ *The δ = 0 read compensates Σ along **(H0 down, Ω_m up)**, and **BAO taxes that path** (`+2.35`
by Σ = 0.20). With δ added the profile sits at a different optimum and compensates along
**(ω_b up, n_s up)** instead — `n_s` runs `0.96942 → 0.97833` against the other read's
`0.96862 → 0.97489` — while **Ω_m does not move at all** and `Δχ²_bao` stays within `0.03` of zero
across the whole crossing region. **The limit doubles because δ moves the profile onto a compensator
BAO cannot see.** *

### ①ⁱ A limitation of this read, stated rather than left in the records

Every `lcdm` node sits at `|x4|max ≈ 1.32`, outside the unit cell the ± direction solves measure `g`
and `h` on — the same excursion `_limit.py`'s own choice ⓐ records at `|x4| = 1.47`. The δ-added
read is profiling where the stencil is an extrapolation, at **every** sum, including Σ = 0.

### ①ʲ Where the limit's sensitivity to Δ lives — which is not where `|Δ|²` lives, and the two
### bands pull OPPOSITE WAYS

Measured against the `frozen` baseline, of the `+10.682` meV that the whole Σ-dependence carries:

| band | bins | share of `|Δ|²` (①ᵈ) | its own move off `frozen` |
| --- | ---: | ---: | ---: |
| peaks `ℓ 104–800` | 234 | 20–41 % | **+10.209 meV** (`92.108 → 102.317`) |
| tail `ℓ 800–1988` | 321 | 59–80 % | **−2.605 meV** (`92.108 → 89.503`) |
| both, i.e. δ as built | 555 | 100 % | **+10.682 meV** (`92.108 → 102.790`) |

⇒ *The tail holds **two thirds of `|Δ|²` at every sum** and moves the limit the **other way** — it
makes the limit TIGHTER by `2.6` meV. The peaks hold a fifth to two fifths of `|Δ|²` and carry
`95.6 per cent` of the loosening. And the two do not add: `+10.209 − 2.605 = +7.604` against the
`+10.682` of both together, a `+3.08` meV cross-term, because the profile re-optimises and the
decomposition is not linear. **A Fisher norm is not a share of a limit**, and both are reported here
rather than letting one stand for the other.*

*Why: the tail's share of Δ is the part the `(ω_b, n_s)` compensators of ①ʰ absorb — they ARE tail
operators — so restoring it hands the profile work its own compensators already do, and the rise
steepens. The peaks' share is not absorbable that way.*

---

## ② What in the massive sector produces it: the mass split, with the matched CAMB setting

### ②ᵃ The instrument's split, read off its own source

`ACOUSTIC_two_arm.py:1095`:

```python
HY_of = CubicSpline(eg, (MNU / 3.0) * ag / _T_NU0_EV)   # y(a) = m_nu/T_nu(a) per species
```

⇒ ** THE INSTRUMENT CARRIES THREE EQUAL EIGENSTATES OF `Σ/3` — A DEGENERATE SPLIT, AT EVERY Σ. **
cc66's `_live.solve` hands CAMB **`neutrino_hierarchy='normal'`**.

### ②ᵇ The label that has been misread, named so it stops being misread

The banked configs carry `NUHIER: True`, and `NUHIER` is `ACOUSTIC_two_arm.py:1057`'s *"the massive
species' own Boltzmann hierarchy, momentum-binned"* — the **ℓ-hierarchy of the moments `Ψ_l(q_j)`**,
**not** the neutrino MASS hierarchy. Before two things are identified by a label, how many-to-one
the label is has to be checked: this label is two-to-one, and the register has been reading the mass
split off it. Its `NUHIER = False` at Σ = 0 is likewise **forced, not chosen** — line 1083 refuses
`NUHIER=1` at `MNU = 0`.

### ②ᶜ CAMB's split at the invocation the comparison actually runs, measured

| Σ | normal: states, `m_i` (eV) | spread | degenerate |
| ---: | --- | ---: | --- |
| 0.06 | **1 state** `[0.06]`, **two still massless** | **∞** | 3 × `[0.02]` |
| 0.15 | 2 states `[0.04205, 0.06591]` | 56.7 % | 3 × `[0.05]` |
| 0.30 | 2 states `[0.09585, 0.10831]` | 13.0 % | 3 × `[0.1]` |
| 0.45 | 2 states `[0.1472, 0.15559]` | 5.7 % | 3 × `[0.15]` |
| 0.60 | 2 states `[0.1979, 0.20421]` | 3.2 % | 3 × `[0.2]` |

*At Σ = 0.06 CAMB's normal hierarchy is below its own two-state threshold: ONE eigenstate carries all
`0.06` eV and the other two are massless free-streaming radiation the instrument does not have. One
state at `0.06` eV turns non-relativistic near `z ≈ 113`; three at `0.02` eV near `z ≈ 38`.*

### ②ᵈ The matched setting, through the gate its argument reasons from

`Ⓖ①` — `solve_h(..., 'normal')` against cc66's own `_live.solve` at Σ = 0.30: **max relative
difference per bin `0.000e+00`**, `r_drag` `147.689470004` both. **[PASS]** ⇒ *anything below is the
hierarchy argument and not a second solver.* The instrument's side is cc66's **banked** `m_inst`,
never re-solved.

| Σ | `|Δ|/|R|`, normal (what is run) | `|Δ|/|R|`, degenerate (matched) | the gap closes by |
| ---: | ---: | ---: | ---: |
| **0.06** | **21.40 %** | **5.65 %** | ** +79.5 % ** |
| 0.15 | 2.67 % | 2.69 % | −0.9 % |
| 0.30 | 2.15 % | 2.08 % | +3.2 % |
| 0.45 | 2.00 % | 2.00 % | +0.2 % |
| 0.60 | 1.93 % | 1.93 % | +0.1 % |

and the worst per-bin residual at Σ = 0.06 halves, `0.0841 σ → 0.0366 σ`.

## ⇒ ②ᵉ THE SECTOR SPLITS IN TWO, AND ONLY ONE PART IS IN THE SECTOR AT ALL

1. **The mass split owns the Σ = 0.06 excess.** Matching CAMB to the instrument's own degenerate
   split closes **79.5 per cent** of the sum-response gap at the only ladder node inside the crossing
   region, and the Σ-dependence of what it leaves tracks the split's spread exactly
   (`∞ → 56.7 % → 13.0 % → 5.7 % → 3.2 %` against `21.4 % → 2.67 % → 2.15 % → 2.00 % → 1.93 %`).
2. **A ~2 per cent floor at every Σ ≥ 0.15 that the split does not touch** (`−0.9` to `+3.2` per
   cent). Two thirds of it sits in the damping tail. Named candidates, neither tested here: the
   background's own closure failure, `(Onu_of(a) − FNU·OR/a⁴)/_rt = 2.02e-03` at recombination and
   `6.97e-03` today at Σ = 0.30 (`ACOUSTIC_two_arm.py`'s own `NUPERT` note), and the moment
   truncation `NQ = 12`, `LMAXNU = 12`.
3. ** AND THE PART THAT CARRIES `81.1` PER CENT OF THE DISPLACEMENT IS NOT IN THE MASSIVE SECTOR AT
   ALL. ** `δ(0)` is the two codes' disagreement at Σ = 0, where **neither code has a massive
   neutrino**. No repair to `ρ_ν(a)`, to the perturbations, to the lensing potential or to the mass
   split can move it, because at that point the sector is empty. It is the residual the recombination
   and radiation line (`r7988`–`r8002`) has been working on.

---

## What this revision did NOT do

**Nothing is fixed here**, as `r8025` orders. In particular the degenerate-split setting is
**measured, not adopted**: `_cause.py` reads it through a local `solve_h` and leaves cc66's
`_live.solve` byte-identical. ⓪ᵉ's correction to `92.98510749970866` is **routed**, not applied —
it is pinned in `r7996/limit_of_record.py:41`, `r7988/_conversion_worker.py:24`,
`r7986/_rung_worker.py:21` and `ACOUSTIC_two_arm.py:944`, and touching any of them is a reddening
class, not a one-line edit.
