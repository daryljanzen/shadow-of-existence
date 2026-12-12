# r7990 — REGISTERED BEFORE ANY MEASUREMENT

`r7989` (69) item ①: name the redshift where this instrument's ionisation history first departs from
CAMB's by more than `0.1 %`, name the TERM of the hydrogen equation responsible, repair it to
RECFAST's physics, wire the Pequignot fit correctly with v1.5's settings, and test `τ = 1` against
CAMB's `1089.9237`.  Item ② carried.  Ruling 2: one comment line at the `93.14` literal.

⛔ **Nothing below has been measured.**  Every number quoted as given is read from a file named here
— `r7987+cc66`'s `history.json`/`history.npz`, `r7988`'s `histories.npz`, or the source of
`storyboard_receipts/RD_diffusion_direct.py` — and every number quoted as a prediction is a
prediction.  The calls are declared STRONG or WEAK, each with a negative that this revision's own
machinery can reach.

## what this revision is given, and from where

- cc66's `history.npz` carries `z`, `x_e`, `tau`, `visibility`, `eta` on `144999` points from
  `z = 3000` to `0`, solved with reionisation **excluded by construction**, at the shared point.
  `history.json` reports `x_e` at ten redshifts — `1.0818792547` at `3000`, `1.0372408820` at
  `2000`, `0.9551773073` at `1500`, `0.3227837566` at `1200`, `0.1318860534` at `1089.92`,
  `0.0488305704` at `1000` — and `τ = 1` at `1089.9236981334`, `3.9e-05` in `z` from CAMB's own
  `zstar`.
- cc66 also reports CAMB's RECFAST settings: hydrogen fudge **`1.125`**, `AGauss1 = -0.1395272483`,
  `AGauss2 = 0.0729891952`, helium fudge `0.8472367977`; and that switching the fudge off moves
  CAMB's epoch **`-0.763`** while switching the Gaussians off moves it **`+0.361`**.
- `r7988`'s `histories.npz` carries this side's two histories (the live reference solve and the
  variants), and `r7988` measured the live `τ = 1` at `1091.0185156` — `+1.0941680` above CAMB's.
- The module's hydrogen equation, read from its source: `n_H0_of = (1-Yp)·ombh2·ρ_c100/m_H` with
  `m_H = 1.6737e-27`; `f_He = Yp/(4(1-Yp))`; a Saha start on hydrogen alone; `aB = _alpha_B_simple`
  `= 1.14·2.6e-19·(T/1e4)^-0.8`; `bB = aB·(m_e k T/2πħ²)^1.5·exp(-B2/kT)` with `B2 = B1/4` and
  `B1 = 13.605693 eV`; `K = λ_α³/(8πH)`; `C = (1 + KΛ₂ₛn_H(1-x))/(1 + K(Λ₂ₛ+β_B)n_H(1-x))`;
  `T = T0(1+z)` **everywhere**; and the recombination term written `aB·n_H·x²`.

## Ⓞ — the comparison's own definition, before any subtraction

- **Ⓞ⓿ STRONG.**  The two `x_e` are on the **same** convention, `n_e/n_H` with helium's electrons
  included, so the subtraction is like for like.  The test is not a reading of either side's prose:
  cc66's `x_e` at `z = 3000` is `1.0818792547`, which exceeds one, and `1 + f_He` at the Y_P its
  record carries (`0.2455852542`) is computed here and compared.  ⌗ *The module's own
  `xe_history` returns **hydrogen alone** and its `xe_total` adds helium, so the two objects on this
  side are not the same object and which one the subtraction uses has to be stated, not assumed.*
  *Negative:* cc66's `x_e(3000)` is not within `1e-3` of `1 + f_He`, so the normalisations differ
  and no subtraction below means anything — **S1**.
- **Ⓞ① STRONG.**  The label `x_e` is therefore **two-to-one** on this side, and this revision
  subtracts cc66's `x_e` against the module's `xe_total`, not against `xe_history`'s output.
  *Negative:* the two differ by less than `1e-6` anywhere above `z = 1200`, which would mean helium
  contributes nothing there and the distinction was idle.
- **Ⓞ② STRONG.**  Both sides are read on ONE grid: cc66's `144999` points restricted to
  `3000 ≥ z ≥ 80`, with this side interpolated onto cc66's abscissae rather than the reverse, so no
  claim rests on this side's own grid spacing.  *Negative:* the interpolation moves this side's own
  `τ = 1` by more than `0.005` in `z` against `r7988`'s banked value.

## Ⓧ — where the histories part, and what carries it

- **Ⓧ① WEAK.**  Scanning DOWN from `z = 3000`, the first redshift at which
  `|x_e,here/x_e,camb - 1| > 0.001` lies **above `z = 1500`**, in the window where helium is still
  partly ionised — because the module's recombination term is written `α n_H x_H²`, using the
  hydrogen fraction for the electron density where the reference uses `α n_H x_e x_H`.
  *Negative:* the parting is at or below `1500`, which puts it inside hydrogen recombination proper
  and makes the helium-electron omission a bystander.
