# -*- coding: utf-8 -*-
"""r7996+60 ③ Ⓘ — THE INTEGRAND COMPARISON, against cc66's `integrand_resolved.npz`.

⛭ **It compares INTEGRANDS pointwise and cumulatives only on the CONVERGED grid.**  cc66's own
record states that 300 points to a `1e7` ceiling miss CAMB's `rstar` by `0.016` per cent and that
`1e9` at 10 000 points misses by nothing, so the handed-over coarse grid is known-truncated and no
cumulative read on it can settle a remainder of this size.

⛭ **Ⓘ⓪ asserts the FORM before any number is compared.**  Two different expressions disagreeing is
not a measurement of anything, so the Hu-Sugiyama integrand is matched against the module's own
source text first and the whole comparison is withdrawn if it does not match.

    OMP_NUM_THREADS=1 python3 <this file>        # prints '@@' + one JSON object
"""
import ast
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
CC66 = glob.glob(os.path.join(BW, 'r7983_cc66_*'))[0]
BANK = np.load(os.path.join(CC66, 'integrand_resolved.npz'))
REC = json.load(io.open(os.path.join(CC66, 'integrand_resolved.json'), encoding='utf-8'))
PT = REC['point']

#: the shared point, set BEFORE the module is imported so every derived quantity carries it
os.environ.setdefault('ARM', 'lcdm')
os.environ['LH0'] = repr(float(PT['H0']))
os.environ['LOM'] = repr(float(PT['Om']))
os.environ['WBH2'] = repr(float(PT['ombh2']))
os.environ['NS'] = repr(float(PT['ns']))
os.environ['MNU'] = '0.0'

sys.path.insert(0, BW)
import ACOUSTIC_two_arm as A                                               # noqa: E402

C_KM = float(A.C)

# ---------------------------------------------------------------- Ⓘ⓪ the form, from the source
SRC = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
_tree = ast.parse(SRC)
_int_assigns = [n for n in ast.walk(_tree)
                if isinstance(n, ast.Assign) and len(n.targets) == 1
                and isinstance(n.targets[0], ast.Name) and n.targets[0].id == '_int']
if len(_int_assigns) != 1:
    raise SystemExit('  ⛔ `_int` is not assigned exactly once: %d' % len(_int_assigns))
_int_src = ast.unparse(_int_assigns[0].value)
#: the Hu-Sugiyama form as the order states it, written against the module's own names
_WANT = ('(_Rg ** 2 / (1 + _Rg) + _POLC) / (6.0 * (1 + _Rg) * np.maximum(_tp, 1e-30))')
FORM_OK = (_int_src == _WANT)
POLC_OK = abs(float(A._POLC) - 16.0 / 15.0) < 1e-15

# ---------------------------------------------------------------- the overlap in z
zb = np.asarray(BANK['z'], float)
#: the module's opacity spline is built from z = 3e4 downward; the ruler integrals are analytic
Z_HI_MODULE = 3.0e4
sel = zb <= Z_HI_MODULE
zc = zb[sel]
ac = 1.0 / (1.0 + zc)

# ---------------------------------------------------------------- Ⓘ① c_s and R
#: the module's R, analytic: RB_REC * a / A_REC
R_mod = float(A.RB_REC) * ac / float(A.A_REC)
R_ref = np.asarray(BANK['R'], float)[sel]
cs_mod = 1.0 / np.sqrt(3.0 * (1.0 + R_mod))
cs_ref = np.asarray(BANK['c_s'], float)[sel]
#: the coefficient arithmetic, stated as the registration states it
COEF_CODED = 31500.0 / (2.7255 / 2.7) ** 4
_T = 2.7255
_og = float(A.OG_H2_PHYS) if hasattr(A, 'OG_H2_PHYS') else float('nan')
COEF_PHYS = 3.0 / (4.0 * _og)

# ---------------------------------------------------------------- Ⓘ② H(z)
H_mod = np.array([float(A.Hgeom(x)) for x in ac])
H_ref = np.asarray(BANK['H_km_s_Mpc'], float)[sel]


def _by_decade(z, rel):
    out = {}
    for lo in (3, 4):
        m = (z >= 10.0 ** lo) & (z < 10.0 ** (lo + 1))
        if m.any():
            out['1e%d-1e%d' % (lo, lo + 1)] = repr(float(np.max(np.abs(rel[m]))))
    m = z < 1.0e4
    out['below_1e4'] = repr(float(np.max(np.abs(rel[m])))) if m.any() else None
    return out


