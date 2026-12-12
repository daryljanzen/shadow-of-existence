# -*- coding: utf-8 -*-
"""r7986+60 — the worker for items ① and ②.  Imports the instrument ONCE and reports:

  ① the SOUND HORIZON's CEILING: `rs_from`'s lower limit in `a` is finite (`1/(1+1e8)` at the
     default), so the integral is re-closed at a ladder of ceilings from the module's OWN integrand
     and the default's deficit against `1e9` is read off that ladder.
  ② the EPOCH BY CAMB's CRITERION: the redshift where the instrument's own RECOMBINATION optical
     depth reaches one.  This instrument carries no reionisation, so there is no `1 + tau_reion`
     offset to apply; that is checked here rather than assumed.

⛔ **IT DOES NOT EDIT THE INSTRUMENT.**  Every quantity at an epoch other than the literal is
re-derived HERE from the module's own `C`, `RB_REC`, `A_REC`, `Hleaf`/`Hgeom`, `tau_of`,
`kD2inv_of`, `ag`, `eg` and `eta_0`, and each re-derivation is gated against the module's own
reported value at the literal epoch before any other number is read.

    python3 <this file>     # with the point in the environment, as the driver sets it
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

sys.path.insert(0, os.getcwd())
import ACOUSTIC_two_arm as A                                               # noqa: E402

#: cc66's ㊾: CAMB's own z_* and the same criterion measured on CAMB's history
Z_CAMB = 1089.923737170305
Z_CAMB_TAU1 = 1089.9243475779326

ag, eg = np.asarray(A.ag, float), np.asarray(A.eg, float)
_H = A.Hleaf if A.LEAFSCALES else A.Hgeom
DEFAULT_CEIL = 1e8                       # the ceiling `ACOUSTIC_two_arm.py:971` passes by default


def _cs(a):
    """the instrument's own sound speed, read off its integrand rather than retyped"""
    return A.C / np.sqrt(3.0 * (1.0 + A.RB_REC * a / A.A_REC))


def _integrand(a):
    return _cs(a) / (a ** 2 * _H(a))


def rs_between(a_up, z_ceil):
    return quad(_integrand, 1.0 / (1.0 + z_ceil), a_up, limit=250)[0]


out = {'point': {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM',
                                                'DNEFF', 'YHE', 'ZSTAR')}}
out['Z_REC'] = float(A.Z_REC)
out['A_REC'] = float(A.A_REC)
out['N_EFF'] = float(A.N_EFF)
out['YP'] = float(A._YP)
out['R_S_reported'] = float(A.R_S)
out['D_M_reported'] = float(A.D_M)
out['L_A_reported'] = float(A.L_A)
out['eta_rec_reported'] = float(A.eta_rec)
out['eta_0'] = float(A.eta_0)
out['ETA_LS'] = float(A.ETA_LS)
out['rD_reported'] = float(A._rD)
out['gi'] = int(A._gi)

# ================================================================ ① THE CEILING
#: the re-closure first: the module's own `R_S` must come back out of this integrand at the
#: module's own default ceiling, or nothing below is about the module.
out['ceiling_default_passed'] = DEFAULT_CEIL
out['rs_reclosure_rel'] = float(abs(rs_between(float(A.A_REC), DEFAULT_CEIL) - float(A.R_S))
                                / float(A.R_S))
_lad = {}
for _zc in (1e6, 1e7, 1e8, 1e9, 1e10, 1e12):
    _lad['%.0e' % _zc] = rs_between(float(A.A_REC), _zc)
out['ceiling_ladder'] = _lad
_ref = _lad['1e+09']
out['ceiling_deficit_per_cent'] = {k: 100.0 * (_ref - v) / _ref for k, v in _lad.items()}
out['ceiling_default_deficit_per_cent'] = out['ceiling_deficit_per_cent']['1e+08']
out['ceiling_deficit_ratio_1e7_over_1e8'] = (
    out['ceiling_deficit_per_cent']['1e+07'] / out['ceiling_deficit_per_cent']['1e+08'])
