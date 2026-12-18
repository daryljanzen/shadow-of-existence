#!/usr/bin/env python3
"""r7997+70 -- order part 2: the exponent the repaired damping scale implies.

Same method as r7577+70's alpha() (measure.py): fit ln(D_x/D_1) = c - alpha*(x-1)*(l/L_D)^2 over
l = 500-2000, on a DAMPX pair at the banked r7099 configuration (ARM=lcdm LEAFREC=1 KFAC=2.0
LMAXL=2200 LSTEP=4 ZSTART=3e7, the rest 0, DAMPX 1.000 and 1.174306).  The repaired pair was made by
one DSCAN projection of the instrument at r7997's head; its paths are given on the command line.

The signature depends on alpha and L_D only through l_eff = L_D/sqrt(alpha), so alpha is reported
against both 1951.9 (the r7611 convention) and the repaired header l_D, and l_eff is the comparison.

Run: python3 -I alpha_repaired.py <old_1.000.npz> <old_1.174.npz> <new_1.000.npz> <new_1.174.npz> <new header l_D>
"""
import sys
import numpy as np

FAC = 1.174306 - 1


def load(p):
    z = np.load(p)
    return z['ls'].astype(float), z['Dl'].astype(float)


def alpha(p0, p1, L_D, lo=500, hi=2000):
    l0, D0 = load(p0); l1, D1 = load(p1)
    assert np.allclose(l0, l1)
    m = (l0 >= lo) & (l0 <= hi) & (D0 > 0) & (D1 > 0)
    x = FAC * (l0[m] / L_D) ** 2; y = np.log(D1[m] / D0[m])
    A = np.vstack([np.ones_like(x), -x]).T
    (c, a), *_ = np.linalg.lstsq(A, y, rcond=None)
    rms = float(np.sqrt(np.mean((y - (c - a * x)) ** 2)))
    return float(a), float(c), rms


o0, o1, n0, n1, lhd = sys.argv[1:6]
lhd = float(lhd)
print('pair                 L_D      alpha      c          rms        l_eff = L_D/sqrt(alpha)')
rows = {}
for name, p0, p1, L in (('banked r7099', o0, o1, 1951.9), ('repaired', n0, n1, 1951.9),
                        ('repaired', n0, n1, lhd)):
    a, c, r = alpha(p0, p1, L)
    le = L / a ** 0.5
    rows[(name, L)] = (a, le)
    print(f'{name:16s} {L:8.1f}   {a:7.4f}   {c:+.5f}   {r:.2e}   {le:8.1f}')
print()
print('sub-window stability (L_D = 1951.9):')
for lo, hi in ((500, 1500), (1000, 2000), (500, 2000)):
    ao = alpha(o0, o1, 1951.9, lo, hi)[0]; an = alpha(n0, n1, 1951.9, lo, hi)[0]
    print(f'  {lo:4d}-{hi:4d}   banked {ao:.4f}   repaired {an:.4f}   ratio {an/ao:.4f}')
a_old, le_old = rows[('banked r7099', 1951.9)]
a_new, le_new = rows[('repaired', 1951.9)]
print()
print(f'l_eff: banked {le_old:.1f}  repaired {le_new:.1f}  ({100*(le_new/le_old-1):+.2f}%);'
      f'  against the r7611 exponent (1.70, 1951.9) -> {1951.9/1.70**0.5:.1f}'
      f' ({100*(le_new/(1951.9/1.70**0.5)-1):+.2f}%)')
print(f'chi2 scales as l_eff^-4: factor {(le_new/(1951.9/1.70**0.5))**-4:.4f} on the r7611 exponent')