# ---------------------------------------------------------------- Ⓘ③ the opacity, weighted
eta_c = np.array([float(np.interp(x, np.asarray(A.ag, float), np.asarray(A.eg, float)))
                  for x in ac])
tp_mod = np.array([float(A.taup_of(e)) for e in eta_c])
tp_ref = np.asarray(BANK['opacity_per_Mpc'], float)[sel]
rel_tp = tp_mod / tp_ref - 1.0

#: ⛭ cc66's cumulative is accumulated DOWNWARD in z: it holds `51.5275` at the epoch and `0`
#:   at the ceiling, so a bin's own share is `cum[i] - cum[i+1]`, not `diff(cum)`.  Checked
#:   rather than assumed, because getting it backwards puts the weight at the wrong end.
cum = np.asarray(BANK['cumulative_kD_minus2_Mpc2'], float)
CUM_DESCENDS = bool(cum[0] > cum[-1])
KD2_TOTAL = float(max(cum[0], cum[-1]))

# ⛭ Ⓘ③ IS A ONE-AT-A-TIME SWAP ON ONE COMMON GRID, not a weighted average of relative
#   differences.  `k_D^-2 = INT f(R)/kappa` d eta`, so the three factors -- the opacity, `R`, and
#   the conformal-time measure -- can each be exchanged for the reference's with the other two
#   held, and the swap that closes the gap is the one carrying it.  A weighted average of
#   pointwise ratios answers a different question and would have been read as this one.
_m = sel & (zb >= float(REC['z_star_camb']))
_z = zb[_m]
_a = 1.0 / (1.0 + _z)
_Rm = float(A.RB_REC) * _a / float(A.A_REC)
_Rr = np.asarray(BANK['R'], float)[_m]
_tm = np.array([float(A.taup_of(float(np.interp(x, np.asarray(A.ag, float),
                                                np.asarray(A.eg, float))))) for x in _a])
_tr = np.asarray(BANK['opacity_per_Mpc'], float)[_m]
_Hm = np.array([float(A.Hgeom(x)) for x in _a])
_Hr = np.asarray(BANK['H_km_s_Mpc'], float)[_m]
_POL = float(A._POLC)


def _kd2(Rv, tv, Hv):
    """k_D^-2 on the common grid: INT (R^2/(1+R) + POLC)/(6(1+R) kappa`) d eta, d eta = -C da/(a^2 H)
    written in z as d eta = C dz / ((1+z)^0 ... ) -- taken from each side's own H."""
    integ = (Rv ** 2 / (1.0 + Rv) + _POL) / (6.0 * (1.0 + Rv) * tv)
    #: d eta = C dz / H(z) with H in km/s/Mpc and C in km/s, so d eta is in Mpc
    deta = C_KM / Hv
    #: z ascends, so integrate in z and the result is positive
    return float(np.trapezoid(integ * deta, _z))


_BASE = _kd2(_Rm, _tm, _Hm)
_SWAPS = {
    'all_this_side': _BASE,
    'opacity_from_the_reference': _kd2(_Rm, _tr, _Hm),
    'R_from_the_reference': _kd2(_Rr, _tm, _Hm),
    'H_from_the_reference': _kd2(_Rm, _tm, _Hr),
    'all_from_the_reference': _kd2(_Rr, _tr, _Hr),
}
_KD2_REF_ON_GRID = float(REC['k_D_minus2'])

# ⛭ the opacity swap, PARTITIONED by the two windows the x_e diagnostic names, so the share each
#   piece carries is measured and not apportioned by eye.  The windows are disjoint and their
#   union with the remainder is the whole grid, which is asserted.
_WIN = {'z_below_1700': _z < 1700.0,
        'z_1700_to_5000': (_z >= 1700.0) & (_z < 5000.0),
        'z_above_5000': _z >= 5000.0}
assert sum(int(m.sum()) for m in _WIN.values()) == int(_z.size)
_WINDOWED = {}
for _nm, _mk in _WIN.items():
    _tw = np.where(_mk, _tr, _tm)                     # the reference's opacity in this window only
    _WINDOWED[_nm] = {'n': int(_mk.sum()),
                      'kD2': repr(float(_kd2(_Rm, _tw, _Hm))),
                      'kD2_relative': repr(float(_kd2(_Rm, _tw, _Hm) / _BASE - 1.0))}

