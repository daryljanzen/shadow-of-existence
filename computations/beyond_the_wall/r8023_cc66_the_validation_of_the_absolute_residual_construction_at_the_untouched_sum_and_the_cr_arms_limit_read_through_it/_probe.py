# -*- coding: utf-8 -*-
"""r8023 — the decisive multi-start probe of ONE node of ONE ladder.

WHY THIS FILE EXISTS.  `_polish.py` was written on the theory that a surviving dip
means an under-converged node starved of evaluations.  At `crerr_joint_hull`'s
Sigma = 0.1500 that theory is REFUTED by its own output: given a budget of 900 the
node stopped after 177 evaluations, so what stopped it was `profile_node`'s
fatol = 5e-3 / xatol = 1e-3 test on a collapsed simplex, NOT the budget, and
raising the budget again cannot move a stop the budget never caused.

And the node's committed x is IDENTICAL to the node above's -- the backward pass
copied it there -- so the two readings are the same parameter point evaluated at two
sums:

    chi2(Sigma = 0.1500, x*) = 733.1674
    chi2(Sigma = 0.2000, x*) = 728.6853

x* satisfies sum|x[0:4]| <= 1 at both sums (0.999961 and 0.999995, both on the
face), and the hull bound does not depend on Sigma, so x* is FEASIBLE at both.  The
constraint sets are identical and the fit at a fixed feasible point is 4.4885 chi2
BETTER at the higher sum.  That is not an optimiser artifact; it is the likelihood.

So the dip is an optimiser artifact only if Sigma = 0.1500 has a basin at least
4.4885 chi2 below 733.1674 that three starts (its own x, the node below, the node
above, each at budget 900) failed to find.  THAT is the question, and this file
answers it the only way it can be answered: by starting the profile from EVERY
node's committed x on the ladder -- thirteen starts spanning the whole scanned
range of the construction -- and reporting the lowest.

If nothing beats the incumbent, the non-monotonicity at that node is a property of
the profile and not of the search, and it must be reported as such rather than
polished again.  If something does beat it, the dip was a search failure after all
and the winning start names which part of the range the search had to be given.

Usage:  LIMFEV_PROBE=900 python3 -u _probe.py crerr_joint_hull 0.1500
"""
import io
import json
import os
import sys
import time

import _limit as L

BUDGET = int(os.environ.get('LIMFEV_PROBE', '900'))


def probe(name, target, maxfev=BUDGET):
    v = L.VARIANTS[name]
    con = L.Construction(v['arm'], zero_delta=v.get('zero_delta', False))
    err = con.worst_validation_error() if v['with_error'] else None
    paths = [os.path.join(L.OUT, name, '%.4f.json' % float(s)) for s in L.SUMS]
    rows = [json.load(io.open(p, encoding='utf-8')) for p in paths]
    i = [k for k, s in enumerate(L.SUMS) if abs(float(s) - target) < 1e-9]
    if not i:
        print('    %s is not a node of this ladder' % target)
        return None
    i = i[0]
    incumbent = float(rows[i]['total'])
    print('\n  %s at Sum = %.4f: %d starts, budget %d each, incumbent %.4f'
          % (name, target, len(rows), maxfev, incumbent))
    t0, best, best_from, results = time.time(), None, None, []
    for j, r in enumerate(rows):
        det = L.profile_node(con, target, list(r['x']), v['lensing'], v['bound'], err, maxfev)
        tot = float(det['total'])
        results.append(dict(start_sum=float(r['sum']), total=tot, nfev=int(det['nfev']),
                            hit_maxfev=bool(det['hit_maxfev'])))
        mark = ''
        if tot < incumbent - 1e-9:
            mark = '  <== BEATS THE INCUMBENT by %.4f' % (incumbent - tot)
        print('    start from Sum = %.4f  ->  %12.4f  nfev %4d%s  [%.0f s]%s'
              % (float(r['sum']), tot, det['nfev'],
                 ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0, mark), flush=True)
        if best is None or tot < best['total']:
            best, best_from = det, float(r['sum'])
    out = dict(variant=name, sum=float(target), incumbent=incumbent,
               budget=maxfev, starts=results,
               best=float(best['total']), best_start_sum=best_from,
               beat_incumbent=bool(float(best['total']) < incumbent - 1e-9),
               stopped_on_budget=bool(best['hit_maxfev']))
    json.dump(out, io.open(os.path.join(L.OUT, '%s.probe.%.4f.json' % (name, float(target))),
                           'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('    => lowest of %d starts: %.4f (from Sum = %.4f), incumbent %.4f -- %s'
          % (len(rows), out['best'], best_from, incumbent,
             'THE DIP WAS A SEARCH FAILURE' if out['beat_incumbent']
             else 'NOTHING BEAT THE INCUMBENT: the dip is in the profile, not the search'))
    return out


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    probe(a[0], float(a[1]))
