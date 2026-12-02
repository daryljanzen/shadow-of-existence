#!/usr/bin/env python3
"""ONE background, and the ONE mass-dependent shape the cheap evaluator needs — nothing else.

`Onu_of(a) = FNU · OR / a⁴ · NUF_of(ln a)`, and **`NUF_of` depends on the species' mass alone**:
not on `H0`, not on `Ω_m`, not on `ω_b`.  So one import per node yields the only piece of the rate
that is not closed form in the point's own parameters, and the cheap evaluator is then the SAME
integral rather than a fit in anything the limit scans.

⛭ `r7920`'s one-process-per-point pattern; the environment is read at import, so this process holds
exactly one background.
"""
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INSTRUMENT = os.path.join(os.path.dirname(HERE), 'ACOUSTIC_two_arm.py')

_spec = importlib.util.spec_from_file_location('_acoustic_nuf', INSTRUMENT)
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

#: ⛭ DENSE, AND OVER THE WHOLE RANGE THE INTEGRAL USES: the sound-horizon integral runs from
#:   `a ~ 1e-8` to about `1e-3`, and the grid is taken wider than that on both sides so no
#:   evaluation ever extrapolates.
LNA = np.linspace(np.log(1e-10), 0.0, 24001)
_on = bool(getattr(M, '_NU_ON', False))
NUF = (np.asarray(M.NUF_of(LNA), float) if _on and M.NUF_of is not None
       else np.ones_like(LNA))
#: ⛭ OFF-GRID TEST POINTS, so the shape's own agreement can be measured directly instead of being
#:   inferred from the integral: deliberately irrational offsets, never a knot of either grid.
TEST = np.log(1e-10) + (np.log(1.0) - np.log(1e-10)) * np.array(
    [0.0137, 0.1731, 0.3571, 0.5039, 0.6673, 0.7919, 0.8821, 0.9573, 0.9941])
NUF_TEST = (np.asarray(M.NUF_of(TEST), float) if _on and M.NUF_of is not None
            else np.ones_like(TEST))

out = {
    'env': {k: os.environ.get(k) for k in ('ARM', 'MNU', 'NUFD', 'BVEL', 'LH0', 'LOM', 'WBH2')},
    'nu_on': _on,
    'MNU': float(M.MNU), 'FNU': float(M.FNU),
    'H0': float(M.H0), 'OM': float(M.OM), 'OR': float(M.OR), 'OL': float(M.OL),
    'OMBH2': float(M.OMBH2), 'ONU_EARLY': float(getattr(M, 'ONU_EARLY', 0.0)),
    'RAD_IN_RATE': bool(M.RAD_IN_RATE),
    'leafscales': bool(M.LEAFSCALES), 'leafgeom': bool(M.LEAFGEOM),
    'Z_REC': float(M.Z_REC), 'A_REC': float(M.A_REC), 'RB_REC': float(M.RB_REC),
    'C': float(M.C),
    'rsfrom': str(getattr(M, '_rsfrom', 'zero')),
    'Z_START': (None if M.Z_START is None else float(M.Z_START)),
    # ── the instrument's own ruler at this point, so the reimplementation has a target
    'R_S_module': float(M.R_S),
    # ── and the one shape that is not closed form
    'lna_lo': float(LNA[0]), 'lna_hi': float(LNA[-1]), 'n_lna': int(LNA.size),
    'nuf': [float(v) for v in NUF],
    'lna_test': [float(v) for v in TEST],
    'nuf_test': [float(v) for v in NUF_TEST],
}
print('__NUF_JSON__' + json.dumps(out))
sys.exit(0)
