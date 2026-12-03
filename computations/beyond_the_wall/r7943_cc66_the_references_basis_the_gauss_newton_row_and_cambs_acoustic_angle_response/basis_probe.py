# -*- coding: utf-8 -*-
"""r7943+cc66 — ㉝ ①: WHAT THE REFERENCE HOLDS WHEN Σ MOVES, READ OFF THE LIVE OBJECT.

⛔ **THE SOURCE IS WHAT THE QUESTION IS ABOUT, SO A READ OF THE SOURCE CANNOT FAIL.**  Every arm
here interrogates a `CAMBparams` object that `ref555_deg._params` actually built, at two sums, and
compares numbers.  A grep for `omch2 =` would agree with the answer and establish nothing.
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

#: r7927's stamped control point, the point ㉜'s letter named
PT = dict(h0=68.545579500, om=0.314821028, wb=0.022399917, ns=0.964869470, tau=0.051942119)
S_LO, S_HI = 0.06, 0.16                 #: two sums, far enough apart that a held thing is obvious

ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


def build(sum_ev, h0, om, wb, ns, tau, passes=2):
    """the reference's own two-pass build, with the pass count exposed so ⓸ can run a third"""
    om_m = om * (h0 / 100.0) ** 2
    onu = 0.0
    seq = []
    for _ in range(passes):
        p = RD._params(sum_ev, h0, om_m, wb, ns, tau, onu)
        onu = float(p.omnuh2)
        seq.append(onu)
    return p, om_m, seq


def read(sum_ev, **kw):
    p, om_m, seq = build(sum_ev, **kw)
    r = camb.get_results(p)
    d = r.get_derived_params()
    return dict(sum=float(sum_ev), om_m_held=float(om_m), omnuh2=float(p.omnuh2),
                omch2=float(p.omch2), ombh2=float(p.ombh2), H0=float(p.H0),
                thetastar=float(d['thetastar']), rdrag=float(d['rdrag']),
                onu_passes=seq)


def main():
    print()
    print("  r7943+cc66 ㉝ ① — THE REFERENCE'S BASIS, FROM THE LIVE CAMBparams OBJECT")
    print('  ' + '=' * 102)
    lo = read(S_LO, **PT)
    hi = read(S_HI, **PT)
    for r in (lo, hi):
        print('    Sigma %.6f  omega_nu %.9f  omega_c %.9f  Om*h^2 %.9f  theta* %.9f'
              % (r['sum'], r['omnuh2'], r['omch2'], r['om_m_held'], r['thetastar']))
    print()

    d_omm = abs(hi['om_m_held'] - lo['om_m_held'])
    d_sum = (hi['omch2'] - lo['omch2']) + (hi['omnuh2'] - lo['omnuh2'])
    arm('Ⓐ⓵', d_omm < 1e-12 and abs(d_sum) < 1e-12,
        'Ⓐ⓵ HELD: Om INCLUDES the neutrinos -- omega_c is the RESIDUAL Om*h^2 - omega_b - omega_nu, '
        'so the held quantity is the TOTAL matter density and a rise in Sigma is paid for by cold '
        'dark matter exactly',
        'd(Om*h^2) %.3e, d(omega_c)+d(omega_nu) %.3e' % (d_omm, d_sum))

    d_omc = abs(hi['omch2'] - lo['omch2'])
    arm('Ⓐ⓶', d_omc > 1e-6,
        'Ⓐ⓶ HELD: omega_c FLOATS -- it is derived from (H0, Om, omega_b, Sigma), not fitted, so the '
        'five parameters beside Sigma are H0, Om, omega_b, n_s and tau',
        'omega_c moves %.9f between the two sums' % d_omc)

    d_th = abs(hi['thetastar'] - lo['thetastar'])
    arm('Ⓐ⓷', d_th > 1e-9 and abs(hi['H0'] - lo['H0']) < 1e-12,
        'Ⓐ⓷ HELD: H0 is FREE and theta_* FLOATS -- nothing in the reference fixes cosmomc_theta, so '
        'the row is in an H0 basis, not a theta_* basis',
        'H0 identical to %.3e, theta_* moves %.9f' % (abs(hi['H0'] - lo['H0']), d_th))

    p3, _, seq3 = build(S_HI, passes=3, **PT)
    d3 = abs(seq3[2] - seq3[1])
    arm('Ⓐ⓸', d3 < 1e-12,
        'Ⓐ⓸ HELD: the two-pass omega_nu solve is AT its fixed point, not merely iterated once -- a '
        'third pass does not move it',
        'pass2 -> pass3 moves omnuh2 by %.3e (passes %s)' % (d3, ['%.9f' % v for v in seq3]))

    #: ⓹ ③'s hold is a DIFFERENT basis: omega_c fixed at the base value, Om let float
    omc_base = lo['omch2']
    p_fix = RD._params(S_HI, PT['h0'], omc_base + PT['wb'] + hi['omnuh2'], PT['wb'],
                       PT['ns'], PT['tau'], hi['omnuh2'])
    d_hold = abs(float(p_fix.omch2) - hi['omch2'])
    arm('Ⓐ⓹', d_hold > 1e-5,
        "Ⓐ⓹ HELD, AND IT IS THE WARNING THE ORDER ASKED FOR: ㉝ ③'s hold (omega_b, omega_c, H0) is "
        'NOT the basis this row is in (omega_b, Om, H0). At the same Sigma the two holds give '
        'different omega_c, so the instrument row and this row are not directly comparable and a '
        'transformation is owed before any sign is called physics',
        'omega_c under the two holds differs by %.9f at Sigma = %.2f' % (d_hold, S_HI))

    out = dict(point=PT, sums=[S_LO, S_HI], at={'%.2f' % S_LO: lo, '%.2f' % S_HI: hi},
               third_pass=seq3, omch2_under_omegac_hold=float(p_fix.omch2),
               arms=[{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS])
    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d' % (len(ARMS), len(ARMS) - nf, nf))
    path = os.path.join(HERE, 'basis_probe.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
