# -*- coding: utf-8 -*-
"""r7990+60 — the worker for item ①: the x_e(z) comparison against CAMB's, term by term.

⛔ **IT DOES NOT EDIT THE INSTRUMENT OR THE IONISATION MODULE.**  Every variant history is solved
HERE from the module's own constants and its own Peebles right-hand side, with ONE term replaced by
RECFAST's form at a time, and the module's own live history is reproduced first so each variant is
measured against the thing the instrument runs.

⛭ **THE TERM SET IS THE ORDER'S SIX PLUS A SEVENTH THE SOURCE SHOWS.**  `r7989` ① names `n_H` (the
mass per hydrogen atom and the `(1-Y_P)` factor), the Saha start, `beta_B` and its exponent, the
Peebles `C` with `K = lam_a^3/(8 pi H)`, the matter temperature and `H(z)`.  The seventh is the
ELECTRON DENSITY in the recombination term: the module writes `alpha n_H x_H^2` where the reference
uses `alpha n_H x_e x_H`, so it omits helium's electrons wherever helium is ionised.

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

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
import glob                                                               # noqa: E402
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
R7988 = glob.glob(os.path.join(BW, 'r7988_60_*'))[0]

#: ⛭ the Pequignot et al. (1991) case-B fit AS RECFAST ENCODES IT -- a, the EXPONENT b, the
#:   DENOMINATOR coefficient c and its exponent d.  `r7988` found the file's dead `alpha_B` has b
#:   and c transposed and assembles the exponent from -0.8 and -0.1052.
PEQ = dict(a=4.309, b=-0.6166, c=0.6703, d=0.5300)
#: ⛭ RECFAST's two hydrogen fudges: 1.14 at v1.0, 1.125 at v1.5 beside the double Gaussian.
FUDGE = dict(v10=1.14, v15=1.125)
#: ⛭ the double Gaussian's CENTRES and WIDTHS, in ln(1+z).  ⛔ These four are TYPED, because cc66's
#:   record carries the two AMPLITUDES and not these; the amplitudes below are READ from that
#:   record.  A request for the four is routed rather than their values assumed correct.
GAUSS_SHAPE = dict(z1=7.28, w1=0.18, z2=6.73, w2=0.33)
#: ⛭ RECFAST's n_H constants as CAMB carries them, against the module's own.
RECFAST_mH = 1.673575e-27            # kg, against the module's 1.6737e-27
RECFAST_He_H_mass_ratio = 3.9715     # against the module's flat 4
#: ⛭ RECFAST's two hydrogen LEVELS as wavenumbers (m^-1), which is how it carries them: the
#:   ionisation level and the Lyman-alpha level SEPARATELY.  The module instead uses the RYDBERG
#:   energy 13.605693 eV (infinite nuclear mass) for the ionisation level and takes Lyman-alpha as
#:   three quarters of it, where RECFAST carries the measured level and Lyman-alpha on its own.
RECFAST_L_H_ion = 1.096787737e7      # m^-1
RECFAST_L_H_alpha = 8.225916453e6    # m^-1

CC = json.load(open(os.path.join(CC66, 'history.json'), 'r', encoding='utf-8'))
AG1 = float(CC['recfast_defaults']['AGauss1'])
AG2 = float(CC['recfast_defaults']['AGauss2'])
CAMB_FUDGE = float(CC['recfast_defaults']['RECFAST_fudge'])
Z_CAMB_TAU1 = float(CC['baseline']['tau_equals_one']['z'])
CC_YP = float(CC['baseline']['Y_He_from_BBN'])

_H = np.load(os.path.join(CC66, 'history.npz'), allow_pickle=True)
CZ, CXE = np.asarray(_H['z'], float), np.asarray(_H['x_e'], float)
#: ⛔ cc66's grid ASCENDS in z (0 -> 3000), the opposite of this side's.  Sorted ONCE here, and
#:   every read below goes through the sorted pair, because `np.interp` needs ascending abscissae
#:   and silently returns an edge value when it does not get them.
_ord = np.argsort(CZ)
CZ, CXE = CZ[_ord], CXE[_ord]
CAMB_ASCENDS = bool(np.all(np.diff(CZ) > 0))

ag, eg = np.asarray(A.ag, float), np.asarray(A.eg, float)
OMBH2, YP = float(A.OMBH2), float(A._YP)

#: the radiation constant, built from the module's own constants rather than typed
A_RAD = 8.0 * np.pi ** 5 * RD.k_B ** 4 / (15.0 * (RD.c_km * 1e3) ** 3 * (2 * np.pi * RD.hbar) ** 3)
COMPTON_CT = (8.0 / 3.0) * (RD.sigT / (RD.m_e * RD.c_km * 1e3)) * A_RAD


def _Hub(z):
    """H in s^-1, exactly as the instrument hands it to `xe_history`"""
    return A.Hrec(1 / (1 + z)) * 1e3 / RD.Mpc_m


#: ⛭ CAMB's OWN H(z), RECOVERED FROM cc66's BANKED CONFORMAL TIME and not from any literal:
#:   eta = int dt/a with dt = -a dz/H gives d eta / dz = -1/H exactly, H in inverse Mpc.  So the
#:   reference's expansion rate is a DERIVATIVE of a grid cc66 banked for another purpose, which
#:   is why the derivative's own smoothness is CHECKED below rather than assumed.
_CETA = np.asarray(_H['eta'], float)[_ord]
_HCAMB_invMpc = -1.0 / np.gradient(_CETA, CZ)


def _Hub_camb(z):
    """H in s^-1, from cc66's banked eta"""
    return float(np.interp(z, CZ, _HCAMB_invMpc)) * RD.c_km * 1e3 / RD.Mpc_m


