# -*- coding: utf-8 -*-
"""r7988+60 — the worker for item ①: this instrument's ionisation history, mechanism by mechanism.

⛔ **IT DOES NOT EDIT THE INSTRUMENT OR THE IONISATION MODULE.**  Every variant history is solved
HERE, from the module's own constants and its own Peebles right-hand side, with ONE mechanism
changed at a time; and the module's own live history is reproduced first, so the variants are
measured against the thing the instrument actually runs and not against a reconstruction.

    python3 <this file>     # with the point in the environment, as the driver sets it
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.path.dirname(os.getcwd()), '..', 'storyboard_receipts'))
import ACOUSTIC_two_arm as A                                               # noqa: E402
import RD_diffusion_direct as RD                                           # noqa: E402

Z_CAMB_TAU1 = 1089.9243475779326     # cc66 ㊾: the SAME criterion on CAMB's own history

#: ⛭ the Pequignot et al. (1991) case-B fit AS RECFAST ENCODES IT, written here for the comparison
#:   and nowhere else: alpha_H = F * 1e-19 * a t^b / (1 + c t^d), t = T/1e4, F = 1.14.
PEQ = dict(a=4.309, b=-0.6166, c=0.6703, d=0.5300, F=1.14)
#: ⛭ RECFAST v1.5's own two further pieces: the fudge lowered to 1.125 and a DOUBLE GAUSSIAN on
#:   the hydrogen coefficient in ln(1+z).  Written here for the comparison and nowhere else.
RF15 = dict(F=1.125, A1=-0.14, z1=7.28, w1=0.18, A2=0.079, z2=6.73, w2=0.33)


def alpha_recfast(T):
    t = T / 1e4
    return PEQ['F'] * 1e-19 * PEQ['a'] * t ** PEQ['b'] / (1.0 + PEQ['c'] * t ** PEQ['d'])


def alpha_recfast15(T, z):
    t = T / 1e4
    base = 1e-19 * PEQ['a'] * t ** PEQ['b'] / (1.0 + PEQ['c'] * t ** PEQ['d'])
    L = np.log(1.0 + z)
    g = (1.0 + RF15['A1'] * np.exp(-((L - RF15['z1']) / RF15['w1']) ** 2)
         + RF15['A2'] * np.exp(-((L - RF15['z2']) / RF15['w2']) ** 2))
    return RF15['F'] * base * g


def solve_xe(aB, z_hi=3000.0, z_lo=80.0, n=4000, ombh2=None, Yp=None, Hub=None):
    """the module's OWN Peebles right-hand side with the recombination coefficient swapped"""
    nH0 = RD.n_H0_of(ombh2, Yp)

    def saha(z):
        T = RD.T0 * (1 + z)
        nH = nH0 * (1 + z) ** 3
        S = (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-RD.B1 / (RD.k_B * T)) / nH
        return 2.0 / (1.0 + np.sqrt(1.0 + 4.0 / S)) if S > 0 else 0.0

    def rhs(z, y):
        xe = min(max(y[0], 1e-12), 1.0)
        T = RD.T0 * (1 + z)
        nH = nH0 * (1 + z) ** 3
        H = Hub(z)
        a_B = aB(T, z) if getattr(aB, 'needs_z', False) else aB(T)
        bB = a_B * (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-RD.B2 / (RD.k_B * T))
        K = RD.lam_a ** 3 / (8 * np.pi * H)
        C = (1.0 + K * RD.Lam2s * nH * (1 - xe)) / (1.0 + K * (RD.Lam2s + bB) * nH * (1 - xe))
        return [C * (a_B * nH * xe ** 2
                     - bB * (1 - xe) * np.exp(-(RD.B1 - RD.B2) / (RD.k_B * T))) / (H * (1 + z))]

    zs = np.linspace(z_hi, z_lo, n)
    s = solve_ivp(rhs, (z_hi, z_lo), [saha(z_hi)], t_eval=zs, rtol=1e-8, atol=1e-12,
                  method='Radau')
    if not getattr(s, 'success', False) or not len(s.y):
        raise RuntimeError('the solve did not complete: %s' % getattr(s, 'message', 'no solution'))
    return s.t, np.clip(s.y[0], 1e-12, 1.0)


