# -*- coding: utf-8 -*-
"""r7992+60 — the worker for item ①'s Ⓓ: what the repair moves.

One import of the live background, one reading. `ORPHYS` comes from the environment, so the driver
runs this twice — once OFF and once ON, at the same point — and the two readings are subtracted
there. ⛔ It computes nothing the module does not already compute for itself, except the epoch,
which it takes by the reference's criterion (the recombination optical depth at unity) on the
instrument's own history and opacity form — the same construction `r7990` used.

    python3 <this file>          # prints '@@' + one JSON object
"""
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.path.dirname(os.getcwd()), '..', 'storyboard_receipts'))
import ACOUSTIC_two_arm as A                                               # noqa: E402
import RD_diffusion_direct as RD                                           # noqa: E402

ag, eg = np.asarray(A.ag, float), np.asarray(A.eg, float)
h = float(A.H0) / 100.0


def tau_unity(na=4000, ne=40000):
    """z where tau from today reaches one, on the instrument's own grid and opacity form"""
    zg, xHg = np.asarray(A._zg, float), np.asarray(A._xeg, float)
    nH0, fHe = float(A._nH0), RD.f_He(float(A._YP))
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
    egrid = np.linspace(float(_ea[0]), float(A.eta_0), ne)
    tp = np.maximum(taup(egrid), 0.0)
    dT = np.diff(egrid)
    tau = np.concatenate([[0.0], np.cumsum(0.5 * (tp[1:] + tp[:-1]) * dT)])
    tau = tau[-1] - tau
    tof = CubicSpline(egrid, tau)
    eta1 = brentq(lambda e: float(tof(e)) - 1.0, float(egrid[0]), float(egrid[-1]),
                  xtol=1e-12, rtol=1e-14)
    return float(1.0 / float(np.interp(eta1, eg, ag)) - 1.0)


_rD_peak = float(np.sqrt(float(A.kD2inv_of(A.ETA_LS))))

#: ⛭ k_D READ AT THE REFERENCE's OWN EPOCH, not at this side's visibility peak.  `r7986` ②
#:   established that the diffusion length is a CUMULATIVE reading at a point and not a ruler at a
#:   surface, so two numbers taken at two different epochs are not a like-for-like comparison.
#:   The reference's `z_star` is read from cc66's record, never typed.
import glob as _glob                                                      # noqa: E402
_CCJ = _glob.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                               'r7985_cc66_*', 'kd_and_epochs.json'))[0]
_CCK = json.load(open(_CCJ, 'r', encoding='utf-8'))['configurations']['3.044 / BBN']
Z_STAR_REF = float(_CCK['z_star'])
KD_REF = float(_CCK['kd'])
RS_REF = float(_CCK['r_star'])
_eta_star = float(np.interp(1.0 / (1.0 + Z_STAR_REF), ag, eg))
_rD_at_ref_epoch = float(np.sqrt(float(A.kD2inv_of(_eta_star))))

#: ⛭ THE PROBE THE EPOCH SPLIT READS.  The epoch is a crossing of an integral over the GRID of
#:   a history solved on the RATE, and the repair moves both.  So each run dumps its grid and its
#:   history separately, and `_epoch_split.py` recombines the two across the pair -- which is the
#:   only way to say how much of the epoch's move is the history's and how much is the integral's.
np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      'probe_orphys%s.npz' % os.environ.get('ORPHYS', '0')),
         ag=ag, eg=eg, zg=np.asarray(A._zg, float), xeg=np.asarray(A._xeg, float),
         nH0=float(A._nH0), YP=float(A._YP), eta_0=float(A.eta_0), ETA_LS=float(A.ETA_LS))

out = {
    'orphys_env': os.environ.get('ORPHYS', '0'),
    'orphys_in_module': bool(getattr(A, 'ORPHYS', False)),
    'orphys_ratio': float(getattr(A, 'ORPHYS_RATIO', float('nan'))),
    'omega_gamma_phys': float(getattr(A, 'OG_H2_PHYS', float('nan'))),
    'background': {
        'H0': float(A.H0), 'OM': float(A.OM), 'OL': float(A.OL),
        'Omega_r': float(A.OR), 'omega_r': float(A.OR) * h ** 2,
        'FNU': float(A.FNU), 'N_eff': float(A.N_EFF),
        'omega_gamma': (1.0 - float(A.FNU)) * float(A.OR) * h ** 2,
        'omega_nu': float(A.FNU) * float(A.OR) * h ** 2},
    'rulers': {
        'r_s_Mpc': float(A.R_S), 'l_A': float(A.L_A), 'D_M_Mpc': float(A.D_M),
        'eta_rec_Mpc': float(A.eta_rec), 'eta_0_Mpc': float(A.eta_0),
        'eta_LS_Mpc': float(A.ETA_LS),
        'r_D_at_visibility_peak_Mpc': _rD_peak,
        'k_D_inv_Mpc': 1.0 / _rD_peak,
        'z_star_reference': Z_STAR_REF,
        'eta_at_the_reference_epoch_Mpc': _eta_star,
        'r_D_at_the_reference_epoch_Mpc': _rD_at_ref_epoch,
        'k_D_at_the_reference_epoch_inv_Mpc': 1.0 / _rD_at_ref_epoch,
        'k_D_reference': KD_REF,
        'k_D_gap_at_the_reference_epoch': (1.0 / _rD_at_ref_epoch) / KD_REF - 1.0,
        'r_s_reference': RS_REF,
        'r_s_gap': float(A.R_S) / RS_REF - 1.0,
        'z_eq': float(A.OM) / float(A.OR) - 1.0},
    'epoch': {'z_tau_equals_one': tau_unity()},
}
print('@@' + json.dumps(out))