def _gauss(z):
    L = np.log(1.0 + z)
    return (1.0 + AG1 * np.exp(-((L - GAUSS_SHAPE['z1']) / GAUSS_SHAPE['w1']) ** 2)
            + AG2 * np.exp(-((L - GAUSS_SHAPE['z2']) / GAUSS_SHAPE['w2']) ** 2))


def _alpha(kind, T, z):
    t = T / 1e4
    if kind == 'live':
        return RD._alpha_B_simple(T)
    base = 1e-19 * PEQ['a'] * t ** PEQ['b'] / (1.0 + PEQ['c'] * t ** PEQ['d'])
    if kind == 'peq10':
        return FUDGE['v10'] * base
    if kind == 'peq15':
        return FUDGE['v15'] * base
    if kind == 'peq15_gauss_on_alpha':
        return FUDGE['v15'] * base * _gauss(z)
    raise ValueError(kind)


def solve(alpha='live', gauss='none', mH=False, fhe=False, saha_he=False, b1=False,
          electrons=False, tm=False, hub='here', yp='here', z_hi=3000.0, z_lo=80.0,
          n=4000):
    """the module's OWN right-hand side with the named terms replaced by RECFAST's, one at a time"""
    m_H = RECFAST_mH if mH else RD.m_H
    #: ⛔ the two sides do NOT run at the same helium fraction: cc66 solved CAMB at
    #:   Y_He = 0.2455852542 from ITS OWN BBN table, and this instrument's relation gives its
    #:   own value.  n_H carries (1 - Y_P), so the difference is in the OPACITY as well as in
    #:   the history, and it is a term of the comparison rather than a term of the equation.
    Yp_ = CC_YP if yp == 'camb' else YP
    nH0 = (1.0 - Yp_) * OMBH2 * RD.rho_c100 / m_H
    Hub = _Hub_camb if hub == 'camb' else _Hub
    ratio = RECFAST_He_H_mass_ratio if fhe else 4.0
    fHe = Yp_ / (ratio * (1.0 - Yp_))
    _hc = 2 * np.pi * RD.hbar * RD.c_km * 1e3
    B1 = (_hc * RECFAST_L_H_ion) if b1 else RD.B1
    B2 = B1 / 4.0
    #: the Lyman-alpha energy: RECFAST's own level when b1 is on, three quarters of B1 otherwise
    E_LYA = (_hc * RECFAST_L_H_alpha) if b1 else (B1 - B2)

    def x_heii(z, xH):
        """the module's own Saha He II -> He I, with the f_He this variant carries"""
        T = RD.T0 * (1 + z)
        nH = nH0 * (1 + z) ** 3
        K = 4.0 * (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-RD.chi_HeI / (RD.k_B * T))
        if K <= 0.0:
            return 0.0
        a_, b_, c_ = fHe * nH, xH * nH + K, -K
        x = (-b_ + np.sqrt(b_ * b_ - 4 * a_ * c_)) / (2 * a_) if a_ > 0 else -c_ / b_
        return float(min(max(x, 0.0), 1.0))

    def saha(z):
        T = RD.T0 * (1 + z)
        nH = nH0 * (1 + z) ** 3
        S = (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-B1 / (RD.k_B * T)) / nH
        if S <= 0:
            return 0.0
        if not saha_he:
            return 2.0 / (1.0 + np.sqrt(1.0 + 4.0 / S))
        #: with helium's electrons present the balance is x(x + fHe x_He) = S(1 - x); solved by
        #: one fixed-point pass on x_He, which is 1 at the start where this matters
        x = 2.0 / (1.0 + np.sqrt(1.0 + 4.0 / S))
        for _ in range(40):
            xe_extra = fHe * x_heii(z, x)
            disc = (S + xe_extra) ** 2 + 4.0 * S
            x_new = 0.5 * (-(S + xe_extra) + np.sqrt(disc)) if disc > 0 else x
            if abs(x_new - x) < 1e-14:
                x = x_new
                break
            x = x_new
        return float(min(max(x, 0.0), 1.0))

    def rhs(z, y):
        xH = min(max(y[0], 1e-12), 1.0)
        Tr = RD.T0 * (1 + z)
        T = (min(max(y[1], 1.0), 1e6) if tm else Tr)
        nH = nH0 * (1 + z) ** 3
        H = Hub(z)
        a_B = _alpha(alpha, T, z)
        if gauss == 'K_factor':
            pass
        bB = a_B * (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-B2 / (RD.k_B * T))
        K = RD.lam_a ** 3 / (8 * np.pi * H)
        if gauss == 'K':
            K = K * _gauss(z)
        C = (1.0 + K * RD.Lam2s * nH * (1 - xH)) / (1.0 + K * (RD.Lam2s + bB) * nH * (1 - xH))
        n_e_over_nH = (xH + fHe * x_heii(z, xH)) if electrons else xH
        dxH = C * (a_B * nH * n_e_over_nH * xH
                   - bB * (1 - xH) * np.exp(-E_LYA / (RD.k_B * T))) / (H * (1 + z))
        if not tm:
            return [dxH, 0.0]
        xe_t = xH + fHe * x_heii(z, xH)
        dT = (2.0 * T / (1 + z)
              + COMPTON_CT * Tr ** 4 * xe_t / (1.0 + xe_t + fHe) * (T - Tr) / (H * (1 + z)))
        return [dxH, dT]

    zs = np.linspace(z_hi, z_lo, n)
    y0 = [saha(z_hi), RD.T0 * (1 + z_hi)]
    s = solve_ivp(rhs, (z_hi, z_lo), y0, t_eval=zs, rtol=1e-8, atol=1e-12, method='Radau')
    if not getattr(s, 'success', False) or not len(s.y):
        raise RuntimeError('the solve did not complete: %s' % getattr(s, 'message', 'no solution'))
    zg = s.t
    xHg = np.clip(s.y[0], 1e-12, 1.0)
    xheg = np.array([x_heii(z, x) for z, x in zip(zg, xHg)])
    return (zg, xHg, nH0, fHe, (np.asarray(s.y[1], float) if tm else None), xheg)


