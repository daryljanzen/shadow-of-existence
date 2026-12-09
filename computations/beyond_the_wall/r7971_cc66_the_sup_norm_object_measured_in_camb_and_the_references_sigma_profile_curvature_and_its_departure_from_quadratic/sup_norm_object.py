#!/usr/bin/env python3
"""r7971 (cc66) item 1 -- 60's STATED OBJECT, MEASURED IN CAMB AT THIS SEAT'S OWN POINT.

Order `r7971` ㊸ ①: *㊶ ⑤ completed on `60`'s stated object* -- the sup-norm of
`Δ(lensed TT / unlensed TT)` on `100`-`1996`, one step in each parameter against one sum node, arms
separate -- and `r7967`'s registered reads scored on it.

** THE OBJECT IS 60's AND IS COPIED FROM ITS OWN STATEMENT, NOT RE-DERIVED ** (`FOR_66_FROM_60.md`,
`r7970` ⓵):

    the vector      the operator's own `ratio_tt`: lensed TT over unlensed TT, per multipole
    the whitening   NONE.  No covariance, no Cholesky factor, no 555-bin mask, no amplitude matching
    the window      the scored range, 100 <= l <= 1996
    the norm        the SUP-norm of the pointwise absolute difference, max|d ratio_tt|
    the base        tag S000, i.e. Sigma = 0
    the denominator tag S006, one sum node at Sigma = 0.06 eV against that same base
    the numerator   the LARGER OF THE TWO ARMS of one grid step, p and m measured separately

⛭ SO THE BASE IS Sigma = 0 AND THE PARAMETER STEPS ARE TAKEN THERE, not at this seat's own node:
60's construction anchors the whole comparison at `S000`, and a comparison re-anchored somewhere else
would not be the quantity 60 published.  The four parameter VALUES are still this seat's own point.

⛔ THIS IS NOT THE QUESTION `r7967` ⑤ ASKED.  That one asked what a step costs the SCORE, through a
whitened quadratic form on binned bandpowers; this asks what a step does to the operator's SHAPE on
raw multipoles.  60's own words for why they differ: the parameter-dependent gap is the absorption the
whitened metric includes and the sup-norm does not.  The whitened reading stays in `r7967`'s record as
a different and still-unasked question; it is not rescored here.

    python3 sup_norm_object.py
"""
import glob
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'sup_norm_object.json')

sys.path.insert(0, glob.glob(os.path.join(BW, 'r7946_60_*'))[0])
import compensators as CP                                                      # noqa: E402
REFD = CP.R

#: this seat's own point of record -- r7923's profile minimum (the r7967 / r7969 point)
X0 = dict(H0=68.398611536, OM=0.301316597, WB=0.022526822, NS=0.968718454, TAU=0.058107579)
BASE_SUM = 0.0                      #: tag S000
NODE_SUM = 0.06                     #: tag S006, one sum node
STEP = dict(H0=2.0, OM=0.015, WB=0.0008, NS=0.02)
PARS = ('H0', 'OM', 'WB', 'NS')
LO, HI = 100, 1996
#: 60's own figures, as FOR_66_FROM_60.md r7970 (1) states them
SIXTY = dict(H0=16.0746, OM=8.3537, WB=3.1327, NS=0.6364)
SIXTY_NODE = 0.001988266
SIXTY_WORSE_ARM = dict(H0='m', OM='m', WB='p', NS='m')
BAR = 3.0