- **Ⓧ② STRONG.**  Whatever the parting redshift is, the term responsible is identified by
  **substitution and not by argument**: each term is replaced, one at a time, by RECFAST's form in a
  fresh solve, and the parting redshift is re-measured.  The terms are the six the order names —
  `n_H` (the mass per hydrogen atom, and the `4` against CAMB's `3.9715` in `f_He`), the Saha start,
  `β_B` and its exponent, the Peebles `C` with `K = λ_α³/(8πH)`, the matter temperature, and `H(z)`
  — plus the **seventh the order does not name and the source shows**: the electron density in the
  recombination term.  *Negative:* no single substitution moves the parting redshift by more than
  the grid step, which would mean the departure is not localised in one term.
- **Ⓧ③ STRONG.**  The matter temperature is **not** the carrier at the parting redshift: Compton
  coupling holds `T_m` to `T_r` to better than `0.1 %` above `z ≈ 200`, so replacing
  `T = T0(1+z)` by an evolved `T_m` moves `τ = 1` by less than `0.05` in `z`.
  *Negative:* it moves it by more, in which case the fixed `T_r` is a carrier and the solve owes a
  temperature equation.
- **Ⓧ④ WEAK.**  Neither constant in `n_H` is a carrier: `m_H = 1.6737e-27` against RECFAST's
  `1.673575e-27` is `+7.5e-05` relative, and `4` against `3.9715` makes `f_He` low by `0.72 %`,
  which is zero at the crossing because helium is neutral there.  Together they are worth less than
  `0.01` in `z`.  *Negative:* either is worth more.

## Ⓚ — the double Gaussian is on the ESCAPE RATE, not on the recombination coefficient

- **Ⓚ⓿ STRONG.**  `r7988`'s `alpha_recfast15` applied RECFAST v1.5's double Gaussian to **α_B**.
  That is the wrong place: in RECFAST the fudge `1.125` multiplies `α_B` while the double Gaussian
  multiplies **`K = λ_α³/(8πH)`**, the Lyman-α escape, with its argument in `ln(1+z)`.  ⇒ *So
  `r7988`'s `+0.0419641` — a move the WRONG way — is a measurement of a misplacement and not of
  v1.5.*  *Negative:* wired onto `K`, the Gaussians move the epoch the same way and by a similar
  amount as they did on `α_B`, which would mean the placement does not matter and `r7988`'s reading
  stands.
- **Ⓚ① STRONG, and this is the sharp one.**  Correctly wired onto `K`, with CAMB's own
  `AGauss1 = -0.1395272483` and `AGauss2 = 0.0729891952` **read from cc66's record rather than
  retyped**, the Gaussians move this side's `τ = 1` **DOWNWARD**, toward CAMB's, by between `0.2`
  and `0.6` in `z`.  The band is cc66's own measurement read backwards: switching them off moves
  CAMB's epoch `+0.361`, so carrying them should move an epoch that lacks them `≈ -0.36`.
  *Negative:* the move is upward, or smaller than `0.2`, or larger than `0.6`.
- **Ⓚ② STRONG.**  The fudge is `1.125` on `α_B` and nowhere else, and the Pequignot fit is wired
  with `a = 4.309`, `b = -0.6166` as the **exponent**, `c = 0.6703` as the **denominator
  coefficient** and `d = 0.5300` — the transposition `r7988` found, repaired.  Unset, the module is
  **byte-identical** and the pre-repair history stays exactly reachable behind a switch.
  *Negative:* any difference with the switch unset.

## Ⓔ — the epoch, and whether it may be adopted

- **Ⓔ① WEAK.**  With the fit wired correctly at v1.5's settings AND the one term `Ⓧ②` names
  repaired, `τ = 1` lands within `0.05` in `z` of `1089.9237`.
  *Negative:* it does not, and then **no epoch is adopted**, the literal stays with its comment, and
  the NEXT term is reported with its size — **S2**.
- **Ⓔ② STRONG.**  No repair this revision adopts is a free scale fitted to the target.  `r7988`
  measured that a `12.9 %` reduction in the rate lands the epoch exactly; that scale is **refused**
  here and is not a candidate.  Every repair adopted is a named mechanism with RECFAST's own value.
  *Negative:* a repair whose only justification is where it lands — **S3**.
- **Ⓔ③ STRONG.**  If the epoch does land and the criterion is adopted, `r_s` and `r_D` are both read
  **there**, at one epoch, which is the two-epoch defect `r7985 ①` found.  *Negative:* the two are
  read at two different loci again.

## Ⓥ — ruling 2, which lands whatever ① does

- **Ⓥ① STRONG.**  One comment line sits at the `93.14` literal in the instrument saying what it is:
  the standard value carrying the non-instantaneous-decoupling distortion of the neutrino spectrum,
  against CAMB's own `92.98510750`, a `0.167 %` rescale of the Σ axis between the two codes, under
  `0.3 meV` on a `156 meV` limit.  The expression is **unchanged**.  *Negative:* the expression
  moves, or the comment states a number this revision has not read from a named file.

## the stops, declared

- **S1.**  If `Ⓞ⓿` fails, no subtraction is reported at all: the convention is re-derived first and
  the revision reports that and nothing else.
- **S2.**  If `Ⓔ①` fails, the epoch is NOT adopted, the literal and its comment stay, and the next
  term is reported with its size.
- **S3.**  If the only thing that lands the epoch is a free scale, it is refused and reported as
  refused.
- **S4.**  If the parting redshift is above `z = 2500`, where helium rather than hydrogen sets `x_e`,
  the subtraction is reported on `x_H` as well as on `x_e` and the revision says which object the
  departure is in, rather than naming a hydrogen term for a helium difference.

## owed, declared

Item ② of the order is CARRIED and not claimed here: the integrand comparison against cc66's
`integrand_resolved` grids; the one enumeration of receipts and corpus figures from `r7982` onward
with the two standalones; the limit of record on **nuhier** with the Fisher σ per bank and the
`93.14`/`92.985` note beside it; and the cr arm's pin re-fit at `N_eff = 3.044` on the leaf ruler.
⛔ *Each needs the epoch settled first, because each is read at an epoch.*