def xe_total_of(zg, xHg, nH0, fHe):
    """n_e/n_H on the variant's own f_He, using the module's own helium Saha"""
    out = np.empty_like(xHg)
    for i, (z, xH) in enumerate(zip(zg, xHg)):
        T = RD.T0 * (1 + z)
        nH = nH0 * (1 + z) ** 3
        K = 4.0 * (RD.m_e * RD.k_B * T / (2 * np.pi * RD.hbar ** 2)) ** 1.5 \
            * np.exp(-RD.chi_HeI / (RD.k_B * T))
        if K <= 0.0:
            x = 0.0
        else:
            a_, b_, c_ = fHe * nH, xH * nH + K, -K
            x = (-b_ + np.sqrt(b_ * b_ - 4 * a_ * c_)) / (2 * a_) if a_ > 0 else -c_ / b_
            x = min(max(x, 0.0), 1.0)
        out[i] = xH + fHe * x
    return out


def tau_unity(zg, xHg, nH0, fHe, na=4000, ne=40000):
    """z where tau from today reaches one, on the instrument's own eta grid and opacity form"""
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
    a1 = float(np.interp(eta1, eg, ag))
    return float(1.0 / a1 - 1.0)


def helium_free_z(zg, xheg, fHe, xHg, frac=1e-4):
    """the highest z below which helium's electrons cannot fake a parting at the tolerance"""
    share = fHe * xheg / np.maximum(xHg + fHe * xheg, 1e-30)
    #: zg descends; walk DOWN and take the first z where the share has fallen below frac
    for z, sh in zip(zg, share):
        if sh < frac:
            return float(z), float(sh)
    return float(zg[-1]), float(share[-1])


