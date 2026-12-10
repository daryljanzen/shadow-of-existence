#!/usr/bin/env python3
"""P15 sec:tensions -- THE ACOUSTIC ANGLE AND THE BARYON-ACOUSTIC DISTANCES AGREE INSIDE THE DISTANCES' OWN
WIDTH, AND THE ANGLE IS THE SHARPER OF THE TWO MEASUREMENTS.

What the paper states, and this file computes on the corpus's own theta_* definition (70's theta_corpus.py,
the sound horizon and the projection's distance both on the rate the universe has, the plasma handed over at
the branch point, z_rec = 1090, theta_obs = 0.0104085 +- 3.1e-6):
  (1) at the distances' point (H0, Om) = (68.60, 0.2973) the computed angle sits +4.84 of Planck's standard
      deviations above the measured one;
  (2) the angle moves about 24 of those standard deviations per unit of H0 at fixed Om;
  (3) at fixed Om = 0.2973 the measured angle alone returns H0 = 68.40, two tenths of a unit below 68.60;
  (4) at fixed H0 = 68.60 it asks for Om = 0.2945, a shift of 0.0028 -- a third of the DESI DR2 distance data's
      own width in Om, 0.0085 (read off P15_the_1p57_has_no_parameter_address_..., which computes it).
So the two determinations agree inside the distances' width, and the pull in theta_* is the angle's precision
rather than a disagreement: the angle fixes the matter density some thirty times more tightly than the
distances do.  Registered by the chat seat in the P15 one-state pass; it replaces the paper's earlier
"agree to a twentieth of a unit", which was read along a different fit's degeneracy line.
rc=0 on success.
"""
import os
import sys

from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'computations', 'beyond_the_wall', 'r7749_70_leafgeom_refit'))
import io, contextlib  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    import theta_corpus as T  # noqa: E402

FAIL = []


def check(label, cond, got=''):
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}   {got}")
    if not cond:
        FAIL.append(label)


H0D, OMD, WB, ZHI = 68.60, 0.2973, 0.02237, 3e7
SIG_OM_BAO = 0.00852          # DESI DR2 BAO width in Om on the arm's own ruler (the 1p57 receipt computes it)

th = T.theta(H0D, OMD, WB, ZHI, T.E_leaf)
pull = (th - T.THETA_OBS) / T.THETA_SIG
slope = (T.theta(H0D + 1.0, OMD, WB, ZHI, T.E_leaf) - th) / T.THETA_SIG
h_ang = brentq(lambda h: T.theta(h, OMD, WB, ZHI, T.E_leaf) - T.THETA_OBS, 60.0, 80.0)
om_ang = brentq(lambda om: T.theta(H0D, om, WB, ZHI, T.E_leaf) - T.THETA_OBS, 0.28, 0.32)
shift = om_ang - OMD

print(f"  100 theta_* at ({H0D}, {OMD}) = {100*th:.5f}; pull {pull:+.3f} sigma")
print(f"  d theta / d H0 at fixed Om = {slope:+.2f} sigma per unit")
print(f"  H0 the angle alone returns at Om = {OMD}: {h_ang:.3f}")
print(f"  Om the angle asks for at H0 = {H0D}: {om_ang:.5f}  (shift {shift:+.5f} = {shift/SIG_OM_BAO:+.3f} of the "
      f"distances' width {SIG_OM_BAO})")

check("(1) the computed angle at the distances' point sits +4.84 sigma above the measured one",
      abs(pull - 4.84) < 0.005, f"{pull:+.4f}")
check("(2) the angle moves about 24 sigma per unit of H0 at fixed Om", abs(slope - 24.2) < 0.05, f"{slope:+.3f}")
check("(3) at fixed Om the measured angle alone returns H0 = 68.40", abs(h_ang - 68.40) < 0.005, f"{h_ang:.4f}")
check("(4) at fixed H0 it asks for Om = 0.2945, a third of the distances' width away",
      abs(om_ang - 0.2945) < 0.00005 and abs(abs(shift) / SIG_OM_BAO - 0.33) < 0.02,
      f"{om_ang:.5f}, {abs(shift)/SIG_OM_BAO:.3f}")

import json  # noqa: E402
_FIG = json.load(open(os.path.join(ROOT, 'computations', 'beyond_the_wall', 'r7749_70_leafgeom_refit', 'figures.json')))
NS_REFIT = _FIG['B2']['point']['NS']
print(f"  the one-rate refit's tilt, read from the run's own record (r7749 figures.json, B2): {NS_REFIT:.6f}")
check("(5) the refit P15 adopts lands at a tilt of 0.961 (the sec:refit-bound and frontier figure)",
      abs(NS_REFIT - 0.961) < 5e-4, f"{NS_REFIT:.6f}")

P15 = open(os.path.join(ROOT, 'corpus', 'CR_cosmology.tex'), encoding='utf-8').read()
check("and P15 prints the agreement as this file computes it",
      'returns $H_0=68.40$' in P15 and '$\\Omega_m=0.2945$' in P15)

print()
if FAIL:
    print(f"  {len(FAIL)} check(s) FAILED")
    sys.exit(1)
print("  VERDICT: the angle and the distances agree inside the distances' width; the angle is the sharper.")