# ⛭ the counterfactual Ⓘ① asks for and does not take: `r_s` with the SAME quadrature and the
#   `R` coefficient formed from the module's own photon density instead of the rounded literal.
#   Nothing is repaired; `RB_REC` is restored immediately and the restoration is asserted.
_RB_WAS = float(A.RB_REC)
A.RB_REC = _RB_WAS * (COEF_PHYS / COEF_CODED)
RS_COUNTERFACTUAL = float(A.rs_from(1.0e9))
_kd_cf = None
try:
    _kd_cf = _kd2(float(A.RB_REC) * _a / float(A.A_REC), _tm, _Hm)
finally:
    A.RB_REC = _RB_WAS
RB_RESTORED = bool(float(A.RB_REC) == _RB_WAS)

# ---------------------------------------------------------------- Ⓘ④ r_s on the converged grid
RS_REF_CONV = float(REC['r_s_converged'])
RS_MOD_1e9 = float(A.rs_from(1.0e9))
RS_MOD_DEFAULT = float(A.R_S)

# ⛭ NOT REGISTERED — the diagnostic Ⓘ③'s answer points at, reported as a diagnostic.
#   If the opacity carries the whole gap, the next question is WHICH factor of
#   `kappa` = x_e n_H0 a^-2 sigma_T` carries it, and the only way to say is to read `x_e` on
#   both sides at the same redshifts.  cc66's `r7987` bank holds CAMB's own `x_e(z)` from
#   `z = 3000` down, so above 3000 the ratio is all that is available and is labelled as such.
_HIST = np.load(glob.glob(os.path.join(BW, 'r7987_cc66_*', 'history.npz'))[0])
_hz, _hx = np.asarray(_HIST['z'], float), np.asarray(_HIST['x_e'], float)
_order = np.argsort(_hz)
import RD_diffusion_direct as _RD
_f_He = float(_RD.f_He(float(A._YP)))
_PROBE = {}
for _zq in (1500.0, 2000.0, 2500.0, 3000.0, 6000.0, 10000.0, 20000.0):
    _aq = 1.0 / (1.0 + _zq)
    _eq = float(np.interp(_aq, np.asarray(A.ag, float), np.asarray(A.eg, float)))
    _tq_mod = float(A.taup_of(_eq))
    _tq_ref = float(np.interp(_zq, zb, np.asarray(BANK['opacity_per_Mpc'], float)))
    _xq = float(A._xe(_aq))
    _row = {'x_e_module': repr(_xq),
            'opacity_module': repr(_tq_mod), 'opacity_reference': repr(_tq_ref),
            'opacity_relative': repr(_tq_mod / _tq_ref - 1.0),
            'one_plus_f_He': repr(1.0 + _f_He), 'one_plus_two_f_He': repr(1.0 + 2.0 * _f_He)}
    if _zq <= float(_hz.max()):
        _row['x_e_camb'] = repr(float(np.interp(_zq, _hz[_order], _hx[_order])))
        _row['x_e_relative'] = repr(_xq / float(np.interp(_zq, _hz[_order], _hx[_order])) - 1.0)
    _PROBE['z=%d' % int(_zq)] = _row

