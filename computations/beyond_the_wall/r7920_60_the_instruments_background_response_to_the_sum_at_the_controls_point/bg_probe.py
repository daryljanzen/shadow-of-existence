#!/usr/bin/env python3
"""ONE background, read out of the instrument itself -- one process per (Σ, configuration).

The env is read at IMPORT time by `ACOUSTIC_two_arm.py`, so one process can hold exactly one
background; the driver spawns this file once per point.  ⛭ Nothing here recomputes a rate: every
number printed is one of the instrument's own module-level objects, or a solve against them.  The
heavy work sits behind that file's `if __name__ == '__main__'`, so an import gives the background
and nothing else -- about a second.
"""
import importlib.util
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
INSTRUMENT = os.path.join(os.path.dirname(HERE), 'ACOUSTIC_two_arm.py')

_spec = importlib.util.spec_from_file_location('_acoustic_bg', INSTRUMENT)
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

A_REC = float(M.A_REC)


def _split(a):
    """the stack's NON-RELATIVISTIC and RELATIVISTIC totals at `a`, split by the instrument's own w

    ⌗ *Under `NUFD` the massive species is neither: the instrument computes its equation of state as
    `NUW_of`, so the split uses THAT rather than a choice of mine -- `3w` of it is relativistic and
    the rest is not.  With the switch unset `NUW_of is None`, the species is the strictly massless
    one inside `OR`, and this reduces to `OM/a³` against `OR/a⁴` term for term, which is the
    internal check that the split is not inventing anything.*
    """
    if getattr(M, '_NU_ON', False):
        rho_nu = float(M.Onu_of(a))
        w = float(M.NUW_of(np.log(a)))
        rel = (1.0 - M.FNU) * M.OR / a ** 4 + 3.0 * w * rho_nu
        nonrel = (M.OM - M.ONU_EARLY) / a ** 3 + (1.0 - 3.0 * w) * rho_nu
    else:
        rel = M.OR / a ** 4
        nonrel = M.OM / a ** 3
    return float(nonrel), float(rel)


def _z_eq_stack():
    """where the two totals cross, solved on the instrument's own terms"""
    f = lambda la: (lambda s: np.log(s[0] / s[1]))(_split(float(np.exp(la))))
    lo, hi = np.log(1e-8), 0.0
    if f(lo) * f(hi) > 0:
        return None
    return float(1.0 / np.exp(brentq(f, lo, hi, xtol=1e-14, rtol=1e-15)) - 1.0)


_nr, _rel = _split(A_REC)
out = {
    # ── the binding proof: WHICH background this process actually holds
    'env': {k: os.environ.get(k) for k in ('ARM', 'MNU', 'NUFD', 'BVEL', 'NUPERT', 'NUHIER')},
    'nu_on': bool(getattr(M, '_NU_ON', False)),
    'rad_in_rate': bool(M.RAD_IN_RATE),
    'MNU': float(M.MNU),
    'FNU': float(M.FNU),
    'OM': float(M.OM), 'OR': float(M.OR), 'OL': float(M.OL), 'H0': float(M.H0),
    'ONU_EARLY': float(getattr(M, 'ONU_EARLY', 0.0)),
    'ONU_FD_at_a1': float(M.Onu_of(1.0)),
    # ── the six the order names
    'z_rec': float(M.Z_REC),
    'a_rec': A_REC,
    'r_s': float(M.R_S),
    'D_M': float(M.D_M),
    'theta_star': float(M.R_S) / float(M.D_M),
    'H_rec_geom': float(M.Hgeom(A_REC)),
    'H_rec_phys': float(M.Hphys(A_REC)),
    'H_rec_leaf': float(M.Hleaf(A_REC)),
    'z_eq_leaf_as_coded': float(M.OM / M.OR - 1.0),
    'z_eq_stack': _z_eq_stack(),
    # ── and the stack at recombination, so the mechanism is visible and not inferred
    'nonrel_at_rec': _nr,
    'rel_at_rec': _rel,
    #: the SPECIES' own equation of state at recombination, from the instrument's own `NUW_of`
    #: rather than from a mass-versus-temperature argument of mine.  `None` with the repair unset,
    #: where the species is the strictly massless one and `w = 1/3` by construction.
    'w_nu_at_rec': (float(M.NUW_of(np.log(A_REC))) if getattr(M, 'NUW_of', None) is not None
                    else None),
    'y_nu_at_rec': (float((M.MNU / 3.0) * A_REC / M._T_NU0_EV) if getattr(M, '_T_NU0_EV', None)
                    else None),
    'eta_rec': float(M.eta_rec),
    'eta_0': float(M.eta_0),
}
sys.stdout.write('__BG_JSON__' + json.dumps(out) + '\n')