#: the integrand's limit as a -> 0: constant if H ~ a^-2 there, which is what makes the deficit ~ a_lo
_tiny = np.array([1e-9, 1e-10, 1e-11])
out['integrand_at_tiny_a'] = [float(_integrand(x)) for x in _tiny]
out['integrand_tiny_a'] = [float(x) for x in _tiny]
out['integrand_tiny_spread_rel'] = float(
    (max(out['integrand_at_tiny_a']) - min(out['integrand_at_tiny_a']))
    / np.mean(out['integrand_at_tiny_a']))

# ================================================================ ② THE EPOCH, BY CAMB's CRITERION
#: Ⓔ⓵ no reionisation anywhere in the opacity: the ionisation history is a Peebles solve on a
#: bounded z range and below it the fraction is HELD at its freeze-out value, with no late source.
import RD_diffusion_direct as _RD                                          # noqa: E402
_src = open(_RD.__file__, 'r', encoding='utf-8').read()
_inst = open(A.__file__, 'r', encoding='utf-8').read()
out['reion_mentions'] = {'instrument': _inst.lower().count('reion'),
                         'ionisation_module': _src.lower().count('reion')}
out['xe_grid_z'] = [float(A._zg[0]), float(A._zg[-1])]
out['xe_frozen_below'] = float(A._xeg[-1])

#: Ⓔ⓶ monotonicity of tau in eta, on the module's own grid
_eg40 = np.asarray(A._egrid, float)
_tauv = np.asarray(A.tau_of(_eg40), float)
_d = np.diff(_tauv)
out['tau_strictly_decreasing_in_eta'] = bool(np.all(_d < 0.0))
out['tau_sign_changes'] = int(np.sum(np.sign(_d[1:]) != np.sign(_d[:-1])))
out['tau_today'] = float(_tauv[-1])
out['tau_at_grid_top'] = float(_tauv[0])
out['tau_unity_crossings_on_grid'] = int(np.sum((_tauv[:-1] - 1.0) * (_tauv[1:] - 1.0) < 0.0))

#: Ⓔ⓷ the crossing itself
_eta_tau1 = brentq(lambda e: float(A.tau_of(e)) - 1.0, float(_eg40[0]), float(_eg40[-1]),
                   xtol=1e-12, rtol=1e-14)
_a_tau1 = float(np.interp(_eta_tau1, eg, ag))
out['eta_tau1'] = float(_eta_tau1)
out['a_tau1'] = _a_tau1
out['z_tau1'] = 1.0 / _a_tau1 - 1.0
out['tau_at_crossing'] = float(A.tau_of(_eta_tau1))
out['tau_at_literal_epoch'] = float(A.tau_of(float(A.eta_rec)))
out['tau_at_visibility_peak'] = float(A.tau_of(float(A.ETA_LS)))
out['z_visibility_peak'] = 1.0 / float(np.interp(float(A.ETA_LS), eg, ag)) - 1.0

#: the three (four) epochs, each with r_s, D_M, theta_*, r_D, k_D, theta_D re-derived here
def _at_epoch(a_ep):
    _eta = float(np.interp(a_ep, ag, eg))
    _rs = rs_between(a_ep, DEFAULT_CEIL)
    _dm = float(A.eta_0) - _eta
    _rd = float(np.sqrt(float(A.kD2inv_of(_eta))))
    return {'z': 1.0 / a_ep - 1.0, 'a': a_ep, 'eta': _eta, 'r_s': _rs, 'D_M': _dm,
            'theta_star': _rs / _dm, 'l_A': float(np.pi) * _dm / _rs,
            'r_D': _rd, 'k_D': 1.0 / _rd, 'theta_D': _rd / _dm}