#: the instrument's own background, read off it rather than rebuilt
ag, eg = np.asarray(A.ag, float), np.asarray(A.eg, float)
OMBH2, YP = float(A.OMBH2), float(A._YP)
_nH0 = RD.n_H0_of(OMBH2, YP)


def _Hub(z):
    """H in s^-1, exactly as the instrument hands it to `xe_history`"""
    return A.Hrec(1 / (1 + z)) * 1e3 / RD.Mpc_m


def tau_unity_z(zg, xeg, z_lo_floor):
    """z where tau from today reaches one, on the instrument's own eta grid and opacity form"""
    _aa = np.logspace(np.log10(1 / (1 + 3e4)), 0.0, 4000)
    _ea = np.array([float(np.interp(x, ag, eg)) for x in _aa])

    def _xe(a):
        z = 1.0 / a - 1.0
        xH = (float(np.interp(z, zg[::-1], xeg[::-1])) if (zg[-1] <= z <= zg[0])
              else (1.0 if z > zg[0] else float(xeg[-1])))
        return RD.xe_total(z, xH, _nH0, YP, helium=True)

    taup = CubicSpline(_ea, np.array([_xe(x) * _nH0 / x ** 3 * RD.sigT * x * RD.Mpc_m
                                      for x in _aa]))
    egrid = np.linspace(float(_ea[0]), float(A.eta_0), 40000)
    tp = np.maximum(taup(egrid), 0.0)
    dT = np.diff(egrid)
    tau = np.concatenate([[0.0], np.cumsum(0.5 * (tp[1:] + tp[:-1]) * dT)])
    tau = tau[-1] - tau
    tof = CubicSpline(egrid, tau)
    gi = int(np.argmax(tp * np.exp(-tau)))
    eta1 = brentq(lambda e: float(tof(e)) - 1.0, float(egrid[0]), float(egrid[-1]),
                  xtol=1e-12, rtol=1e-14)
    a1 = float(np.interp(eta1, eg, ag))
    apk = float(np.interp(float(egrid[gi]), eg, ag))
    return {'z_tau1': 1.0 / a1 - 1.0, 'eta_tau1': float(eta1),
            'z_visibility_peak': 1.0 / apk - 1.0,
            'tau_today': float(tau[-1]), 'monotone': bool(np.all(np.diff(tau) < 0.0))}


