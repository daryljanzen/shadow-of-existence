# -*- coding: utf-8 -*-
"""r7943+cc66 — ㉝ ③: CAMB's dtheta_*/dSigma, AT TWO DIFFERENT HOLDS, BANKED FOR 60's r7944 ③.

The order asks for the response at fixed `(omega_b, omega_c, H0)`.  ㉝ ① established that the
reference's own likelihood holds `(omega_b, Om, H0)` instead, with `omega_c` as the RESIDUAL
`Om*h^2 - omega_b - omega_nu`.  So BOTH are given here and the difference is measured: the order's
hold is what `60` needs, and the reference's hold is what this seat's row is actually in.

⛭ **THE TWO HOLDS PULL r_s IN OPPOSITE DIRECTIONS**, which is why ③ cannot be read off ①:
  • at fixed `omega_c`, a rise in Sigma ADDS `omega_nu` on top, raising the pre-recombination
    density and SHRINKING the sound horizon;
  • at fixed `Om`, the same rise in Sigma TAKES the mass out of `omega_c`, and a neutrino that is
    still relativistic near recombination carries less density there than the cold matter it
    replaced, so the sound horizon GROWS.
⇒ The sign is not a formality, and Ⓒ⓵ is registered as a sign and nothing more.
"""
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: 60's r7941 note, BEFORE numpy

import glob                                                                  # noqa: E402
import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0])

import camb                                                                  # noqa: E402
import ref555_deg as RD                                                      # noqa: E402

#: r7927's stamped control point -- the point 60's r7944 ③ wants it banked at
PT = dict(h0=68.545579500, om=0.314821028, wb=0.022399917, ns=0.964869470, tau=0.051942119)
S0 = 0.06
H_FULL = 0.010                                              #: r7903's Sigma step, r7941's STEP[0]

_SOLVES = [0]
ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


def _solve(sum_ev, om_m, onu_seed=None):
    """one CAMB solve with the TOTAL matter density given directly, so either hold can be posed"""
    onu = 0.0 if onu_seed is None else float(onu_seed)
    for _ in range(2):
        p = RD._params(sum_ev, PT['h0'], om_m, PT['wb'], PT['ns'], PT['tau'], onu)
        onu = float(p.omnuh2)
    r = camb.get_results(p)
    d = r.get_derived_params()
    _SOLVES[0] += 1
    return dict(thetastar=float(d['thetastar']), rdrag=float(d['rdrag']),
                omnuh2=float(p.omnuh2), omch2=float(p.omch2), om_m=float(om_m))


def omnu_of(sum_ev):
    """omega_nu CAMB builds at this sum -- needed to pose the omega_c hold, which must ADD it on"""
    onu = 0.0
    for _ in range(2):
        p = RD._params(sum_ev, PT['h0'], PT['om'] * (PT['h0'] / 100.0) ** 2,
                       PT['wb'], PT['ns'], PT['tau'], onu)
        onu = float(p.omnuh2)
    return onu


OMC0 = None                                                 #: omega_c at the base point, set below


def at_hold(sum_ev, hold):
    """`omegac`: omega_b, omega_c, H0 held -- Om*h^2 = omega_c + omega_b + omega_nu(Sigma) RISES.
       `Om`:     omega_b, Om,      H0 held -- Om*h^2 fixed, omega_c falls by d(omega_nu)."""
    if hold == 'Om':
        return _solve(sum_ev, PT['om'] * (PT['h0'] / 100.0) ** 2)
    onu = omnu_of(sum_ev)
    return _solve(sum_ev, OMC0 + PT['wb'] + onu, onu_seed=onu)


def deriv(hold, h):
    hi, lo = at_hold(S0 + h, hold), at_hold(S0 - h, hold)
    return ((hi['thetastar'] - lo['thetastar']) / (2.0 * h), hi, lo)


