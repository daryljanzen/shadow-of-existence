#!/usr/bin/env python3
"""r7971 (cc66) item 2 -- THE REFERENCE'S Sigma PROFILE: ITS MINIMUM, ITS CURVATURE, AND WHAT A
QUADRATIC DOES TO IT.

Order `r7971` ㊸ ②: *the reference side of `60`'s `r7972` ③, independently*: this seat's profile
`d chi2(Sigma)` from `r7939`'s nodes, with `Sigma` at the minimum, the curvature there, and the
departure from quadratic out to `33.98` meV.  Banked for `60`.

⛭ ** NO SOLVE IS SPENT AND NONE IS NEEDED: THE PROFILE IS ALREADY BANKED ** in `r7939`'s own
`channel_test.json`, four sums x four configurations, each point a full re-profile of the five other
parameters.  This instrument READS that record and derives what the order asks for.  Which is why
`PREDICTION.md` says in terms that the node values and the minimum's location are ALREADY OBSERVED
and registers only the derived quantities -- registering a prediction about a number already read
would be a fiction.

⛔ ** THE MINIMUM IS AT THE BOUNDARY OF THE SAMPLED RANGE (`Sigma = 0`) ON ALL FOUR CONFIGURATIONS. **
So there is NO two-sided curvature at it and none is manufactured here: every curvature below is
one-sided, taken from nodes on one side only, and is labelled so in the record.  A boundary minimum
with a nonzero one-sided slope is not the shape a Gaussian limit assumes, and measuring how far it
departs from that shape is the point of the item.

THE THREE CONSTRUCTIONS, each named so a reader can tell which one a figure came from:
  `C3`  the exactly-determined quadratic `a*S + C*S^2/2` through the THREE lowest nodes
  `C4`  the same form least-squares fitted to ALL FOUR nodes
  the one-parameter fits `a*S` and `b*S^2`, to ask which single shape the profile is closer to

    python3 sigma_profile.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
OUT = os.path.join(HERE, 'sigma_profile.json')

CROSS = 2.71                        #: r7939's own bar, the 95% one-sided Delta chi2
TARGET_MEV = 33.980256063513636     #: r7939's refined crossing on the free configuration
GAUSS = 1.645                       #: the one-sided 95% point of a standard normal
CONFIGS = ('free', 'ns_held', 'wb_held', 'both_held')

_FAILS, _RAN = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def fit_quadratic(s, y):
    """`a*S + C*S^2/2` with no constant: returns (a, C). Exact on three points, LS on more."""
    A = np.column_stack([s, 0.5 * s ** 2])
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return float(coef[0]), float(coef[1])


def fit_one(s, y, power):
    """the single-parameter fit `k * S**power`; returns (k, rms residual over all nodes)"""
    x = s ** power
    k = float((x @ y) / (x @ x))
    return k, float(np.sqrt(np.mean((y - k * x) ** 2)))


def main():
    print(__doc__)
    print('=' * 104)
    CT = json.load(io.open(os.path.join(R39, 'channel_test.json'), encoding='utf-8'))
    sums = np.asarray(CT['sums'], float)
    rec = dict(revision='r7971', node='cc66', item=2, source=os.path.basename(R39),
               sums=[float(v) for v in sums], cross=CROSS, target_meV=TARGET_MEV,
               minimum_is_at_the_sampled_boundary=True, curvature_is_one_sided=True,
               camb_solves=0)

    print('\n  Ⓟ  THE BANKED PROFILE, AS r7939 LEFT IT (no solve is spent here)')
    print('  ' + '-' * 102)
    print('    %-11s %9s %9s %9s %9s %14s %9s'
          % ('config', 'S=0.00', 'S=0.03', 'S=0.05', 'S=0.10', 'crossing meV', 'min at'))
    rows = {}
    for cfg in CONFIGS:
        r = CT['rows'][cfg]
        d = np.asarray(r['delta'], float)
        rows[cfg] = dict(delta=[float(v) for v in d], crossing_meV=float(r['crossing_meV']),
                         min_at=float(r['min_at']))
        print('    %-11s %9.6f %9.6f %9.6f %9.6f %14.6f %9.3f'
              % (cfg, d[0], d[1], d[2], d[3], r['crossing_meV'], r['min_at']))

    print('\n    the three terms at the free configuration`s four nodes, for 60`s own split:')
    fr = CT['rows']['free']['points']
    for k in sorted(fr):
        p = fr[k]
        print('      S = %s   total %.6f   cmb %.6f   bao %.6f   lens %.6f'
              % (k, p['total'], p['chi2_cmb'], p['chi2_bao'], p['chi2_lens']))
    rec['free_terms'] = {k: {t: float(fr[k][t]) for t in
                             ('total', 'chi2_cmb', 'chi2_bao', 'chi2_lens')} for k in fr}

    print('\n  Ⓒ  THE CURVATURE AT A BOUNDARY MINIMUM, UNDER TWO NODE SUBSETS')
    print('  ' + '-' * 102)
    print('    %-11s %12s %12s %12s %12s %12s'
          % ('config', 'a (3 nodes)', 'C (3 nodes)', 'a (4 nodes)', 'C (4 nodes)', 'C4/C3'))
    for cfg in CONFIGS:
        d = np.asarray(rows[cfg]['delta'], float)
        a3, c3 = fit_quadratic(sums[:3], d[:3])
        a4, c4 = fit_quadratic(sums, d)
        rows[cfg].update(a_three=a3, C_three=c3, a_four=a4, C_four=c4,
                         C_ratio=c4 / c3 if c3 else None,
                         C_spread=abs(c4 - c3) / min(abs(c3), abs(c4)) if c3 and c4 else None)
        print('    %-11s %12.4f %12.4f %12.4f %12.4f %12.6f' % (cfg, a3, c3, a4, c4, c4 / c3))

    print('\n  Ⓠ  WHAT A PURE QUADRATIC CARRYING THAT CURVATURE DOES')
    print('  ' + '-' * 102)
    print('    %-11s %14s %14s %14s %14s'
          % ('config', 'quad crossing', 'measured', 'relative miss', 'quad at S=0.1'))
    for cfg in CONFIGS:
        r = rows[cfg]
        d = np.asarray(r['delta'], float)
        sq_meV = float(np.sqrt(2.0 * CROSS / r['C_three']) * 1000.0)
        q_at_tenth = float(r['a_three'] * 0.1 + 0.5 * r['C_three'] * 0.01)
        sig_meV = float(1000.0 / np.sqrt(r['C_three']))
        r.update(quadratic_crossing_meV=sq_meV,
                 quadratic_crossing_relative_miss=abs(sq_meV / r['crossing_meV'] - 1.0),
                 quadratic_at_tenth=q_at_tenth, measured_at_tenth=float(d[3]),
                 quadratic_overshoots_at_tenth=bool(q_at_tenth > d[3]),
                 one_sigma_meV=sig_meV, gaussian_95_meV=GAUSS * sig_meV,
                 gaussian_relative_miss=abs(GAUSS * sig_meV / r['crossing_meV'] - 1.0))
        print('    %-11s %14.6f %14.6f %14.6f %14.6f'
              % (cfg, sq_meV, r['crossing_meV'], r['quadratic_crossing_relative_miss'],
                 q_at_tenth))

    print('\n  Ⓛ  WHICH SINGLE SHAPE THE PROFILE IS CLOSER TO')
    print('  ' + '-' * 102)
    print('    %-11s %12s %12s %12s %12s %10s'
          % ('config', 'a linear', 'rms linear', 'b quadratic', 'rms quad', 'closer'))
    for cfg in CONFIGS:
        d = np.asarray(rows[cfg]['delta'], float)
        al, rl = fit_one(sums, d, 1)
        bq, rq = fit_one(sums, d, 2)
        rows[cfg].update(linear_k=al, linear_rms=rl, quadratic_k=bq, quadratic_rms=rq,
                         closer_to='linear' if rl < rq else 'quadratic')
        print('    %-11s %12.4f %12.6f %12.4f %12.6f %10s'
              % (cfg, al, rl, bq, rq, rows[cfg]['closer_to']))
    rec['rows'] = rows
    F = rows['free']

    # -- the registered reads -------------------------------------------------------------------
    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    g('Ⓑ⓵ THE CURVATURE AT THE MINIMUM IS NOT WELL DEFINED FOR THIS PROFILE: the three-node and '
      'four-node estimates differ by more than 20 per cent of the smaller',
      F['C_spread'] > 0.20,
      'C(3 nodes) %.4f against C(4 nodes) %.4f -- %.4f of the smaller'
      % (F['C_three'], F['C_four'], F['C_spread']))

    g('Ⓑ⓶ the profile is closer to LINEAR than to quadratic in Sigma: the one-parameter linear '
      'fit`s RMS residual is the smaller', F['closer_to'] == 'linear',
      'rms linear %.6f against rms quadratic %.6f' % (F['linear_rms'], F['quadratic_rms']))

    g('Ⓑ⓷ a quadratic carrying the curvature at the minimum MISSES the crossing badly: its own '
      '`2.71` crossing differs from `33.98` meV by more than 10 per cent relative',
      F['quadratic_crossing_relative_miss'] > 0.10,
      'the quadratic crosses at %.6f meV against the measured %.6f -- %.4f relative'
      % (F['quadratic_crossing_meV'], F['crossing_meV'],
         F['quadratic_crossing_relative_miss']))

    g('Ⓑ⓸ and the departure is SIGNED: beyond the nodes the three-node quadratic OVERSHOOTS the '
      'measured profile, predicting a larger `d chi2` at `Sigma = 0.1` eV than was measured',
      F['quadratic_overshoots_at_tenth'],
      'the quadratic gives %.6f where %.6f was measured'
      % (F['quadratic_at_tenth'], F['measured_at_tenth']))

    g('Ⓑ⓹ THE BOUND IS NOT A GAUSSIAN SIGMA: the `1.645` sigma point of the width implied by that '
      'curvature differs from `33.98` meV by more than 10 per cent relative, so quoting the '
      'crossing as a 95 per cent Gaussian limit at that curvature is not available',
      F['gaussian_relative_miss'] > 0.10,
      'one sigma %.6f meV, so 1.645 sigma %.6f against the measured %.6f -- %.4f relative'
      % (F['one_sigma_meV'], F['gaussian_95_meV'], F['crossing_meV'],
         F['gaussian_relative_miss']))

    g('Ⓑ⓺ ⌗ AND THE READING IS NOT PECULIAR TO THE FREE CONFIGURATION: all four configurations put '
      'the minimum at the sampled boundary, all four are closer to linear than to quadratic, and '
      'all four quadratics overshoot at `Sigma = 0.1` eV',
      all(rows[c]['min_at'] == 0.0 and rows[c]['closer_to'] == 'linear'
          and rows[c]['quadratic_overshoots_at_tenth'] for c in CONFIGS),
      'relative misses: ' + ', '.join('%s %.4f' % (c, rows[c]['quadratic_crossing_relative_miss'])
                                      for c in CONFIGS))

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed; 0 CAMB solve(s)' % (len(_RAN), len(_FAILS)))
    print('  written: %s' % os.path.basename(OUT))
    print('\n  VERDICT: ' + ('ALL REGISTERED READS HOLD' if not _FAILS
                             else 'DOES NOT HOLD: ' + '; '.join(l.split(':')[0] for l in _FAILS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
