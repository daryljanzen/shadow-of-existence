# r7997+70 — PREDICTION: the r7611 collapse re-run on the repaired instrument

Registered before any run. Order: `FOR_70.md` r7997 (69), items ①–③.

**The instrument.** `ACOUSTIC_two_arm.py` and `storyboard_receipts/RD_diffusion_direct.py` are both at `25625d704` (r7996+60.1). That commit carries:
- the recombination change (nine parts, eight on);
- ORPHYS on by default (r7994);
- N_eff 3.044 (r7982).

The originals in `r7611_70_faithful_exponent/` are **not edited**. Every new output is banked in this directory beside its original.

## ① The four scripts at r7611's exponent (α = 1.70, ℓ_F = 1951.9)
They are run unchanged from `r7611_70_faithful_exponent/`, and their outputs are copied here as `*_repaired.txt`.

| arm | figure | r7611 (old instrument) | predicted | band | p |
|---|---|---|---|---|---|
| H-1 | collapse: ruled visibility-peak row, χ² amplitude alone | 6.53 | 6.75 (60 measured 6.749) | 6.6–6.9 | 0.85 |
| H-2 | collapse: r at the visibility peak | 0.99179 | 0.99165 (60) | ±0.0001 | 0.85 |
| H-3 | collapse: r at recombination | 1.0231 | 1.02275 (60) | ±0.0002 | 0.85 |
| H-4 | collapse: the sharp-cut row | 51 | 49.33 (60) | 48–50.5 | 0.8 |
| H-5 | collapse: the 1.082 leg | 618 | unmoved (60) | ±1 % | 0.8 |
| H-6 | collapse: tilt on the ruled row | +0.0065 | about +0.0066 | +0.0060–0.0072 | 0.7 |
| H-7 | share absorbed by amplitude + tilt | 70 % | unchanged | 0.65–0.75 | 0.85 |
| H-8 | jointfit, absorber, tail: none reads the instrument's solver | as banked | unmoved, bit-for-bit or to print precision | exact | 0.8 |

H-8 is a structural guess. `absorber_faithful.py` is exact arithmetic, and `tail_faithful.py` reads banked mocks. Whether `jointfit_faithful.py` calls `machinery()` is checked, not assumed. If it does, its figures move with H-2.

## ② The exponent the repaired damping scale implies
- **Method.** r7577's α is a fit of ln(D_1.174/D_1.000) against (DAMPX−1)(ℓ/ℓ_D)² over ℓ 500–2000. The pair is regenerated on the repaired instrument with r7099's configuration, in one `DSCAN` run:
  - ARM = lcdm, LEAFREC = 1, KFAC = 2.0, LMAXL = 2200, LSTEP = 4, ZSTART = 3e7, DAMPX ∈ {1.000, 1.174306};
  - all other switches at their recorded r7099 values.
- **The fit is run against two ℓ_D values:**
  - the old header ℓ_D, 1951.9, which isolates the shape change;
  - the repaired header ℓ_D, read from the instrument's printed `diffusion: … l_D` line, which is the convention r7997 names.
- **Predictions:**

| arm | figure | old | predicted | band | p |
|---|---|---|---|---|---|
| E-1 | repaired header ℓ_D | 1951.9 | moves by under 3 % | 1890–2010 | 0.7 |
| E-2 | α against the repaired header ℓ_D | 1.70 | 1.70 × (ℓ_D,new/1951.9)², with the shape unchanged | ±0.05 of that | 0.6 |
| E-3 | ℓ_eff = ℓ_D/√α (the physical scale) | 1497 | within 2 % of 1497 | 1467–1527 | 0.65 |
| E-4 | the ruled-row χ² at the new (α, ℓ_D) | — | within 5 % of H-1, because ℓ_eff moves little | ±5 % of H-1 | 0.6 |

**Reachable negatives.**
- If E-3 moves by more than 2 %, the recombination change moved the damping shape, not only its header label. Every figure that depends on the exponent then moves with it.
- If H-8 fails, a receipt I believed instrument-free reads the solver.

## ③ The table
Every figure in r7611's scorecard is listed with its old value, its repaired value at α = 1.70, and its value at the repaired exponent, for the P15 rewrite. I do not edit the paper.

**Effort.** One instrument `DSCAN` run, of order an hour at LMAXL 2200 and LSTEP 4. Then the four scripts, each run twice, at about 35 minutes of fits each time.