def main():
    global OMC0
    print()
    print("  r7943+cc66 ㉝ ③ — CAMB's dtheta_*/dSigma AT TWO HOLDS")
    print('  ' + '=' * 102)
    print('  at: H0 %.9f  Om %.9f  omega_b %.9f  n_s %.9f  tau %.9f'
          % (PT['h0'], PT['om'], PT['wb'], PT['ns'], PT['tau']))

    base = _solve(S0, PT['om'] * (PT['h0'] / 100.0) ** 2)
    OMC0 = base['omch2']
    print('  base Sigma %.3f: theta_* %.9f  r_drag %.9f  omega_c %.9f  omega_nu %.9f'
          % (S0, base['thetastar'], base['rdrag'], base['omch2'], base['omnuh2']))
    print()

    out = {'base': base, 'step_full': H_FULL, 'point': PT, 'sum': S0, 'holds': {}}
    for hold, label in (('omegac', 'omega_b, omega_c, H0 held  (the ORDER\'s hold)'),
                        ('Om', 'omega_b, Om, H0 held      (the REFERENCE\'s own hold)')):
        d_full, hi1, lo1 = deriv(hold, H_FULL)
        d_half, hi2, lo2 = deriv(hold, H_FULL / 2.0)
        pct = abs(d_half - d_full) / abs(d_full) * 100.0 if d_full else float('inf')
        out['holds'][hold] = dict(label=label, d_full=float(d_full), d_half=float(d_half),
                                  move_pct=float(pct),
                                  at_plus=hi1, at_minus=lo1,
                                  at_plus_half=hi2, at_minus_half=lo2,
                                  om_m_plus=hi1['om_m'], om_m_minus=lo1['om_m'])
        print('  %s' % label)
        print('    dtheta_*/dSigma  full step %+.9f   half step %+.9f   move %.6f %%'
              % (d_full, d_half, pct))
        print('    r_drag %.6f -> %.6f    omega_c %.9f -> %.9f    (%d solve(s) so far)'
              % (lo1['rdrag'], hi1['rdrag'], lo1['omch2'], hi1['omch2'], _SOLVES[0]))
    print()

    oc = out['holds']['omegac']
    om = out['holds']['Om']
    print('  Ⓒ  ㉝ ③\'s REGISTERED BAND')
    print('  ' + '-' * 102)

    arm('Ⓒ⓵', oc['d_full'] < 0.0,
        'Ⓒ⓵ %s: dtheta_*/dSigma at fixed (omega_b, omega_c, H0) is NEGATIVE, as registered -- '
        'adding omega_nu on top of a held omega_c raises the pre-recombination density, and the '
        'sound horizon shrinks faster than the angular distance does'
        % ('HELD' if oc['d_full'] < 0.0 else
           "REFUTED, AND Ⓒ⓸ SAYS WHY: it is POSITIVE. The two shrinkages do compete, as the "
           "registration said, but the sound horizon barely moves at all under this hold, so the "
           "ANGULAR DISTANCE decides the sign on its own"),
        'dtheta_*/dSigma %+.9f per eV, r_drag %.6f -> %.6f'
        % (oc['d_full'], oc['at_minus']['rdrag'], oc['at_plus']['rdrag']))

    #: UNREGISTERED: theta_* = r_s / D_A, so the response SPLITS, and a refuted sign is worth
    #: more as a decomposition than as a wrong guess.
    for _h, _d in (('omegac', oc), ('Om', om)):
        dln_rs = ((_d['at_plus']['rdrag'] - _d['at_minus']['rdrag'])
                  / (2.0 * H_FULL) / out['base']['rdrag'])
        dln_th = _d['d_full'] / out['base']['thetastar']
        _d['dln_rs_dSigma'] = float(dln_rs)
        _d['dln_theta_dSigma'] = float(dln_th)
        _d['dln_DA_dSigma'] = float(dln_rs - dln_th)
        _d['rs_share_pct'] = float(abs(dln_rs) / (abs(dln_rs) + abs(dln_rs - dln_th)) * 100.0)
    arm('Ⓒ⓸', oc['rs_share_pct'] < 10.0,
        'Ⓒ⓸ UNREGISTERED, and it is the content of Ⓒ⓵\'s refutation: theta_* = r_s / D_A, so the '
        'response splits, and under the ORDER\'s hold the sound horizon carries almost none of it '
        '-- the angular diameter distance carries the rest and sets the sign',
        'order hold: r_s share %.4f %% (dln r_s/dSigma %+.6e, dln D_A/dSigma %+.6e); '
        'reference hold: r_s share %.4f %%'
        % (oc['rs_share_pct'], oc['dln_rs_dSigma'], oc['dln_DA_dSigma'], om['rs_share_pct']))

    arm('Ⓒ⓶', oc['move_pct'] < 2.0,
        'Ⓒ⓶ %s: halving the Sigma step moves dtheta_*/dSigma by less than the registered 2 per '
        'cent, so the response is read off a converged difference and not off truncation'
        % ('HELD' if oc['move_pct'] < 2.0 else 'REFUTED'),
        'moves %.6f %% on halving (%+.9f -> %+.9f)'
        % (oc['move_pct'], oc['d_full'], oc['d_half']))

    rel = abs(abs(om['d_full']) - abs(oc['d_full'])) / abs(oc['d_full']) * 100.0
    same_sign = np.sign(om['d_full']) == np.sign(oc['d_full'])
    arm('Ⓒ⓷', rel > 5.0,
        'Ⓒ⓷ %s: the SAME response under the reference\'s own hold differs in magnitude by more than '
        'the registered 5 per cent, so ① Ⓐ⓹\'s warning is quantitative -- the order\'s hold and the '
        'basis this seat\'s row is in are different objects, and they %s in sign'
        % ('HELD' if rel > 5.0 else 'REFUTED',
           'AGREE' if same_sign else 'DISAGREE'),
        'order hold %+.9f vs reference hold %+.9f -- %.4f %% apart in magnitude, signs %s'
        % (oc['d_full'], om['d_full'], rel, 'agree' if same_sign else 'DISAGREE'))

    out['arms'] = [{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS]
    out['solves'] = _SOLVES[0]
    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d' % (len(ARMS), len(ARMS) - nf, nf))
    for a in ARMS:
        if not a['ok']:
            print('  FAILED: %s' % a['text'])
    path = os.path.join(HERE, 'theta_star_response.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