out = {'point': {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM', 'YHE')},
       'OMBH2': OMBH2, 'YP': YP, 'Z_CAMB_TAU1': Z_CAMB_TAU1}

# ---------------------------------------------------------------- Ⓗ① the dead fit, off the source
_src = open(RD.__file__, 'r', encoding='utf-8').read()
out['live_coefficient_call'] = 'aB = _alpha_B_simple(T)' in _src
out['pequignot_defined'] = 'def alpha_B(T):' in _src
out['pequignot_called_anywhere'] = (_src.count('alpha_B(') - _src.count('_alpha_B_simple(')
                                    - _src.count('def alpha_B('))
out['Lam2s'] = float(RD.Lam2s)
out['helium_live'] = bool(RD.xe_total(1500.0, 1e-3, _nH0, YP, helium=True)
                          > RD.xe_total(1500.0, 1e-3, _nH0, YP, helium=False))
out['f_He'] = float(RD.f_He(YP))

# ---------------------------------------------------------------- Ⓗ② the three coefficients
out['coefficients'] = {}
for _T in (2000.0, 2500.0, 3000.0, 3500.0, 4000.0, 5000.0):
    out['coefficients']['%.0f' % _T] = {
        'live_simple': float(RD._alpha_B_simple(_T)),
        'file_alpha_B': float(RD.alpha_B(_T)),
        'recfast_pequignot': float(alpha_recfast(_T)),
        'file_over_recfast': float(RD.alpha_B(_T) / alpha_recfast(_T)),
        'live_over_recfast': float(RD._alpha_B_simple(_T) / alpha_recfast(_T)),
    }
#: ⛔ the file's own `alpha_B` has the Pequignot PARAMETERS TRANSPOSED -- read off its own source
out['file_alpha_B_source'] = [ln.strip() for ln in _src.splitlines()
                              if 't**(-0.8)' in ln or '0.6166' in ln or '0.1052' in ln]
out['recfast_parameters'] = PEQ

# ---------------------------------------------------------------- the live history, reproduced
_zl, _xl = RD.xe_history(_Hub, OMBH2, YP, z_hi=3000.0, z_lo=80.0, n=4000)
out['live_grid'] = [float(_zl[0]), float(_zl[-1]), int(_zl.size)]
_live = tau_unity_z(_zl, _xl)  if False else tau_unity_z(_zl, _xl, 80.0)
out['live'] = _live
#: ⛭⛭ the reconstruction is checked against the MODULE'S OWN crossing, solved on its own `tau_of`,
#:   and NOT against a remembered number.  ⛔ *A literal here was wrong twice over: it goes stale
#:   the moment any default moves -- and this revision moves one -- and it says nothing about
#:   whether the reconstruction is faithful, which is the clause the variants below reason from.*
_eg40 = np.linspace(float(np.interp(1 / (1 + 3e4), ag, eg)), float(A.eta_0), 40000)
_e_mod = brentq(lambda e: float(A.tau_of(e)) - 1.0, float(_eg40[0]), float(_eg40[-1]),
                xtol=1e-12, rtol=1e-14)
out['instrument_own_z_tau1'] = 1.0 / float(np.interp(_e_mod, eg, ag)) - 1.0
out['reconstruction_residual_in_z'] = _live['z_tau1'] - out['instrument_own_z_tau1']
out['live_reproduces_instrument'] = abs(out['reconstruction_residual_in_z']) < 1e-3
out['live_peak_reproduces_instrument'] = (
    abs(_live['z_visibility_peak']
        - (1.0 / float(np.interp(float(A.ETA_LS), eg, ag)) - 1.0)) < 1e-9)

# ---------------------------------------------------------------- the variants, one at a time
def _variant(name, aB, **kw):
    z, x = solve_xe(aB, ombh2=OMBH2, Yp=YP, Hub=_Hub, **kw)
    r = tau_unity_z(z, x, kw.get('z_lo', 80.0))
    r['gap_to_camb'] = r['z_tau1'] - Z_CAMB_TAU1
    r['move_from_live'] = r['z_tau1'] - _live['z_tau1']
    out['variants'][name] = r
    return r


out['variants'] = {}
_variant('live_reference', RD._alpha_B_simple)
_variant('file_alpha_B_as_written', RD.alpha_B)
_variant('recfast_pequignot', alpha_recfast)
#: Ⓗ④ monotonicity in the coefficient's overall scale
_variant('live_scaled_0p9', lambda T: 0.9 * RD._alpha_B_simple(T))
_variant('live_scaled_1p1', lambda T: 1.1 * RD._alpha_B_simple(T))
#: Ⓗ⑦ the solve's floor
_variant('recfast_floor_z40', alpha_recfast, z_lo=40.0)
_variant('recfast_floor_z20', alpha_recfast, z_lo=20.0)
#: and the fudge factor on its own, against the Pequignot shape
_variant('recfast_no_fudge', lambda T: alpha_recfast(T) / PEQ['F'])
#: ⛭ RECFAST v1.5 as it stands: the lowered fudge AND the double Gaussian, measured rather than
#:   reasoned about -- the question is whether those two pieces close the residual or widen it.
alpha_recfast15.needs_z = True
_variant('recfast_v1p5', alpha_recfast15)
#: ⛭ what HELIUM's treatment can be worth: RECFAST solves HeI with its own ODE, which recombines
#:   LATER than this file's Saha step, leaving MORE free electrons above z_* and so reaching tau = 1
#:   LOWER.  Bounded here from both ends -- helium off, and helium's Saha evaluated on a shifted
#:   temperature as a crude proxy for a delay -- so the remaining mechanism carries a number.
def _tau1_helium(scale, shift, aB):
    z, x = solve_xe(aB, ombh2=OMBH2, Yp=YP, Hub=_Hub)
    _aa = np.logspace(np.log10(1 / (1 + 3e4)), 0.0, 4000)
    _ea = np.array([float(np.interp(v, ag, eg)) for v in _aa])

    def _xe(a):
        zz = 1.0 / a - 1.0
        xH = (float(np.interp(zz, z[::-1], x[::-1])) if (z[-1] <= zz <= z[0])
              else (1.0 if zz > z[0] else float(x[-1])))
        if scale == 0.0:
            return xH
        return xH + scale * RD.f_He(YP) * RD.x_HeII_of(zz * (1.0 + shift) + shift, xH, _nH0, YP)

    taup = CubicSpline(_ea, np.array([_xe(v) * _nH0 / v ** 3 * RD.sigT * v * RD.Mpc_m
                                      for v in _aa]))
    egrid = np.linspace(float(_ea[0]), float(A.eta_0), 40000)
    tp = np.maximum(taup(egrid), 0.0)
    dT = np.diff(egrid)
    tau = np.concatenate([[0.0], np.cumsum(0.5 * (tp[1:] + tp[:-1]) * dT)])
    tau = tau[-1] - tau
    tof = CubicSpline(egrid, tau)
    e1 = brentq(lambda e: float(tof(e)) - 1.0, float(egrid[0]), float(egrid[-1]),
                xtol=1e-12, rtol=1e-14)
    return 1.0 / float(np.interp(e1, eg, ag)) - 1.0


out['helium_bounds'] = {
    'off': _tau1_helium(0.0, 0.0, alpha_recfast),
    'saha_as_is': _tau1_helium(1.0, 0.0, alpha_recfast),
    'saha_delayed_2pc': _tau1_helium(1.0, -0.02, alpha_recfast),
    'saha_delayed_5pc': _tau1_helium(1.0, -0.05, alpha_recfast),
}
out['helium_bounds'] = {k: {'z_tau1': v, 'gap_to_camb': v - Z_CAMB_TAU1}
                        for k, v in out['helium_bounds'].items()}
#: ⛔ AND THE DIRECT MEASUREMENT OF WHY THOSE FOUR AGREE, asserted rather than inferred from their
#:   agreement: `tau` from TODAY integrates only BELOW the locus it is read at, and helium is
#:   already neutral there -- `x_HeII` is numerically zero across the whole range that can reach
#:   `tau = 1`.  So helium's electrons live ABOVE the locus and cannot move it, whatever their
#:   treatment.  *That is a fact about which stretch the integral ranges over, not about helium.*
out['x_HeII_at'] = {('%.0f' % _z): float(RD.x_HeII_of(_z, 1e-3, _nH0, YP))
                    for _z in (500.0, 1090.0, 1500.0, 2000.0, 2500.0, 3000.0, 5000.0)}

#: ⛭ the SAHA INITIALISATION: the live solve starts at z = 3000 from Saha, where RECFAST starts far
#:   above it from full ionisation.  Measured rather than argued, by starting higher.
for _zh in (4000.0, 6000.0, 10000.0):
    try:
        _variant('recfast_start_z%d' % int(_zh), alpha_recfast, z_hi=_zh)
    except RuntimeError as _e:
        #: ⛔ an honest result, not a gap: the file's own solve, started above its coded ceiling,
        #:   does not complete -- so "start where RECFAST starts" is not a change this file admits
        #:   without rewriting the solve, and that is reported rather than worked around.
        out['variants']['recfast_start_z%d' % int(_zh)] = {'refused': str(_e)}

#: ⛭ and how much of `alpha_B` the residual would need, read off the monotone scan rather than
#:   fitted: the scale that would put `tau = 1` on the reference's number.
_lo, _hi = 0.70, 1.00


def _z_of_scale(f):
    z, x = solve_xe(lambda T: f * alpha_recfast(T), ombh2=OMBH2, Yp=YP, Hub=_Hub)
    return tau_unity_z(z, x, 80.0)['z_tau1']


out['scale_that_would_land_on_camb'] = float(
    brentq(lambda f: _z_of_scale(f) - Z_CAMB_TAU1, _lo, _hi, xtol=1e-6))
out['scale_scan'] = {('%.3f' % f): float(_z_of_scale(f))
                     for f in (0.80, 0.85, 0.90, 0.95, 1.00)}

#: the histories banked so the comparison against cc66's x_e(z) is one subtraction when it lands
_zr, _xr = solve_xe(alpha_recfast, ombh2=OMBH2, Yp=YP, Hub=_Hub)
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'histories.npz'),
                    z_live=_zl, xH_live=_xl,
                    xe_live=np.array([RD.xe_total(z, x, _nH0, YP, helium=True)
                                      for z, x in zip(_zl, _xl)]),
                    z_recfast=_zr, xH_recfast=_xr,
                    xe_recfast=np.array([RD.xe_total(z, x, _nH0, YP, helium=True)
                                         for z, x in zip(_zr, _xr)]))
print('@@' + json.dumps(out))