out['epochs'] = {
    'literal': _at_epoch(float(A.A_REC)),
    'tau_one': _at_epoch(_a_tau1),
    'visibility_peak': _at_epoch(float(np.interp(float(A.ETA_LS), eg, ag))),
    'camb': _at_epoch(1.0 / (1.0 + Z_CAMB)),
}
#: the gates: the module's own reported values must come back out of `_at_epoch` at the literal
_L = out['epochs']['literal']
out['gate_rs'] = float(abs(_L['r_s'] - float(A.R_S)) / float(A.R_S))
out['gate_DM'] = float(abs(_L['D_M'] - float(A.D_M)) / float(A.D_M))
out['gate_lA'] = float(abs(_L['l_A'] - float(A.L_A)) / float(A.L_A))
out['gate_rD_at_peak'] = float(abs(out['epochs']['visibility_peak']['r_D'] - float(A._rD))
                               / float(A._rD))

#: the moves, in per cent, of each epoch against the literal
def _moves(name):
    e, b = out['epochs'][name], _L
    return {k: 100.0 * (e[k] - b[k]) / b[k]
            for k in ('r_s', 'D_M', 'theta_star', 'l_A', 'r_D', 'k_D', 'theta_D')}
out['moves_per_cent'] = {n: _moves(n) for n in ('tau_one', 'visibility_peak', 'camb')}

#: against cc66's bank
out['vs_cc66'] = {
    'z_tau1_minus_camb_tau1': out['z_tau1'] - Z_CAMB_TAU1,
    'z_tau1_minus_camb_zstar': out['z_tau1'] - Z_CAMB,
    'z_literal_minus_camb_zstar': float(A.Z_REC) - Z_CAMB,
    'z_peak_minus_camb_zstar': out['z_visibility_peak'] - Z_CAMB,
}

# ================================================================ Ⓔ⓻ᵃ WHAT r_D IS, AS AN OBJECT
#: ⛭ The ruling says "both `r_s` and `r_D` are read there".  `r_s` is a ruler at a SURFACE; `r_D` is
#:   a CUMULATIVE integral whose reported value is taken at the visibility PEAK.  Before the two are
#:   identified by the one label "the epoch", the question is how many-to-one that label is on the
#:   loci this object itself distinguishes -- so the visibility-WEIGHTED diffusion scale is formed
#:   here beside the point readings, and the locus that reproduces the reference's own `k_D` is
#:   found by inversion rather than assumed.
K_D_CAMB = 0.13995210915690492           # cc66 ㊾, CAMB's own
K_D_CC66_QUAD = 0.13930938380347174      # cc66's own quadrature of the Hu-Sugiyama form TO z_*
_gv = np.asarray(A.vis_of(_eg40), float)
_kv = np.asarray(A.kD2inv_of(_eg40), float)
_w = float(np.trapezoid(_gv, _eg40)) if hasattr(np, 'trapezoid') else float(np.trapz(_gv, _eg40))
_TZ = np.trapezoid if hasattr(np, 'trapezoid') else np.trapz
out['rD_visibility_weighted'] = float(np.sqrt(float(_TZ(_gv * _kv, _eg40)) / _w))
out['kD_visibility_weighted'] = 1.0 / out['rD_visibility_weighted']
out['rD_visibility_weighted_sqrt_first'] = float(_TZ(_gv * np.sqrt(_kv), _eg40) / _w)
out['vis_norm'] = _w
#: the locus where the instrument's own cumulative diffusion scale equals the reference's r_D
_rd_camb = 1.0 / K_D_CAMB
try:
    _eta_m = brentq(lambda e: float(np.sqrt(float(A.kD2inv_of(e)))) - _rd_camb,
                    float(_eg40[0]) + 1e-9, float(_eg40[-1]), xtol=1e-12, rtol=1e-14)
    out['eta_matching_camb_rD'] = float(_eta_m)
    out['z_matching_camb_rD'] = 1.0 / float(np.interp(_eta_m, eg, ag)) - 1.0
except ValueError as _e:
    out['eta_matching_camb_rD'] = None
    out['z_matching_camb_rD'] = None
    out['matching_bracket_error'] = str(_e)