_FAILS, _RAN, _SOLVES = [], [], [0]


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def ratio_tt(sum_ev, **over):
    """ONE CAMB solve -> the per-multipole lensed/unlensed TT ratio on the window"""
    import camb
    q = dict(X0)
    q.update(over)
    om_m = float(q['OM']) * (float(q['H0']) / 100.0) ** 2
    p = REFD._params(sum_ev, q['H0'], om_m, q['WB'], q['NS'], q['TAU'], 0.0)
    p = REFD._params(sum_ev, q['H0'], om_m, q['WB'], q['NS'], q['TAU'], p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar', 'unlensed_scalar'])
    _SOLVES[0] += 1
    lens = np.asarray(cl['lensed_scalar'], float)[:, 0]
    unl = np.asarray(cl['unlensed_scalar'], float)[:, 0]
    n = min(lens.shape[0], unl.shape[0])
    ls = np.arange(n, dtype=int)
    m = (ls >= LO) & (ls <= HI)
    #: ⛔ a zero in the DENOMINATOR is the one way this object stops existing: report it, never patch
    bad = int(np.sum(unl[:n][m] == 0.0))
    return lens[:n][m] / unl[:n][m], bad, int(m.sum())


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7971', node='cc66', item=1, point=dict(X0), steps=dict(STEP),
               base_sum=BASE_SUM, node_sum=NODE_SUM, window=[LO, HI], bar=BAR,
               sixty=dict(SIXTY), sixty_node=SIXTY_NODE,
               object="60's own: unwhitened sup-norm of d(lensed TT/unlensed TT), arms separate")
    print('\n  the point: %s   at the base sum %.2f eV'
          % (', '.join('%s %.6f' % (k, X0[k]) for k in PARS), BASE_SUM))

    base, bad0, nb = ratio_tt(BASE_SUM)
    node, bad1, _ = ratio_tt(NODE_SUM)
    rec['bins'] = nb
    rec['zero_denominators'] = bad0 + bad1
    print('    the window carries %d integer multipole(s), %d to %d; %d zero denominator(s)'
          % (nb, LO, HI, bad0 + bad1))

    node_sup = float(np.max(np.abs(node - base)))
    rec['node_sup'] = node_sup
    print('\n  Ⓝ  THE DENOMINATOR: one sum node of %.2f eV against the base' % NODE_SUM)
    print('    CAMB  %.9f        60`s instrument  %.9f        ratio  %.6f'
          % (node_sup, SIXTY_NODE, node_sup / SIXTY_NODE))

    print('\n  Ⓢ  THE NUMERATORS: both arms of each step, separately, as 60 takes them')
    print('  ' + '-' * 102)
    print('    %-4s %-10s %14s %14s %7s %14s %12s %10s'
          % ('par', 'step', '+ arm', '- arm', 'worse', 'worst', 'ratio', "60's"))
    rows = {}
    for p in PARS:
        arms = {}
        for sgn, s in (('p', +1.0), ('m', -1.0)):
            v, badp, _ = ratio_tt(BASE_SUM, **{p: X0[p] + s * STEP[p]})
            rec['zero_denominators'] += badp
            arms[sgn] = float(np.max(np.abs(v - base)))
        worse = 'p' if arms['p'] >= arms['m'] else 'm'
        worst = arms[worse]
        rows[p] = dict(step=STEP[p], arm_p=arms['p'], arm_m=arms['m'], worse_arm=worse,
                       worst=worst, ratio=worst / node_sup, sixty=SIXTY[p],
                       factor_against_sixty=(worst / node_sup) / SIXTY[p],
                       within_bar=bool(1.0 / BAR <= (worst / node_sup) / SIXTY[p] <= BAR),
                       arm_matches_sixty=bool(worse == SIXTY_WORSE_ARM[p]))
        print('    %-4s %-10.4g %14.9f %14.9f %7s %14.9f %12.4f %10.4f'
              % (p, STEP[p], arms['p'], arms['m'], worse, worst, worst / node_sup, SIXTY[p]))
    rec['rows'] = rows
    rec['camb_solves'] = _SOLVES[0]
    print('    CAMB solves taken: %d (registered bound: ten)' % _SOLVES[0])

    # -- the registered reads -------------------------------------------------------------------
    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    g('Ⓐ⓵ the denominator is the same size in both codes: CAMB`s own sum-node sup-norm is within a '
      'factor of 3 of 60`s `0.001988266`',
      1.0 / BAR <= node_sup / SIXTY_NODE <= BAR,
      'CAMB %.9f against 60`s %.9f, a factor %.6f' % (node_sup, SIXTY_NODE, node_sup / SIXTY_NODE))

    order = [p for p in sorted(PARS, key=lambda q: -rows[q]['ratio'])]
    inversions = [(PARS[i], PARS[i + 1]) for i in range(len(PARS) - 1)
                  if rows[PARS[i]]['ratio'] <= rows[PARS[i + 1]]['ratio']]
    rec['ordering'] = order
    rec['inversions'] = inversions
    g('Ⓐ⓶ the ORDERING is physics and CAMB shares it: `H0` > `Om` > `wb` > `ns` on the stated '
      'object', not inversions,
      'CAMB`s order is %s%s' % (' > '.join(order),
                                ('; inverted pair(s): '
                                 + ', '.join('%s/%s' % ab for ab in inversions))
                                if inversions else ''))

    g('Ⓐ⓷ the headline sign survives: CAMB`s `H0` ratio against the `0.06` eV sum node is above `1`',
      rows['H0']['ratio'] > 1.0, 'H0 ratio %.6f' % rows['H0']['ratio'])

    missed = [p for p in PARS if not rows[p]['within_bar']]
    g('Ⓐ⓸ THE BAR THAT CAN ACTUALLY FAIL: each of the four CAMB ratios lies within a factor of 3 of '
      '60`s', not missed,
      ('every one holds: ' if not missed else 'missed by %s: ' % ', '.join(missed))
      + ', '.join('%s %.4f vs %.4f (x%.3f)'
                  % (p, rows[p]['ratio'], SIXTY[p], rows[p]['factor_against_sixty'])
                  for p in PARS))

    g('Ⓐ⓹ `ns` is below one in CAMB too: the sum node moves the ratio more than an `ns` step does',
      rows['NS']['ratio'] < 1.0, 'ns ratio %.6f' % rows['NS']['ratio'])

    agree = [p for p in PARS if rows[p]['arm_matches_sixty']]
    g('Ⓐ⓺ the arms agree on which side is worse for at least three of the four parameters',
      len(agree) >= 3,
      '%d of four agree (%s); 60`s worse arms are %s'
      % (len(agree), ', '.join(agree) or 'none',
         ', '.join('%s %s' % (p, SIXTY_WORSE_ARM[p]) for p in PARS)))

    g('Ⓐ⓻ ⌗ AND THE OBJECT EXISTS EVERYWHERE IT WAS MEASURED: no unlensed TT value in the window is '
      'zero, in any of the ten solves, so no ratio was patched or dropped',
      rec['zero_denominators'] == 0, '%d zero denominator(s)' % rec['zero_denominators'])

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    rec['seconds'] = round(time.time() - t0, 1)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed; %d CAMB solve(s) in %.1f s'
          % (len(_RAN), len(_FAILS), _SOLVES[0], rec['seconds']))
    print('  written: %s' % os.path.basename(OUT))
    print('\n  VERDICT: ' + ('ALL REGISTERED READS HOLD' if not _FAILS
                             else 'DOES NOT HOLD: ' + '; '.join(l.split(':')[0] for l in _FAILS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