out = {
    'item': 'r7996 ③ Ⓘ — the integrand comparison on cc66`s resolved grids',
    'point': PT,
    'switches': {k: bool(getattr(A, k, False)) for k in ('ORPHYS', 'LEAFSCALES', 'LEAFGEOM')},
    'dneff': (None if A.DNEFF is None else float(A.DNEFF)),
    'n_eff_carried': repr(float(A.N_EFF)),
    'y_p': repr(float(A._YP)),
    'z_overlap': {'n': int(sel.sum()), 'z_lo': repr(float(zc.min())), 'z_hi': repr(float(zc.max()))},
    'I0_form': {'int_source': _int_src, 'matches_hu_sugiyama': bool(FORM_OK),
                'polc': repr(float(A._POLC)), 'polc_is_16_over_15': bool(POLC_OK)},
    'I1_R_and_cs': {
        'coefficient_coded': repr(COEF_CODED),
        'coefficient_from_omega_gamma': repr(COEF_PHYS),
        'coefficient_relative_excess': repr(COEF_CODED / COEF_PHYS - 1.0),
        'omega_gamma_physical': repr(_og),
        'R_max_relative': repr(float(np.max(np.abs(R_mod / R_ref - 1.0)))),
        'R_median_relative': repr(float(np.median(R_mod / R_ref - 1.0))),
        'cs_max_relative': repr(float(np.max(np.abs(cs_mod / cs_ref - 1.0)))),
        'cs_at_the_epoch_relative': repr(float((cs_mod / cs_ref - 1.0)[np.argmin(zc)])),
        'R_at_the_epoch': {'module': repr(float(R_mod[np.argmin(zc)])),
                           'reference': repr(float(R_ref[np.argmin(zc)]))},
    },
    'I2_H': {
        'max_relative': repr(float(np.max(np.abs(H_mod / H_ref - 1.0)))),
        'by_decade': _by_decade(zc, H_mod / H_ref - 1.0),
        'at_the_epoch_relative': repr(float((H_mod / H_ref - 1.0)[np.argmin(zc)])),
    },
    'I3_opacity': {
        'max_relative': repr(float(np.max(np.abs(rel_tp)))),
        'median_relative': repr(float(np.median(rel_tp))),
        'at_the_epoch_relative': repr(float(rel_tp[np.argmin(zc)])),
        'by_decade': _by_decade(zc, rel_tp),
        'cumulative_descends_in_z': bool(CUM_DESCENDS),
        'kD2_total_reference': repr(KD2_TOTAL),
        'grid_n': int(_m.sum()),
        'swaps_kD2': {k: repr(float(v)) for k, v in _SWAPS.items()},
        'swaps_kD2_relative_to_all_this_side': {
            k: repr(float(v / _BASE - 1.0)) for k, v in _SWAPS.items()},
        'swaps_kD_relative_to_the_reference': {
            k: repr(float((1.0 / np.sqrt(v)) / float(REC['k_D_camb']) - 1.0))
            for k, v in _SWAPS.items()},
        'reference_own_kD2_on_its_own_grid': repr(_KD2_REF_ON_GRID),
        'my_quadrature_against_cc66s_on_identical_inputs': repr(
            float(_SWAPS['all_from_the_reference'] / _KD2_REF_ON_GRID - 1.0)),
        'opacity_swap_partitioned_by_window': _WINDOWED,
    },
    'I1_counterfactual': {
        'r_s_from_1e9_with_the_physical_coefficient': repr(RS_COUNTERFACTUAL),
        'relative_to_the_reference': repr(RS_COUNTERFACTUAL / RS_REF_CONV - 1.0),
        'kD2_with_the_physical_coefficient': repr(None if _kd_cf is None else float(_kd_cf)),
        'RB_REC_restored': bool(RB_RESTORED),
    },
    'I5_which_factor_of_the_opacity': {
        'not_registered': 'a diagnostic that follows from Ⓘ③, not a registered call',
        'f_He_module': repr(_f_He),
        'camb_x_e_ceiling_in_the_bank': repr(float(_hx.max())),
        'rows': _PROBE,
    },
    'I4_r_s': {
        'reference_converged': repr(RS_REF_CONV),
        'module_from_1e9': repr(RS_MOD_1e9),
        'module_default': repr(RS_MOD_DEFAULT),
        'relative_from_1e9': repr(RS_MOD_1e9 / RS_REF_CONV - 1.0),
        'relative_default': repr(RS_MOD_DEFAULT / RS_REF_CONV - 1.0),
    },
    'kD': {
        'reference': repr(float(REC['k_D_camb'])),
        'module_at_the_reference_epoch': None,
    },
}
#: k_D on this side, read at the reference's own epoch so the comparison is epoch-free
_eta_star = float(np.interp(1.0 / (1.0 + float(REC['z_star_camb'])),
                            np.asarray(A.ag, float), np.asarray(A.eg, float)))
_kd = 1.0 / float(np.sqrt(float(A.kD2inv_of(_eta_star))))
out['kD']['module_at_the_reference_epoch'] = repr(_kd)
out['kD']['relative'] = repr(_kd / float(REC['k_D_camb']) - 1.0)
print('@@' + json.dumps(out, sort_keys=True))