out['kD_camb'] = K_D_CAMB
out['kD_cc66_quadrature_to_zstar'] = K_D_CC66_QUAD
out['kD_cc66_quad_vs_camb_per_cent'] = 100.0 * (K_D_CC66_QUAD / K_D_CAMB - 1.0)
out['kD_per_cent_vs_camb'] = {n: 100.0 * (e['k_D'] / K_D_CAMB - 1.0)
                              for n, e in out['epochs'].items()}
out['kD_vis_weighted_per_cent_vs_camb'] = 100.0 * (out['kD_visibility_weighted'] / K_D_CAMB - 1.0)
#: and the same comparison for r_s, against the reference's own r_*
R_STAR_CAMB = 145.1200839817595
out['r_star_camb'] = R_STAR_CAMB
out['rs_per_cent_vs_camb'] = {n: 100.0 * (e['r_s'] / R_STAR_CAMB - 1.0)
                              for n, e in out['epochs'].items()}

# ---------------------------------------------------------------- the weighted mean, and why not
#: ⚠ **UNREGISTERED DIAGNOSTIC, AND IT FAILS AS AN OBJECT.**  A visibility-weighted diffusion scale
#:   is the obvious way to ask the ruling's question without picking a point -- but `_kD2inv` is a
#:   CUMULATIVE integral of `1/(6(1+R) dkappa/deta)`, and once the opacity vanishes that integrand
#:   DIVERGES.  So the mean over the whole eta grid is dominated by a late tail where `g` is tiny and
#:   `kD2inv` is astronomical, and it is not the diffusion scale at all.  The divergence is measured
#:   here rather than described, and the weighted mean is then taken on the visibility's OWN support.
out['kD2inv_divergence'] = {
    'at_peak': float(A.kD2inv_of(float(A.ETA_LS))),
    'at_peak_plus_FWHM': float(A.kD2inv_of(float(A.ETA_LS) + float(A.ETA_LS_W))),
    'at_peak_plus_10FWHM': float(A.kD2inv_of(float(A.ETA_LS) + 10.0 * float(A.ETA_LS_W))),
    'at_eta_0': float(A.kD2inv_of(float(A.eta_0))),
}
out['ETA_LS_W'] = float(A.ETA_LS_W)
_lo = float(A.ETA_LS) - 3.0 * float(A.ETA_LS_W)
_hi = float(A.ETA_LS) + 3.0 * float(A.ETA_LS_W)
_m = (_eg40 >= _lo) & (_eg40 <= _hi)
_wS = float(_TZ(_gv[_m], _eg40[_m]))
out['rD_weighted_on_support'] = float(np.sqrt(float(_TZ(_gv[_m] * _kv[_m], _eg40[_m])) / _wS))
out['kD_weighted_on_support'] = 1.0 / out['rD_weighted_on_support']
out['kD_weighted_on_support_per_cent_vs_camb'] = 100.0 * (
    out['kD_weighted_on_support'] / K_D_CAMB - 1.0)
out['support_eta'] = [_lo, _hi]
out['support_fraction_of_visibility'] = _wS / _w

# ---------------------------------------------------------------- the two sensitivities, per unit z
#: how many per cent each quantity moves per unit redshift of the epoch, read at the literal
_dz = 0.5
_aA = 1.0 / (1.0 + float(A.Z_REC) - _dz)
_aB = 1.0 / (1.0 + float(A.Z_REC) + _dz)
_eA, _eB = _at_epoch(_aA), _at_epoch(_aB)
out['sensitivity_per_unit_z'] = {
    'r_s': 100.0 * (_eB['r_s'] - _eA['r_s']) / _L['r_s'] / (2.0 * _dz),
    'k_D': 100.0 * (_eB['k_D'] - _eA['k_D']) / _L['k_D'] / (2.0 * _dz),
    'theta_star': 100.0 * (_eB['theta_star'] - _eA['theta_star']) / _L['theta_star'] / (2.0 * _dz),
}
out['sensitivity_ratio_kD_over_rs'] = (out['sensitivity_per_unit_z']['k_D']
                                       / out['sensitivity_per_unit_z']['r_s'])

print('@@' + json.dumps(out))
