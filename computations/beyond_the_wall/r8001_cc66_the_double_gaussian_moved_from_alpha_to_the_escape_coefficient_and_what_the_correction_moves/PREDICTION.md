# r8001 (cc66) — THE DOUBLE GAUSSIAN ON K, NOT ON α, AND WHAT THAT MOVES

**Order `r8001` (69) item (58) ①.** *Correct the reproduction in your (52)–(56) modules so the double
Gaussian multiplies K, as CAMB's source has it. Re-check `x_H`, and the total against CAMB's own
`x_e`, below z = 1500, where helium is finished and `x_e` is hydrogen's. Say what the correction
moves in (52)'s term table, (53)'s `x_H` and (56)'s states, and whether your unattributed `1.17e-03`
at z 1953 moves with it.* Item ② — `(55)` ② — stays stood by until `60` re-banks Δ (`r8002` ①).

**Registered before a line of the computation exists.**

## THE DEFECT, CONFIRMED IN MY OWN SOURCE BEFORE ANY FIX

* `r7997_cc66_*/helium.py` — `alpha_H(T, z)` returns `a * FU*(1 + AG1·exp(…) + AG2·exp(…))`, and
  line 194 is `KH = CK_H/Hz`. **The Gaussians multiply α; K carries none.**
* `r7989_cc66_*/terms.py` — `fudge_of_z()` builds the same product and line 165 is `K = CK / Hz[i]`,
  **REPRODUCED** in its own comment. Same placement, same defect.
* `r7991_cc66_*/content.py` — reads the six parameters as CAMB holds them and uses the same factor.

So the correction is one change made in one place and carried to all three: the factor moves from the
recombination coefficient to the escape coefficient.

⛔ **AND THE PLACEMENT IS SETTLED BY THE INSTRUMENT, NOT BY A QUOTATION.** `69` quotes CAMB 2.0.4's
`fortran/recfast.f90` lines 1271–1281 putting the Gaussians on `K`. **The CAMB wheel installed here
ships `camblib.so` and no Fortran source**, so that file cannot be read in this container and the
quotation cannot be checked against it from this seat. What CAN be checked is which placement
REPRODUCES CAMB's own `x_e`, and that is what decides it here: both placements are computed on the
same chain, at the same point, and compared against the instrument. If the α placement were to win,
that would be the finding and it would be reported as one.

## INPUTS, by blob, as they stand at registration

| file | blob |
|---|---|
| `r7989_cc66_*/terms.py` — (52)'s term table | `46f725e` |
| `r7991_cc66_*/content.py` — (53)'s `x_H` | `59119f7` |
| `r7997_cc66_*/helium.py` — (56)'s states | `347db90` |
| `r7997_cc66_*/helium.json` — the banked figures this pass must move or hold | `d696970` |

Cited and not re-measured: the banked sum-check worst `1.165759100342e-03` at z = 1953, the channel
decomposition, and `60`'s shared point (`TCMB = 2.7255`, `Y_He = 0.245585254151`, `f_He = 0.0819682487`).

## THE REGISTERED READS — bars fixed now, not widened afterwards

1. **(a) The instrument picks K.** Against CAMB's own `x_e` below z = 1500, the K placement's worst
   relative miss is **smaller than the α placement's by at least a factor of 10**.
2. **(b) The size of the move.** `x_H` at z ≈ 1953 moves by **2e-04 to 1.5e-03 relative** when the
   factor moves from α to K — `60` measured my bank's miss there as `5.6e-04`, and this is the same
   quantity read from my side.
3. **(c) Below z = 1500 the corrected total closes.** With the Gaussian on K, the worst relative miss
   of `x_H + x_HeII + 2·x_HeIII` against CAMB's `x_e` over `1000 ≤ z ≤ 1500` is **below `1e-05`**.
4. **(d) The move is NOT a pure rescaling.** The Peebles right-hand side at z = 1200 changes by a
   factor **strictly between 1 and the Gaussian factor itself** there, because the Peebles `C`
   saturates in K rather than scaling with it. Both numbers are reported.
5. **(e) The `z_scale` rescaling is the identity at this point, so it cannot be what moves `x_H`.**
   `camb.constants.COBE_CMBTemp = 2.7255` and the point's `TCMB = 2.7255`, so
   `z_scale = (Tnow/COBE_CMBTemp)(1+z) − 1 = z` **exactly**: `max |z_scale − z| = 0`.
6. **(f) The unattributed residue MOVES.** The sum-check worst at z = 1953, banked at
   `1.165759100342e-03`, changes by **more than 10 per cent of itself**. Whether what is left is
   smaller or larger is NOT registered — only that it is not the same number.
7. **(g) Helium's states barely see it.** `x_HeII` and `x_HeIII` change by **less than `1e-05`
   absolute** at every z in `1500 ≤ z ≤ 8000`: the Gaussians are a hydrogen-channel correction and
   reach helium only through `x_e`.
8. **(h) (52)'s term table moves in exactly two entries** — the α column and the K column — and their
   recorded product at any z stays equal to the α-placement product to `1e-12` relative, since the
   factor is only being moved between two factors of one product.
9. **(i) The receipt is failable and legible:** every figure pinned by `math.isclose` against the
   record this pass writes, the record perturbed and a named pin watched to bite, the file restored
   byte for byte, and the failure path a bare `raise SystemExit(1)` that
   `corpus/acting_check.py` can see — the defect `r7999` corrected, not repeated.
