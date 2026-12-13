# -*- coding: utf-8 -*-
"""r7992+60 — the epoch's move, split into the history's part and the integral's part.

⛭ **WHY A SPLIT IS NEEDED AT ALL, and it is `r7138`'s clock guard again.**  `r7990` measured the
term "CAMB's `H(z)`" at `-0.0118426` in `z` by substituting the reference's rate into the Peebles
right-hand side ALONE.  The repair this revision makes is not that term: it also moves the
conformal-time grid the optical depth is integrated over, and `tau' = x_e n_H sigma_T a` integrated
in `eta` carries `1/H` through `d eta`.  So "the radiation repair moves the epoch by X" is TWO
descriptions until the two are separated, and the difference between them does NOT survive a change
of clock — it is a change of clock.

⇒ The four readings are `tau = 1` on {history OFF, history ON} x {grid OFF, grid ON}.  The
diagonal pair are the two direct readings; the off-diagonal pair are the counterfactuals that name
each part's own size.

    python3 <this file>          # prints '@@' + one JSON object
"""
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', '..', '..', 'storyboard_receipts'))
import RD_diffusion_direct as RD                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
P = {k: np.load(os.path.join(HERE, 'probe_orphys%s.npz' % k)) for k in ('0', '1')}


def tau_unity(hist, grid, na=4000, ne=40000):
    """tau = 1 with the history from `hist` and the eta<->a grid from `grid`"""
    ag, eg = np.asarray(grid['ag'], float), np.asarray(grid['eg'], float)
    eta_0 = float(grid['eta_0'])
    zg, xHg = np.asarray(hist['zg'], float), np.asarray(hist['xeg'], float)
    nH0, fHe = float(hist['nH0']), RD.f_He(float(hist['YP']))
    _aa = np.logspace(np.log10(1 / (1 + 3e4)), 0.0, na)
    _ea = np.array([float(np.interp(x, ag, eg)) for x in _aa])
    zr, xr = zg[::-1], xHg[::-1]

    def _xe(a):
        z = 1.0 / a - 1.0
        xH = (float(np.interp(z, zr, xr)) if (zg[-1] <= z <= zg[0])
              else (1.0 if z > zg[0] else float(xHg[-1])))
        T = RD.T0 * (1 + z)
        nH = nH0 * (1 + z) ** 3
        K = 4.0 * (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-RD.chi_HeI / (RD.k_B * T))
        if K <= 0.0:
            xhe = 0.0
        else:
            a_, b_, c_ = fHe * nH, xH * nH + K, -K
            xhe = (-b_ + np.sqrt(b_ * b_ - 4 * a_ * c_)) / (2 * a_) if a_ > 0 else -c_ / b_
            xhe = min(max(xhe, 0.0), 1.0)
        return xH + fHe * xhe

    taup = CubicSpline(_ea, np.array([_xe(x) * nH0 / x ** 3 * RD.sigT * x * RD.Mpc_m
                                      for x in _aa]))
    egrid = np.linspace(float(_ea[0]), eta_0, ne)
    tp = np.maximum(taup(egrid), 0.0)
    dT = np.diff(egrid)
    tau = np.concatenate([[0.0], np.cumsum(0.5 * (tp[1:] + tp[:-1]) * dT)])
    tau = tau[-1] - tau
    tof = CubicSpline(egrid, tau)
    eta1 = brentq(lambda e: float(tof(e)) - 1.0, float(egrid[0]), float(egrid[-1]),
                  xtol=1e-12, rtol=1e-14)
    return float(1.0 / float(np.interp(eta1, eg, ag)) - 1.0)


#: read from cc66's own record, never typed
import glob  # noqa: E402
_CC = glob.glob(os.path.join(HERE, '..', 'r7987_cc66_*', 'history.json'))[0]
Z_CAMB = float(json.load(open(_CC, 'r', encoding='utf-8'))['baseline']['tau_equals_one']['z'])
cells = {}
for hk in ('0', '1'):
    for gk in ('0', '1'):
        cells['history%s_grid%s' % (hk, gk)] = tau_unity(P[hk], P[gk])

z00, z11 = cells['history0_grid0'], cells['history1_grid1']
z10, z01 = cells['history1_grid0'], cells['history0_grid1']
out = {
    'item': 'r7992 ① Ⓓ — the epoch`s move, split',
    'z_camb_tau1': Z_CAMB,
    'cells': cells,
    'direct': {'off': z00, 'on': z11, 'move': z11 - z00,
               'gap_off': z00 - Z_CAMB, 'gap_on': z11 - Z_CAMB},
    'split': {
        'history_alone_on_the_off_grid': z10 - z00,
        'grid_alone_with_the_off_history': z01 - z00,
        'sum_of_the_two': (z10 - z00) + (z01 - z00),
        'cross_term': (z11 - z00) - ((z10 - z00) + (z01 - z00))},
}
print('@@' + json.dumps(out))
