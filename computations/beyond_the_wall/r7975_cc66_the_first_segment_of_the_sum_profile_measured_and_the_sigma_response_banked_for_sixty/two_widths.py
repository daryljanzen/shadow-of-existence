#!/usr/bin/env python3
"""r7975 (cc66) item 4 -- THE Sigma WIDTH ON THE 613-BIN CROSSING SCORER, AND ON THE 555-BIN ONE.

Order `r7975` ㊺ ④: *the Sigma width on the 613-bin crossing scorer, with the 555-bin width beside
it* -- `69`'s answer to this seat's own question, on the ground that the `33.98` limit of record is
read on the `613`-bin scorer.

** THE TWO NUMBERS ARE NOT THE SAME KIND OF OBJECT AND THIS FILE SAYS SO IN ITS OWN OUTPUT. **
  the `613`-bin width  from this seat's OWN PROFILE: every node re-minimised on that scorer
  the `555`-bin width  the `613`-bin profile's own minima RE-SCORED through `ref555_deg` -- a
                       RE-SCORE, not a profile, because the `555`-bin optimum need not sit where the
                       `613`-bin optimum does.  Printed with that word attached every time.

THE WIDTH, defined once for both: the one-sided curvature `C` of a quadratic `a*S + C*S^2/2` fitted
through the three lowest nodes of that scorer's own `d chi2(Sigma)`, and `sigma = 1/sqrt(C)`.  The
minimum is at the sampled boundary on this profile (`r7971`), so there is no two-sided curvature and
none is manufactured.

    python3 two_widths.py
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'two_widths.json')
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0])
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0])
import ref555_deg as REF                                                       # noqa: E402

KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']
CROSS = 2.71
GAUSS = 1.645
TARGET_MEV = 33.980256063513636
_RAN, _FAILS, _SOLVES = [], [], [0]


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def fit_one_sided(s, y):
    """`a*S + C*S^2/2` with no constant; exact on three points"""
    A = np.column_stack([s, 0.5 * s ** 2])
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return float(coef[0]), float(coef[1])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    CT = json.load(io.open(os.path.join(R39, 'channel_test.json'), encoding='utf-8'))
    pts = dict(CT['rows']['free']['points'])
    for p in sorted(glob.glob(os.path.join(HERE, 'nodes', 'free_*.json'))):
        d = json.load(io.open(p, encoding='utf-8'))
        pts['%.3f' % d['sum']] = d
    keys = sorted(pts, key=float)
    sums = np.array([float(k) for k in keys])
    print('\n  the nodes on this seat`s profile: %s' % ', '.join(keys))

    tot613 = np.array([float(pts[k]['total']) for k in keys])
    d613 = tot613 - tot613.min()
    print('\n  Ⓐ  THE 613-BIN SCORER -- this seat`s own profile, every node re-minimised on it')
    print('  ' + '-' * 102)
    for k, v in zip(keys, d613):
        print('    Sigma %-7s d chi2 %12.6f' % (k, v))

    print('\n  Ⓑ  THE 555-BIN SCORER -- a RE-SCORE of those same minima, NOT a profile')
    print('  ' + '-' * 102)
    t555 = []
    for k in keys:
        v = [float(pts[k][x]) for x in KEYS5]
        tot, _ = REF.score555(float(k), *v)
        _SOLVES[0] += 1
        t555.append(float(tot))
        print('    Sigma %-7s total %14.6f   (re-scored, not re-profiled)' % (k, tot))
    t555 = np.array(t555)
    d555 = t555 - t555.min()

    rec = dict(revision='r7975', node='cc66', item=4, nodes=keys,
               delta_613=[float(v) for v in d613], delta_555=[float(v) for v in d555],
               total_555=[float(v) for v in t555],
               the_555_is_a_rescore=True, camb_solves=_SOLVES[0])
    out = {}
    for nm, d in (('613-bin, profiled', d613), ('555-bin, re-scored', d555)):
        a, C = fit_one_sided(sums[:3], d[:3])
        sig_meV = float(1000.0 / np.sqrt(C)) if C > 0 else float('nan')
        cross_meV = float(np.sqrt(2.0 * CROSS / C) * 1000.0) if C > 0 else float('nan')
        out[nm] = dict(a=a, C=C, sigma_meV=sig_meV, gaussian95_meV=GAUSS * sig_meV,
                       quadratic_crossing_meV=cross_meV,
                       slope_first_segment=float(d[1] / sums[1]) if sums[1] else None)
        print('\n    %-22s a %12.4f   C %12.4f   sigma %10.6f meV   1.645 sigma %10.6f meV'
              % (nm, a, C, sig_meV, GAUSS * sig_meV))
    rec['widths'] = out

    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    w6, w5 = out['613-bin, profiled']['sigma_meV'], out['555-bin, re-scored']['sigma_meV']
    g('Ⓓ⓵ more bins, less width: the `613`-bin width is the SMALLER of the two', w6 < w5,
      '613-bin %.6f meV against 555-bin %.6f meV (the latter a re-score)' % (w6, w5))

    miss = {nm: abs(out[nm]['gaussian95_meV'] / TARGET_MEV - 1.0) for nm in out}
    g('Ⓓ⓶ neither width reproduces the crossing of record under a Gaussian reading: `1.645 sigma` '
      'differs from the `2.71` crossing of `33.980256` meV by more than ten per cent relative on '
      'both scorers', all(v > 0.10 for v in miss.values()),
      ', '.join('%s %.4f' % (nm, miss[nm]) for nm in out))

    rec['gaussian_relative_miss'] = miss
    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    rec['seconds'] = round(time.time() - t0, 1)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s'
          % (len(_RAN), len(_FAILS), _SOLVES[0], rec['seconds']))
    print('  written: %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
