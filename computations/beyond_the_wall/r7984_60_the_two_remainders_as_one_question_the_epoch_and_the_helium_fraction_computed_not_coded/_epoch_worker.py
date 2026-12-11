# -*- coding: utf-8 -*-
"""r7984+60 — the worker for item ①: imports the instrument ONCE and reports the epoch quantities.

⛔ **IT DOES NOT EDIT THE INSTRUMENT.**  `r_s` to an epoch other than the literal is re-integrated
HERE from the instrument's OWN integrand — its `C`, `RB_REC`, `A_REC`, `Hleaf`/`Hgeom` and
`LEAFSCALES` — and the re-integration is gated against `rs_from` at the literal before any other
number is read.  *A reordering of the module is a change to every banked configuration; that is not
a thing to do inside a measurement.*

    python3 <this file>     # with the point in the environment, as the driver sets it
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.getcwd())
import ACOUSTIC_two_arm as A                                               # noqa: E402

Z_CAMB = 1089.92374                      # cc66's ㊼ ① z_*, the reference's own computed epoch
TZ = np.trapezoid if hasattr(np, 'trapezoid') else np.trapz

ag, eg = np.asarray(A.ag, float), np.asarray(A.eg, float)
_H = A.Hleaf if A.LEAFSCALES else A.Hgeom


def _cs(a):
    """the instrument's own sound speed, read off the integrand rather than retyped"""
    return A.C / np.sqrt(3.0 * (1.0 + A.RB_REC * a / A.A_REC))


def _integrand(a):
    return _cs(a) / (a ** 2 * _H(a))


def rs_to(a_up, z_lo=1e8):
    """`rs_from`'s integrand, with the UPPER limit free -- the one thing the literal epoch sets"""
    return quad(_integrand, 1.0 / (1.0 + z_lo), a_up, limit=250)[0]


out = {}
out['point'] = {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM', 'DNEFF',
                                               'YHE')}
out['Z_REC'] = float(A.Z_REC)
out['A_REC'] = float(A.A_REC)
out['N_EFF'] = float(A.N_EFF)
out['YP'] = float(A._YP)
out['R_S_reported'] = float(A.R_S)
out['D_M'] = float(A.D_M)
out['L_A'] = float(A.L_A)
out['eta_rec'] = float(A.eta_rec)
out['eta_0'] = float(A.eta_0)
out['ETA_LS'] = float(A.ETA_LS)
out['rD_reported'] = float(A._rD)
out['gi'] = int(A._gi)

# ---------------------------------------------------------------- Ⓐ⓵ the literal cancels inside
_probe = np.geomspace(1e-7, float(A.A_REC), 9)
_lhs = A.RB_REC * _probe / A.A_REC
_rhs = 31500.0 * A.OMBH2 / (2.7255 / 2.7) ** 4 * _probe
out['loading_identity_max_rel'] = float(np.max(np.abs(_lhs - _rhs) / np.abs(_rhs)))
out['loading_probe_a'] = [float(x) for x in _probe]

# ---------------------------------------------------------------- the re-closure, before anything
out['rs_reclosure_rel'] = float(abs(rs_to(float(A.A_REC)) - float(A.R_S)) / float(A.R_S))

# ---------------------------------------------------------------- Ⓔ the three epochs
_a_ls = float(np.interp(A.ETA_LS, eg, ag))
_a_camb = 1.0 / (1.0 + Z_CAMB)
out['z_computed'] = 1.0 / _a_ls - 1.0
out['a_at_ETA_LS'] = _a_ls
out['epochs'] = {
    'literal': {'z': float(A.Z_REC), 'a': float(A.A_REC), 'r_s': rs_to(float(A.A_REC))},
    'computed': {'z': out['z_computed'], 'a': _a_ls, 'r_s': rs_to(_a_ls)},
    'camb': {'z': Z_CAMB, 'a': _a_camb, 'r_s': rs_to(_a_camb)},
}

# ---------------------------------------------------------------- Ⓔ⓸ the diffusion scale's epoch
#: ⛭ `_rD` is read at `_gi`, the visibility peak.  What the epoch is worth on the DAMPING side is
#:   the same scale read at the LITERAL epoch's conformal time instead -- the mirror of the r_s test.
out['rD_at_computed'] = float(np.sqrt(float(A.kD2inv_of(float(A.ETA_LS)))))
out['rD_at_literal'] = float(np.sqrt(float(A.kD2inv_of(float(A.eta_rec)))))
_eta_camb = float(np.interp(_a_camb, ag, eg))
out['eta_camb'] = _eta_camb
out['rD_at_camb'] = float(np.sqrt(float(A.kD2inv_of(_eta_camb))))
out['kD_reported'] = 1.0 / float(A._rD)

# ---------------------------------------------------------------- Ⓘ the integrands, tabulated
#: the instrument's own c_s(z) and H(z) on a grid spanning z_* upward, and the sound-horizon
#: integral re-closed on that tabulation rather than on the quadrature.
_zt = np.unique(np.concatenate([np.geomspace(float(A.Z_REC), 1e8, 4001),
                                [float(A.Z_REC), out['z_computed'], Z_CAMB]]))
_at = 1.0 / (1.0 + _zt)
_cst = _cs(_at)
_Ht = np.array([float(_H(x)) for x in _at])
_itg = _integrand(_at)
#: da = -dz/(1+z)^2, so the integral in a from a(z_hi) to a(z_lo) is the z-integral reversed
_order = np.argsort(_at)
out['tab_rs_literal'] = float(TZ(_itg[_order], _at[_order]))
out['tab_rs_reclosure_rel'] = float(abs(out['tab_rs_literal'] - out['epochs']['literal']['r_s'])
                                    / out['epochs']['literal']['r_s'])
out['tab_n'] = int(_zt.size)
out['cs_at_zrec'] = float(_cs(float(A.A_REC)))
out['H_at_zrec'] = float(_H(float(A.A_REC)))

# ---------------------------------------------------------------- Ⓘ⓶ the diffusion re-closure
out['kD2inv_at_gi'] = float(A.kD2inv_of(float(A.ETA_LS)))
out['rD_reclosure_rel'] = float(abs(out['rD_at_computed'] - float(A._rD)) / float(A._rD))

# the tabulated integrands, banked so the comparison against cc66's ㊾ ② is one subtraction
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'integrands.npz'),
                    z=_zt, a=_at, c_s=_cst, H=_Ht, rs_integrand=_itg,
                    eta=np.asarray(A._egrid, float),
                    kD2inv=np.asarray(A.kD2inv_of(np.asarray(A._egrid, float)), float))
print('@@' + json.dumps(out))