def parting(zg, xg, tol=1e-3, z_floor=200.0):
    """highest z, scanning DOWN from the top of the common window, where |here/camb - 1| > tol"""
    lo, hi = max(float(zg[-1]), z_floor), float(zg[0])
    m = (CZ <= hi) & (CZ >= lo) & (CXE > 0)
    zc, xc = CZ[m], CXE[m]
    xh = np.interp(zc, zg[::-1], xg[::-1])
    rel = xh / xc - 1.0
    #: scanning DOWN means walking the sorted arrays from the back
    for i in range(len(zc) - 1, -1, -1):
        if abs(rel[i]) > tol:
            return {'z': float(zc[i]), 'rel': float(rel[i]),
                    'here': float(xh[i]), 'camb': float(xc[i]),
                    'window': [lo, hi], 'n_points': int(len(zc))}
    return {'z': None, 'max_abs_rel': float(np.max(np.abs(rel))),
            'window': [lo, hi], 'n_points': int(len(zc))}


out = {'camb_grid_ascends': CAMB_ASCENDS, 'point': {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM', 'YHE')},
       'OMBH2': OMBH2, 'YP': YP, 'Z_CAMB_TAU1': Z_CAMB_TAU1,
       'camb_AGauss1': AG1, 'camb_AGauss2': AG2, 'camb_fudge': CAMB_FUDGE,
       'gauss_shape_typed_here': GAUSS_SHAPE, 'cc66_Yp': CC_YP}

# ---------------------------------------------------------------- Ⓞ the convention, first
_fhe_live = YP / (4.0 * (1.0 - YP))
_fhe_cc = CC_YP / (4.0 * (1.0 - CC_YP))
_i3000 = int(np.argmin(np.abs(CZ - 3000.0)))
out['convention'] = {
    'camb_x_e_at_3000': float(CXE[_i3000]),
    'camb_z_at_that_index': float(CZ[_i3000]),
    'one_plus_fHe_here': 1.0 + _fhe_live,
    'one_plus_fHe_on_cc66_Yp': 1.0 + _fhe_cc,
    'gap_to_one_plus_fHe_here': float(CXE[_i3000] - (1.0 + _fhe_live)),
    'gap_to_one_plus_fHe_cc66': float(CXE[_i3000] - (1.0 + _fhe_cc)),
    'module_returns_hydrogen_alone': 'Returns (z, x_e) descending in z' in RD.xe_history.__doc__,
    'xe_total_doc': RD.xe_total.__doc__.strip().split('\n')[0],
}

# ---------------------------------------------------------------- the live reference solve
_zg, _xH, _nH0, _fHe, _, _xhe = solve()
_xe = xe_total_of(_zg, _xH, _nH0, _fHe)
_z1_live = tau_unity(_zg, _xH, _nH0, _fHe)
_zHe, _shHe = helium_free_z(_zg, _xhe, _fHe, _xH)
out['helium_free_window'] = {
    'z_below_which_helium_cannot_fake_a_parting': _zHe,
    'helium_share_of_n_e_there': _shHe,
    'x_HeII_at_2732': float(np.interp(2732.41, _zg[::-1], _xhe[::-1])),
    'x_HeII_at_1500': float(np.interp(1500.0, _zg[::-1], _xhe[::-1])),
    'helium_share_at_2732': float(np.interp(
        2732.41, _zg[::-1], (_fHe * _xhe / np.maximum(_xH + _fHe * _xhe, 1e-30))[::-1])),
}
out['live'] = {'z_tau1': _z1_live, 'gap_to_camb': _z1_live - Z_CAMB_TAU1,
               'parting_on_xe': parting(_zg, _xe), 'parting_on_xH': parting(_zg, _xH),
               'parting_in_the_hydrogen_window': parting(_zg, _xe, z_floor=200.0)
               if _zHe <= 200.0 else parting(_zg[_zg <= _zHe], _xe[_zg <= _zHe], z_floor=200.0),
               'x_H_at_3000': float(_xH[0]), 'x_e_at_3000': float(_xe[0]),
               'x_H_minus_x_e_max_above_1200': float(np.max(np.abs(
                   _xe[_zg >= 1200] - _xH[_zg >= 1200])))}

# ---------------------------------------------------------------- the flags are ACTIVE: a control
_ze, _xHe_, _, _, _, _ = solve(electrons=True)
out['control_electron_flag_is_active'] = {
    'max_abs_dxH': float(np.max(np.abs(_xHe_ - _xH))),
    'dxH_at_2732': float(np.interp(2732.41, _ze[::-1], (_xHe_ - _xH)[::-1])),
    'n_e_over_nH_against_xH_at_2732': float(
        np.interp(2732.41, _zg[::-1], ((_xH + _fHe * _xhe) / _xH)[::-1])),
}

# ---------------------------------------------------------------- Ⓧ② term by term
TERMS = (
    ('mass per hydrogen atom', dict(mH=True)),
    ('the helium-to-hydrogen mass ratio in f_He', dict(fhe=True)),
    ('the Saha start with helium`s electrons', dict(saha_he=True)),
    ('the hydrogen binding energy', dict(b1=True)),
    ('the electron density in the recombination term', dict(electrons=True)),
    ('the matter temperature evolved', dict(tm=True)),
    ('the Pequignot fit at v1.0`s fudge', dict(alpha='peq10')),
    ('the Pequignot fit at v1.5`s fudge', dict(alpha='peq15')),
    ('v1.5 with the Gaussians on K, where they belong', dict(alpha='peq15', gauss='K')),
    ('v1.5 with the Gaussians on alpha, as r7988 had them',
     dict(alpha='peq15_gauss_on_alpha')),
    ('the Gaussians on K alone, the live coefficient kept', dict(gauss='K')),
    ('the expansion rate, CAMB`s own from the banked conformal time', dict(hub='camb')),
    ('the helium fraction the reference ran at, not this side`s own', dict(yp='camb')),
)
out['terms'] = {}
for _name, _kw in TERMS:
    try:
        zg, xH, nH0, fHe, Tm, xheg = solve(**_kw)
        xe = xe_total_of(zg, xH, nH0, fHe)
        z1 = tau_unity(zg, xH, nH0, fHe)
        _zh, _ = helium_free_z(zg, xheg, fHe, xH)
        rec = {'z_tau1': z1, 'gap_to_camb': z1 - Z_CAMB_TAU1,
               'move_from_live': z1 - _z1_live,
               'parting_on_xe': parting(zg, xe), 'parting_on_xH': parting(zg, xH),
               'parting_in_the_hydrogen_window': parting(zg[zg <= _zh], xe[zg <= _zh]),
               'hydrogen_window_top': _zh}
        if Tm is not None:
            Tr = RD.T0 * (1 + zg)
            rec['Tm_over_Tr_minus_one_at_parting'] = float(
                np.interp(1089.9, zg[::-1], (Tm / Tr - 1.0)[::-1]))
            rec['Tm_over_Tr_minus_one_max_above_200'] = float(
                np.max(np.abs((Tm / Tr - 1.0)[zg >= 200])))
        out['terms'][_name] = rec
    except Exception as exc:                                      # noqa: BLE001
        out['terms'][_name] = {'refused': '%s: %s' % (type(exc).__name__, exc)}

# ---------------------------------------------------------------- the combinations that matter
COMBOS = (
    ('v1.5 on K plus the electron density', dict(alpha='peq15', gauss='K', electrons=True)),
    ('v1.5 on K plus the electron density plus T_m',
     dict(alpha='peq15', gauss='K', electrons=True, tm=True)),
    ('every term at RECFAST`s value',
     dict(alpha='peq15', gauss='K', electrons=True, tm=True, mH=True, fhe=True,
          saha_he=True, b1=True)),
    ('every term at RECFAST`s value AND CAMB`s own expansion rate',
     dict(alpha='peq15', gauss='K', electrons=True, tm=True, mH=True, fhe=True,
          saha_he=True, b1=True, hub='camb')),
    ('CAMB`s expansion rate alone, every other term left as the file has it',
     dict(hub='camb')),
    ('every term at RECFAST`s value, CAMB`s expansion rate AND CAMB`s helium fraction',
     dict(alpha='peq15', gauss='K', electrons=True, tm=True, mH=True, fhe=True,
          saha_he=True, b1=True, hub='camb', yp='camb')),
)
out['combinations'] = {}
for _name, _kw in COMBOS:
    try:
        zg, xH, nH0, fHe, Tm, xheg = solve(**_kw)
        xe = xe_total_of(zg, xH, nH0, fHe)
        z1 = tau_unity(zg, xH, nH0, fHe)
        _zh, _ = helium_free_z(zg, xheg, fHe, xH)
        out['combinations'][_name] = {
            'z_tau1': z1, 'gap_to_camb': z1 - Z_CAMB_TAU1, 'move_from_live': z1 - _z1_live,
            'parting_on_xe': parting(zg, xe), 'parting_on_xH': parting(zg, xH),
            'parting_in_the_hydrogen_window': parting(zg[zg <= _zh], xe[zg <= _zh]),
            'hydrogen_window_top': _zh,
            'lands_within_0p05': bool(abs(z1 - Z_CAMB_TAU1) < 0.05)}
    except Exception as exc:                                      # noqa: BLE001
        out['combinations'][_name] = {'refused': '%s: %s' % (type(exc).__name__, exc)}

# ---------------------------------------------------------------- Ⓗ the expansion rate itself
_HZ = (1500.0, 1300.0, 1089.9237, 1000.0, 800.0, 400.0, 200.0)
out['expansion_rate'] = {
    'at': {('%.4f' % z): {'here_km_s_Mpc': float(A.Hrec(1 / (1 + z))),
                          'camb_km_s_Mpc': float(np.interp(z, CZ, _HCAMB_invMpc)) * RD.c_km,
                          'rel': float(A.Hrec(1 / (1 + z))
                                       / (np.interp(z, CZ, _HCAMB_invMpc) * RD.c_km) - 1.0)}
           for z in _HZ},
    'stencil_check_max_abs_rel_200_to_1500': float(np.max(np.abs(
        ((-1.0 / np.gradient(_CETA[::5], CZ[::5]))
         / np.interp(CZ[::5], CZ, _HCAMB_invMpc) - 1.0)[
            (CZ[::5] >= 200) & (CZ[::5] <= 1500)]))),
}

# ---------------------------------------------------------------- the ratio profile, both ways
PROFILE_Z = (3000.0, 2732.41, 2500.0, 2135.46, 2000.0, 1800.0, 1600.0, 1500.0, 1400.0, 1300.0,
             1200.0, 1100.0, 1089.92, 1000.0, 900.0, 800.0, 600.0, 400.0, 200.0, 100.0, 80.0)


def profile(zg, xg):
    out_ = {}
    for z in PROFILE_Z:
        if not (zg[-1] <= z <= zg[0]):
            continue
        here = float(np.interp(z, zg[::-1], xg[::-1]))
        camb = float(np.interp(z, CZ, CXE))
        out_['%.2f' % z] = {'here': here, 'camb': camb,
                            'rel': (here / camb - 1.0) if camb else None}
    return out_


ALL_RECFAST = dict(alpha='peq15', gauss='K', electrons=True, tm=True, mH=True, fhe=True,
                   saha_he=True, b1=True)
_zf, _xHf, _nHf, _fHef, _Tmf, _xhef = solve(**ALL_RECFAST)
_xef = xe_total_of(_zf, _xHf, _nHf, _fHef)
out['profiles'] = {'live': profile(_zg, _xe), 'all_recfast': profile(_zf, _xef)}

# ------------------------------------------------- the tau machinery's OWN convergence, first
#   ⛔ a residual of a few hundredths in z is charged to physics only after the integral that
#     measures it is shown to have converged, on the SAME history, by refining both grids.
ALL_PLUS = dict(ALL_RECFAST, hub='camb', yp='camb')
_zc, _xHc, _nHc, _fHec, _, _ = solve(**ALL_PLUS)
out['tau_convergence'] = {}
for _na, _ne in ((4000, 40000), (8000, 80000), (16000, 160000), (4000, 160000),
                 (16000, 40000)):
    out['tau_convergence']['na=%d ne=%d' % (_na, _ne)] = {
        'z_tau1': tau_unity(_zc, _xHc, _nHc, _fHec, na=_na, ne=_ne)}
out['solve_convergence'] = {}
for _n in (4000, 8000, 16000):
    zg, xH, nH0, fHe, _, _ = solve(n=_n, **ALL_PLUS)
    out['solve_convergence']['n=%d' % _n] = {'z_tau1': tau_unity(zg, xH, nH0, fHe)}

# ---------------------------------------------------------------- the floor below the solve's end
out['floor'] = {}
for _zlo in (80.0, 40.0, 20.0, 10.0):
    try:
        zg, xH, nH0, fHe, Tm, xheg = solve(z_lo=_zlo, n=int(4000 * (3000 - _zlo) / 2920), **ALL_RECFAST)
        z1 = tau_unity(zg, xH, nH0, fHe)
        out['floor']['z_lo = %.0f' % _zlo] = {
            'z_tau1': z1, 'gap_to_camb': z1 - Z_CAMB_TAU1,
            'x_e_at_the_end': float(xe_total_of(zg[-1:], xH[-1:], nH0, fHe)[0]),
            'camb_x_e_there': float(np.interp(_zlo, CZ, CXE))}
    except Exception as exc:                                      # noqa: BLE001
        out['floor']['z_lo = %.0f' % _zlo] = {'refused': '%s: %s' % (type(exc).__name__, exc)}

print('@@' + json.dumps(out, ensure_ascii=False, sort_keys=True))
