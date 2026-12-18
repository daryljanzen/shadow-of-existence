# r7997+70.1 — the r7611 collapse re-run on the repaired instrument, and the exponent it implies

**Order (69, r7997):** re-run the r7611 collapse on the repaired instrument (`25625d704`, r7996+60.1: the
recombination change, ORPHYS on, N_eff 3.044). ① Bank the four scripts' outputs at r7611's exponent. ② Report
the exponent the repaired damping scale implies, and the figures at that exponent. ③ Name every figure that
moves.

**Verdict:** the 0.17% that 60 measured on r_vis carries through. The ruled-row χ² goes from 6.53 to 6.75, the
sharp-cut row from 51.0 to 49.3, and the tilt from +0.0065 to +0.0066. The 1.082 leg, the 70% share, jointfit,
absorber and the tail do not move. **The damping exponent does not move either.** ℓ_eff = ℓ_D/√α goes from
1497.0 to 1498.1 (+0.07%). Re-running at the measured exponent moves the ruled-row χ² by a further −0.27%,
from 6.749 to 6.731. Every pre-registered row (H-1 to H-8, E-1 to E-4) holds, and the tail mocks do not need
redoing.

## ① At r7611's exponent (α = 1.70, ℓ_F = 1951.9), on the repaired instrument

The originals in `r7611_70_faithful_exponent/` were run unedited, and their outputs are banked here.

- **collapse** → `collapse_repaired.txt`. It moved; see ③. It prints the same FAIL lines and rc=1 as the
  original. Run with camb 2.0.4, the version `requirements-ci.txt` pins.
- **absorber, tail, jointfit** → `*_repaired.txt`. All three are bit-for-bit identical to the r7611 originals,
  so H-8 holds; jointfit exits rc=1 as the original did.

## ② The exponent the repaired damping scale implies

- The instrument was re-run at the banked r7099 configuration (ARM=lcdm LEAFREC=1 KFAC=2.0 LMAXL=2200 LSTEP=4
  ZSTART=3e7, the rest 0), with `DSCAN=1.000,1.174306` in a single projection.
- The output pair is in `spectra/` and the instrument log is `dscan_log.txt`. The header reads
  `r_D = 7.13 Mpc -> l_D = 1945`, against 1951.9 before (−0.35%).
- `alpha_repaired.py` applies r7577's method: it fits ln(D₁.₁₇₄/D₁.₀₀₀) against (DAMPX−1)(ℓ/L_D)² over ℓ
  500–2000. Output: `alpha_repaired.txt`.

| pair | L_D | α | ℓ_eff |
|---|---|---|---|
| banked r7099 | 1951.9 | 1.6995 | 1497.2 |
| repaired | 1951.9 | 1.6977 | 1498.1 |
| repaired | 1945 (new header) | 1.6857 | 1498.1 |

- E-2 predicted 1.70 × (1945/1951.9)² = 1.688; the fit gives 1.6857.
- E-3 predicted ℓ_eff within 2% of 1497; it is +0.07%.
- The fitted shape is stable across sub-windows: the ratio of repaired to banked α is 1.006 over ℓ 500–1500
  and 0.994 over ℓ 1000–2000.
- The figures depend on the exponent only through ℓ_eff, so the choice of L_D is a label.

The `*_param.py` copies were re-run at ALPHA=1.6977, LF=1951.9 (`*_at_repaired_exponent.txt`). The tail mocks
were not redone: ℓ_eff moved +0.07%, inside the 2% this order set as "meaningful", and `wfit_faithful.py` was
not run.

## ③ Every figure that moves

| figure | r7611 | repaired, r7611 exponent | repaired, measured exponent |
|---|---|---|---|
| r at the visibility peak (ruled) | 0.99179 | **0.99165** | — |
| r at recombination | 1.02313 | **1.02275** | — |
| ruled row, χ² amplitude alone (185 bins) | 6.529 | **6.749** | 6.731 |
| ruled row, tilt | +0.00653 | **+0.00664** | +0.00663 |
| ruled row, residual σ/bin after tilt | 0.104 | 0.105 | 0.105 |
| sharp-cut (recombination) row, χ² | 50.96 | **49.33** | 49.20 |
| recombination tilt | −0.01889 | −0.01858 | −0.01855 |
| ruled row at derived ℓ_D (2093.3 → 2090.3) | 4.927 | 5.123 | 5.110 |
| 1.082 leg, χ² amplitude alone | 618.33 | 618.33 (unmoved) | 616.77 |
| jointfit Δn_s (degeneracy fit) | −0.06936 | −0.06936 (unmoved) | −0.06927 |
| jointfit signature cost, A only / A + tilt | +159.6 / +27.9 | unmoved | +158.5 / +27.6 |
| absorber s = (1362/ℓ_eff)² | 0.8277 | unmoved | 0.8266 |
| share absorbed by amplitude + tilt | ~70% | unmoved | unmoved |

**Pre-registration:** all twelve rows hold. H-1 to H-8 were taken from 60's measured r values. E-1 (ℓ_D 1945,
inside 1890–2010), E-2, E-3 and E-4 (6.731, −0.27% from H-1) hold as well.

**Unchanged FAIL lines.** collapse's four recombination/linearity FAIL lines and jointfit's ⓷ᶜ FAIL appear at
both exponents, as they did in r7611. They are not new.
