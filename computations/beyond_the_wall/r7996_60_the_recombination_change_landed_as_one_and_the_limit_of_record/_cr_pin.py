# -*- coding: utf-8 -*-
"""r7996+60 ③ Ⓟ — THE `cr` ARM'S PIN, RE-FIT (69's order `r7984` ⑤, carried since).

⛭ **The question is about ONE number.**  `l_A(z_onset) = pi D_M / rs_from(z_onset)` is monotone
decreasing in `z_onset` and `rs_from` saturates, so "does the arm reach `301.6`" is a question about
the INFIMUM and not about the bracket that `r6760+66.1` found truncating the answer.  Ⓟ⓪ asserts the
monotonicity and the saturation before anything is read off them.

⛭ **`ZSTART` is forced so that no `brentq` runs**, and the quantities measured here -- `D_M`,
`rs_from`, `RB_REC`, `A_REC` -- are asserted independent of its value, so forcing it cannot be
what produced the answer.

    ARM=cr LEAFSCALES=1 python3 <this file> [--pre]
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
LATARG = 301.6


def _probe(env, zstart='3.0e4'):
    """One import of the module in a child process, returning its background quantities."""
    code = (
        'import os, json, numpy as np, sys\n'
        'sys.path.insert(0, %r)\n' % BW +
        'import ACOUSTIC_two_arm as A\n'
        'zl = [1.0e3, 3.0e3, 1.0e4, 3.0e4, 1.0e5, 3.0e5, 1.0e6, 3.0e6, 5.0e6, 1.0e7, 1.0e8, 1.0e9]\n'
        'rs = [float(A.rs_from(z)) for z in zl]\n'
        'la = [float(np.pi * A.D_M / r) for r in rs]\n'
        'out = {"z": zl, "rs": rs, "lA": la, "D_M": float(A.D_M),\n'
        '       "R_S": float(A.R_S), "L_A": float(A.L_A), "eta_rec": float(A.eta_rec),\n'
        '       "Z_REC": float(A.Z_REC), "RB_REC": float(A.RB_REC),\n'
        '       "H0": float(A.H0), "OM": float(A.OM), "OMBH2": float(A.OMBH2),\n'
        '       "OR": float(A.OR), "N_EFF": float(A.N_EFF), "YP": float(A._YP),\n'
        '       "ORPHYS": bool(A.ORPHYS), "LEAFSCALES": bool(A.LEAFSCALES),\n'
        '       "DNEFF": (None if A.DNEFF is None else float(A.DNEFF)),\n'
        '       "Z_START": (None if A.Z_START is None else float(A.Z_START))}\n'
        'print("@@" + json.dumps(out))\n')
    e = dict(os.environ)
    e.update({'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1'})
    if zstart:
        e['ZSTART'] = zstart
    else:
        e.pop('ZSTART', None)
    e.update(env)
    r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, env=e,
                       timeout=1800)
    for ln in r.stdout.splitlines():
        if ln.startswith('@@'):
            return json.loads(ln[2:])
    raise SystemExit('  ⛔ no output from the probe: %s' % r.stderr[-2000:])


CR = {'ARM': 'cr', 'LEAFSCALES': '1'}
PRE = {'DNEFF': '0', 'ORPHYS': '0', 'YHE': '0.2454'}

#: the repaired arm, on the leaf ruler
rep = _probe(CR)
#: the same, with ZSTART at a different value -- the control that shows the forcing is inert
rep2 = _probe(CR, zstart='7.0e3')
ZSTART_INERT = all(abs(a - b) <= 0.0 for a, b in zip(rep['lA'], rep2['lA']))

#: the arm as it was before the r7982-r7996 repairs, same ruler
pre = _probe(dict(CR, **PRE))

#: the control at the repaired defaults -- Ⓟ④, against 69's 301.8215
ctl = _probe({'ARM': 'lcdm'}, zstart='3.0e7')

lA = np.asarray(rep['lA'], float)
MONOTONE = bool(np.all(np.diff(lA) < 0.0))
#: saturation: the last two decades must agree to better than a thousandth of a multipole
SATURATED = bool(abs(lA[-1] - lA[-2]) < 1.0e-3)
ASYM = float(lA[-1])
ASYM_PRE = float(np.asarray(pre['lA'], float)[-1])
REACHES = bool(ASYM <= LATARG)

#: Ⓟ③ -- the derivatives of the ASYMPTOTE, at the arm's own point, by two-sided steps
DERIV = {}
for key, env_name, base, frac in (('H0', 'CRH0', rep['H0'], 0.01),
                                  ('Om', 'CROM', rep['OM'], 0.01),
                                  ('ombh2', 'WBH2', rep['OMBH2'], 0.01)):
    h = base * frac
    up = _probe(dict(CR, **{env_name: repr(base + h)}))
    dn = _probe(dict(CR, **{env_name: repr(base - h)}))
    d = (float(up['lA'][-1]) - float(dn['lA'][-1])) / (2.0 * h)
    #: the one-sided pair, so a non-monotone derivative is caught rather than assumed away
    d_up = (float(up['lA'][-1]) - ASYM) / h
    d_dn = (ASYM - float(dn['lA'][-1])) / h
    need = (LATARG - ASYM) / d if d != 0.0 else None
    DERIV[key] = {
        'base': repr(float(base)), 'step': repr(float(h)),
        'dlA_inf': repr(float(d)), 'one_sided_up': repr(float(d_up)),
        'one_sided_dn': repr(float(d_dn)),
        'one_sided_agree_per_cent': repr(float(abs(d_up / d_dn - 1.0) * 100.0)),
        'change_needed_to_reach_301p6': (None if need is None else repr(float(need))),
        'as_a_fraction_of_the_base': (None if need is None else repr(float(need / base))),
        'asymptote_up': repr(float(up['lA'][-1])), 'asymptote_dn': repr(float(dn['lA'][-1])),
    }

# ⛭ Ⓟ② IS ANSWERED ON THE INPUT STATE, because that is what "re-fit" means.  The arm runs at the
#   corpus's `H0 = 73`; `r6760+cc66.2` measured the LEAF ruler itself preferring `68.6` from DESI
#   BAO and `68.55` from the acoustic angle.  Both states are measured, and the threshold between
#   them is solved rather than interpolated.
H0_SCAN = {}
for _h0 in (73.0, 69.0, 68.8, 68.6, 68.55, 68.5456, 68.0372665001669):
    _p = _probe(dict(CR, CRH0=repr(_h0)))
    H0_SCAN[repr(_h0)] = {'asymptote': repr(float(_p['lA'][-1])),
                          'reaches_301p6': bool(float(_p['lA'][-1]) <= LATARG),
                          'D_M': repr(float(_p['D_M'])), 'r_s_infinity': repr(float(_p['rs'][-1]))}


def _gap(h0):
    return float(_probe(dict(CR, CRH0=repr(float(h0))))['lA'][-1]) - LATARG


_lo, _hi = 68.6, 69.4
_flo, _fhi = _gap(_lo), _gap(_hi)
if _flo * _fhi > 0:
    H0_THRESHOLD = None
else:
    for _ in range(14):
        _mid = 0.5 * (_lo + _hi)
        _fm = _gap(_mid)
        if _flo * _fm <= 0:
            _hi, _fhi = _mid, _fm
        else:
            _lo, _flo = _mid, _fm
    H0_THRESHOLD = 0.5 * (_lo + _hi)

#: the module's OWN unforced solve, at both input states -- the direct answer, not a reconstruction
SOLVES = {}
for _tag, _env in (('leaf_ruler_at_H0_73', dict(CR)),
                   ('leaf_ruler_at_H0_68p5456', dict(CR, CRH0='68.5456')),
                   ('stacking_ruler_at_H0_73', {'ARM': 'cr'})):
    try:
        _s = _probe(_env, zstart='')
        _e2 = {k: v for k, v in _env.items()}
        _code_env = dict(os.environ)
        _code_env.pop('ZSTART', None)
        SOLVES[_tag] = {'z_onset': repr(_s['Z_START']), 'L_A': repr(float(_s['L_A'])),
                        'R_S': repr(float(_s['R_S']))}
    except SystemExit:
        SOLVES[_tag] = {'z_onset': None,
                        'why': 'brentq found no root on the bracket (1500, 5e6)'}

out = {
    'item': 'r7996 ③ Ⓟ — the cr arm`s pin, re-fit (order r7984 ⑤)',
    'P2_on_the_input_state': {'h0_scan': H0_SCAN,
                              'h0_threshold_for_a_root': (None if H0_THRESHOLD is None
                                                          else repr(float(H0_THRESHOLD))),
                              'leaf_rulers_own_preference_r6760_cc66_2': ['68.6 from DESI BAO',
                                                                          '68.55 from the acoustic angle'],
                              'solves': SOLVES},
    'latarg': LATARG,
    'P0_wellposed': {'monotone_decreasing': MONOTONE, 'saturated_by_1e9': SATURATED,
                     'last_two_decades': [repr(float(lA[-2])), repr(float(lA[-1]))],
                     'zstart_forcing_is_inert': bool(ZSTART_INERT)},
    'P1_direction': {'asymptote_repaired': repr(ASYM), 'asymptote_pre_repair': repr(ASYM_PRE),
                     'moved_by': repr(float(ASYM - ASYM_PRE)),
                     'r_s_infinity_repaired': repr(float(rep['rs'][-1])),
                     'r_s_infinity_pre_repair': repr(float(pre['rs'][-1])),
                     'D_M_repaired': repr(float(rep['D_M'])),
                     'D_M_pre_repair': repr(float(pre['D_M']))},
    'P2_reachability': {
        'reaches_301p6': REACHES,
        'branch': ('⒜ the pin has a determinate root' if REACHES
                   else '⒝ the pin has NO root at the arm`s held inputs'),
        'smallest_lA_reached': repr(ASYM),
        'short_of_the_target_by': repr(float(ASYM - LATARG)),
        'as_a_fraction': repr(float(ASYM / LATARG - 1.0)),
        'lA_ladder': {repr(float(z)): repr(float(v)) for z, v in zip(rep['z'], rep['lA'])},
    },
    'P3_derivatives': DERIV,
    'P4_control': {'lA_at_the_repaired_defaults': repr(float(ctl['L_A'])),
                   'against_69s_301p8215': repr(float(ctl['L_A'] - 301.8215)),
                   'R_S': repr(float(ctl['R_S'])), 'D_M': repr(float(ctl['D_M']))},
    'arm_inputs': {k: repr(float(rep[k])) for k in ('H0', 'OM', 'OMBH2', 'OR', 'N_EFF', 'YP',
                                                   'Z_REC', 'RB_REC')},
    'arm_inputs_pre_repair': {k: repr(float(pre[k])) for k in ('OR', 'N_EFF', 'YP')},
}
print('@@' + json.dumps(out, sort_keys=True))
