#!/usr/bin/env python3
"""r7975 (cc66) item 3 -- THE CMB RISE FROM Sigma ALONE, AGAINST THE PART THE COMPENSATORS ADD.

Order `r7975` ㊺ ③: *the same split `60` is doing, on your side: your CMB rise 0 -> 0.030 (or
0 -> 0.010 with ①'s node) from Sigma ALONE at your Sigma = 0 optimum, against the part the
COMPENSATORS add, by parameter.*

THE CONSTRUCTION, and it is the only one that answers the question as asked:
  `alone`     all five parameters HELD at the Sigma = 0 optimum, Sigma raised to the node
  `profiled`  the node's own re-minimised point, read from `nodes/` -- not recomputed here
  `compensators = profiled - alone`, which is NEGATIVE if the free parameters are doing their job
  per parameter: ONE parameter moved from its Sigma = 0 value to its node value, the other four
  left at Sigma = 0, with Sigma at the node -- so each number is that parameter's own contribution
  at the Sigma = 0 point and NOT a term in an exact decomposition

⛭ THE PER-PARAMETER NUMBERS DO NOT SUM TO THE WHOLE AND THE RECORD SAYS SO: the five single moves
are measured at one corner of a five-dimensional move, so their sum differs from the joint effect by
the cross terms, which are reported rather than hidden.  `r7968` found the same shape on `60`'s side
(four single-freeze shares summing to 4.4 rather than to one), and a sum that is quoted as a
partition is the error that finding warns against.

    python3 compensator_split.py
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
OUT = os.path.join(HERE, 'compensator_split.json')
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R53 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
sys.path.insert(0, R53)
import profile_likeforlike as PL                                               # noqa: E402

MODE = 'rd_camb'
KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']
NODE = 0.010
_RAN, _FAILS, _SOLVES = [], [], [0]


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def score(sum_ev, v):
    _SOLVES[0] += 1
    return PL.score(sum_ev, *[v[k] for k in KEYS5], MODE)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    p0 = json.load(io.open(os.path.join(R39, 'channel_test.json'),
                           encoding='utf-8'))['rows']['free']['points']['0.000']
    base = {k: float(p0[k]) for k in KEYS5}
    npath = os.path.join(HERE, 'nodes', 'free_%.3f.json' % NODE)
    if not os.path.exists(npath):
        print('  ⛔ NOT EVALUABLE: the Sigma = %.3f node has not been profiled yet' % NODE)
        return 1
    nd = json.load(io.open(npath, encoding='utf-8'))
    prof = {k: float(nd[k]) for k in KEYS5}
    print('\n  the Sigma = 0 optimum: %s' % ', '.join('%s %.9f' % (k, base[k]) for k in KEYS5))
    print('  the Sigma = %.3f node:  %s' % (NODE, ', '.join('%s %.9f' % (k, prof[k])
                                                            for k in KEYS5)))

    _, d0 = score(0.0, base)
    _, dalone = score(NODE, base)
    cmb0, cmb_alone, cmb_prof = (float(d0['chi2_cmb']), float(dalone['chi2_cmb']),
                                 float(nd['chi2_cmb']))
    rise_alone = cmb_alone - cmb0
    rise_prof = cmb_prof - cmb0
    comp_total = rise_prof - rise_alone

    print('\n  Ⓢ  THE SPLIT ON 0 -> %.3f eV, IN THE CMB TERM' % NODE)
    print('  ' + '-' * 102)
    print('    chi2_cmb at Sigma = 0                       %14.6f' % cmb0)
    print('    Sigma raised ALONE, parameters held         %14.6f   rise %+.6f'
          % (cmb_alone, rise_alone))
    print('    the node`s own re-minimised point           %14.6f   rise %+.6f'
          % (cmb_prof, rise_prof))
    print('    ⇒ what the compensators contribute          %14s   %+.6f' % ('', comp_total))

    print('\n  Ⓟ  BY PARAMETER: one moved to its node value, the other four held at Sigma = 0')
    print('  ' + '-' * 102)
    print('    %-8s %16s %16s %16s' % ('par', 'its move', 'chi2_cmb', 'contribution'))
    per = {}
    for k in KEYS5:
        v = dict(base)
        v[k] = prof[k]
        _, dk = score(NODE, v)
        per[k] = dict(move=prof[k] - base[k], chi2_cmb=float(dk['chi2_cmb']),
                      contribution=float(dk['chi2_cmb']) - cmb_alone)
        print('    %-8s %+16.9f %16.6f %+16.6f'
              % (k, per[k]['move'], per[k]['chi2_cmb'], per[k]['contribution']))
    ssum = sum(per[k]['contribution'] for k in KEYS5)
    cross = comp_total - ssum
    print('    %-8s %16s %16s %+16.6f' % ('sum', '', '', ssum))
    print('    ⌗ the five single moves sum to %+.6f against the joint %+.6f, so the cross terms '
          'carry %+.6f and NO PARTITION IS QUOTED' % (ssum, comp_total, cross))

    rec = dict(revision='r7975', node='cc66', item=3, node_sum=NODE, base=base, profiled=prof,
               chi2_cmb_at_zero=cmb0, chi2_cmb_sigma_alone=cmb_alone,
               chi2_cmb_profiled=cmb_prof, rise_alone=rise_alone, rise_profiled=rise_prof,
               compensator_contribution=comp_total, per_parameter=per,
               single_move_sum=ssum, cross_terms=cross, camb_solves=_SOLVES[0])

    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    g('Ⓒ⓵ THE COMPENSATORS SUBTRACT: raising Sigma with the five parameters held at the Sigma = 0 '
      'optimum costs MORE in the CMB term than the re-profiled rise does, so their contribution is '
      'negative', comp_total < 0.0,
      'alone %+.6f against profiled %+.6f -- the compensators contribute %+.6f'
      % (rise_alone, rise_prof, comp_total))

    big = min(per, key=lambda k: per[k]['contribution'])
    rec['largest_single_contribution'] = big
    g('Ⓒ⓶ `H0` is the largest single compensator contribution to that difference by absolute '
      'chi-squared', big == 'H0',
      ', '.join('%s %+.6f' % (k, per[k]['contribution']) for k in KEYS5))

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
