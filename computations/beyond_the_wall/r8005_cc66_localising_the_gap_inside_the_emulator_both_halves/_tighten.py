# -*- coding: utf-8 -*-
"""r8005 (cc66) -- WHY BAR (f) FAILS AT Sigma = 0.20 AND NOWHERE ELSE, as a separate diagnostic.

⛔ THIS IS NOT BAR (f) AND CANNOT ADJUDICATE IT.  `_reprofile.py`'s own docstring is right that
a different tolerance is a different profile, so nothing here is reported as (f)'s comparison.
(f) is adjudicated by `_reprofile.py` alone, at its registered 5e-03, and at Sigma = 0.20 it
FAILS: 614.635966 against `r7999`'s warm-started 614.626273, apart by +9.6929e-03.

⛭ WHAT THIS ASKS INSTEAD.  The bar was registered at 5e-03 -- the SAME number as the minimiser's
own `fatol`.  A Nelder-Mead that converges under `fatol = 5e-03` may stop that far above its local
minimum, so two runs of it can differ by about the sum of their tolerances, ~1e-02, with no
difference in the surface at all.  +9.69e-03 is almost exactly that, which makes the bar as
registered unable to tell a surface difference from its own stopping rule at that node.  Four
nodes argue the same way: 0.03 agrees with `r7999` to 4.8e-06 and 0.10 to 2.9e-04, which no
systematic warm-versus-cold offset would produce.

So: restart the SAME likelihood at Sigma = 0.20 under a tolerance ten times finer, twice --
⒜ from the emulator's own point again, and ⒝ from where the 5e-03 run stopped, which is the
standard restart that escapes a collapsed simplex.

    descends to <= 614.626273  -> the basin IS shared and (f)'s miss at 0.20 is the stopping rule
    stalls near 614.6360       -> the surface genuinely differs there and the point is elsewhere

Either way the finding is reported as what it is, and bar (f) still reads FAILED at 0.20 as
registered, because a bar is adjudicated against its own words and not against a kinder re-run.
"""
import io
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # `-I` drops the script dir
import _reprofile as RP                                                      # noqa: E402

SUM = 0.20
REF = 614.626273                                   # r7999's warm-started total at this node
OUT = os.path.join(RP.HERE, '_tighten')
XATOL = 1e-4
FATOL = 5e-4
MAXFEV = 1500


def run(start, label):
    calls = [0]

    def f(x):
        if not all(lo <= v <= hi for v, (lo, hi) in zip(x, RP.PL.BOX)):
            return 1e9
        _tot, det = RP.PL.score(SUM, *x, RP.MODE)
        calls[0] += 1
        return 1e9 if not det else RP.half_total(det)

    t0 = time.time()
    r = minimize(f, np.array(start, float), method='Nelder-Mead',
                 options=dict(xatol=XATOL, fatol=FATOL, maxfev=MAXFEV))
    tot_full, det = RP.PL.score(SUM, *r.x, RP.MODE)
    if not det:
        raise RuntimeError('the minimiser landed where CAMB will not solve')
    det.update(sum=float(SUM), kept=list(RP.KEPT), half_total=RP.half_total(det),
               total_full=float(tot_full), nfev=int(r.nfev), label=label,
               hit_maxfev=bool(r.nfev >= MAXFEV), start=[float(v) for v in start],
               free=RP.KEYS5, mode=RP.MODE, calls=int(calls[0]),
               xatol=XATOL, fatol=FATOL, maxfev=MAXFEV,
               r7999_warm=REF, apart=RP.half_total(det) - REF,
               descends_to_or_below_r7999=bool(RP.half_total(det) <= REF))
    print('  %-16s half %12.6f   r7999 %12.6f   apart %+.4e   nfev %d%s   [%.0f s]'
          % (label, det['half_total'], REF, det['half_total'] - REF, det['nfev'],
             ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0), flush=True)
    return det


def main():
    os.makedirs(OUT, exist_ok=True)
    coarse = json.load(io.open(os.path.join(RP.OUT, '0.200.json'), encoding='utf-8'))
    emulator_start = [float(v) for v in coarse['start']]
    where_it_stopped = [float(coarse[k]) for k in ('H0', 'Om', 'ombh2', 'ns', 'tau')]
    print('  node Sigma = %.2f, tolerance %g (was %g), r7999 warm %.6f, the 5e-03 run %.6f'
          % (SUM, FATOL, 5e-3, REF, coarse['half_total']), flush=True)
    out = {}
    for label, start in (('from_emulator', emulator_start),
                         ('from_where_it_stopped', where_it_stopped)):
        path = os.path.join(OUT, '%s.json' % label)
        if os.path.exists(path):
            print('  skip (already done): %s' % label, flush=True)
            out[label] = json.load(io.open(path, encoding='utf-8'))
            continue
        det = run(start, label)
        json.dump(det, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        out[label] = det
    best = min(d['half_total'] for d in out.values())
    verdict = ('the basin IS shared: a finer tolerance descends to or below r7999, so (f)-at-0.20 '
               'is the stopping rule and not the surface' if best <= REF else
               'the surface genuinely differs at this node: a tolerance ten times finer still '
               'stalls above r7999')
    rec = dict(sum=SUM, r7999_warm=REF, coarse=coarse['half_total'],
               coarse_apart=coarse['half_total'] - REF, best_fine=best,
               best_fine_apart=best - REF, xatol=XATOL, fatol=FATOL, maxfev=MAXFEV,
               runs={k: v['half_total'] for k, v in out.items()}, verdict=verdict,
               bar_f_at_0p20_as_registered='FAILED (+9.6929e-03 against a 5e-03 bar)')
    json.dump(rec, io.open(os.path.join(OUT, 'verdict.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('  => %s' % verdict, flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
